"""Build the three Emil sections of the full manual report from MCP snapshot."""
import argparse
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape
from collections import defaultdict

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, PageBreak, Spacer
from pypdf import PdfReader
import pypdfium2
from buat_laporan_selvi_manual import hierarchy_label, num, percent


def main(snapshot, output):
    data=json.loads(snapshot.read_text(encoding='utf-8'))
    scratch=snapshot.parent
    w,h=landscape(A4); cw=w-72
    blue=colors.HexColor('#123650'); teal=colors.HexColor('#07858c')
    pdfmetrics.registerFont(TTFont('Emil','C:/Windows/Fonts/arial.ttf'))
    pdfmetrics.registerFont(TTFont('EmilBold','C:/Windows/Fonts/arialbd.ttf'))
    pdfmetrics.registerFontFamily('Emil',normal='Emil',bold='EmilBold',italic='Emil',boldItalic='EmilBold')
    styles={
        'h':ParagraphStyle('h',fontName='EmilBold',fontSize=17,leading=21,textColor=blue,spaceAfter=8),
        'b':ParagraphStyle('b',fontName='Emil',fontSize=9.3,leading=13,textColor=blue,spaceAfter=7),
        's':ParagraphStyle('s',fontName='Emil',fontSize=7.5,leading=10,textColor=colors.HexColor('#526575'),spaceAfter=6),
        'c':ParagraphStyle('c',fontName='Emil',fontSize=8.1,leading=10.5,textColor=blue),
        'r':ParagraphStyle('r',fontName='Emil',fontSize=8.1,leading=10.5,textColor=blue,alignment=TA_RIGHT),
        'th':ParagraphStyle('th',fontName='EmilBold',fontSize=8,leading=10.5,textColor=colors.white),
    }
    story=[]
    def p(text,style='b'): story.append(Paragraph(text,styles[style]))
    def section(title):
        if story: story.append(PageBreak())
        p('LAPORAN EMIL | '+title,'h')
        p('SIMULASI/DUMMY · 1–28 Januari 2027 · W1 1–7 Jan | W2 8–14 Jan | W3 15–21 Jan | W4 22–28 Jan','s')
    def table(headers,rows,widths):
        grid=[[Paragraph(str(x),styles['th']) for x in headers]]
        grid += [[Paragraph(str(x),styles['r' if i>0 and re.fullmatch(r'[-+]?[\d.,]+%?',str(x)) else 'c']) for i,x in enumerate(row)] for row in rows]
        obj=Table(grid,colWidths=widths,repeatRows=1,hAlign='LEFT')
        obj.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),blue),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#edf5f7')]),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#d4e0e6')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5)]))
        story.extend([obj,Spacer(1,7)])
    def source(gid,range_,detail):
        url=f'https://docs.google.com/spreadsheets/d/{data["spreadsheet_id"]}/edit#gid={gid}'
        p(f'Sumber: TEST LAPORAN SALES · <link href="{url}" color="#07858c">gid {gid}</link> · {range_} · {detail}. Dibaca ulang 14 Desember 2026 pada sesi mulai 14:34 WIB; UNFORMATTED_VALUE.','s')

    section('Breakdown Target Mitra')
    nodes=data['emil_nodes']; root=nodes[0]; children=nodes[1:]
    assert root['depth']==1 and all(x['depth']==2 for x in children)
    weekly=[sum(x['raw_delta'][i] for x in children) for i in range(4)]
    assert sum(weekly)==root['reported_total'] and sum(x['target'] for x in children)==root['target']
    rows=[]
    for i,node in enumerate(nodes):
        values=weekly if i==0 else node['raw_delta']
        assert sum(values)==node['reported_total']
        description=f'Capaian {percent(sum(values)/node["target"])}; gap Rp{num(node["target"]-sum(values))}. '+('Induk dihitung dari anak; raw induk kosong.' if i==0 else escape(node['notes']))
        rows.append([hierarchy_label(node['name'],node['depth']),num(node['target']),num(node['reported_total'])]+[num(v) for v in values]+[description])
    table(['Nama target / mitra','Target (Rp)','Realisasi Total (Rp)','W1 (Rp)','W2 (Rp)','W3 (Rp)','W4 (Rp)','Analisa'],rows,[180,80,85]+[60]*4+[cw-585])
    p(f'<b>Analisis progres.</b> Mitra mencapai Rp{num(root["reported_total"])} dari target Rp{num(root["target"])}, atau {percent(root["reported_total"]/root["target"])}. Gap Rp{num(root["target"]-root["reported_total"])}. Delta mingguan naik '+', '.join('Rp'+num(v) for v in weekly)+f'; pertumbuhan W4/W3 {percent(weekly[-1]/weekly[-2]-1)}. Ini bukan proyeksi pencapaian seluruh Januari; 29–31 Januari tidak diamati.')
    p('<b>Kontribusi dan kendala.</b> Catatan sumber menyatakan pembagian delta 60% Alfa dan 40% Beta. Capaian kedua cabang sama secara proporsional pada fixture; tidak ada dasar menilai kualitas mitra sebenarnya. Kendala operasional, ID transaksi, retur dan margin BELUM ADA DATA. Pengelola Emil perlu melengkapi sebelum laporan aktual berikutnya (usulan).')
    p('<b>Kontrol hierarki.</b> Level 1 tanpa awalan; level 2 “--”; level 3 “----”. Target tiap cabang dipakai sekali walau berulang di raw. Induk tidak ditambah lagi dengan anak. Total ini sama dengan channel Mitra Penjualan pada Selvi sehingga bukan pendapatan tambahan.')
    source(data['emil_raw_gid'],'A2:G13','12 catatan: 8 delta anak, 4 induk kosong')
    source(data['emil_report_gid'],'A6:M8','tiga rekap target cocok dengan delta raw dan periode 1–28 Januari 2027')

    metrics={'target_total':root['target'],'realisasi':root['reported_total'],'weekly':weekly}
    for key,title,field,program_key,gid_key,columns_key in [
        ('emil_booster','Poin Booster','model','emil_booster_program','emil_booster_gid','emil_booster_models'),
        ('emil_monthly','Poin Bulanan','category','emil_monthly_program','emil_monthly_gid','emil_monthly_categories')]:
        section(title)
        participants=data[key]; program=data[program_key]
        weekly_points=[sum(x['weekly'][i] for x in participants) for i in range(4)]
        total=sum(weekly_points); customers={x['customer'] for x in participants}
        p('A. Progres mingguan — '+escape(program),'b')
        rows=[[escape(program),escape(x['customer']),escape(x[field])]+[num(v) for v in x['weekly']]+[num(sum(x['weekly']))] for x in participants]
        rows.append(['TOTAL PROGRAM','','']+[num(v) for v in weekly_points]+[num(total)])
        table(['Nama program','Customer / kode','Model / kategori','W1 (poin)','W2','W3','W4','Total (poin)'],rows,[150,100,125]+[(cw-375)/5]*5)
        p(f'<b>Analisis mingguan.</b> Total {num(total)} poin dari {len(participants)*4} catatan bertanggal, {len(customers)} customer aktif dan empat observasi per customer. Nilai mingguan '+', '.join(num(v) for v in weekly_points)+'. Jumlah peserta mingguan tetap; kenaikan berasal dari poin per catatan pada dummy, bukan perluasan anggota. Nama pada master yang tidak memiliki input tidak dihitung sebagai peserta aktif.')
        cols=data[columns_key]
        recap=[]
        for customer in sorted(customers):
            relevant=[x for x in participants if x['customer']==customer]
            values=[sum(sum(x['weekly']) for x in relevant if x[field]==col) for col in cols]
            recap.append([escape(program),escape(customer)]+[num(v) for v in values]+[num(sum(values))])
        coltotals=[sum(sum(x['weekly']) for x in participants if x[field]==col) for col in cols]
        assert sum(coltotals)==total
        recap.append(['TOTAL','']+[num(v) for v in coltotals]+[num(total)])
        p('B. Rekap periode — tampilan lain dari data yang sama','b')
        table(['Program','Customer / kode']+[escape(c)+' (poin)' for c in cols]+['Total (poin)'],recap,[150,110]+[(cw-260)/(len(cols)+1)]*(len(cols)+1))
        p(f'<b>Analisis komposisi.</b> Setiap customer aktif menyumbang {num(sum(participants[0]["weekly"]))} poin pada fixture. '+('Maida Dress muncul pada master tetapi tidak memiliki input aktif dalam periode; nol pada rekap tidak berarti penjualan aktual model tersebut nol.' if field=='model' else 'OMSET, Repeat Order, Penjualan Booster dan Order Web di sini kategori poin, bukan rupiah atau jumlah transaksi. Empat kategori mempunyai total poin sama pada fixture.'))
        p('<b>Batasan dan tindakan.</b> Target poin, aturan kelayakan, rumus reward dan hubungan ID transaksi belum tersedia. Jangan mengubah poin menjadi pcs/omzet/reward atau menjumlah anggota kedua program sebagai orang unik. Pengelola Emil mengonfirmasi aturan dan dasar transaksi sebelum penilaian/reward aktual berikutnya (usulan). Rekap tidak ditambahkan lagi ke histori sebagai poin baru.')
        source(data[gid_key],'A4:E'+('15' if field=='model' else '19'),'input valid saja; master dan rekap kanan dipakai cek, bukan aktivitas tambahan')
        metrics[key]={'weekly':weekly_points,'total':total,'active_customers':len(customers),'dated_rows':len(participants)*4,'columns':cols,'column_totals':coltotals}
    assert metrics['emil_booster']['total']==30 and metrics['emil_monthly']['total']==40

    def footer(canvas,doc):
        canvas.saveState(); canvas.setStrokeColor(colors.HexColor('#d6e2e8')); canvas.line(36,34,w-36,34)
        canvas.setFont('EmilBold',8); canvas.setFillColor(colors.HexColor('#a34c13'))
        canvas.drawString(36,21,'SIMULASI/DUMMY — BUKAN KINERJA AKTUAL | 1–28 JAN 2027')
        canvas.setFont('Emil',8); canvas.setFillColor(blue); canvas.drawRightString(w-36,21,f'Emil | {doc.page}'); canvas.restoreState()
    output.parent.mkdir(parents=True,exist_ok=True)
    doc=SimpleDocTemplate(str(output),pagesize=landscape(A4),leftMargin=36,rightMargin=36,topMargin=28,bottomMargin=47,title='Laporan Emil Lengkap — Simulasi Januari 2027',author='Silmi Marketing-Sales')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    reader=PdfReader(str(output)); texts=[x.extract_text() or '' for x in reader.pages]
    assert len(texts)==3, f'Overflow: {len(texts)} pages'
    assert all('SIMULASI/DUMMY' in x for x in texts)
    assert all(k in '\n'.join(texts) for k in ['Breakdown Target Mitra','Poin Booster','Poin Bulanan','14.000.000','-- MITRA ALFA'])
    assert hierarchy_label('ROOT',1)=='ROOT' and hierarchy_label('LEAF',3)=='---- LEAF'
    (scratch/'emil-full-metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')
    raster=pypdfium2.PdfDocument(str(output)); images=[]
    for i,text in enumerate(texts):
        (scratch/f'emil-full-page-{i+1:02d}.txt').write_text(text,encoding='utf-8')
        img=scratch/f'emil-full-page-{i+1:02d}.png'; raster[i].render(scale=1.25).to_pil().save(img); images.append(str(img))
    print(json.dumps({'pdf':str(output.resolve()),'pages':len(texts),'bytes':output.stat().st_size,'metrics':metrics,'images':images},ensure_ascii=False,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('snapshot',type=Path); parser.add_argument('output',type=Path)
    args=parser.parse_args(); main(args.snapshot,args.output)
