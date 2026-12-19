"""Laporan Nikmah sembilan bagian; Sheets read-only, snapshot MCP terbaru.
Run with documents environment python; optional --snapshot / --output.
Tidak mengakses/menulis Sheets dan tidak menggabungkan laporan lain.
"""
from pathlib import Path
from datetime import datetime, timedelta, timezone
from collections import Counter
import argparse, json, math, re
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, String, Rect, Line
from pypdf import PdfReader
import pypdfium2 as pdfium

ROOT=Path(__file__).resolve().parents[1]
SCR=Path('C:/Users/robot/AppData/Local/hermes/profiles/silmi-marketing-sales/cache/scratch')
SPILL=SCR.parent/'spillover'
ID='1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q'
URL=f'https://docs.google.com/spreadsheets/d/{ID}/edit#gid='
WEEKS=['W1 1–7 Jan','W2 8–14 Jan','W3 15–21 Jan','W4 22–28 Jan']
HEADINGS=['Rincian Hasil per Akun','Performa Toko','Leads Landing Page','Analisa Produk per Toko dan Pembatalan','Live — Ringkasan dan Rincian','Performa Shopee per Toko','Ringkasan Performa TikTok','Data Affiliate dan Performa Video','Analisa Terpadu dan Prioritas Tindakan']

def raw(name):
    return json.JSONDecoder().raw_decode((SPILL/name).read_text(encoding='utf-8').lstrip())[0]
def f(n,d=0):
    if n is None:return 'N/A'
    return f'{n:,.{d}f}'.replace(',','~').replace('.',',').replace('~','.')
def pct(n):return f(n*100,2)+'%'
def ratio(a,b):return a/b if b else None
def dt(s):return datetime(1899,12,30)+timedelta(days=s)
def totals(xs):return [*xs,sum(xs)]
def quotient(a,b):return [ratio(x,y) for x,y in zip(a,b)]+[ratio(sum(a),sum(b))]
def freeze():
    s=json.loads((SCR/'nikmah-latest-supplement.json').read_text(encoding='utf-8'))
    a=raw('call_5473bfd090c0441280bed4a24e1d0f02.txt')
    s['account_raw_rows']=a['rows']
    s['account_rows']=[r for r in a['rows'][4:] if len(r)>1 and isinstance(r[0],(float,int)) and r[1] and 46388<=r[0]<=46415]
    m=raw('call_28d313aeb645425a99e8e6997b5b86e4.txt')['metadata']
    s['metadata']={'properties':m['properties'],'sheets':[x['properties'] for x in m['sheets'] if 'NIKMAH' in x['properties']['title']]}
    for name in ['call_23995c763d1d46dcb1f1dab7339885b3.txt','call_b770355f2ca4429dbe571a6352e36047.txt']:
        rr=raw(name)['rows']; assert not any(r and isinstance(r[0],(int,float)) for r in rr)
    s['captured_at_wib']=datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds')
    s['reading_window']='14 Desember 2026; selesai pembekuan '+datetime.now(timezone(timedelta(hours=7))).strftime('%H:%M:%S')+' WIB'
    s['note']='MCP terbaru; input akun asli dipertahankan termasuk baris formula. Data lain transkripsi nilai tool terstruktur; rasio dihitung ulang, tidak mengandalkan cache lama.'
    path=SCR/'nikmah-latest-snapshot.json';path.write_text(json.dumps(s,ensure_ascii=False,indent=2),encoding='utf-8');return path

parser=argparse.ArgumentParser();parser.add_argument('--snapshot',type=Path);parser.add_argument('--output',type=Path,default=ROOT/'reports/2026-12-14-nikmah-lengkap-bagian.pdf');args=parser.parse_args()
snapshot=args.snapshot or freeze();s=json.loads(snapshot.read_text(encoding='utf-8'))
accounts={a:[r for r in s['account_rows'] if r[1]==a] for a in dict.fromkeys(r[1] for r in s['account_rows'])}
checks=[]
def check(label,ok):
    checks.append({'check':label,'ok':bool(ok)});assert ok,label
check('16 observasi akun / 4 akun x 4 minggu',len(s['account_rows'])==16 and len(accounts)==4)
check('Tidak ada duplikat kunci tanggal-akun',len({(r[0],r[1]) for r in s['account_rows']})==16)
for a,rows in accounts.items():
    check(a+' target bulanan konsisten',len({r[2] for r in rows})==1)
    check(a+' empat minggu lengkap',[r[0] for r in rows]==[46394,46401,46408,46415])
    z=next(x for x in s['snapshot_accounts'] if x[2]==a)
    for src,col in [(3,4),(4,6),(5,7),(6,8),(7,9),(8,10),(9,11)]:check(a+' rekap kolom '+str(col),math.isclose(sum(r[src] for r in rows),z[col],abs_tol=.01))
    check(a+' pembanding analisa omzet',[r[3] for r in rows]==s['analysis_omzet'][a])
    check(a+' pembanding analisa ads',[r[4] for r in rows]==s['analysis_ads'][a])
    st=next(r for r in s['store_rows'] if r[2]==a)
    check(a+' laba tercatat vs narasi',sum(s['analysis_laba'][a])==st[12])
    check(a+' performa omzet dan biaya',st[10]==z[4] and st[11]==z[6])
    for r in rows:
        check(a+' komponen biaya '+str(r[0]),math.isclose(r[8],r[5]+r[6]+r[7],abs_tol=.01))
for product_name,x in s['produk_official'].items():
    z=next(r for r in s['product_rekap'] if r[0].lower()==product_name.lower())
    check(product_name+' rekap produk',z[1]==sum(x['batal_pcs']) and z[2]==sum(x['volume_F']))
check('Live analisa cocok',s['analysis_live']==s['live']['omzet'])
check('TikTok analisa cocok',s['analysis_tiktok']==s['tiktok']['transaksi'])
check('Leads analisa cocok',s['analysis_closing']==[r[4] for r in s['leads_rows']])
check('Komponen impresi TikTok cocok',all(s['tiktok']['impresi'][i]==sum(s['tiktok'][k][i] for k in ['impresi_kartu','impresi_affiliate','impresi_video']) for i in range(4)))
check('4 URL video unik',len({r[1] for r in s['video_rows']})==len(s['video_rows'])==4)
check('2 affiliate dikecualikan karena Oktober',len(s['affiliate_excluded'])==2 and all('2026' in r[3] for r in s['affiliate_excluded']))

pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'));pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='ArialBold')
INK=colors.HexColor('#17334D');TEAL=colors.HexColor('#087F8C');LIGHT=colors.HexColor('#EFF5F8')
styles={k:ParagraphStyle(k,fontName='Arial',fontSize=size,leading=lead,textColor=INK,spaceAfter=space) for k,size,lead,space in [('body',9,12,7),('small',8,10,5),('title',19,23,9),('h',14,18,9),('sub',11,14,8),('cell',8.5,11,0),('num',8.5,11,0),('header',8.5,11,0)]}
styles['num'].alignment=TA_RIGHT
styles['header'].textColor=colors.white;styles['header'].fontName='ArialBold'
for k in ['title','h','sub']:styles[k].fontName='ArialBold'
story=[];page_tags=[]
def p(text,sty='body'):return Paragraph(text,styles[sty])
def para(text,sty='body'):story.append(p(text,sty))
def page(title,sub=None):
    if story:story.append(PageBreak())
    page_tags.append(title);para(title,'h')
    if sub:para(sub,'small')
def table(headers,rows,widths=None,textcols=(0,)):
    n=len(headers);widths=widths or [770/n]*n
    body=[[p(escape(str(x)),'header') for x in headers]]
    for row in rows:
        body.append([p(escape(str(x)),'cell' if i in textcols else 'num') for i,x in enumerate(row)])
    t=Table(body,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),INK),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,LIGHT]),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,0),(-1,0),.6,TEAL),('LINEBELOW',(0,-1),(-1,-1),.5,colors.HexColor('#B8CBD7'))]))
    story.append(t);story.append(Spacer(1,8))
def source(*gids):
    for gid in gids:
        para(f'Sumber: <link href="{URL}{gid}" color="#087F8C">{URL}{gid}</link> · {escape(s["ranges"][str(gid)])}','small')
def metric(label,x,unit='hitungan',percent=False):
    return [label,unit]+[(pct(v) if percent else f(v,2 if isinstance(v,float) and not v.is_integer() else 0)) for v in x]
def weekly(headers,rows,widths=None,textcols=(0,1)):
    table(headers+WEEKS+['Total / rasio periode'],rows,widths,textcols)
def series_metric(label,unit,a,percent=False):return metric(label,totals(a),unit,percent)
def ratios_metric(label,unit,a,b,percent=True):return metric(label,quotient(a,b),unit,percent)
def analysis(text):para('<b>Analisis.</b> '+text)
def action(text):para('<b>Tindakan (usulan).</b> '+text)
def graph(omzet,cost):
    d=Drawing(760,128);mx=max(omzet)*1.1
    for i,(a,b) in enumerate(zip(omzet,cost)):
        x=65+i*170
        for j,(v,col) in enumerate([(a,TEAL),(b,colors.HexColor('#E5A247'))]):
            h=v/mx*86;d.add(Rect(x+j*35,20,30,h,fillColor=col,strokeColor=None))
            d.add(String(x+j*35+15,23+h,f(v/1e6,2),fontName='Arial',fontSize=8,textAnchor='middle'))
        d.add(String(x+30,6,'W'+str(i+1),fontName='Arial',fontSize=9,textAnchor='middle'))
    d.add(String(5,115,'Rp juta • teal: omzet • emas: total biaya akun',fontName='Arial',fontSize=9));story.append(d)

allom=[sum(rows[i][3] for rows in accounts.values()) for i in range(4)]
allad=[sum(rows[i][4] for rows in accounts.values()) for i in range(4)]
allcost=[sum(rows[i][8] for rows in accounts.values()) for i in range(4)]
target=sum(rows[0][2] for rows in accounts.values())
page('Laporan Nikmah | 1–28 Januari 2027','SIMULASI/DUMMY disetujui pengguna. Disusun 14 Desember 2026 WIB; periode simulasi berada di masa depan, bukan laporan aktual. Empat minggu penuh; 29–31 Januari di luar cakupan, bukan data hilang dalam periode ini.')
para('Sumber: TEST LAPORAN SALES · MCP baca-saja · '+s['reading_window']+'. Snapshot dibekukan '+s['captured_at_wib']+'.','small')
para('1. '+HEADINGS[0],'sub');para('A. Target bulan dan omzet bersih (Rp). Target Januari dipakai satu kali, tidak diprorata untuk 28 hari.','small')
rows=[]
for a,rr in accounts.items():
    vv=[r[3] for r in rr];tt=rr[0][2]
    rows.append([a,f(tt),*[f(v) for v in vv],f(sum(vv)),pct(sum(vv)/tt),f(tt-sum(vv))])
rows.append(['TOTAL AKUN',f(target),*[f(v) for v in allom],f(sum(allom)),pct(sum(allom)/target),f(target-sum(allom))])
table(['Akun / toko','Target bulan Rp']+WEEKS+['Total Rp','Capaian','Gap Rp'],rows,[110,86,86,86,86,86,86,68,76])
graph(allom,allcost)
analysis(f'Omzet {f(sum(allom))} dari target {f(target)} ({pct(sum(allom)/target)}), gap Rp {f(target-sum(allom))}. WoW omzet W2/W3/W4: '+', '.join(pct(allom[i]/allom[i-1]-1) for i in range(1,4))+'. Tidak menjumlah omzet live, produk atau rekap kembali ke akun.')
source(16192075)

for a,rr in accounts.items():
    page('1. Rincian Hasil per Akun — '+a,'B. Biaya dan rasio per akun · empat delta mingguan, Rp kecuali rasio kali')
    out=[]
    for label,col in [('Iklan sebelum PPN',4),('Iklan + PPN sumber',5),('Koin & admin',6),('Komisi affiliate',7),('Total biaya sumber',8),('Omset Shopee Video',9)]:out.append(series_metric(label,'Rp',[r[col] for r in rr]))
    out.append(ratios_metric('ROAS sumber / proxy','Omzet / iklan pra-PPN',[r[3] for r in rr],[r[4] for r in rr],False))
    out.append(ratios_metric('RASIO sumber','Omzet / total biaya',[r[3] for r in rr],[r[8] for r in rr],False))
    weekly(['Metrik','Satuan / pembagi'],out,[172,148,90,90,90,90,90])
    rev=sum(r[3] for r in rr);cost=sum(r[8] for r in rr);ad=sum(r[4] for r in rr)
    analysis(f'Kontribusi omzet akun {pct(rev/sum(allom))}; beban biaya {pct(cost/rev)}. W4 vs W3 omzet {pct(rr[3][3]/rr[2][3]-1)}, biaya {pct(rr[3][8]/rr[2][8]-1)}. Proxy pra-PPN periode {f(rev/ad,2)} kali; setelah komponen biaya {f(rev/cost,2)} kali. Ini efisiensi seluruh omzet akun, bukan bukti atribusi iklan.')
    para('Verifikasi formula: F=E×1,1; I=F+G+H; K=D/E; L=D/I. Pengali tambahan 10% adalah <b>menurut formula sumber</b>, bukan verifikasi tarif pajak yang berlaku. Iklan sebelum dan sesudah PPN tidak dijumlah; video sudah merupakan tampilan terkait, bukan omzet tambahan.','small')
    action('Nikmah/pengelola akun mengonfirmasi basis PPN, cakupan biaya dan atribusi; target usulan 15 Desember 2026 sebelum simulasi dipakai untuk keputusan anggaran.')
    source(16192075,465483729)

page('2. '+HEADINGS[1],'Snapshot 1–28 Januari 2027; histori mingguan BELUM ADA DATA — Nikmah perlu melengkapi bila dibutuhkan.')
para('A. Aktivitas dan posisi akun','sub')
rows=[]
for r in s['store_rows']:rows.append([r[2],'1–28 Jan 2027',f(r[3]),f(r[4]),f(r[5]),f(r[5]-r[4]),f(r[7]),str(r[8])+' / '+str(r[9]),'Snapshot sumber'])
table(['Toko','Periode','Video','Followers awal','Followers akhir','Selisih','Etalase akhir*','Iklan satuan / grup*','Catatan'],rows,[104,92,45,78,78,58,72,98,105],textcols=(0,1,7,8))
para('B. Performa finansial (Rp; laba tercatat sumber, bukan audit laba bersih)','sub')
rows=[[r[2],f(r[10]),f(r[11]),f(r[12]),pct(r[12]/r[10]),f(r[13]),'Rasio laba / penjualan sumber'] for r in s['store_rows']]
table(['Toko','Penjualan iklan','Biaya iklan','Laba sumber','Laba / penjualan','Selisih pesanan iklan*','Analisa'],rows,[105,115,95,100,100,105,150],textcols=(0,6))
analysis(f'Postingan tercatat {sum(r[3] for r in s["store_rows"])}; followers berubah {sum(r[5]-r[4] for r in s["store_rows"])} (penjumlahan posisi akun, bukan pelanggan unik). Laba sumber total Rp {f(sum(r[12] for r in s["store_rows"]))}; TikTok memiliki rasio laba sumber terendah. Aktivitas bukan bukti penyebab peningkatan omzet.')
para('*Etalase/iklan ditampilkan sebagai posisi snapshot; definisi aktivitas vs posisi akhir dan satuan selisih pesanan BELUM ADA DATA. Followers akhir tidak dijumlah antarminggu. Cakupan HPP, retur dan semua biaya dalam label LABA BERSIH belum diaudit.','small')
action('Nikmah mengonfirmasi definisi snapshot, satuan pesanan, dan komponen laba; usulan 15 Desember 2026.')
source(1645327772)

le=[r[2] for r in s['leads_rows']];cl=[r[4] for r in s['leads_rows']]
page('3. '+HEADINGS[2],'Empat agregat mingguan; jumlah leads belum membuktikan orang unik atau cohort closing yang sama.')
weekly(['Metrik','Satuan / definisi'],[series_metric('Leads','hitungan sumber',le),series_metric('Closing','hitungan sumber',cl),ratios_metric('Closing / leads','% total pembilang / penyebut',cl,le)],[165,155,90,90,90,90,90])
rows=[]
for i,r in enumerate(s['leads_rows']):rows.append([WEEKS[i],r[3],'Risiko leads tidak ditindaklanjuti; penyebab belum terbukti',['Uji CTA','Uji katalog','Catat SLA respons','Uji ulang pola follow-up'][i],'Nikmah; 15 Des 2026 (usulan)'])
table(['Minggu','Catatan chat / kendala sumber','Dampak (hipotesis)','Tindakan usulan','PIC / tenggat usulan'],rows,[90,260,160,120,140],textcols=(0,1,2,3,4))
analysis(f'Total {sum(le)} leads, {sum(cl)} closing; rasio {pct(sum(cl)/sum(le))}. W4 vs W3 leads {pct(le[3]/le[2]-1)}, closing {pct(cl[3]/cl[2]-1)}; kenaikan rasio {(cl[3]/le[3]-cl[2]/le[2])*100:.2f} poin persentase. WoW closing W2 atas W1 N/A (pembagi nol). Catatan sumber berisi progres/saran, bukan bukti akar masalah. Biaya per lead/closing dan omzet closing BELUM ADA DATA — Nikmah perlu melengkapi biaya/nominal terkait.')
source(579606125)

page('4. '+HEADINGS[3],'Shopee / Silmi Official saja · 12 observasi (3 produk × 4 minggu). Semua kuantitas dalam pcs, bukan nomor pesanan.')
rows=[]
for product,x in s['produk_official'].items():
    for label,key in [('Pembatalan','batal_pcs'),('Iklan langsung','volume_F'),('Penjualan iklan','volume_F'),('Penjualan Ecoll','volume_F')]:rows.append([product,label,'pcs',*[f(v) for v in totals(x[key])]])
    rows.append([product,'Rasio pembatalan','E / F (%)',*[pct(v) for v in quotient(x['batal_pcs'],x['volume_F'])]])
table(['Produk / toko: Official','Metrik','Satuan']+WEEKS+['Total / rasio'],rows,[122,114,84,90,90,90,90,90],textcols=(0,1,2))
analysis('Total 88 pcs pada satu basis volume; pembatalan 7 pcs / 88 pcs = '+pct(7/88)+'. Rekap gid 1371747465 cocok untuk ketiga produk; selisih pcs 0. F/G/H adalah tampilan metrik yang sama: bukan 264 pcs. Izumy menyumbang 3 dari 7 pcs batal; alasannya BELUM ADA DATA. Rumus I2=E2/F2 mengonfirmasi penyebut iklan langsung, bukan total F+G+H.')
source(873952326,1371747465)

L=s['live']
page('5. '+HEADINGS[4],'A. Produktivitas dan funnel · empat observasi mingguan, bukan empat sesi/hari terverifikasi.')
rows=[series_metric('Durasi','jam',L['durasi_jam']),series_metric('Penonton','hitungan sumber',L['penonton']),ratios_metric('View per jam','penonton / jam',L['penonton'],L['durasi_jam'],False),series_metric('Tambah keranjang','hitungan sumber',L['keranjang']),series_metric('Penonton bertahan','hitungan sumber',L['bertahan']),ratios_metric('RA / retensi','bertahan / penonton (%)',L['bertahan'],L['penonton']),series_metric('Transaksi','transaksi',L['transaksi']),ratios_metric('CR sumber','transaksi / bertahan (%)',L['transaksi'],L['bertahan']),ratios_metric('CR semua penonton','transaksi / penonton (%)',L['transaksi'],L['penonton'])]
weekly(['Metrik','Satuan / rumus'],rows,[165,155,90,90,90,90,90])
analysis(f'Jangkauan per jam naik {f(L["penonton"][0]/8)} menjadi {f(L["penonton"][3]/8)}. Retensi naik {(L["bertahan"][3]/L["penonton"][3]-L["bertahan"][0]/L["penonton"][0])*100:.2f} poin persentase; transaksi W4 vs W3 {pct(L["transaksi"][3]/L["transaksi"][2]-1)}. CR periode terhadap bertahan {pct(sum(L["transaksi"])/sum(L["bertahan"]))}, berbeda dari terhadap semua penonton {pct(sum(L["transaksi"])/sum(L["penonton"]))}. Penonton dapat berulang; tidak menyatakan individu unik.')
action('Nikmah menguji pembuka live/CTA dan mencatat sesi serta sumber trafik; usulan desain uji 16 Desember 2026. Hubungan retensi dan transaksi belum membuktikan kausalitas.')
source(517239789)
page('5. Live — Ringkasan dan Rincian (lanjutan)','B. Biaya dan omzet · biaya dalam Rp, voucher hitungan klaim dipisahkan.')
rows=[series_metric(label,'Rp',L[key]) for label,key in [('Biaya iklan','biaya_iklan'),('Biaya koin','biaya_koin'),('Biaya gaji','biaya_gaji'),('Total biaya sumber','total_biaya'),('Omzet live','omzet')]]
weekly(['Metrik','Satuan'],rows,[165,155,90,90,90,90,90])
weekly(['Metrik terpisah','Satuan / rumus'],[series_metric('Voucher diklaim','klaim, bukan rupiah',L['voucher']),ratios_metric('Omzet per jam','Rp / jam',L['omzet'],L['durasi_jam'],False),ratios_metric('Biaya per transaksi','Rp / transaksi',L['total_biaya'],L['transaksi'],False)],[165,155,90,90,90,90,90])
analysis(f'Omzet Rp {f(sum(L["omzet"]))} pada {f(sum(L["durasi_jam"]))} jam, biaya Rp {f(sum(L["total_biaya"]))}. Biaya/transaksi turun dari Rp {f(L["total_biaya"][0]/L["transaksi"][0])} ke Rp {f(L["total_biaya"][3]/L["transaksi"][3])}. Selisih omzet−biaya bukan laba bersih: HPP/biaya lain belum lengkap. Tidak menambahkan omzet live ke omzet akun. Target live sesuai periode/satuan BELUM ADA DATA — Nikmah perlu mengonfirmasi; header lama tidak dipakai.')
source(517239789)

page('6. '+HEADINGS[5],'A. Trafik dan konversi · 12 observasi (3 toko × 4 minggu). Pengunjung adalah hitungan sumber, belum tentu unik.')
rows=[]
for a,x in s['shopee'].items():
    rows.append([a,'Pesanan',*[f(v) for v in totals(x['pesanan'])]])
    rows.append([a,'Pengunjung',*[f(v) for v in totals(x['pengunjung'])]])
    rows.append([a,'Pesanan / pengunjung (%)',*[pct(v) for v in quotient(x['pesanan'],x['pengunjung'])]])
weekly(['Toko','Metrik'],rows,[120,200,90,90,90,90,90])
table(['Toko','Target konversi berlaku','Konversi periode','Selisih poin persentase','Analisa'],[[a,'BELUM ADA DATA',pct(sum(x['pesanan'])/sum(x['pengunjung'])),'N/A — target belum sah','Jangan menerapkan target header lama'] for a,x in s['shopee'].items()],[120,160,110,160,220],textcols=(0,1,3,4))
analysis('Semua toko mengalami kenaikan trafik dan rasio pesanan/pengunjung W1→W4; secara aritmetis keduanya mendukung pertumbuhan pesanan, bukan bukti penyebab. F “konversi_omset_tercatat” sama dengan pesanan/pengunjung, bukan rupiah. Tidak mengisi hari lain dengan nol aktual.')
source(1842247725)
page('6. Performa Shopee per Toko (lanjutan)','B. Pesanan, pembatalan dan checkout ulang · 24 catatan rekap; satuan no_pesanan.')
rows=[]
for a,x in s['shopee'].items():
    for label,vv in [('pesanan_masuk',x['pesanan']),('pesanan_dibatalkan',s['shopee_cancel'][a])]:rows.append([a,label,'no_pesanan',*[f(v) for v in totals(vv)],'Agregat, tanpa ID order'])
table(['Toko','Kategori sumber','Satuan']+WEEKS+['Total','Catatan'],rows,[105,140,90,65,65,65,65,65,110],textcols=(0,1,2,8))
table(['Minggu / periode','Dari toko','Ke toko','Produk / rincian','Jumlah kasus','Interpretasi / batas data'],[['1–28 Jan 2027','BELUM ADA DATA','BELUM ADA DATA','Checkout ulang / perpindahan','N/A','Kategori tidak tersedia, bukan nol kasus']],[110,120,120,140,90,190],textcols=(0,1,2,3,4,5))
orders=sum(sum(x['pesanan']) for x in s['shopee'].values());vis=sum(sum(x['pengunjung']) for x in s['shopee'].values());cancel=sum(sum(x) for x in s['shopee_cancel'].values())
analysis(f'Total {orders} no_pesanan masuk, {cancel} dibatalkan; rasio agregat batal/masuk {pct(cancel/orders)}. Seluruh pesanan masuk per toko/minggu cocok dengan histori (selisih 0). Produk Official 7 pcs batal kebetulan sama dengan 7 no_pesanan batal pada fixture; unit berbeda, bukan rekonsiliasi ID order. Masuk, batal, checkout ulang/perpindahan bisa beririsan dan tidak dijumlah sebagai permintaan baru.')
action('Nikmah mengisi ID pesanan, alasan batal dan hubungan checkout ulang pada periode yang sama; usulan 16 Desember 2026. Target konversi baru perlu disahkan sebelum pengujian.')
source(1009950355,1842247725)

T=s['tiktok']
page('7. '+HEADINGS[6],'Empat agregat mingguan; omzet/biaya akun tidak diturunkan dari jumlah transaksi.')
rows=[series_metric('Impresi total','impresi',T['impresi']),series_metric('Pengunjung','hitungan sumber',T['pengunjung']),series_metric('Transaksi','transaksi',T['transaksi']),ratios_metric('CR','transaksi / pengunjung (%)',T['transaksi'],T['pengunjung'])]
rows += [series_metric(label,unit,T[key]) for label,unit,key in [('Impresi kartu produk','impresi','impresi_kartu'),('Impresi affiliate','impresi','impresi_affiliate'),('Impresi video','impresi','impresi_video'),('Klik kartu produk','klik','klik_kartu'),('Klik affiliate','klik','klik_affiliate'),('Klik video','klik','klik_video')]]
weekly(['Metrik','Satuan / definisi'],rows,[165,155,90,90,90,90,90])
analysis(f'CR periode {pct(sum(T["transaksi"])/sum(T["pengunjung"]))}; W4 vs W3 pengunjung {pct(T["pengunjung"][3]/T["pengunjung"][2]-1)}, transaksi {pct(T["transaksi"][3]/T["transaksi"][2]-1)}. Impresi komponen cocok secara aritmetis dengan total (selisih 0), bukan bukti audiens saling eksklusif. Klik kartu/affiliate/video {f(sum(T["klik_kartu"]))}/{f(sum(T["klik_affiliate"]))}/{f(sum(T["klik_video"]))}; klik bukan pengunjung unik. Target CR berlaku BELUM ADA DATA — Nikmah perlu mengonfirmasi; bukan standar permanen.')
action('Nikmah menguji CTA kartu produk dan tracking jalur hingga transaksi; usulan 16 Desember 2026. Performa laba akun dibahas terpisah pada snapshot keuangan.')
source(1824464287)

V=s['video_rows']
page('8. '+HEADINGS[7],'A. Rincian konten · hanya 4 video dummy, 1 akun sampel. Angka snapshot teramati pada ekstraksi '+s['captured_at_wib']+'.')
rows=[]
for i,r in enumerate(V):rows.append([r[0],r[2],dt(r[3]).strftime('%d/%m/%Y %H:%M'),WEEKS[i],r[1],f(r[4]),pct(r[5]),f(r[6]),f(r[7]),pct(r[8]),pct(r[9])])
table(['Akun / kreator','Produk','Waktu posting','Minggu','Tautan dummy','Tayangan','Menonton','Suka','Dibagi','CTR sumber','Interaksi'],rows,[76,70,85,60,130,65,60,50,50,62,66],textcols=(0,1,2,3,4))
analysis('W4 memiliki tayangan terbanyak dalam sampel (3.500), produk Izumy; ini bukan seluruh video/postingan toko atau bukti penjualan. URL example.com adalah dummy, tidak menyatakan konten nyata. Tanggal posting Januari 2027 berada setelah tanggal ekstraksi Desember 2026: kronologi ini sengaja merupakan fixture simulasi, sehingga umur konten aktual N/A. Kenaikan watch rate/CTR adalah nilai per video, bukan rasio gabungan.')
para('DATA AFFILIATE gid 1552741197 dibaca terbaru: dua konten bertanggal 26 dan 28 Oktober 2026 dikecualikan seluruhnya dari Januari. Affiliate Januari pada tab tersebut <b>BELUM ADA DATA</b> — Nikmah perlu melengkapi. Sampel tiktok_video tidak menggantikan seluruh affiliate.','small')
action('Nikmah menyiapkan uji produk/hook dengan jendela observasi sama, ID/URL nyata dan pembilang/penyebut CTR; usulan 16 Desember 2026. Jangan mengarang komisi/penjualan dari tayangan.')
source(1330896963,1552741197)
page('8. Data Affiliate dan Performa Video (lanjutan)','B. Cohort minggu posting; tayangan/suka/dibagikan adalah snapshot saat ekstraksi, bukan delta pada minggu posting.')
rows=[]
for i,r in enumerate(V):rows.append([WEEKS[i],1,1,f(r[4]),f(r[6]),f(r[7]),'Sampel dummy; satu video, satu akun'])
rows.append(['PERIODE',len({r[1] for r in V}),len({r[0] for r in V}),f(sum(r[4] for r in V)),f(sum(r[6] for r in V)),f(sum(r[7] for r in V)),'Akun unik periode dideduplikasi, bukan 4 akun'])
table(['Cohort posting','Video unik','Akun unik','Tayangan teramati','Suka teramati','Dibagikan','Cakupan'],rows,[100,80,80,110,100,90,210],textcols=(0,6))
table(['Metrik gabungan','Status','Yang diperlukan'],[['Watch rate / CTR / interaksi','BELUM ADA DATA','Pembilang dan penyebut metrik sesuai definisi sumber'],['Umur konten aktual','N/A — simulasi masa depan','Posting dan waktu pengamatan aktual yang sah'],['Penjualan / komisi per video','BELUM ADA DATA','ID atribusi transaksi / biaya komisi']],[180,220,370],textcols=(0,1,2))
analysis(f'Deduplikasi menggunakan URL lengkap: {len({r[1] for r in V})} video unik, {len({r[0] for r in V})} akun unik. Tayangan sampel {f(sum(r[4] for r in V))}, suka {f(sum(r[6] for r in V))}, dibagikan {f(sum(r[7] for r in V))}. Angka tayangan sampel kebetulan sama dengan impresi total TikTok; unit/cakupan berbeda, tidak dijumlah atau dianggap bukti atribusi. Tidak menghitung rata-rata rasio tanpa komponen.')
source(1330896963)

page('9. '+HEADINGS[8],'Pembanding analisa gid 352619569: 28 catatan (16 omzet akun + 4 live + 4 TikTok + 4 leads); bukan transaksi tambahan.')
rows=[]
for a,rr in accounts.items():rows.append([a,'Omzet bersih','Rp',*[f(r[3]) for r in rr],f(sum(r[3] for r in rr)),'Cocok analisa dan rekap; selisih 0'])
rows += [['Live','Omzet, overlap kanal','Rp',*[f(v) for v in L['omzet']],f(sum(L['omzet'])),'Tidak ditambah akun'],['TikTok','Transaksi','transaksi',*[f(v) for v in T['transaksi']],f(sum(T['transaksi'])),'Cocok analisa; selisih 0'],['Landing page','Closing','closing',*[f(v) for v in cl],f(sum(cl)),'Cocok analisa; selisih 0']]
table(['Kanal / kategori','Metrik','Satuan']+WEEKS+['Total','Analisa singkat'],rows,[105,105,65,75,75,75,75,75,120],textcols=(0,1,2,8))
weekly(['Metrik lintas akun','Satuan / definisi'],[series_metric('Omzet total akun','Rp',allom),series_metric('Iklan pra-PPN','Rp',allad),series_metric('Total biaya sumber','Rp',allcost),ratios_metric('Proxy efisiensi','omzet / iklan pra-PPN',allom,allad,False)],[165,155,90,90,90,90,90])
analysis(f'Omzet Rp {f(sum(allom))}; total biaya sumber Rp {f(sum(allcost))}. Store+Official menyumbang {pct((sum(r[3] for r in accounts["Silmi Store"])+sum(r[3] for r in accounts["Silmi Official"]))/sum(allom))} omzet. Definisi laba narasi cocok dengan snapshot, namun bukan laba bersih terverifikasi. Rekonsiliasi omzet/iklan, produk, live, transaksi dan closing tidak menemukan selisih dalam cakupan fixture; tidak membuktikan kelengkapan transaksi bisnis.')
source(352619569,465483729)

page('9. Analisa Terpadu dan Prioritas Tindakan (lanjutan)','Keputusan dan kontrol kualitas. Seluruh PIC/tenggat adalah usulan, bukan penugasan atau persetujuan resmi.')
prior=[['P1',f'Gap omzet Rp {f(target-sum(allom))}; capaian {pct(sum(allom)/target)}','Sumber dummy; sebab gap belum tersedia','Konfirmasi sumber produksi, target dan pemilik metrik','Nikmah + Lukman','15 Des 2026','Workbook produksi dan definisi disetujui'],['P1','TikTok omzet Rp 2.800.000; biaya Rp 1.067.000','Atribusi belum terbukti; laba belum diaudit','Audit basis biaya, HPP dan tracking; jangan tambah anggaran hanya dari CR','Nikmah / keuangan','15 Des 2026','Komponen laba dan aturan atribusi terdokumentasi'],['P2',f'{cancel} no_pesanan batal; produk Official 7 pcs','Alasan batal dan hubungan checkout ulang tidak ada','Lengkapi ID pesanan, alasan dan tautan checkout ulang','Nikmah','16 Des 2026','ID unik dan pembatalan per unit dapat direkonsiliasi'],['P2',f'{sum(cl)} closing / {sum(le)} leads','Bukan cohort; catatan hanya progres','Catat ID lead, SLA respons, tanggal closing dan biaya terkait','Nikmah','16 Des 2026','Cohort dan biaya per lead dapat dihitung sah'],['P2','4 video dummy; 2 affiliate Oktober dikecualikan','Cakupan sempit, umur aktual tidak sah','Lengkapi konten Januari dan komponen rasio / tanggal pengamatan','Nikmah','16 Des 2026','URL nyata, periode cocok dan dedup teruji']]
table(['Prioritas','Temuan terukur','Kendala / hipotesis','Tindakan usulan','PIC usulan','Tenggat usulan','Ukuran selesai'],prior,[45,120,140,165,80,75,135],textcols=tuple(range(7)))
analysis('Prioritas pertama adalah kelayakan data sebelum keputusan anggaran. Peningkatan simulasi bukan bukti perbaikan bisnis nyata. Seluruh tindakan di atas merupakan persiapan/pengujian format, bukan klaim masalah aktual Januari. Batas: target konversi berlaku, HPP, identitas order/lead, atribusi konten dan histori toko mingguan BELUM ADA DATA — Nikmah/pengelola terkait perlu melengkapi.')
source(352619569)

# Coverage and reconciliation audit page, appended within section 9.
page('9. Analisa Terpadu — Cakupan dan Rekonsiliasi','Audit pembacaan terbaru, kunci, satuan dan batas penghitungan. Tidak ada perubahan Google Sheets.')
counts={'16192075':len(s['account_rows']),'465483729':len(s['snapshot_accounts']),'1645327772':len(s['store_rows']),'579606125':len(s['leads_rows']),'873952326':sum(len(x['volume_F']) for x in s['produk_official'].values()),'1371747465':len(s['product_rekap']),'517239789':len(L['omzet']),'1842247725':sum(len(x['pesanan']) for x in s['shopee'].values()),'1009950355':sum(len(x['pesanan']) for x in s['shopee'].values())+sum(len(x) for x in s['shopee_cancel'].values()),'1824464287':len(T['transaksi']),'1330896963':len(V),'1552741197':len(s['affiliate_excluded']),'352619569':sum(len(x) for x in s['analysis_omzet'].values())+len(s['analysis_live'])+len(s['analysis_tiktok'])+len(s['analysis_closing'])}
check('Jumlah observasi 13 sumber sesuai hasil MCP',counts=={'16192075':16,'465483729':4,'1645327772':4,'579606125':4,'873952326':12,'1371747465':3,'517239789':4,'1842247725':12,'1009950355':24,'1824464287':4,'1330896963':4,'1552741197':2,'352619569':28})
rows=[]
for gid,count in counts.items():
    title=next(x['title'] for x in s['metadata']['sheets'] if str(x['sheetId'])==gid)
    note='Dikecualikan: Oktober 2026' if gid=='1552741197' else ('3 detail produk; total 1 bukan entitas baru' if gid=='1371747465' else 'Input / snapshot periode; tidak digabung antartab')
    rows.append([gid,title.replace('(LAPORAN NIKMAH)',''),s['ranges'][gid],count,note])
table(['gid','Tab persis (prefix LAPORAN NIKMAH disingkat)','Range dibaca','Baris sah','Perlakuan'],rows,[75,240,160,55,230],textcols=(0,1,2,4))
para('Kunci input akun: tanggal + akun; target konsisten satu nilai/akun. Baris formula tanpa tanggal/akun dikeluarkan. Snapshot periode cocok 1–28 Januari. Total arus dijumlah, rasio total pembilang/penyebut; followers/etalase posisi akhir tidak dipecah mingguan. Rekap sumber tidak ditambahkan lagi. Total akun, live dan produk bukan tiga pendapatan berbeda.','small')
para('Status pemeriksaan: '+str(len(checks))+' uji rekonsiliasi/konsistensi lulus sebelum build; nilai uang dibulatkan ke Rp terdekat pada tampilan, rasio dua desimal. Sumber URL mengikuti pola '+URL+'[gid]. Snapshot dan script mendukung reproduksi.','small')

args.output.parent.mkdir(parents=True,exist_ok=True)
def footer(c,doc):
    w,h=landscape(A4);c.setStrokeColor(TEAL);c.line(36,34,w-36,34)
    c.setFont('ArialBold',8);c.setFillColor(INK);c.drawString(36,22,'SIMULASI/DUMMY • 1–28 Januari 2027 • bukan fakta bisnis • disusun 14 Desember 2026 WIB')
    c.setFont('Arial',8);c.drawRightString(w-36,22,f'Nikmah | {doc.page}')
doc=SimpleDocTemplate(str(args.output),pagesize=landscape(A4),leftMargin=36,rightMargin=35,topMargin=30,bottomMargin=46,title='Laporan Nikmah Lengkap — SIMULASI Januari 2027',author='Silmi Marketing-Sales')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
reader=PdfReader(args.output);texts=[x.extract_text() or '' for x in reader.pages];text='\n'.join(texts)
check('Semua sembilan judul diekstrak',all(h in text for h in HEADINGS))
check('Urutan sembilan bagian', [text.find(h) for h in HEADINGS]==sorted(text.find(h) for h in HEADINGS))
check('Label dummy setiap halaman',all('SIMULASI/DUMMY' in t for t in texts))
check('Total utama ada di teks',all(x in text for x in [f(sum(allom)),f(sum(allcost)),f(target),f(orders)]))
check('Tidak ada error spreadsheet',not any(x in text for x in ['#REF!','#DIV/0!','#VALUE!','#N/A']))
check('Jumlah halaman sesuai layout eksplisit',len(texts)==len(page_tags))
(SCR/'nikmah-extracted.txt').write_text(text,encoding='utf-8')
# Independent PDF layout bounds based on extracted glyphs.
import pdfplumber
with pdfplumber.open(args.output) as pp:
    bad=[]
    for i,pg in enumerate(pp.pages):
        for ch in pg.chars:
            if ch['x0']<32 or ch['x1']>pg.width-31 or ch['top']<20 or ch['bottom']>pg.height-17:bad.append((i+1,ch['text']))
check('Tidak ada glyph melampaui batas halaman',not bad)
# Render all pages; make review contact sheets with four different layouts each.
from PIL import Image, ImageDraw
pd=pdfium.PdfDocument(str(args.output));images=[]
for i in range(len(pd)):
    im=pd[i].render(scale=1.3).to_pil().convert('RGB');path=SCR/f'nikmah-page-{i+1:02}.png';im.save(path);images.append(path)
for start in range(0,len(images),4):
    tiles=[]
    for i,path in enumerate(images[start:start+4],start):
        im=Image.open(path);im.thumbnail((842,596));tile=Image.new('RGB',(862,626),'#D8E0E5');tile.paste(im,(10,24));ImageDraw.Draw(tile).text((10,5),f'Halaman {i+1}',fill='black');tiles.append(tile)
    sheet=Image.new('RGB',(1724,1252),'white')
    for j,tile in enumerate(tiles):sheet.paste(tile,((j%2)*862,(j//2)*626))
    sheet.save(SCR/f'nikmah-review-{start//4+1}.png')
report={'pdf':str(args.output.resolve()),'pages':len(texts),'snapshot':str(snapshot),'script':str(Path(__file__).resolve()),'counts':counts,'totals':{'target_month':target,'omzet_akun':sum(allom),'ads_pra_ppn':sum(allad),'biaya_akun':sum(allcost),'gap':target-sum(allom),'capaian':sum(allom)/target,'leads':sum(le),'closing':sum(cl),'live_omzet_overlap':sum(L['omzet']),'live_transaksi':sum(L['transaksi']),'live_biaya':sum(L['total_biaya']),'shopee_pesanan':orders,'shopee_pengunjung':vis,'shopee_batal_no_pesanan':cancel,'tiktok_transaksi':sum(T['transaksi']),'tiktok_pengunjung':sum(T['pengunjung']),'laba_tercatat_sumber_bukan_audit':sum(r[12] for r in s['store_rows'])},'checks':checks,'page_titles':page_tags,'rendered':list(map(str,images))}
(SCR/'nikmah-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['checks','page_titles','rendered']},ensure_ascii=False,indent=2));print('CHECKS PASSED',len(checks))
