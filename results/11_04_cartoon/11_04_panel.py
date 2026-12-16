"""Label the 12 degree orthographic rendering without moving any chains."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
out=Path(__file__).parent
im=Image.open('work/11_04_cartoon/11_04_ribbon.png').convert('RGBA')
assert im.height==4800
im.save(out/'11_04_transparent.png',dpi=(600,600))
canvas=Image.new('RGB',(3840,4800),'white')
d=ImageDraw.Draw(canvas)
def pt(x,y):return (round(4*(x+172)),round(y*4))
for a,b in [((203,682),(241,678)),((299,665),(262,667)),((195,942),(202,999))]:
 def part(t):return pt(*(x+t*(y-x) for x,y in zip(a,b)))
 for k in range(5):d.line([part(k/5),part((k+.55)/5)],'#596d80',7)
canvas.paste(im,pt(0,0),im)
def font(size,bold=False):
 face='Liberation Sans'+(':bold' if bold else '')
 return ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',face],text=True),size*4)
def tag(x,y,anchor,name,detail,color,edge):
 d.text(pt(x,y-11),name,font=font(26,True),fill=color,anchor=anchor+'s')
 d.text(pt(x,y+17),detail,font=font(19),fill='#36495C',anchor=anchor+'s')
 d.line([pt(x,y+31),pt(edge,y+31)],color,5)
 p,q=pt(edge,y+31)
 d.ellipse((p-10,q-10,p+10,q+10),fill=color)
tag(250,127,'r','B7-H3','Human 4Ig ectodomain','#A75808',393)
tag(46,449,'r','Fab A','412-MPNN025','#155DA6',84)
tag(506,430,'l','Fab B','B152','#007764',471)
tag(424,752,'l','IgG1 Fc','Reference structure','#566683',380)
tag(401,1022,'l','TfR1 scFv','ab_242_dldesign_3_HL','#7C3C99',349)
canvas.save(out/'11_04_labeled.png',dpi=(600,600))
canvas.resize((768,960),Image.Resampling.LANCZOS).save(out/'11_04_preview.png')
