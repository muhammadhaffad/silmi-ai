"""Build a verified synthetic weekly report from a retrieved MCP snapshot.

Usage: python scripts/buat_laporan_marketing_pdf.py INPUT_JSON OUTPUT_PDF
Dependencies: reportlab, pypdf, pypdfium2 (Hermes documents environment).
"""
import argparse
import datetime as dt
import json
import math
import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from pypdf import PdfReader
import pypdfium2


BLUE = colors.HexColor('#153650')
TEAL = colors.HexColor('#087f8c')
PALE = colors.HexColor('#eff6f8')
ORANGE = colors.HexColor('#aa4b13')
GRAY = colors.HexColor('#546575')
WIDTH, HEIGHT = landscape(A4)
BODY_WIDTH = WIDTH - 76


def idnum(value, digits=0):
    return f'{value:,.{digits}f}'.replace(',', '_').replace('.', ',').replace('_', '.')


def pct(value):
    return idnum(value * 100, 2) + '%'


def money(value):
    return idnum(value / 1000000, 2)


def ratio(a, b):
    return a / b if b else None


def total_vectors(mapping, key):
    return [sum(obj[key][i] for obj in mapping.values()) for i in range(4)]


def change(values):
    return [None] + [ratio(values[i] - values[i-1], values[i-1]) for i in range(1, 4)]


def run(input_path, output_path):
    data = json.loads(input_path.read_text(encoding='utf-8'))
    serials = data['week_end_serials']
    week_ends = [dt.date(1899, 12, 30) + dt.timedelta(days=n) for n in serials]
    assert week_ends == [dt.date(2027, 1, d) for d in (7, 14, 21, 28)]
    weeks = [f'M{i+1}<br/>{i*7+1:02d}-{i*7+7:02d} Jan 2027' for i in range(4)]
    c = data['channels']
    assert len(c) == 4 and all(len(v) == 4 for o in c.values() for v in o.values())
    rev, ads, profit = [total_vectors(c, key) for key in ('omzet', 'ads', 'laba_sumber')]
    account_raw = json.JSONDecoder().raw_decode(Path(data['account_check_spill']).read_text(encoding='utf-8').lstrip())[0]
    account_rows = [r for r in account_raw['rows'][1:] if r and isinstance(r[0], (int, float)) and r[2]]
    assert len(account_rows) == 4
    accounts = {r[2]: r for r in account_rows}
    for name, obj in c.items():
        r = accounts[name]
        assert r[0] == 46388 and r[1] == 46415
        assert sum(obj['omzet']) == r[4] and sum(obj['ads']) == r[6]
        assert math.isclose(sum(obj['omzet']) / sum(obj['ads']), r[12])
    targets = {name: r[3] for name, r in accounts.items()}
    sh = data['shopee']
    orders, visitors = [total_vectors(sh, key) for key in ('pesanan', 'pengunjung')]
    pr = data['produk_official']
    volume, cancelled = [total_vectors(pr, key) for key in ('volume_F', 'batal_pcs')]
    assert volume == sh['Silmi Official']['pesanan'], 'Fixture-only reconciliation mismatch'
    live, tk, leads = [data[k] for k in ('live', 'tiktok', 'leads')]
    assert all(live['total_biaya'][i] == live['biaya_iklan'][i] + live['biaya_koin'][i] + live['biaya_gaji'][i] for i in range(4))
    assert all(tk['impresi'][i] == tk['impresi_kartu'][i] + tk['impresi_affiliate'][i] + tk['impresi_video'][i] for i in range(4))
    weekly_points = {}
    for key in ('poin_booster_rows', 'poin_bulanan_rows'):
        rows = data[key]
        assert set(r[0] for r in rows) == set(serials)
        weekly_points[key] = [sum(r[1] for r in rows if r[0] == date) for date in serials]
    sv, em = data['target_selvi'], data['target_emil']
    sv_delta, em_delta = total_vectors(sv, 'delta'), total_vectors(em, 'delta')
    sv_target = sum(x['target'] for x in sv.values())
    em_target = sum(x['target'] for x in em.values())
    sumrev, sumads, sumprofit = sum(rev), sum(ads), sum(profit)
    total_target = sum(targets.values())
    metrics = {
        'weeks': [d.isoformat() for d in week_ends],
        'weekly_omzet': rev, 'weekly_ads': ads, 'weekly_laba_sumber': profit,
        'omzet_total': sumrev, 'target_total': total_target,
        'achievement': sumrev / total_target, 'gap': total_target-sumrev,
        'roas_proxy_total': sumrev/sumads,
        'weekly_orders_shopee': orders, 'weekly_visitors_shopee': visitors,
        'shopee_period_conversion': sum(orders)/sum(visitors),
        'product_cancel_ratio': sum(cancelled)/sum(volume),
        'live_conversion_retained': sum(live['transaksi'])/sum(live['bertahan']),
        'tiktok_conversion': sum(tk['transaksi'])/sum(tk['pengunjung']),
        'leads_conversion': sum(leads['closing'])/sum(leads['jumlah']),
        'selvi_total': sum(sv_delta), 'emil_total': sum(em_delta),
        'points': weekly_points,
        'checks': {'channels_reconcile_account_snapshot': True, 'product_volume_matches_fixture_official_orders': True,
                   'live_cost_components': True, 'tiktok_impression_components': True,
                   'source_count': len(data['sources']), 'channel_weeks': len(c)*4,
                   'shopee_store_weeks': len(sh)*4, 'product_weeks': len(pr)*4},
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    scratch = input_path.parent
    (scratch / 'marketing-2027-01-metrics.json').write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding='utf-8')

    regular = Path('C:/Windows/Fonts/arial.ttf')
    bold = Path('C:/Windows/Fonts/arialbd.ttf')
    assert regular.exists() and bold.exists(), 'Unicode fonts missing'
    pdfmetrics.registerFont(TTFont('ReportFont', str(regular)))
    pdfmetrics.registerFont(TTFont('ReportBold', str(bold)))
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='TitleLocal', fontName='ReportBold', fontSize=23, leading=28, textColor=BLUE, spaceAfter=10))
    styles.add(ParagraphStyle(name='SectionLocal', fontName='ReportBold', fontSize=16, leading=20, textColor=BLUE, spaceAfter=9))
    styles.add(ParagraphStyle(name='SubLocal', fontName='ReportBold', fontSize=10.4, leading=14, textColor=TEAL, spaceBefore=8, spaceAfter=5))
    styles.add(ParagraphStyle(name='BodyLocal', fontName='ReportFont', fontSize=9.2, leading=13.2, spaceAfter=7, textColor=BLUE))
    styles.add(ParagraphStyle(name='SmallLocal', fontName='ReportFont', fontSize=7.6, leading=10, textColor=GRAY, spaceAfter=5))
    styles.add(ParagraphStyle(name='CellLocal', fontName='ReportFont', fontSize=8.1, leading=10.6, textColor=BLUE))
    styles.add(ParagraphStyle(name='CellRightLocal', parent=styles['CellLocal'], alignment=TA_RIGHT))
    styles.add(ParagraphStyle(name='CellHeadLocal', fontName='ReportBold', fontSize=8, leading=10.2, textColor=colors.white))
    story = []
    def para(text, style='BodyLocal'):
        return Paragraph(text, styles[style])
    def p(text, style='BodyLocal'):
        story.append(para(text, style))
    def page(title):
        if story:
            story.append(PageBreak())
        p(title, 'SectionLocal')
    def table(headers, rows, widths=None):
        widths = widths or [BODY_WIDTH / len(headers)] * len(headers)
        grid = [[para(str(x), 'CellHeadLocal') for x in headers]]
        for row in rows:
            grid.append([
                para(str(x), 'CellRightLocal' if i > 0 and re.fullmatch(r'[-+]?[\d.,]+%?', str(x)) else 'CellLocal')
                for i, x in enumerate(row)
            ])
        t = Table(grid, colWidths=widths, repeatRows=1, hAlign='LEFT')
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), BLUE), ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, PALE]),
            ('GRID', (0,0), (-1,-1), 0.35, colors.HexColor('#d5e1e6')),
            ('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING',(0,0),(-1,-1),6),
            ('RIGHTPADDING',(0,0),(-1,-1),6), ('TOPPADDING',(0,0),(-1,-1),5),
            ('BOTTOMPADDING',(0,0),(-1,-1),5),
        ]))
        story.extend([t, Spacer(1, 7)])
    def weekly_table(rows, last='Total / rasio periode'):
        table(['Metrik / satuan']+weeks+[last], rows, [190]+[(BODY_WIDTH-190)/5]*5)
    def src(keys):
        selected = [s for s in data['sources'] if s['key'] in keys]
        parts = [f"gid {s['gid']} · {escape(s['used'])}" for s in selected]
        p('Sumber: TEST LAPORAN SALES | ' + ' ; '.join(parts) + '. Render UNFORMATTED_VALUE; diambil 14 Des 2026.', 'SmallLocal')
    def row_values(label, values, fmt=idnum, total=None):
        return [label] + [fmt(x) for x in values] + [fmt(sum(values) if total is None else total)]
    def ratio_row(label, nums, dens):
        return [label] + [pct(a/b) if b else 'N/A' for a,b in zip(nums,dens)] + [pct(sum(nums)/sum(dens)) if sum(dens) else 'N/A']

    # PAGE 1
    p('SILMI | MARKETING-SALES', 'SmallLocal')
    p('Laporan perbandingan mingguan', 'TitleLocal')
    p('<b>SIMULASI / DATA DUMMY — BUKAN KINERJA BISNIS NYATA</b><br/>Periode analisis: 1–28 Januari 2027 · Empat minggu lengkap · Disusun 14 Desember 2026.', 'BodyLocal')
    weekly_table([
        row_values('Omzet 4 kanal (Rp juta)', rev, money),
        row_values('Biaya iklan kanal (Rp juta)', ads, money),
        row_values('Laba tercatat sumber (Rp juta)', profit, money),
        row_values('Pesanan Shopee (pesanan)', orders),
        ratio_row('Konversi Shopee (pesanan/kunjungan)', orders, visitors),
    ])
    p(f'<b>Inti simulasi.</b> Omzet empat kanal berjumlah Rp{idnum(sumrev)} dengan pencapaian {pct(sumrev/total_target)} terhadap target Rp{idnum(total_target)}. Kenaikan omzet M4 terhadap M1 sebesar {pct(rev[-1]/rev[0]-1)}, tetapi masih ada gap Rp{idnum(total_target-sumrev)}. Ini menunjukkan contoh bagaimana pertumbuhan mingguan dapat tetap belum memenuhi target bulanan.', 'BodyLocal')
    p('<b>Perubahan periode disetujui pengguna.</b> Permintaan awal “1 bulan ke belakang” mengarah ke 14 November–13 Desember 2026. Pengguna memilih data dummy 1–28 Januari 2027 karena seri mingguan aktual periode awal belum tersedia pada sumber yang diperiksa. Januari 2027 berada di masa depan terhadap tanggal penyusunan. Empat minggu ini berjumlah 28 hari, bukan seluruh Januari; 29–31 Januari tidak tercakup.', 'BodyLocal')
    p('<b>Cakupan.</b> Analisis meliputi kanal online, funnel Shopee, pembatalan produk, live, TikTok, leads landing page, target toko Selvi, target mitra Emil dan poin program. Bukan audit seluruh 42 tab. Angka simulasi diambil dari Sheets, tidak dibuat ulang atau ditulis ke Sheets oleh laporan ini.', 'BodyLocal')
    src(['channels','shopee','account_check'])

    # PAGE 2
    page('1. Omzet kanal dan pencapaian target')
    weekly_table([row_values(name+' (Rp juta)', obj['omzet'], money) for name,obj in c.items()] + [row_values('TOTAL 4 KANAL (Rp juta)', rev, money)])
    p(f'<b>Tren.</b> Pertumbuhan total berurutan M2/M1 {pct(rev[1]/rev[0]-1)}, M3/M2 {pct(rev[2]/rev[1]-1)}, dan M4/M3 {pct(rev[3]/rev[2]-1)}. Nilai tambah nominal minggu terakhir Rp{idnum(rev[3]-rev[2])}; porsi M4 mencapai {pct(rev[3]/sumrev)} dari periode. Pertumbuhan masih positif, tetapi persentase melandai saat basis omzet membesar; pola monoton pada dummy tidak membuktikan tren pasar.', 'BodyLocal')
    table(['Kanal','Total (Rp juta)','Target bulan (Rp juta)','Capaian','Gap (Rp juta)'], [[name,money(sum(o['omzet'])),money(targets[name]),pct(sum(o['omzet'])/targets[name]),money(targets[name]-sum(o['omzet']))] for name,o in c.items()], [190,140,150,120,BODY_WIDTH-600])
    top2 = sum(sum(c[name]['omzet']) for name in ('Silmi Store','Silmi Official'))
    p(f'<b>Konsentrasi dan prioritas.</b> Official dan Store menyumbang {pct(top2/sumrev)} omzet empat kanal. Official memiliki gap nominal Rp{idnum(targets["Silmi Official"]-sum(c["Silmi Official"]["omzet"]))}; TikTok capaian relatif terendah, {pct(sum(c["Silmi (tiktok)"]["omzet"])/targets["Silmi (tiktok)"])}. Prioritas contoh: lindungi kanal besar sambil memperbaiki kualitas konversi TikTok, bukan menyamakan anggaran semua kanal. Target di sini target bulan penuh dari snapshot, tidak diprorata menjadi target mingguan.', 'BodyLocal')
    src(['channels','account_check'])

    # PAGE 3
    page('2. Efisiensi iklan dan laba tercatat')
    weekly_table([
        row_values('Omzet kanal (Rp juta)', rev, money),
        row_values('Biaya iklan (Rp juta)', ads, money),
        ['Omzet / biaya iklan (kali)']+[idnum(a/b,2) for a,b in zip(rev,ads)]+[idnum(sumrev/sumads,2)],
        ratio_row('Beban iklan / omzet (%)', ads, rev),
        row_values('Laba tercatat (Rp juta)', profit, money),
        ratio_row('Laba tercatat / omzet (%)', profit, rev),
    ])
    p(f'<b>Observasi.</b> Omzet M4/M1 tumbuh {pct(rev[-1]/rev[0]-1)}, sedangkan biaya iklan tumbuh {pct(ads[-1]/ads[0]-1)}. Rasio omzet/iklan membaik dari {idnum(rev[0]/ads[0],2)} menjadi {idnum(rev[-1]/ads[-1],2)} kali. Laba tercatat total Rp{idnum(sumprofit)} atau {pct(sumprofit/sumrev)} omzet. Angka laba disalin dari teks “laba” pada analisa; komponen biaya lengkap dan definisi laba bersih belum diaudit.', 'BodyLocal')
    table(['Kanal','Omzet/iklan (kali)','Iklan/omzet','Laba sumber (Rp juta)','Margin sumber'], [[name,idnum(sum(o['omzet'])/sum(o['ads']),2),pct(sum(o['ads'])/sum(o['omzet'])),money(sum(o['laba_sumber'])),pct(sum(o['laba_sumber'])/sum(o['omzet']))] for name,o in c.items()], [190,145,125,155,BODY_WIDTH-615])
    p('<b>Interpretasi dan risiko.</b> Rasio memakai seluruh omzet kanal dibagi biaya iklan, bukan penjualan yang terbukti teratribusi iklan; sebut sebagai proxy ROAS/efisiensi kanal. Biaya pada perhitungan ini sebelum PPN, berbeda dari kolom biaya+PPN di snapshot. TikTok perlu perhatian karena laba M1 negatif dan M2 impas sebelum menjadi positif. Jangan menyimpulkan kenaikan iklan menyebabkan pertumbuhan: harga, promo, stok dan atribusi tidak tersedia. Uji anggaran bertahap dengan laba kontribusi dan pembatalan sebagai pagar pengaman; jangan mengambil keputusan belanja aktual dari dummy.', 'BodyLocal')
    src(['channels','account_check'])

    # PAGE 4
    page('3. Shopee: trafik, konversi dan pembatalan produk')
    weekly_table([
        row_values('Pesanan seluruh 3 toko', orders), row_values('Kunjungan toko (bukan unik lintas waktu)', visitors),
        ratio_row('Konversi pesanan / kunjungan', orders, visitors),
        row_values('Volume F Official (pcs)', volume), row_values('Pembatalan produk Official (pcs)', cancelled),
        ratio_row('Rasio batal / volume F (pcs/pcs)', cancelled, volume),
    ])
    p(f'<b>Funnel.</b> Pesanan meningkat dari {orders[0]} menjadi {orders[-1]}, tumbuh {pct(orders[-1]/orders[0]-1)}; kunjungan naik {pct(visitors[-1]/visitors[0]-1)}. Konversi gabungan bertambah {idnum((orders[-1]/visitors[-1]-orders[0]/visitors[0])*100,2)} poin persentase. Karena kenaikan pesanan melebihi kenaikan trafik, simulasi menunjukkan perbaikan konversi juga berperan secara aritmetis. Konversi periode {pct(sum(orders)/sum(visitors))} dihitung dari total pesanan/total kunjungan, bukan rata-rata persentase toko/minggu. Kunjungan dapat mencakup orang yang sama berkali-kali.', 'BodyLocal')
    table(['Produk (dummy; Official saja)','Volume F periode (pcs)','Batal periode (pcs)','Rasio batal'], [[name,idnum(sum(o['volume_F'])),idnum(sum(o['batal_pcs'])),pct(sum(o['batal_pcs'])/sum(o['volume_F']))] for name,o in pr.items()], [280,165,165,BODY_WIDTH-610])
    p(f'<b>Kualitas penjualan.</b> Rasio pembatalan produk Official turun dari {pct(cancelled[0]/volume[0])} ke {pct(cancelled[-1]/volume[-1])}; periode {sum(cancelled)} pcs dari volume {sum(volume)} pcs. Periksa alasan batal, ukuran/stok dan waktu proses; penyebab belum tersedia. Kolom F/G/H produk adalah representasi tumpang tindih, sehingga hanya F digunakan. Kesamaan jumlah F dengan pesanan Official adalah rekonsiliasi fixture dummy, bukan bukti satu pcs sama satu pesanan di bisnis nyata. Jangan mengurangkan batal produk dari total pesanan tiga toko.', 'BodyLocal')
    src(['shopee','produk_official'])

    # PAGE 5
    page('4. Live: produktivitas, retensi dan biaya')
    weekly_table([
        row_values('Durasi (jam)', live['durasi_jam']), row_values('Penonton (hitungan sumber)', live['penonton']),
        row_values('Penonton bertahan (hitungan)', live['bertahan']), ratio_row('Retensi = bertahan / penonton', live['bertahan'], live['penonton']),
        row_values('Transaksi (transaksi)', live['transaksi']), ratio_row('CR = transaksi / penonton bertahan',live['transaksi'],live['bertahan']),
        row_values('Omzet live (Rp juta)', live['omzet'], money), row_values('Biaya live (Rp juta)',live['total_biaya'],money),
    ])
    p(f'<b>Produktivitas.</b> Durasi konstan {live["durasi_jam"][0]} jam per minggu; penonton/jam naik dari {idnum(live["penonton"][0]/8)} ke {idnum(live["penonton"][-1]/8)}. Omzet/jam naik dari Rp{idnum(live["omzet"][0]/8)} menjadi Rp{idnum(live["omzet"][-1]/8)}. Retensi naik {idnum((live["bertahan"][-1]/live["penonton"][-1]-live["bertahan"][0]/live["penonton"][0])*100,2)} poin persentase. Dalam simulasi, peningkatan tidak berasal dari penambahan jam, melainkan kenaikan jangkauan dan rasio funnel.', 'BodyLocal')
    p(f'<b>Efisiensi dan definisi.</b> Biaya total Rp{idnum(sum(live["total_biaya"]))} mencakup iklan, koin dan gaji yang tercatat. Biaya/transaksi berubah dari Rp{idnum(live["total_biaya"][0]/live["transaksi"][0])} menjadi Rp{idnum(live["total_biaya"][-1]/live["transaksi"][-1])}. CR periode terhadap penonton bertahan {pct(sum(live["transaksi"])/sum(live["bertahan"]))}; bila pembaginya semua penonton, hasilnya {pct(sum(live["transaksi"])/sum(live["penonton"]))}. Keduanya tidak dapat dipertukarkan. Selisih omzet-biaya live bukan laba bersih karena HPP dan biaya kanal lain belum lengkap.', 'BodyLocal')
    p('<b>Tindakan contoh.</b> Pertahankan slot/jam pengamatan yang setara, uji pembukaan live dan demonstrasi produk, lalu ukur retensi, checkout dan biaya/transaksi. Durasi “bertahan” dan keunikan penonton belum didefinisikan oleh sumber. Omzet live adalah metrik aktivitas yang dapat sudah masuk kanal; tidak ditambahkan ke omzet empat kanal. Tidak ada dasar dari fixture untuk memperpanjang jam kerja atau menambah staf secara aktual.', 'BodyLocal')
    src(['live'])

    # PAGE 6
    page('5. TikTok dan landing page: kualitas funnel')
    clicks = [tk['klik_kartu'][i]+tk['klik_affiliate'][i]+tk['klik_video'][i] for i in range(4)]
    weekly_table([
        row_values('Impresi TikTok',tk['impresi']), row_values('Pengunjung TikTok',tk['pengunjung']),
        row_values('Klik komponen TikTok (jumlah)', clicks), row_values('Transaksi TikTok',tk['transaksi']),
        ratio_row('CR TikTok = transaksi/pengunjung',tk['transaksi'],tk['pengunjung']),
        row_values('Leads landing page',leads['jumlah']), row_values('Closing landing page',leads['closing']),
        ratio_row('Closing / leads',leads['closing'],leads['jumlah']),
    ])
    p(f'<b>TikTok.</b> Impresi naik {pct(tk["impresi"][-1]/tk["impresi"][0]-1)} dari M1 ke M4; transaksi dari {tk["transaksi"][0]} ke {tk["transaksi"][-1]}. CR naik dari {pct(tk["transaksi"][0]/tk["pengunjung"][0])} ke {pct(tk["transaksi"][-1]/tk["pengunjung"][-1])}; periode {pct(sum(tk["transaksi"])/sum(tk["pengunjung"]))}. Total impresi cocok dengan jumlah impresi kartu, affiliate dan video. Klik komponen dijumlah sebagai aktivitas, bukan pengguna unik. Jangan menyamakan klik dengan pengunjung atau menyebut rasio klik/impresi sebagai CTR resmi tanpa definisi deduplikasi.', 'BodyLocal')
    p(f'<b>Leads.</b> Periode mencatat {sum(leads["jumlah"])} leads dan {sum(leads["closing"])} closing, rasio {pct(sum(leads["closing"])/sum(leads["jumlah"]))}. M1 memiliki nol closing yang sah, sehingga persentase pertumbuhan closing M2/M1 tidak terdefinisi, bukan tak terhingga. M4 mencapai {pct(leads["closing"][-1]/leads["jumlah"][-1])}. Catatan sumber menyebut CTA, katalog dan follow-up; ini narasi fixture, bukan bukti kausal keberhasilan intervensi.', 'BodyLocal')
    p('<b>Usulan uji.</b> Pisahkan eksperimen konten/affiliate di TikTok dari eksperimen CTA dan SLA follow-up landing page. Simpan waktu masuk lead, waktu respon, kanal asal dan status closing agar dapat dibandingkan pada cohort yang sama. Transaksi TikTok di sini hanya 14 sepanjang periode, sehingga angka persentase sensitif terhadap sedikit transaksi; jangan menganggap hasil stabil. Nilai omzet per closing dan biaya per lead BELUM ADA DATA.', 'BodyLocal')
    src(['tiktok','leads'])

    # PAGE 7
    page('6. Selvi: realisasi target toko bertingkat')
    weekly_table([row_values(name+' (Rp juta; delta)', o['delta'], money) for name,o in sv.items()] + [row_values('TOTAL TOKO (Rp juta; delta)',sv_delta,money),row_values('Kumulatif toko (Rp juta)',[sum(sv_delta[:i+1]) for i in range(4)],money,total=sum(sv_delta))], last='Total / akhir periode')
    p(f'<b>Pembacaan.</b> Jumlah realisasi anak Rp{idnum(sum(sv_delta))} terhadap target induk Rp{idnum(sv_target)}, capaian {pct(sum(sv_delta)/sv_target)} dan gap Rp{idnum(sv_target-sum(sv_delta))}. Delta M4 Rp{idnum(sv_delta[-1])}, tumbuh {pct(sv_delta[-1]/sv_delta[-2]-1)} dari M3. Baris kumulatif menampilkan posisi akhir tiap minggu; kolom akhirnya nilai akhir M4, bukan jumlah seluruh posisi kumulatif.', 'BodyLocal')
    table(['Komponen toko','Target (Rp juta)','Realisasi (Rp juta)','Capaian','Gap (Rp juta)'],[[name,money(o['target']),money(sum(o['delta'])),pct(sum(o['delta'])/o['target']),money(o['target']-sum(o['delta']))] for name,o in sv.items()],[220,135,145,115,BODY_WIDTH-615])
    p('<b>Struktur pertumbuhan.</b> Ketiga cabang mengikuti proporsi tetap pada fixture: seragaman dan customer toko masing-masing 40%, konsinyasi 20%. Karena pola seragam dirancang sintetis, tidak ada dasar menyimpulkan satu cabang lebih efektif secara kausal. Periksa prospek seragam, penjualan konsinyasi dan pelanggan toko secara terpisah dalam data aktual. Gap tidak dibagi ke sisa Januari untuk membuat proyeksi karena 29–31 Januari tidak diamati.', 'BodyLocal')
    p('<b>Kontrol agregasi.</b> Induk raw kosong; laporan ini menjumlah anak satu kali. Target berulang per tanggal dipakai satu kali per cabang, bukan dijumlah. Toko tidak digabung ke total empat kanal online karena ruang lingkup berbeda dan pemetaan transaksi belum diaudit. Canvasing/konsinyasi tampilan juga tidak ditambahkan lagi ke cabang toko. Data input periode Januari adalah simulasi; jangan menjalankan SAVE ulang untuk “memperbarui” laporan.', 'BodyLocal')
    src(['target_selvi'])

    # PAGE 8
    page('7. Emil: target mitra dan aktivitas poin')
    booster, monthly = weekly_points['poin_booster_rows'], weekly_points['poin_bulanan_rows']
    weekly_table([row_values(name+' (Rp juta; delta)', o['delta'], money) for name,o in em.items()] + [row_values('TOTAL MITRA (Rp juta; delta)',em_delta,money),row_values('Poin booster (poin)',booster),row_values('Poin bulanan (poin)',monthly)])
    p(f'<b>Target mitra.</b> Realisasi Rp{idnum(sum(em_delta))} dari target Rp{idnum(em_target)} berarti capaian {pct(sum(em_delta)/em_target)} dan gap Rp{idnum(em_target-sum(em_delta))}. Mitra Alfa mencapai Rp{idnum(sum(em["MITRA ALFA"]["delta"]))}; Beta Rp{idnum(sum(em["MITRA BETA"]["delta"]))}. Keduanya memiliki rasio pencapaian sama karena fixture dirancang 60:40. Tidak ada bukti empiris untuk menilai kualitas mitra atau menetapkan limit kredit dari simulasi ini.', 'BodyLocal')
    table(['Metrik','Total periode','Definisi / batas interpretasi'],[
        ['Realisasi mitra',f'Rp{idnum(sum(em_delta))}','Jumlah delta anak; induk kosong tidak ikut dihitung.'],
        ['Booster',f'{sum(booster)} poin','12 catatan bertanggal; tiga customer aktif yang sama setiap minggu.'],
        ['Bulanan',f'{sum(monthly)} poin','16 catatan bertanggal; empat customer aktif yang sama setiap minggu.'],
        ['Target dan aturan poin','BELUM ADA DATA','Tidak ada target poin atau rumus ekuivalen omzet/reward terverifikasi.'],
    ],[170,155,BODY_WIDTH-325])
    p(f'<b>Poin bukan omzet.</b> Booster naik {booster[0]} ke {booster[-1]} poin dan bulanan {monthly[0]} ke {monthly[-1]} poin dengan jumlah peserta mingguan tetap. Kenaikan dipicu nilai poin per catatan pada dummy, bukan perluasan peserta. Kedua program dapat berbagi customer/aktivitas; jangan menjumlah sebagai anggota unik atau mengubahnya menjadi nilai penjualan. Tidak ada dasar menghitung ROI program dari poin saja.', 'BodyLocal')
    p('<b>Usulan pengawasan.</b> Sebelum laporan aktual, konfirmasi aturan poin, syarat repeat order, transaksi referensi dan periode validitas. Sertakan target mitra per cabang dan status order, lalu rekonsiliasi dengan ERP pada scope yang setara. Nama mitra/customer pada fixture bukan dasar tindakan bisnis nyata.', 'BodyLocal')
    src(['target_emil','poin_booster_rows','poin_bulanan_rows'])

    # PAGE 9
    page('8. Sintesis keputusan dan rencana verifikasi')
    table(['Prioritas / temuan simulasi','Usulan tindakan','PIC untuk konfirmasi','Tenggat usulan / ukuran selesai'],[
        ['P0 — sumber berstatus dummy; periode masa depan','Tetapkan workbook produksi, periode aktual dan definisi tiap metrik sebelum dipakai untuk keputusan.','Lukman/pemilik workbook','Sebelum laporan aktual berikutnya; sumber dan PIC disetujui.'],
        ['P1 — gap target empat kanal meski tren naik','Validasi target bulanan, buat tracking delta mingguan dan cek kontribusi channel tanpa overlap.','Pengelola kelompok Nikmah','Satu siklus laporan setelah data aktual tersedia; omzet/target cocok dengan sumber.'],
        ['P1 — TikTok efisiensi relatif lemah','Uji konten/landing page dan batasi kenaikan budget sampai margin kontribusi aktual terverifikasi.','Pengelola kelompok Nikmah','Uji 2 minggu setelah persetujuan; ukur CR, biaya/transaksi, laba kontribusi.'],
        ['P1 — pembatalan produk perlu konteks','Rekam alasan batal, status stok/ukuran dan SLA proses; pisahkan pcs dari pesanan.','Pengelola kelompok Nikmah + operasional toko','Laporan mingguan aktual berikutnya; seluruh batal memiliki kategori sebab.'],
        ['P2 — target bertingkat berisiko dihitung ganda','Simpan delta dan kumulatif terpisah; gunakan target unik; rekonsiliasi anak/induk.','Pengelola kelompok Selvi dan Emil','Sebelum setiap publikasi laporan; selisih rekonsiliasi nol.'],
        ['P2 — poin belum terhubung transaksi','Dokumentasikan aturan program, kunci transaksi dan peserta unik.','Pengelola kelompok Emil','Sebelum penilaian/reward aktual; tidak ada klaim omzet dari poin saja.'],
    ],[175,260,135,BODY_WIDTH-570])
    p('<b>Kesimpulan.</b> Simulasi memperlihatkan contoh pertumbuhan omzet dan konversi bersamaan dengan perbaikan efisiensi. Namun gap target tetap ada, kontribusi terkonsentrasi, dan indikator aktivitas belum menjelaskan laba bersih. Kesimpulan yang sah adalah pola dalam fixture; bukan bahwa bisnis Silmi sedang tumbuh atau kanal tertentu harus langsung menerima tambahan anggaran.', 'BodyLocal')
    p('<b>Fakta, hipotesis, keputusan.</b> Fakta sumber adalah nilai dummy yang terbaca dan label periodenya. Fakta hitung adalah agregat/rasio yang direkonsiliasi. Harga, stok, promo, kreativitas konten dan kualitas follow-up sebagai penyebab adalah hipotesis yang perlu diuji. Seluruh PIC di atas adalah usulan berdasarkan kelompok nama tab; jabatan dan tenggat belum disetujui. Tidak ada pesan penugasan atau perubahan data yang dikirim.', 'BodyLocal')
    p('<b>Yang belum tersedia.</b> Data aktual 14 November–13 Desember 2026 dalam bentuk mingguan, biaya lengkap/HPP, atribusi iklan, alasan batal, biaya leads, cohort pelanggan, dan target mingguan resmi. Tanpa itu tidak dapat dihitung profitabilitas bersih, dampak kausal kampanye, ataupun prakiraan akhir bulan yang dapat diandalkan.', 'BodyLocal')

    # PAGE 10
    page('9. Metodologi, cakupan dan sumber yang dapat ditelusuri')
    table(['Aspek','Perlakuan laporan'],[
        ['Periode','M1 1–7, M2 8–14, M3 15–21, M4 22–28 Januari 2027. Observasi 7/14/21/28 diperlakukan sebagai delta mingguan sesuai label fixture. Tidak mengisi 29–31 Januari.'],
        ['Pembersihan','Ambil rentang penuh yang tersedia; hanya catatan bertanggal/akun yang sah. Baris formula tanpa tanggal/akun bukan transaksi. Snapshot normalisasi hanya memuat kolom analisis dan bukan dump data pribadi.'],
        ['Rasio','Total pembilang dibagi total penyebut; nol penyebut menjadi N/A. WoW = (minggu ini/minggu lalu)-1; pembanding nol tidak diberi persen. Margin = laba sumber/omzet.'],
        ['Target','Target bulanan dari snapshot akun; target anak raw dihitung unik sekali. Tidak memprorata target bulanan atau menjumlah posisi kumulatif.'],
        ['Overlap','Omzet kanal analisa saja untuk total online. Live, toko, mitra, leads, produk dan poin tidak ditambahkan menjadi satu grand total bisnis.'],
        ['Rekonsiliasi','16 kanal-minggu cocok ke 4 snapshot akun untuk omzet dan iklan; 12 toko-minggu; 12 produk-minggu; 4 live, 4 TikTok, 4 leads; 12 anak toko, 8 anak mitra; 12 catatan booster, 16 bulanan.'],
    ],[135,BODY_WIDTH-135])
    p('<b>Daftar sumber (semua dalam TEST LAPORAN SALES; pembacaan 14 Desember 2026).</b> Tautan gid berikut dapat diklik. Rincian header lengkap ada di knowledge/data-sources.md. Semua angka yang dianalisis pada PDF ini berstatus DUMMY/SINTETIS.', 'BodyLocal')
    base = 'https://docs.google.com/spreadsheets/d/' + data['spreadsheet_id'] + '/edit#gid='
    for s in data['sources']:
        p(f'<link href="{base+s["gid"]}" color="#087f8c">gid {s["gid"]}</link> — {escape(s["tab"])} · {s["range"]} · {escape(s["used"])}.', 'SmallLocal')
    p('Dokumen dibuat dari pembacaan sumber, tanpa menulis ulang atau menghasilkan data dummy baru di Google Sheets. Laporan bukan audit laporan keuangan dan bukan dasar tunggal keputusan aktual.', 'SmallLocal')

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor('#d5e1e6'))
        canvas.line(38, 35, WIDTH-38, 35)
        canvas.setFont('ReportBold', 8)
        canvas.setFillColor(ORANGE)
        canvas.drawString(38, 22, 'SIMULASI / DUMMY — BUKAN KINERJA AKTUAL | 1–28 JAN 2027')
        canvas.setFont('ReportFont', 8)
        canvas.setFillColor(GRAY)
        canvas.drawRightString(WIDTH-38, 22, f'Silmi | {doc.page}')
        canvas.restoreState()

    doc = SimpleDocTemplate(str(output_path), pagesize=landscape(A4), rightMargin=38, leftMargin=38,
                            topMargin=31, bottomMargin=47, title='Silmi — Laporan Mingguan Simulasi 1–28 Januari 2027',
                            author='Silmi Marketing-Sales', subject='Perbandingan mingguan berbasis data dummy Google Sheets')
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    reader = PdfReader(str(output_path))
    texts = [p.extract_text() or '' for p in reader.pages]
    assert len(texts) == 10, f'Unexpected layout overflow: {len(texts)} pages'
    assert all('SIMULASI / DUMMY' in x for x in texts), 'Missing simulation footer'
    assert all(len(x) > 600 for x in texts), 'Empty or almost-empty page'
    assert all(not any(e in x for e in ('#REF!', '#DIV/0!', '#VALUE!', '#N/A')) for x in texts)
    for needle in (money(sumrev), idnum(total_target), money(sum(sv_delta)), money(sum(em_delta))):
        assert needle in '\n'.join(texts), f'Missing expected displayed total {needle}'
    for i, x in enumerate(texts):
        (scratch / f'marketing-report-page-{i+1:02d}.txt').write_text(x, encoding='utf-8')
    pdf = pypdfium2.PdfDocument(str(output_path))
    images = []
    for i in range(len(pdf)):
        target = scratch / f'marketing-report-page-{i+1:02d}.png'
        pdf[i].render(scale=1.25).to_pil().save(target)
        images.append(str(target))
    verification = {'pdf': str(output_path.resolve()), 'page_count': len(texts), 'bytes': output_path.stat().st_size,
                    'metrics': metrics, 'images': images, 'verified_text': True}
    (scratch / 'marketing-report-verification.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2), encoding='utf-8')
    print(json.dumps(verification, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    run(args.input, args.output)
