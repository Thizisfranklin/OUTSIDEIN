import zipfile,io,openpyxl,re
from decimal import Decimal
from openpyxl.styles import Font
with zipfile.ZipFile('candidate.pptx') as src,zipfile.ZipFile('candidate_noted.pptx','w',zipfile.ZIP_DEFLATED) as dst:
 for f in src.infolist():
  b=src.read(f.filename)
  if '/embeddings/' in f.filename and f.filename.endswith('.xlsx'):
   w=openpyxl.load_workbook(io.BytesIO(b));s=w.active;last=s.max_row
   for col in range(1,s.max_column+1):
    if s.cell(1,col).value is None:s.cell(1,col,'Category')
    s.column_dimensions[openpyxl.utils.get_column_letter(col)].width=26
   s.cell(last+2,1,'Source: OutsideIn SEC EDGAR corporate data and experiment result CSVs; Wikimedia Analytics API.')
   for row in s.iter_rows():
    for c in row:c.font=Font(name='Arial',size=11,bold=c.row==1)
   out=io.BytesIO();w.save(out)
   # Preserve the exact decimal values from the chart numeric caches after openpyxl float serialization.
   rebuilt=io.BytesIO()
   with zipfile.ZipFile(out) as wsrc,zipfile.ZipFile(rebuilt,'w',zipfile.ZIP_DEFLATED) as wdst:
    for item in wsrc.infolist():
     payload=wsrc.read(item.filename)
     if item.filename.startswith('xl/worksheets/sheet') and item.filename.endswith('.xml'):
      payload=re.sub(rb'<v>(-?[0-9]+\.[0-9]+)</v>',lambda m: b'<v>'+format(Decimal(m.group(1).decode()).quantize(Decimal('0.01')),'f').encode()+b'</v>',payload)
     wdst.writestr(item,payload)
   b=rebuilt.getvalue()
  dst.writestr(f,b)
