"""Generate the Selvi report following knowledge/format-laporan.md.
Usage: python scripts/buat_laporan_selvi_manual.py SNAPSHOT_JSON OUTPUT_PDF
Requires the Hermes documents environment (reportlab, pypdf, pypdfium2).
"""
import argparse
import datetime as dt
import json
import math
import re
from pathlib import Path
from xml.sax.saxutils import escape
from collections import defaultdict

from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, NextPageTemplate, Paragraph, Table, TableStyle, PageBreak, Spacer
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle
from pypdf import PdfReader
import pypdfium2

BLUE = colors.HexColor('#123650')
TEAL = colors.HexColor('#07858c')
GRAY = colors.HexColor('#526575')
PALE = colors.HexColor('#edf5f7')
W, H = landscape(A4)
CW = W - 72


def num(x, digits=0):
    return f'{x:,.{digits}f}'.replace(',', '_').replace('.', ',').replace('_', '.')


def percent(x):
    return num(x*100, 2) + '%'


def hierarchy_label(name, depth):
    if not isinstance(depth, int) or depth < 1:
        raise ValueError('Depth must be a positive integer')
    prefix = '--' * (depth - 1)
    return (prefix + ' ' if prefix else '') + escape(name)


def main(snapshot_path, output):
    s = json.loads(snapshot_path.read_text(encoding='utf-8'))
    raw = json.JSONDecoder().raw_decode(Path(s['product_spill']).read_text(encoding='utf-8').lstrip())[0]
    product_rows = [r for r in raw['rows'][3:] if r and isinstance(r[0], (float, int)) and r[0] in s['serials']]
    assert len(product_rows) == 12
    products = list(dict.fromkeys(r[1] for r in product_rows))
    assert len(products) == 3
    product_values = {}
    for name in products:
        rows = sorted([r for r in product_rows if r[1] == name], key=lambda r:r[0])
        assert [r[0] for r in rows] == s['serials']
        product_values[name] = {k:[r[k] for r in rows] for k in range(2,10)}
        summary = rows[0][13:21]
        assert summary == [sum(product_values[name][k]) for k in range(2,10)]
        assert all(r[9] == r[4]+r[6]+r[8] for r in rows)
    channels = s['channels']
    assert len(channels) == 6 and len(s['programs']) == 6
    totals = {key:[sum(c[key][i] for c in channels) for i in range(4)] for key in ('omset','ecer','gp')}
    target_keys = {'omset':'target','ecer':'target_ecer','gp':'target_gp'}
    target = {key:sum(c[target_keys[key]] for c in channels) for key in totals}
    for c in channels:
        assert [sum(c[k]) for k in ('omset','ecer','gp')] == c['summary']
    for program in s['programs']:
        assert len(program['weekly']) == len(program['notes']) == 4
        assert sum(program['weekly']) == program['summary'] and program['target_min'] == program['target_max']
    product_totals = {k:[sum(product_values[n][k][i] for n in products) for i in range(4)] for k in range(2,10)}
    metrics = {'status':'SIMULASI', 'weekly':totals,'targets':target,
               'products_weekly':product_totals,'products_count':len(products),'source_product_rows':len(product_rows),
               'channels':{c['name']:{'omset':sum(c['omset']),'gp':sum(c['gp'])} for c in channels},
               'checks':{'channel_summary':True,'product_summary':True,'program_summary':True,'product_omzet_components':True}}
    scratch = snapshot_path.parent
    (scratch/'selvi-manual-metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')

    pdfmetrics.registerFont(TTFont('Selvi', 'C:/Windows/Fonts/arial.ttf'))
    pdfmetrics.registerFont(TTFont('SelviBold', 'C:/Windows/Fonts/arialbd.ttf'))
    styles = {
        'h':ParagraphStyle('h',fontName='SelviBold',fontSize=17,leading=21,textColor=BLUE,spaceAfter=8),
        'sub':ParagraphStyle('sub',fontName='SelviBold',fontSize=10.2,leading=13,textColor=TEAL,spaceAfter=5),
        'b':ParagraphStyle('b',fontName='Selvi',fontSize=9.4,leading=13.5,textColor=BLUE,spaceAfter=7),
        'small':ParagraphStyle('small',fontName='Selvi',fontSize=7.5,leading=10,textColor=GRAY,spaceAfter=5),
        'cell':ParagraphStyle('cell',fontName='Selvi',fontSize=8.1,leading=10.5,textColor=BLUE),
        'right':ParagraphStyle('right',fontName='Selvi',fontSize=8.1,leading=10.5,textColor=BLUE,alignment=TA_RIGHT),
        'head':ParagraphStyle('head',fontName='SelviBold',fontSize=8,leading=10.3,textColor=colors.white),
    }
    story=[]
    def P(text,style='b'):
        return Paragraph(text,styles[style])
    def p(text,style='b'):
        story.append(P(text,style))
    def page(title, wide=False):
        if story:
            story.extend([NextPageTemplate('wide' if wide else 'normal'), PageBreak()])
        p('LAPORAN SELVI | '+title,'h')
        p('SIMULASI / DUMMY · 1–28 Januari 2027 · W1: 1–7 Jan | W2: 8–14 Jan | W3: 15–21 Jan | W4: 22–28 Jan','small')
    def table(headers, rows, widths, groups=None):
        hrows=2 if groups else 1
        grid=[]
        spans=[]
        if groups:
            group_row=['Produk']+['']*(len(headers)-1)
            for label,start,end in groups:
                group_row[start]=label
                spans.append(('SPAN',(start,0),(end,0)))
            spans.append(('SPAN',(0,0),(0,1)))
            grid.append([P(str(x),'head') for x in group_row])
        grid.append([P(str(x),'head') for x in headers])
        for row in rows:
            grid.append([P(str(x),'right' if i>0 and re.fullmatch(r'[-+]?[\d.,]+%?',str(x)) else 'cell') for i,x in enumerate(row)])
        t=Table(grid,colWidths=widths,repeatRows=hrows,hAlign='LEFT')
        t.setStyle(TableStyle([
            ('BACKGROUND',(0,0),(-1,hrows-1),BLUE),('ROWBACKGROUNDS',(0,hrows),(-1,-1),[colors.white,PALE]),
            ('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#d4e0e6')),('VALIGN',(0,0),(-1,-1),'TOP'),
            ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
            ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),*spans]))
        story.extend([t,Spacer(1,8)])
    def source(gid,range_,text):
        url=f'https://docs.google.com/spreadsheets/d/{s["spreadsheet_id"]}/edit#gid={gid}'
        p(f'Sumber: <link href="{url}" color="#07858c">gid {gid}</link> · {range_} · {text}. Pembacaan 14 Desember 2026; UNFORMATTED_VALUE.','small')
    def chart(values,label):
        d=Drawing(CW,116)
        d.add(String(3,103,label,fontName='SelviBold',fontSize=9,fillColor=BLUE))
        ymax=max(values) if max(values)>0 else 1
        x0,y0,bw,gap=120,20,94,55
        d.add(Line(x0-20,y0,x0+4*(bw+gap)-30,y0,strokeColor=GRAY,strokeWidth=0.5))
        for i,v in enumerate(values):
            x=x0+i*(bw+gap)
            barh=v/ymax*61
            if v: d.add(Rect(x,y0,bw,barh,fillColor=TEAL,strokeColor=None))
            else: d.add(Circle(x+bw/2,y0,2,fillColor=TEAL,strokeColor=TEAL))
            d.add(String(x+bw/2,y0+barh+6,num(v/1000000,2),textAnchor='middle',fontName='SelviBold',fontSize=9,fillColor=BLUE))
            d.add(String(x+bw/2,5,f'W{i+1}',textAnchor='middle',fontName='Selvi',fontSize=8,fillColor=GRAY))
        story.extend([d,Spacer(1,5)])

    # 1: omzet
    page('Omset — pencapaian per channel')
    p('Format: knowledge/format-laporan.md. Sumber: TEST LAPORAN SALES. Pembacaan ulang sesi mulai 14 Desember 2026, 14:34 WIB. Status SIMULASI/DUMMY; cakupan enam bagian Selvi. Periode pengganti disetujui pengguna, bukan sebulan aktual ke belakang. Januari 2027 masih masa depan; 29–31 Januari tidak tercakup. Jumlah catatan dan batas verifikasi dijelaskan per bagian.','small')
    for key,label in [('omset','Target (Rp)'),('ecer','Target Ecer (Rp)'),('gp','Target GP (Rp)')]:
        if key!='omset': page('Omset — '+('pencapaian ecer' if key=='ecer' else 'pencapaian GP'))
        table(['Target / channel',label]+[f'W{i+1} (Rp)' for i in range(4)]+['Total (Rp)'],
              [[escape(c['name']),num(c[target_keys[key]])]+[num(x) for x in c[key]]+[num(sum(c[key]))] for c in channels]+
              [['TOTAL 6 CHANNEL',num(target[key])]+[num(x) for x in totals[key]]+[num(sum(totals[key]))]],
              [190]+[(CW-190)/6]*6)
        chart(totals[key],('Omset' if key=='omset' else 'Ecer' if key=='ecer' else 'GP')+' per minggu — Rp juta (delta, bukan kumulatif)')
        if key=='omset':
            total=sum(totals[key]); gap=target[key]-total
            p(f'<b>Analisis.</b> Total enam channel Rp{num(total)} dari target bulan penuh Rp{num(target[key])}, capaian {percent(total/target[key])} dan gap Rp{num(gap)}. Omset naik dari Rp{num(totals[key][0])} ke Rp{num(totals[key][-1])}; pertumbuhan W2/W1 {percent(totals[key][1]/totals[key][0]-1)}, W3/W2 {percent(totals[key][2]/totals[key][1]-1)}, W4/W3 {percent(totals[key][3]/totals[key][2]-1)}. Kenaikan absolut membesar meskipun laju persentasenya melandai.')
            p('<b>Prioritas.</b> Gap terbesar pada Gallery, disusul Official. Mitra dan Fashion memiliki capaian relatif tinggi, sedangkan TikTok tertinggal. Bandingkan pipeline dan konversi masing-masing; jangan menutup gap dengan menambahkan omzet program/produk karena bisa sudah tercakup channel. Enam channel adalah agregat label dalam fixture, bukan penjualan konsolidasi yang sudah diaudit kunci transaksinya. Target tetap bulanan, tidak diprorata.')
        elif key=='ecer':
            p('<b>Analisis.</b> Target ecer dan seluruh pencapaian ecer bernilai nol pada enam channel. Grafik datar menunjukkan nilai nol yang benar-benar ada di fixture, bukan baris hilang. Rasio capaian tidak dapat dihitung karena pembagi target nol; jangan menyebutnya 0% atau 100%. Tidak ada dasar menilai kinerja ecer naik/turun ataupun membuat proyeksi.')
            p('<b>Tindak lanjut usulan.</b> Selvi/pengelola laporan perlu mengonfirmasi apakah ecer memang tidak diaktifkan, dicatat dalam omzet umum Mitra, atau belum diisi secara terpisah. Label “Kemitraan/Ecer” tidak membuktikan ada penjualan ecer terpisah. Konfirmasi sebelum laporan aktual berikutnya; target maupun transaksi tidak boleh diisi dengan angka perkiraan untuk melengkapi tabel.')
        else:
            total=sum(totals[key]); tik=next(c for c in channels if c['name']=='Silmi.Official TikTok')
            p(f'<b>Analisis.</b> GP tercatat Rp{num(total)} dari target Rp{num(target[key])}, capaian {percent(total/target[key])}; selisih kekurangan Rp{num(target[key]-total)}. GP/omset gabungan {percent(total/sum(totals["omset"]))}. TikTok mencatat GP W1 Rp{num(tik["gp"][0])}, W2 nol, lalu positif; totalnya hanya {percent(sum(tik["gp"])/tik["target_gp"])} dari target GP, sehingga pertumbuhan omzetnya belum berarti target profitabilitas tercapai.')
            p('<b>Batas interpretasi.</b> “GP” mengikuti nama kolom sumber. Definisi HPP, komponen biaya, serta apakah angka ini laba kotor/neto belum diaudit. Lima channel pada fixture memiliki GP 20% dari omzet secara mekanis; jangan mengartikannya sebagai margin bisnis yang telah dibuktikan. Periksa biaya dan margin transaksi aktual sebelum mengubah budget atau harga.')
        source(s['omset_gid'],'A4:E27; G4:L9; N4:V9','24 catatan mingguan dan 6 target/rekap; hasil penjumlahan cocok dengan blok laporan')

    # 4: all programs and distributor analysis
    page('Program — tabel pencapaian mingguan')
    table(['Nama Program','Jenis target','Target']+[f'W{i+1}' for i in range(4)]+['Total'],
          [[escape(o['name']),o['type'],num(o['target_min'])]+[num(x) for x in o['weekly']]+[num(sum(o['weekly']))] for o in s['programs']],
          [180,90,90]+[(CW-360)/5]*5)
    p('Satuan baris Distributor adalah hitungan distributor menurut sumber; baris Nominal menggunakan rupiah. Target minimal = maksimal pada seluruh program sehingga satu kolom Target cukup. Tidak ada grand total lintas satuan; peserta lintas program belum dideduplikasi.','small')
    p('<b>Analisis berdasarkan catatan “Kendala” — program distributor.</b> Sumber dummy berisi catatan progres, bukan uraian akar kendala. Ketiga program masing-masing mencatat satu capaian baru per minggu dan total empat; ini tidak membuktikan ada 12 distributor unik.')
    for o in s['programs'][:3]:
        advice={'Program Push Permodel (Booster)':'Verifikasi distributor memenuhi syarat per model dan lampirkan transaksi booster; capaian peserta tidak menjelaskan omzet atau serapan stok.',
                'Program Reward Bulanan':'Periksa ketentuan repeat order/reward dan peserta unik; jangan menyimpulkan program menguntungkan hanya karena jumlah peserta terpenuhi.',
                'Program DB Sambung API':'Verifikasi sambungan API benar-benar aktif, stabil dan menghasilkan transaksi; hitungan distributor bukan bukti keberhasilan integrasi atau penjualan.'}[o['name']]
        p(f'<b>{escape(o["name"])}.</b> {num(sum(o["weekly"]))}/{num(o["target_min"])} atau {percent(sum(o["weekly"])/o["target_min"])}; W1–W4 masing-masing {num(o["weekly"][0])}. Catatan: “{escape(o["notes"][1])}” hingga “{escape(o["notes"][3])}”. {advice} Kendala penyebab: BELUM ADA DATA; perlu konfirmasi pengelola Selvi.')
    source(s['program_gid'],'A4:D27; F4:L9; N4:T9','24 catatan program; total 6 program cocok dengan blok laporan')

    # 5: nominal program analysis based on each actual note
    page('Program — analisis kendala per program nominal')
    nominal=s['programs'][3:]
    table(['Program','Capaian / target','Gap (Rp)','Catatan W1 → W4 dari sumber'],
          [[escape(o['name']),percent(sum(o['weekly'])/o['target_min']),num(o['target_min']-sum(o['weekly'])),escape(' | '.join(o['notes']))] for o in nominal],
          [155,100,95,CW-350])
    for o in nominal:
        values=o['weekly']; total=sum(values); gap=o['target_min']-total
        if 'Recovery' in o['name']:
            interpretation='Catatan “closing bertambah” menunjukkan progres pencatatan, tetapi SKU recovery, umur stok, harga dan alasan sisa target tidak tersedia. Prioritaskan daftar SKU/stok tua dan pipeline closing; cek apakah penjualan hanya memindahkan permintaan dari program lain. Kendala akar: BELUM ADA DATA.'
        elif 'Nodebat' in o['name']:
            interpretation='Catatan “respons meningkat” dan “target tercapai” sejalan dengan agregat angka, tetapi biaya promo, diskon, margin dan transaksi berulang belum tersedia. Pertahankan sebagai contoh pola yang perlu diuji, bukan bukti promo efektif secara kausal. Kendala spesifik tidak dilaporkan; jangan menafsirkannya pasti tidak ada kendala.'
        else:
            interpretation='Catatan W4 masih meminta tindak lanjut sisa target. Belum ada data untuk menyebut musim, harga, stok atau konten sebagai penyebab gap. Periksa jangkauan promo, funnel respons-ke-closing dan alasan penolakan; hentikan kesimpulan penyebab sampai bukti aktual tersedia.'
        p(f'<b>{escape(o["name"])}.</b> W1 Rp{num(values[0])} menjadi W4 Rp{num(values[-1])}; total Rp{num(total)}, capaian {percent(total/o["target_min"])} dan gap Rp{num(gap)}. {interpretation}')
    p('<b>Usulan tindak lanjut.</b> Pengelola Selvi melengkapi alasan hambatan dan transaksi acuan pada masing-masing program sebelum laporan aktual berikutnya (tenggat usulan). Kendala pada tab PROGRAM asli berperiode November 2026 tidak dicampurkan ke simulasi Januari 2027. Program tidak dijumlah dengan omset channel untuk menghindari hitung ganda.')
    source(s['program_gid'],'A4:D27; F4:L9','catatan sintetis sesuai periode; bukan kendala operasional aktual')

    # 6: current manual asks for exactly three monetary groups in one matrix.
    page('Penjualan Produk Baru', wide=True)
    p('Sesuai format terbaru: satu tabel berkelompok Mitra Kirim (Rp), Online Omset (Rp), dan Offline Toko (Rp), masing-masing W1–W4 dan Total. Halaman ini A3 landscape agar nilai rupiah penuh tetap terbaca; halaman lainnya A4 landscape.','small')
    selected=[(4,'Mitra Kirim (Rp)'),(6,'Online Omset (Rp)'),(8,'Offline Toko (Rp)')]
    product_table=[]
    for name in products:
        row=[name]
        for k,_ in selected:
            row += [num(v) for v in product_values[name][k]]+[num(sum(product_values[name][k]))]
        product_table.append(row)
    row=['TOTAL 3 PRODUK']
    for k,_ in selected:
        row += [num(v) for v in product_totals[k]]+[num(sum(product_totals[k]))]
    product_table.append(row)
    wide_width=landscape(A3)[0]-72
    table(['']+['W1','W2','W3','W4','Total']*3,product_table,
          [160]+[(wide_width-160)/15]*15,
          groups=[(label,1+5*i,5+5*i) for i,(_,label) in enumerate(selected)])
    period_total=sum(product_totals[9])
    p(f'<b>Perbandingan nilai penjualan.</b> Mitra kirim Rp{num(sum(product_totals[4]))} ({percent(sum(product_totals[4])/period_total)}), online Rp{num(sum(product_totals[6]))} ({percent(sum(product_totals[6])/period_total)}) dan offline/toko Rp{num(sum(product_totals[8]))} ({percent(sum(product_totals[8])/period_total)}). Total ketiganya Rp{num(period_total)}. Selisih online terhadap mitra kirim Rp{num(sum(product_totals[6])-sum(product_totals[4]))}; online dan offline sama besar pada fixture.')
    p(f'<b>Perbandingan antarproduk.</b> Ketiga produk mempunyai total yang sama, masing-masing Rp{num(sum(product_values[products[0]][9]))}, sehingga tidak ada produk unggulan berdasarkan omzet dalam data ini. Pola W1→W4 meningkat mengikuti jumlah pcs yang dirancang sintetis, bukan bukti perubahan preferensi pelanggan atau dampak kampanye.')
    p(f'<b>Konteks pcs sesuai permintaan analisis.</b> Total volume mitra {num(sum(product_totals[2]))} pcs, online {num(sum(product_totals[5]))} pcs dan offline {num(sum(product_totals[7]))} pcs. Nilai mitra kirim per pcs mitra Rp{num(sum(product_totals[4])/sum(product_totals[2]))}, sedangkan online dan offline masing-masing Rp{num(sum(product_totals[6])/sum(product_totals[5]))}/pcs. Rasio ini bukan margin bersih atau bukti daftar harga karena HPP, diskon dan biaya belum lengkap; kolom pcs tidak ditambahkan kembali ke matriks yang sudah disederhanakan pengguna.')
    p(f'<b>Rekonsiliasi dan tindak lanjut.</b> Jumlah mingguan tiap produk cocok dengan ringkasan kanan; Total Omset = Mitra Kirim + Online Omset + Offline/Toko pada seluruh {len(product_rows)} baris. Rp{num(period_total)} ini tidak ditambahkan lagi ke total enam channel karena cakupan produk dapat sudah tercakup kanal. Pengelola Selvi perlu memverifikasi margin, stok dan ID order sebelum memilih kanal/produk untuk ekspansi. Tenggat usulan: sebelum laporan aktual berikutnya.')
    source(s['product_gid'],'A4:J15; M4:U6','12 catatan, 3 produk; tiga metrik rupiah sesuai revisi format; baris formula tanpa tanggal diabaikan')

    # 7: canvassing history is one timeline, not four independent deals.
    page('Silmi Galery Canvassing & Deal Seragam')
    canvas_rows=s['canvas']
    assert [r[0] for r in canvas_rows] == s['serials'] and len(canvas_rows)==4
    timeline=[]
    for i,r in enumerate(canvas_rows):
        end=dt.date(1899,12,30)+dt.timedelta(days=r[0])
        timeline.append([f'W{i+1}<br/>{1+i*7}–{7+i*7} Jan',end.strftime('%d/%m/%Y'),escape(r[1]),escape(r[2]),escape(r[3])])
    table(['Minggu','Tanggal catat','Tahapan','Prospek / keterangan','Hasil tahapan dari sumber'],timeline,[75,80,110,145,CW-410])
    p('<b>Analisis progres.</b> Satu prospek sintetis, SEKOLAH ALFA, bergerak dari pendataan kebutuhan W1, persetujuan sampel/follow-up W2, deal W3, lalu pengiriman W4. Catatan prospek 40 pcs bukan penjualan: W1 dan W2 eksplisit belum ada transaksi. Deal 20 pcs W3 dan kirim 20 pcs W4 adalah dua tahap dari order yang sama, bukan 40 pcs order baru.')
    p('<b>Kaitan nominal.</b> Catatan W3 mencantumkan deal Rp2.000.000 yang sudah menjadi bagian cabang SERAGAMAN W3. Catatan W4 menyebut omzet cabang Rp2.800.000 termasuk order sintetis lain; tidak seluruh nilai itu dapat diatribusikan kepada SEKOLAH ALFA. Jangan menjumlah nominal deal W3 dan omzet cabang W4 sebagai pendapatan unik atau menghitung harga per pcs dari angka W4.')
    p('<b>Kendala dan tindak lanjut.</b> Tidak ada akar kendala operasional yang tercatat; BELUM ADA DATA bukan berarti proses tanpa hambatan. Selvi/pengelola canvassing perlu melampirkan ID prospek/order, status pembayaran, jadwal kirim dan sisa kebutuhan yang belum deal sebelum laporan aktual berikutnya (usulan). Rasio 20/40 hanya perbandingan jumlah deal dengan kebutuhan pada satu prospek dummy, bukan conversion rate seluruh pipeline.')
    source(s['canvas_gid'],'A4:D7; H4:K7','empat aktivitas berurutan; blok input dan tampilan tidak dihitung dua kali')

    # 8: derive root only where raw has no direct realization; preserve hierarchy.
    page('Target Toko Breakdown')
    nodes=s['target_nodes']
    assert len(nodes)==4 and nodes[0]['depth']==1 and all(n['depth']==2 for n in nodes[1:])
    children=nodes[1:]
    root_delta=[sum(n['raw_delta'][i] for n in children) for i in range(4)]
    assert all(v is None for v in nodes[0]['raw_delta'])
    assert sum(root_delta)==nodes[0]['reported_total']
    assert sum(n['target'] for n in children)==nodes[0]['target']
    assert root_delta==next(c['omset'] for c in channels if c['name']=='Toko Silmi Gallery')
    target_rows=[]
    for i,n in enumerate(nodes):
        vals=root_delta if i==0 else n['raw_delta']
        assert sum(vals)==n['reported_total']
        gap=n['target']-sum(vals)
        description=f'Capaian {percent(sum(vals)/n["target"])}; gap Rp{num(gap)}. '
        description+=('Induk dihitung dari anak; raw induk kosong.' if i==0 else 'Delta mingguan, bukan kumulatif.')
        description+=' Keterangan sintetis; penyebab kendala belum dicatat.'
        target_rows.append([hierarchy_label(n['name'], n['depth']),num(n['target']),num(n['reported_total'])]+[num(v) for v in vals]+[description])
    table(['Nama target','Target (Rp)','Realisasi Total (Rp)']+[f'W{i+1} (Rp)' for i in range(4)]+['Analisa'],
          target_rows,[150,83,86]+[61]*4+[CW-563])
    root=nodes[0]
    p(f'<b>Pembacaan hierarki.</b> Level 1 tanpa awalan; level 2 “--”; level 3 “----”. Awalan “--” diulang kedalaman−1, bukan mengikuti nomor baris. Total toko Rp{num(root["reported_total"])} dari target Rp{num(root["target"])}, capaian {percent(root["reported_total"]/root["target"])}; gap Rp{num(root["target"]-root["reported_total"])}. Seluruh cabang memiliki rasio capaian sama karena fixture berpola tetap; tidak ada alasan menilai satu cabang lebih efektif dari data ini.')
    p('<b>Keterangan dan kendala.</b> Raw mencatat “root menjumlah anak” untuk induk dan “delta mingguan” untuk cabang pada keempat minggu. Angka mingguan induk merupakan hasil hitung dari anak, bukan nilai langsung yang diisi pada raw. Penyebab gap, pipeline sisa target dan hambatan customer tidak tersedia; perlu diisi pengelola Selvi sebelum laporan aktual berikutnya (usulan).')
    p('<b>Kontrol hitung.</b> Target anak dihitung sekali, walaupun diulang pada setiap tanggal raw. Tidak ada grand total yang menambahkan baris induk dan anak. Realisasi toko cocok dengan channel Gallery pada tabel Omset; canvassing/produk/konsinyasi bukan omzet tambahan untuk ditambahkan lagi. Nilai 0 tetap sah, berbeda dari kosong; target/rumus Sheets tidak diubah.')
    source(s['target_raw_gid'],'A2:G17','16 catatan raw: 12 anak dan 4 induk kosong; delta induk dihitung satu kali')
    source(s['target_report_gid'],'A3:H3; A6:M9','periode Januari 1–28 dan empat total hierarki cocok; rekap tidak ditulis ulang')
    metrics['target_breakdown']={'root_weekly':root_delta,'root_total':root['reported_total'],'depths':[n['depth'] for n in nodes],'reconciled':True}
    metrics['canvas_activities']=len(canvas_rows)

    # 9: the sixth Selvi section required by the full manual.
    page('Silmi Gallery Konsinyasi')
    consignment=s['consignment']
    assert len(consignment)==4 and [r[0] for r in consignment]==s['serials']
    customers=list(dict.fromkeys(r[1] for r in consignment))
    cons_rows=[]
    for customer in customers:
        customer_rows=[r for r in consignment if r[1]==customer]
        pcs=[sum(r[2] for r in customer_rows if r[0]==date) for date in s['serials']]
        rupiah=[sum(r[3] for r in customer_rows if r[0]==date) for date in s['serials']]
        cons_rows.append([escape(customer)]+[num(x) for x in pcs]+[num(sum(pcs))]+[num(x) for x in rupiah]+[num(sum(rupiah))])
    cons_pcs=[sum(r[2] for r in consignment if r[0]==date) for date in s['serials']]
    cons_rp=[sum(r[3] for r in consignment if r[0]==date) for date in s['serials']]
    cons_rows.append(['TOTAL']+[num(x) for x in cons_pcs]+[num(sum(cons_pcs))]+[num(x) for x in cons_rp]+[num(sum(cons_rp))])
    table(['Customer / kode']+[f'W{i+1} (pcs)' for i in range(4)]+['Total (pcs)']+[f'W{i+1} (Rp)' for i in range(4)]+['Total (Rp)'],cons_rows,[130]+[(CW-130)/10]*10)
    node=next(n for n in nodes if n['name']=='KONSINYASI')
    assert cons_rp==node['raw_delta'] and sum(cons_rp)==node['reported_total']
    p(f'<b>Analisis.</b> Empat catatan pada satu customer sintetis menghasilkan {num(sum(cons_pcs))} pcs dan nominal Rp{num(sum(cons_rp))}. Jumlah mingguan {", ".join(num(x) for x in cons_pcs)} pcs; nominal meningkat dari Rp{num(cons_rp[0])} ke Rp{num(cons_rp[-1])}. Nilai rata-rata periode Rp{num(sum(cons_rp)/sum(cons_pcs))}/pcs, dihitung total nominal/total pcs, bukan rata-rata sederhana nilai mingguan.')
    p('<b>Konsentrasi dan batas definisi.</b> Seluruh catatan berada pada satu customer dummy; ini menjelaskan konsentrasi fixture, bukan risiko customer aktual. Header hanya menyebut Jumlah dan Nominal. Belum terverifikasi apakah nominal berarti barang dititip, barang laku, tagihan atau kas diterima. Nilai per pcs bukan margin; stok sisa, umur piutang, pembayaran dan retur BELUM ADA DATA.')
    p('<b>Rekonsiliasi.</b> Nominal setiap minggu cocok dengan cabang KONSINYASI pada Data Raw target toko. Nilai ini sudah tercakup cabang/induk Gallery dan tidak ditambahkan lagi ke omzet toko. Jumlah data yang diperiksa empat baris bertanggal; tidak ada dasar mengklaim semua transaksi konsinyasi produksi tercakup.')
    p('<b>Tindak lanjut usulan.</b> Selvi/pengelola konsinyasi mengonfirmasi definisi nominal dan melengkapi ID transaksi, status titip/laku, retur serta pembayaran sebelum laporan aktual berikutnya. Kendala operasional belum dilaporkan; jangan menyimpulkan tidak ada hambatan hanya dari tren simulasi yang naik.')
    source(s['consignment_gid'],'A3:D6','empat catatan dalam pembacaan A1:D998; 1 customer sintetis; nominal cocok cabang KONSINYASI')
    metrics['consignment']={'rows':len(consignment),'customers':len(customers),'pcs':sum(cons_pcs),'rupiah':sum(cons_rp),'reconciled':True}
    (scratch/'selvi-manual-metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')

    def footer(canvas,doc):
        canvas.saveState()
        page_width=canvas._pagesize[0]
        canvas.setStrokeColor(colors.HexColor('#d6e2e8')); canvas.line(36,34,page_width-36,34)
        canvas.setFillColor(colors.HexColor('#a34c13')); canvas.setFont('SelviBold',8)
        canvas.drawString(36,21,'SIMULASI / DUMMY — BUKAN LAPORAN KINERJA AKTUAL | 1–28 JAN 2027')
        canvas.setFont('Selvi',8); canvas.setFillColor(GRAY)
        canvas.drawRightString(page_width-36,21,f'Selvi | {doc.page}')
        canvas.restoreState()
    output.parent.mkdir(parents=True,exist_ok=True)
    doc=BaseDocTemplate(str(output),pagesize=landscape(A4),leftMargin=36,rightMargin=36,topMargin=28,bottomMargin=47,
                          title='Laporan Selvi — Format Manual — Simulasi Januari 2027',author='Silmi Marketing-Sales')
    for template_id,size in [('normal',landscape(A4)),('wide',landscape(A3))]:
        frame=Frame(36,47,size[0]-72,size[1]-75,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id=template_id)
        doc.addPageTemplates(PageTemplate(id=template_id,frames=[frame],onPage=footer,pagesize=size))
    doc.build(story)
    reader=PdfReader(str(output)); texts=[p.extract_text() or '' for p in reader.pages]
    assert len(texts)==9, f'Layout overflow: {len(texts)} pages'
    assert all('SIMULASI / DUMMY' in t for t in texts)
    full='\n'.join(texts)
    for expected in [num(sum(totals['omset'])),num(sum(totals['gp'])),num(sum(product_totals[9])), 'Program Recovery Stock','Offline Toko','Canvassing & Deal Seragam','Target Toko Breakdown','-- CUSTOMER TOKO','TOKO SILMI GALLERY','Silmi Gallery Konsinyasi']:
        assert expected in full, f'Missing expected content: {expected}'
    assert hierarchy_label('ROOT',1)=='ROOT' and hierarchy_label('CHILD',2)=='-- CHILD' and hierarchy_label('LEAF',3)=='---- LEAF'
    assert 'Mitra Keep' not in texts[5] and 'Online Toko' not in texts[5], 'Obsolete product labels retained'
    assert all(not any(e in t for e in ('#REF!','#DIV/0!','#VALUE!')) for t in texts)
    raster=pypdfium2.PdfDocument(str(output)); images=[]
    for i,text in enumerate(texts):
        (scratch/f'selvi-manual-page-{i+1:02d}.txt').write_text(text,encoding='utf-8')
        img=scratch/f'selvi-manual-page-{i+1:02d}.png'
        raster[i].render(scale=1.25).to_pil().save(img); images.append(str(img))
    print(json.dumps({'pdf':str(output.resolve()),'pages':len(texts),'bytes':output.stat().st_size,'metrics':metrics,'images':images},ensure_ascii=False,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('snapshot',type=Path); parser.add_argument('output',type=Path)
    a=parser.parse_args(); main(a.snapshot,a.output)
