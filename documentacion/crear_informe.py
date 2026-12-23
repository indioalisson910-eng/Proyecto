from pathlib import Path
import json
from PIL import Image
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
ROOT=Path(__file__).resolve().parent
DATA=json.loads((ROOT/'pruebas-completas.json').read_text(encoding='utf-8'))
doc=Document();sec=doc.sections[0]
sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.top_margin=Inches(.7);sec.bottom_margin=Inches(.65);sec.left_margin=sec.right_margin=Inches(.8)
sec.footer_distance=Inches(.3)
for name in ['Normal','Title','Subtitle','Heading 1','Heading 2','Heading 3','Caption']:
 style=doc.styles[name];style.font.name='Arial';style.font.color.rgb=RGBColor(0,0,0)
normal=doc.styles['Normal'];normal.font.size=Pt(11);normal.paragraph_format.space_after=Pt(8);normal.paragraph_format.line_spacing=1.12
for name,size in [('Title',28),('Heading 1',19),('Heading 2',13),('Heading 3',11),('Subtitle',13),('Caption',10)]:
 doc.styles[name].font.size=Pt(size)
 doc.styles[name].paragraph_format.space_before=Pt(10)
 doc.styles[name].paragraph_format.space_after=Pt(10)
doc.styles['Title'].paragraph_format.space_before=Pt(0)
for border in list(doc.styles._element.iter(qn('w:pBdr'))):
 border.getparent().remove(border)
doc.styles['Caption'].font.italic=False
footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.RIGHT
footer.add_run('Página ').font.size=Pt(9)
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');footer._p.append(field)
def p(text,bold=False):
 para=doc.add_paragraph();para.add_run(text).bold=bold;return para
def h(text,level=1):return doc.add_heading(text,level)
def newpage():doc.add_page_break()
def table(headers,rows,widths):
 t=doc.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
 for c,w in zip(t.columns,widths):c.width=Inches(w)
 for i,head in enumerate(headers):t.rows[0].cells[i].text=head
 for row in rows:
  cells=t.add_row().cells
  for cell,value in zip(cells,row):cell.text=str(value)
 for ri,row in enumerate(t.rows):
  trpr=row._tr.get_or_add_trPr();cant=OxmlElement('w:cantSplit');trpr.append(cant)
  if ri==0:
   repeat=OxmlElement('w:tblHeader');trpr.append(repeat)
  for ci,cell in enumerate(row.cells):
   cell.width=Inches(widths[ci]);cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   pr=cell._tc.get_or_add_tcPr();borders=OxmlElement('w:tcBorders')
   for edge in ['top','left','bottom','right']:
    e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
   pr.append(borders)
   shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'24435A' if ri==0 else ('F1F4F6' if ri%2==0 else 'FFFFFF'));pr.append(shade)
   margins=OxmlElement('w:tcMar')
   for side in ['top','bottom','left','right']:
    m=OxmlElement('w:'+side);m.set(qn('w:w'),'100');m.set(qn('w:type'),'dxa');margins.append(m)
   pr.append(margins)
   for para in cell.paragraphs:
    para.paragraph_format.space_after=Pt(3);para.paragraph_format.space_before=Pt(3);para.paragraph_format.line_spacing=1.05
    if widths[ci]<1.6:para.alignment=WD_ALIGN_PARAGRAPH.CENTER
    for run in para.runs:
     run.font.size=Pt(10);run.font.color.rgb=RGBColor(255,255,255) if ri==0 else RGBColor(0,0,0);run.bold=ri==0
 doc.add_paragraph().paragraph_format.space_after=Pt(0)
 return t

doc.core_properties.title='Informe de pruebas y anexos de Seguridad Digital'
doc.core_properties.subject='Funcionamiento de actividades educativas y acompañamiento ante errores'
doc.core_properties.author='Proyecto Seguridad Digital Dolores Sucre'
doc.add_paragraph('Informe de pruebas y anexos de Seguridad Digital','Title')
doc.add_paragraph('Unidad Educativa Fiscal Dolores Sucre','Subtitle')
p('Fecha de revisión: 30 de septiembre de 2026')
p('El sitio educativo funciona localmente y sus actividades respondieron correctamente en las 191 comprobaciones ejecutadas. Se verificaron todas las opciones de las 20 preguntas, los resultados finales y los reinicios. Las respuestas incorrectas ahora incorporan un panel con una pista específica, una explicación y un enlace para repasar el tema.')
h('Datos del proyecto',2)
p('Proyecto de Grado de Bachillerato Técnico en Informática. Dirigido a estudiantes de 8.º año de Educación Básica Superior, de aproximadamente 12 a 14 años.')
p('Tema: Diseño y publicación de un sitio web informativo acerca del Ciberacoso y Delitos Informáticos para los estudiantes de 8vo año de Educación Básica Superior de la Unidad Educativa Fiscal Dolores Sucre.')
p('Estudiantes autoras: Rodríguez Silva Ivette, Franco Santos Fiorella y Suarez Merchan Brithany.')
p('Curso: 3ro Bachillerato Técnico Informática B. Año lectivo: 2026 - 2027. Guayaquil - Ecuador.')
h('Contenido del informe',2)
p('El documento registra el método de prueba, los resultados funcionales, el tratamiento de errores y la clave de respuestas de las tres actividades. Los diez anexos presentan capturas reales de la aplicación con una nota que explica qué demuestra cada imagen.')
p('Para iniciar la aplicación se abre index.html directamente en un navegador moderno. Sus recursos son locales y las funciones principales no necesitan conexión a Internet.')

newpage();h('Método y resultados de la verificación')
p(f"Las pruebas se ejecutaron en {DATA['navegador']} mediante file://, con la red desactivada. Se combinó automatización de interacciones en la página con clics de ratón y navegación por teclado. Las capturas corresponden al estado observado del navegador durante esta revisión.")
table(['Grupo de comprobaciones','Cantidad','Resultado'],[
 ['Funcionamiento general y adaptación de pantalla',23,'Aprobadas'],['Todas las opciones de las actividades',65,'Aprobadas'],['Reinicio tras cada combinación de respuesta',65,'Aprobadas'],['Todas las puntuaciones finales posibles',23,'Aprobadas'],['Intentos de avanzar sin responder',3,'Aprobadas'],['Interacción adicional y comprobaciones finales',12,'Aprobadas'],['Total',191,'191 aprobadas']], [4.6,.8,1.5])
p('Las 65 combinaciones se distribuyen en 30 opciones del quiz, 10 opciones de verdadero o falso y 25 opciones de identificación de riesgos. En cada caso se comprobó la clasificación de la respuesta, el bloqueo de opciones, la explicación, la pista ante un error y el resultado de la ronda.')
h('Funciones generales comprobadas',2)
p('Carga de HTML, CSS, JavaScript e imagen local; destinos de los enlaces; identificadores sin duplicados; desplegables; contadores y reinicio de las dos checklists; menú móvil y cierre con Escape; salto al contenido con teclado; botón de volver arriba; movimiento reducido y estilos de impresión.')
p('La adaptación de pantalla se revisó a 320, 390, 768, 1024 y 1440 píxeles. No se observó desbordamiento horizontal. Durante las pruebas ampliadas no se registraron errores de consola ni solicitudes HTTP o HTTPS del sitio.')
p('Los registros detallados se conservan en documentacion/pruebas-completas.json. Las pruebas se pueden repetir con verificacion/verificar.py y verificacion/pruebas_completas.py; estas herramientas de desarrollo no son necesarias para utilizar la aplicación.')

newpage();h('Acompañamiento cuando el estudiante se equivoca')
p('Antes de esta revisión, el sitio mostraba una explicación de la respuesta. Se amplió ese acompañamiento con un panel contextual que aparece automáticamente después de una respuesta incorrecta en cualquiera de las tres actividades.')
h('Respuesta observable ante un error',2)
for text in [
 'Se muestra el mensaje “Esta vez no fue la respuesta correcta. Vamos paso a paso.”',
 'La opción correcta se identifica visualmente y también se escribe en la explicación, para que la información no dependa solo del color.',
 'El panel “Una pista para la próxima vez” ofrece una recomendación relacionada con la pregunta: contraseñas, privacidad, phishing, evidencias, apoyo o reconocimiento de amenazas.',
 'Se recuerda que equivocarse forma parte de aprender y que se puede continuar a su ritmo.',
 'Un enlace conduce a la sección de repaso. La actividad conserva su progreso al navegar a ese contenido.',
 'El estudiante puede avanzar después de leer la ayuda. La pista anterior se retira al mostrar una nueva pregunta.'
]:p(text)
h('Control de puntuación y repetición',2)
p('Cada pregunta permite una selección por ronda. Una respuesta incorrecta no suma puntos y una correcta suma uno. Las opciones se bloquean para evitar duplicar la puntuación. Al finalizar se puede reiniciar; se borran los mensajes, las pistas y la puntuación de esa actividad.')
p('Se comprobaron todos los resultados del quiz, desde 0 hasta 10, y de las actividades breves, desde 0 hasta 5. Los tres rangos del quiz conservan sus mensajes de resultado y añaden estímulo para repasar cuando es necesario.')
h('Alcance de los resultados',2)
p('Las comprobaciones validan el comportamiento de la aplicación en el navegador utilizado. Las pantallas móviles se emularon; no se probó con dispositivos físicos, todos los navegadores ni lectores de pantalla. La impresión se revisó mediante los estilos y eventos de la página, sin una impresora física. La mejora busca acompañar al estudiante; su efecto sobre la frustración requiere observar su uso con estudiantes reales.')

for start,end in [(0,5),(5,10)]:
 newpage();h(f'Respuestas del quiz de la pregunta {start+1} a la {end}')
 p('Se probaron A, B y C en cada pregunta. La respuesta indicada sumó un punto; las otras dos mostraron explicación y pista sin sumar. Todas las combinaciones y sus reinicios fueron aprobadas.')
 for item in DATA['banco']['quiz'][start:end]:
  h(f"Pregunta {item['numero']}",2)
  p(item['pregunta'])
  idx=item['indice_correcto'];letter=chr(65+idx);answer=item['opciones'][idx][1:]
  p(f'Respuesta correcta {letter}: {answer}',True)
  states=' · '.join(f'{chr(65+i)} {"correcta" if i==idx else "con ayuda"}' for i in range(3))
  para=p('Resultado de las opciones: '+states+'.');para.paragraph_format.space_after=Pt(4)
  explanation=item['explicacion'].split(' ',1)[0] # La explicación se desarrolla en los paneles capturados.

newpage();h('Respuestas de verdadero o falso')
p('Las dos opciones se probaron en cada afirmación. La respuesta incorrecta mostró una pista y la correcta sumó un punto. Se comprobaron los seis resultados posibles y el reinicio de la actividad.')
rows=[]
for item in DATA['banco']['tf']:
 rows.append([item['numero'],item['pregunta'],item['opciones'][item['indice_correcto']]])
table(['N.º','Afirmación','Respuesta'],rows,[.6,5.15,1.15])
h('Respuestas de identificación de riesgos')
p('Se probaron las cinco categorías en cada situación. Solo la categoría esperada sumó un punto; las otras cuatro mostraron ayuda. Las cinco situaciones y sus reinicios fueron aprobados.')
rows=[]
for item in DATA['banco']['risk']:
 rows.append([item['numero'],item['pregunta'],item['opciones'][item['indice_correcto']]])
table(['N.º','Situación ficticia','Riesgo'],rows,[.6,4.8,1.5])

ANNEXES=[
 ('Inicio del sitio','anexo-01-inicio.png','La portada utiliza la brújula digital, los accesos de aprendizaje y los recordatorios de seguridad. La captura corresponde a la aplicación abierta localmente.'),
 ('Ruta de ayuda ante el ciberacoso','anexo-02-ayuda.png','La sección presenta seis pasos para actuar, conservar evidencias, bloquear, reportar y pedir apoyo a un adulto responsable.'),
 ('Respuesta correcta en el quiz','anexo-03-quiz-acierto.png','La selección de la opción B en la primera pregunta suma un acierto, bloquea las opciones y explica por qué no se deben entregar datos para reclamar un premio.'),
 ('Respuesta incorrecta con pista en el quiz','anexo-04-quiz-error.png','La opción A no suma puntos. El panel explica la respuesta correcta, ofrece una pista sobre mensajes engañosos y permite repasar el tema antes de continuar.'),
 ('Resultado del quiz con cero aciertos','anexo-05-quiz-resultado.png','La ronda de diez respuestas incorrectas termina en 0 de 10. Se invita a repasar y volver a intentarlo; el botón permite iniciar una nueva ronda.'),
 ('Ayuda en verdadero o falso','anexo-06-verdadero-falso-error.png','Se respondió Verdadero a la afirmación de compartir una contraseña. La aplicación identifica Falso como respuesta correcta y muestra una pista sobre privacidad de claves y códigos.'),
 ('Ayuda para identificar un riesgo','anexo-07-riesgo-error.png','Se eligió Ciberacoso ante un correo que solicita una contraseña. La respuesta correcta es Phishing y la pista enseña a reconocer la presión y verificar por un canal oficial.'),
 ('Listas interactivas de revisión','anexo-08-recursos.png','Las casillas permiten revisar decisiones antes de publicar y hábitos de protección de cuentas. Sus contadores cambian al marcar y se pueden reiniciar.'),
 ('Panel de ayuda en pantalla móvil','anexo-09-movil-error.png','La captura utiliza un ancho emulado de 390 píxeles. Pregunta, explicación, pista y enlace se ajustan al panel sin desbordamiento horizontal.'),
 ('Tarjeta educativa sobre phishing','anexo-10-amenazas.png','La primera tarjeta está desplegada y permite consultar señales de alerta, prevención y acciones de respuesta. La captura muestra completa la tarjeta sobre phishing.')
]
newpage();h('Índice de anexos')
p('Las imágenes se capturaron después de las mejoras y muestran estados reales de la aplicación. Cada anexo incluye una nota breve para relacionar la evidencia con la función comprobada.')
table(['Anexo','Captura'],[(i,title) for i,(title,_,_) in enumerate(ANNEXES,1)],[.8,6.1])
p('Las capturas se conservan también como archivos PNG en documentacion/capturas. La numeración de sus nombres corresponde con la de este informe.')
for i,(title,file,note) in enumerate(ANNEXES,1):
 newpage();h(f'Anexo {i} {title}')
 p('Nota: '+note)
 path=ROOT/'capturas'/file
 with Image.open(path) as image:w,hpx=image.size
 width=min(6.9,6.6*w/hpx)
 if i==9:width=min(width,2.65)
 para=doc.add_paragraph();para.alignment=WD_ALIGN_PARAGRAPH.CENTER
 para.paragraph_format.space_before=Pt(10);para.paragraph_format.space_after=Pt(8)
 run=para.add_run();run.add_picture(str(path),width=Inches(width))
 pic=run._r.xpath('.//wp:docPr')[0];pic.set('descr',title+'. '+note)
 para=doc.add_paragraph(f'Captura {i} de la aplicación local',style='Caption');para.alignment=WD_ALIGN_PARAGRAPH.CENTER
DOC=ROOT/'Informe_pruebas_y_anexos_Seguridad_Digital.docx'
doc.save(DOC);print(DOC)
