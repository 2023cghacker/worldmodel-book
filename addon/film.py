import imageio_ffmpeg as ff, math
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=Path(__file__).with_name('sync.mp4')
w=ff.write_frames(str(out),(1080,608),fps=24,codec='libx264',quality=8,macro_block_size=1,output_params=['-movflags','faststart'])
w.send(None)
fonts={i:ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',i) for i in [23,27,39]}
ink='#163d39';g='#00796d';o='#bb572e'
for k in range(432):
 t=k/24
 im=Image.new('RGB',(1080,608),'#fcfbf7');d=ImageDraw.Draw(im)
 def label(x,y,s,n=23,c=ink):d.text((x,y),s,font=fonts[n],fill=c)
 label(66,42,'17.1    /    时间同步                                        匀速直线运动   ·   教学模拟',23,g)
 label(64,99,['两台传感器，看的是同一个位置吗？','速度翻倍，空间偏差也翻倍','按时间戳外推到当前时刻'][k//144],39)
 speed=1 if t<6 else 2
 dt=.4 if t<12 else .4*(1-min(1,(t-12)/3))
 x=218+speed*64*(t%6);a=x-dt*speed*64
 for i in range(14):
  u=154+i*64
  d.line((u,236,u,431),'#e0e7df',2)
  label(u-6,439,str(i),23,'#59756e')
 for y,z,c,s in [(278,x,g,'当前'),(390,a,o,'视觉')]:
  label(65,y-17,s,23,c);d.line((154,y,986,y),'#c6d5cf',2);d.line((154,y,z,y),c,4)
  d.ellipse((z-13,y-13,z+13,y+13),c);d.line((z,y,z,334),c,2)
 d.line((a,334,x,334),ink,4)
 label(68,517,f'速度  {speed} m/s       剩余时差  {dt:.2f} s       位置误差  {dt*speed:.2f} m',27)
 label(970,481,'米')
 w.send(im.tobytes())
w.close()
