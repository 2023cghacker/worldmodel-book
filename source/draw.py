import xml.etree.ElementTree as E
def plate(D,x0,y0,xml):
 scale=A/660
 def X(x):return x0+float(x)*scale
 def Y(y):return H-y0-float(y)*scale
 rect(x0,y0,A,320*scale,'#F3F7F4')
 D.saveState()
 for e in E.fromstring('<svg>'+xml+'</svg>'):
  a=e.attrib;t=e.tag;fill=a.get('fill')
  D.setDash([])
  if fill and fill!='none':D.setFillColor(HexColor(fill))
  if 'stroke' in a:
   D.setStrokeColor(HexColor(a['stroke']));D.setLineWidth(float(a['stroke-width'])*scale)
  if a.get('stroke-dasharray'):D.setDash([float(z)*scale for z in a['stroke-dasharray'].split()])
  if t=='line':D.line(X(a['x1']),Y(a['y1']),X(a['x2']),Y(a['y2']))
  if t=='circle':D.circle(X(a['cx']),Y(a['cy']),float(a['r'])*scale,fill=1,stroke=0)
  if t=='rect':
   wid,hei=float(a['width'])*scale,float(a['height'])*scale
   D.rect(X(a['x']),Y(a['y'])-hei,wid,hei,fill=1,stroke=0)
  if t=='text':tx(X(a['x']),H-Y(a['y']),e.text,float(a['font-size'])*scale,fill,'U',{'end':'r','start':'l','middle':'c'}[a['text-anchor']])
  if t=='polyline':
   coords=[(X(i),Y(j)) for i,j in (pair.split(',') for pair in a['points'].split())]
   path=D.beginPath();path.moveTo(*coords[0])
   for pair in coords[1:]:path.lineTo(*pair)
   D.drawPath(path)
 D.restoreState()

