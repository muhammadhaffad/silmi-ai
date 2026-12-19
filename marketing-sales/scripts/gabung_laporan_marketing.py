"""Merge the three verified groups into one complete PDF with index and page numbers.

Usage: python scripts/gabung_laporan_marketing.py SELVI_PDF EMIL_PDF NIKMAH_PDF OUTPUT_PDF
"""
import argparse
import io
import json
import re
import unicodedata
from pathlib import Path

from pypdf import PdfReader, PdfWriter
import pdfplumber
import pypdfium2
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.pdfgen import canvas


REQUIRED = {
    'Selvi': [
        ['Omset','Omzet'], ['Program'], ['Penjualan Produk Baru'], ['Canvassing','Canvasing'],
        ['Target Toko Breakdown'], ['Gallery Konsinyasi','Galery Konsinyasi','Konsinyasi'],
    ],
    'Emil': [['Breakdown Target Mitra'], ['Poin Booster'], ['Poin Bulanan']],
    'Nikmah': [
        ['Rincian Hasil per Akun','Hasil per Akun'], ['Performa Toko'], ['Leads Landing Page','Leads'],
        ['Analisa Produk','Analisis Produk','Produk per Toko'], ['Live'], ['Shopee'], ['TikTok'],
        ['Affiliate','Performa Video'], ['Analisa Terpadu','Analisis Terpadu','Prioritas Tindakan'],
    ],
}


def normalize(text):
    return ' '.join(unicodedata.normalize('NFKC',text).casefold().split())


def validate_group(name, path):
    if not path.is_file():
        raise FileNotFoundError(path)
    reader=PdfReader(str(path))
    texts=[page.extract_text() or '' for page in reader.pages]
    assert texts and all(len(t)>250 for t in texts), f'{name}: empty page'
    joined=normalize('\n'.join(texts))
    for aliases in REQUIRED[name]:
        assert any(normalize(a) in joined for a in aliases), f'{name}: missing section {aliases}'
    assert all('dummy' in normalize(t) and 'simulasi' in normalize(t) for t in texts), f'{name}: missing simulation labels'
    assert all(not any(error in t for error in ['#REF!','#DIV/0!','#VALUE!']) for t in texts), f'{name}: spreadsheet errors'
    return reader,texts


def create_cover(target, groups):
    pdfmetrics.registerFont(TTFont('MergeFont','C:/Windows/Fonts/arial.ttf'))
    pdfmetrics.registerFont(TTFont('MergeBold','C:/Windows/Fonts/arialbd.ttf'))
    pdfmetrics.registerFontFamily('MergeFont',normal='MergeFont',bold='MergeBold',italic='MergeFont',boldItalic='MergeBold')
    blue=colors.HexColor('#123650')
    styles={
        'title':ParagraphStyle('title',fontName='MergeBold',fontSize=23,leading=28,textColor=blue,spaceAfter=12),
        'body':ParagraphStyle('body',fontName='MergeFont',fontSize=10,leading=14,textColor=blue,spaceAfter=10),
        'head':ParagraphStyle('head',fontName='MergeBold',fontSize=9,leading=12,textColor=colors.white),
        'cell':ParagraphStyle('cell',fontName='MergeFont',fontSize=9,leading=12,textColor=blue),
    }
    def para(t,kind='body'): return Paragraph(t,styles[kind])
    story=[para('Laporan Marketing-Sales Lengkap','title'),
           para('<b>SIMULASI/DUMMY — BUKAN KINERJA AKTUAL</b><br/>Periode data: 1–28 Januari 2027 · Disusun 14 Desember 2026 · Zona waktu Asia/Jakarta (WIB).'),
           para('Sumber: TEST LAPORAN SALES · Spreadsheet ID: 1SAQwQmwhoph2P6pY2KCk-9K3n3CO-cE7N8LvgNFwU1Q.<br/>Format: knowledge/format-laporan.md. Data diambil ulang pada sesi penyusunan; waktu/range/cakupan dijelaskan di bagian terkait.'),
           para('<b>Cakupan: 18 bagian operasional</b> — 6 Selvi, 3 Emil, dan 9 Nikmah. Input, raw, master, hitung dan rekap digunakan sebagai sumber/pembanding, bukan transaksi tambahan.')]
    entries={
        'Selvi':'Omset (target, ecer, GP dan grafik); program; produk baru; canvassing/deal seragam; target toko; konsinyasi.',
        'Emil':'Breakdown target mitra; poin booster; poin bulanan, termasuk rekap dan analisis.',
        'Nikmah':'Hasil per akun; performa toko; leads; produk/pembatalan; live; Shopee; TikTok; affiliate/video; analisis terpadu.'
    }
    rows=[[para(x,'head') for x in ['Kelompok','Isi','Halaman bagian']]]
    rows += [[para(name,'cell'),para(entries[name],'cell'),para(str(count),'cell')] for name,count in groups]
    t=Table(rows,colWidths=[85,540,landscape(A4)[0]-72-625],repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),blue),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#edf5f7')]),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#d4e0e6')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    story += [t,Spacer(1,12),
              para('<b>Batas interpretasi.</b> Periode dummy dipilih pengguna sebagai pengganti permintaan awal satu bulan ke belakang. Januari 2027 masih masa depan pada tanggal susun. Empat minggu ini bukan seluruh Januari; 29–31 Januari tidak tercakup. Data aktual periode awal belum tersedia dalam seri yang memadai.'),
              para('Angka antarkelompok dapat beririsan: mitra/toko pada Emil atau Selvi, aktivitas live, produk, konsinyasi dan ringkasan akun tidak ditambahkan menjadi grand total baru. Poin bukan rupiah. Rasio, snapshot, kendala yang belum tersedia, dan selisih rekonsiliasi dijelaskan pada tiap bagian.'),
              para('Dokumen ini alat simulasi pelaporan, bukan audit keuangan atau dasar keputusan belanja/produksi aktual. Google Sheets tidak diubah. Label sumber produksi dan PIC resmi tetap perlu konfirmasi.')]
    def footer(c,doc):
        width=c._pagesize[0]
        c.setFont('MergeBold',8); c.setFillColor(colors.HexColor('#a34c13'))
        c.drawString(36,22,'SIMULASI/DUMMY — BUKAN KINERJA AKTUAL | 1–28 JAN 2027')
    doc=SimpleDocTemplate(str(target),pagesize=landscape(A4),leftMargin=36,rightMargin=36,topMargin=30,bottomMargin=48,
                          title='Laporan Marketing-Sales Lengkap — Simulasi Januari 2027',author='Silmi Marketing-Sales')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    return len(PdfReader(str(target)).pages)


def merge(parts, output):
    validated={name:validate_group(name,path) for name,path in parts.items()}
    scratch=Path('C:/Users/robot/AppData/Local/hermes/profiles/silmi-marketing-sales/cache/scratch')
    cover=scratch/'marketing-full-cover.pdf'
    cover_count=create_cover(cover,[(name,len(value[0].pages)) for name,value in validated.items()])
    writer=PdfWriter()
    writer.append(str(cover),outline_item='Identitas, cakupan dan batas interpretasi')
    bookmarks={}; next_page=cover_count
    for name,path in parts.items():
        reader,texts=validated[name]
        bookmarks[name]={'start_page':next_page+1,'pages':len(reader.pages)}
        writer.append(str(path),outline_item='Laporan '+name)
        next_page += len(reader.pages)
    writer.add_metadata({'/Title':'Laporan Marketing-Sales Lengkap — Simulasi 1–28 Januari 2027',
                         '/Author':'Silmi Marketing-Sales','/Subject':'18 bagian operasional sesuai format manual; data dummy, bukan kinerja aktual'})
    total=len(writer.pages)
    for index,page in enumerate(writer.pages):
        width=float(page.mediabox.width); height=float(page.mediabox.height)
        stamp=io.BytesIO(); c=canvas.Canvas(stamp,pagesize=(width,height))
        c.setFillColor(colors.HexColor('#526575')); c.setFont('Helvetica',7.5)
        c.drawCentredString(width/2,10,f'Halaman {index+1} / {total}')
        c.save(); stamp.seek(0); page.merge_page(PdfReader(stamp).pages[0])
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open('wb') as handle: writer.write(handle)
    final=PdfReader(str(output)); texts=[page.extract_text() or '' for page in final.pages]
    expected=cover_count+sum(len(value[0].pages) for value in validated.values())
    assert len(final.pages)==expected==total
    assert all('dummy' in normalize(t) and 'simulasi' in normalize(t) for t in texts)
    assert all(f'Halaman {i+1} / {total}' in text for i,text in enumerate(texts))
    issues=[]
    with pdfplumber.open(str(output)) as pdf:
        for i,page in enumerate(pdf.pages):
            for word in page.extract_words():
                if word['x0']<25 or word['x1']>page.width-25 or word['top']<15 or word['bottom']>page.height-4:
                    issues.append((i+1,word['text']))
    assert not issues, f'Text outside page safe bounds: {issues[:10]}'
    (scratch/'marketing-full-extracted.txt').write_text('\n\n'.join(f'PAGE {i+1}\n{t}' for i,t in enumerate(texts)),encoding='utf-8')
    raster=pypdfium2.PdfDocument(str(output)); image_pages={0,total-1}
    image_pages.update(info['start_page']-1 for info in bookmarks.values())
    images=[]
    for index in sorted(image_pages):
        path=scratch/f'marketing-full-page-{index+1:02d}.png'
        raster[index].render(scale=1.25).to_pil().save(path); images.append(str(path))
    report={'pdf':str(output.resolve()),'pages':total,'bytes':output.stat().st_size,'cover_pages':cover_count,
            'sections_verified':{name:len(REQUIRED[name]) for name in REQUIRED},'group_pages':bookmarks,
            'text_boundary_check':True,'page_numbers_verified':True,'images':images}
    (scratch/'marketing-full-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('selvi',type=Path); p.add_argument('emil',type=Path); p.add_argument('nikmah',type=Path); p.add_argument('output',type=Path)
    a=p.parse_args(); merge({'Selvi':a.selvi,'Emil':a.emil,'Nikmah':a.nikmah},a.output)
