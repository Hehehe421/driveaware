"""Create a silent 30-second concept animation from original drawn UI frames.
Requires Pillow and FFmpeg. Run from any directory; output next to this script.
This is an illustration, not a screen recording or recorded weather data."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import subprocess, tempfile, math
OUT=Path(__file__).resolve().parent/'DriveAware_Demo.mp4'
W,H=1280,720
INK='#18323b'; DARK='#103e42'; MID='#487075'; TEAL='#087a75'; PAPER='#eff5f1'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(sz,b=False): return ImageFont.truetype(BOLD if b else FONT,sz)
def txt(d,p,s,sz=24,col=INK,b=False,anchor=None):d.text(p,s,font=f(sz,b),fill=col,anchor=anchor)
def roundbox(d,r,fill,outline=None,width=1,radius=18):d.rounded_rectangle(r,radius=radius,fill=fill,outline=outline,width=width)
def wrap(d,words,width,sz=28,b=False):
 lines=[];line=''
 for word in words.split():
  test=(line+' '+word).strip()
  if d.textlength(test,font=f(sz,b))>width and line:lines.append(line);line=word
  else:line=test
 return lines+[line]
def paragraph(d,x,y,content,width,sz=26,col=MID,b=False,leading=9):
 for line in wrap(d,content,width,sz,b):txt(d,(x,y),line,sz,col,b);y+=sz+leading
 return y
SCENES=[
 (4,'The problem','Conditions can change on the way.','A driver may leave with clear roads and encounter cooler conditions later. Keep the weather context glanceable.',None,'SIMULATED ROUTE',.06),
 (4,'Fresh data','One small, useful signal.','Show the current local outside-air temperature below the speed limit, without extra taps.',8,'Valid local reading',.12),
 (4,'Near freezing','Make the change noticeable.','A subtle cold cue helps communicate the temperature change. It does not detect ice.',0,'Fresh reading · near freezing',.44),
 (4,'Stale sample','Hide the temperature.','A cached reading is not a reliable substitute for current, local data.',None,'Weather sample too old',.57),
 (4,'Offline','No connection. No reading.','The indicator disappears when connectivity is lost, even if a cached value exists.',None,'Network unavailable',.72),
 (4,'Reconnecting','Wait for fresh data.','Network recovery alone is not enough. Keep the reading hidden until validation succeeds.',None,'Awaiting validated sample',.89),
 (6,'Recovered','Restore only when valid.','A new, local weather sample arrives. The temperature indicator returns.',2,'New valid local reading',.98)]
def frame(scene,t):
 dur,kicker,head,desc,temp,status,progress=scene
 im=Image.new('RGB',(W,H),PAPER);d=ImageDraw.Draw(im)
 txt(d,(52,38),'DriveAware',27,DARK,True);txt(d,(W-52,48),'INDEPENDENT CONCEPT  /  SIMULATED DATA',13,MID,True,'ra')
 d.line((52,86,W-52,86),fill='#c7d8d1',width=1)
 txt(d,(52,131),kicker.upper(),17,TEAL,True)
 y=paragraph(d,52,171,head,500,48,INK,True,7)
 paragraph(d,52,y+24,desc,490,25,MID,False,10)
 roundbox(d,(52,540,530,613),'#dcece4',radius=12)
 txt(d,(69,553),'DESIGN INTENT',12,TEAL,True)
 txt(d,(69,574),'Show only when data is trustworthy.',18,DARK,True)
 # Original, generic navigation concept
 x0,y0,x1,y1=570,117,1228,615
 roundbox(d,(x0,y0,x1,y1),'#ffffff','#c5d6d0',2,22)
 roundbox(d,(x0+2,y0+2,x1-2,y0+80),DARK,radius=19)
 d.rectangle((x0+2,y0+40,x1-2,y0+80),fill=DARK)
 txt(d,(x0+26,y0+17),'↑',38,'#b5e5d7',True)
 txt(d,(x0+80,y0+16),'Continue south',27,'#ffffff',True)
 txt(d,(x0+82,y0+49),'I-5 corridor  /  schematic',14,'#b6d7d0')
 # map rectangle
 a,b,c,e=x0+2,y0+80,x1-2,y1-72
 d.rectangle((a,b,c,e),fill='#e4eee6')
 d.polygon([(a,b),(a+183,b),(a+151,b+44),(a+78,b+87),(a+112,b+140),(a,b+177)],fill='#c6dde0')
 d.polygon([(a+400,b),(c,b),(c,b+175),(c-137,b+139),(a+340,b+54)],fill='#d3e6d4')
 d.polygon([(a,e-102),(a+155,e-179),(a+277,e-48),(a+148,e),(a,e)],fill='#d4e8d4')
 for i in range(1,8):
  yy=b+i*(e-b)//8;d.line([(a,yy),(a+190,yy-7),(a+400,yy+9),(c,yy-4)],fill='#f9fcf8',width=3)
 for i in range(1,8):
  xx=a+i*(c-a)//8;d.line([(xx,b),(xx+22,b+110),(xx-12,e)],fill='#f7faf5',width=2)
 pts=[(a+220,b+37),(a+228,b+70),(a+273,b+110),(a+232,b+145),(a+210,b+182),(a+258,b+221),(a+277,b+270),(a+320,e-13)]
 d.line(pts,fill='white',width=13,joint='curve');d.line(pts,fill='#7fa5a0',width=8,joint='curve')
 j=progress*(len(pts)-1);n=min(int(j),len(pts)-2);p=(pts[n][0]+(pts[n+1][0]-pts[n][0])*(j-n),pts[n][1]+(pts[n+1][1]-pts[n][1])*(j-n))
 d.line(pts[:n+1]+[p],fill=TEAL,width=8,joint='curve')
 d.ellipse((p[0]-13,p[1]-13,p[0]+13,p[1]+13),fill='white');d.ellipse((p[0]-9,p[1]-9,p[0]+9,p[1]+9),fill=TEAL)
 for name,i,side in [('Seattle',0,-1),('Tacoma',2,1),('Olympia',4,-1),('Portland',7,1)]:
  px,py=pts[i];txt(d,(px+side*12,py-3),name,13,'#46675e',True,'rm' if side<0 else 'lm')
 # HUD
 rx=c-121;ry=b+15
 roundbox(d,(rx,ry,rx+103,ry+94),'white','#21343d',2,11)
 txt(d,(rx+51,ry+10),'SPEED LIMIT',10,INK,True,'ma')
 txt(d,(rx+51,ry+27),'60',43,INK,True,'ma')
 txt(d,(rx+51,ry+78),'mph · demo',10,MID,False,'ms')
 if temp is not None:
  fill='#e9f2ff' if temp<=3 else '#ffffff';tc='#205997' if temp<=3 else DARK
  roundbox(d,(rx,ry+102,rx+103,ry+169),fill,'#8eb4d6' if temp<=3 else '#c1d6cd',2,11)
  txt(d,(rx+51,ry+109),str(temp)+'°C',29,tc,True,'ma');txt(d,(rx+51,ry+151),'Near freezing' if temp<=3 else 'Outside air',11,tc,True,'ms')
 txt(d,(x0+20,y1-55),status,17,DARK,True)
 txt(d,(x0+20,y1-28),'Illustration only · not live directions or weather',12,MID)
 # bottom message and progress
 txt(d,(52,647),'Air temperature ≠ road temperature. Ice is possible above freezing.',17,MID,True)
 d.rectangle((52,688,W-52,692),fill='#c6dad1')
 d.rectangle((52,688,52+(W-104)*t/30,692),fill=TEAL)
 return im
with tempfile.TemporaryDirectory() as td:
 folder=Path(td);lst=[];t=0
 for i,s in enumerate(SCENES):
  p=folder/f'{i}.png';frame(s,t).save(p)
  lst += [f"file '{p}'",f'duration {s[0]}'];t+=s[0]
 lst.append(f"file '{p}'")
 (folder/'concat.txt').write_text('\n'.join(lst)+'\n')
 subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(folder/'concat.txt'),'-t','30','-vf','fps=24,format=yuv420p','-c:v','libx264','-crf','22','-movflags','+faststart',str(OUT)],check=True)
print(OUT)
