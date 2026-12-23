from pathlib import Path
import pypdfium2 as pdfium
from pypdf import PdfReader
from PIL import Image,ImageOps,ImageDraw
root=Path('C:/Dev/proyecto2doloressucre/documentacion/revision')
path=root/'Informe_pruebas_y_anexos_Seguridad_Digital.pdf'
pdf=pdfium.PdfDocument(path)
thumbs=[]
for i,page in enumerate(pdf):
 img=page.render(scale=1.8).to_pil();img.save(root/f'page-{i+1}.png')
 thumb=img.copy();thumb.thumbnail((306,396))
 tile=Image.new('RGB',(326,425),'#dddddd');tile.paste(thumb,((326-thumb.width)//2,12));ImageDraw.Draw(tile).text((12,407),f'Pagina {i+1}',fill='black');thumbs.append(tile)
for batch in range(0,len(thumbs),8):
 sheet=Image.new('RGB',(326*4,425*2),'#bbbbbb')
 for j,tile in enumerate(thumbs[batch:batch+8]):sheet.paste(tile,((j%4)*326,(j//4)*425))
 sheet.save(root/f'resumen-{batch//8+1}.png')
reader=PdfReader(path)
print('Paginas:',len(reader.pages))
for i,page in enumerate(reader.pages):
 txt=page.extract_text()
 print(i+1,len(txt),txt[:105].replace('\n',' '),txt[-80:].replace('\n',' '))
