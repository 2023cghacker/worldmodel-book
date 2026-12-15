from pathlib import Path
import base64,sys
p=Path(__file__).resolve().parent
target=Path(sys.argv[1]) if len(sys.argv)>1 else p.parent/'index.html'
s=target.read_text('utf-8-sig')
if '.studio .sliders' in s:
 raise SystemExit('Already installed')
for i in ['7_2','8_5','9_2','11_3','12_2','14_1','15_4','17_1','18_4','19_2']:
 assert 'id="embed'+i+'"' in s,i
js=(p/'labs.js').read_text('utf-8-sig').replace('__FILM__',base64.b64encode((p/'sync.mp4').read_bytes()).decode())
s=s.replace('</style>',(p/'labs.css').read_text('utf-8-sig')+'</style>',1)
key="all('[data-lab]').forEach(connectLab);"
assert key in s
s=s.replace(key,';'+js+';\n'+key)
target.write_text(s,'utf8')
