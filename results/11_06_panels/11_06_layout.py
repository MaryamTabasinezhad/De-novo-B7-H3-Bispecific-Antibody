"""Compose native-resolution panels from the 11_05 original and Blender passes."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import subprocess, shutil, sys
out=Path(__file__).parent
work=Path('work/11_06_panels')
height=int(sys.argv[1])
scale=height/1200
def pt(x,y):return round(x*scale),round(y*scale)
def font(size,bold=False):
    face='Liberation Sans'+(':bold' if bold else '')
    return ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',face],text=True),round(size*scale))
def label(x,y,anchor,title,detail,color,edge=None):
    d.text(pt(x,y-11),title,font=font(26,True),fill=color,anchor=anchor+'s')
    d.text(pt(x,y+17),detail,font=font(19),fill='#36495C',anchor=anchor+'s')
    if edge:
        d.line([pt(x,y+31),pt(edge,y+31)],color,round(1.25*scale))
        d.ellipse([pt(edge-2.5,y+28.5),pt(edge+2.5,y+33.5)],fill=color)
for panel,arm,name,res,color in [('B','A','412-MPNN025','127, 128, 129','#155DA6'),('C','B','B152','228, 229, 232','#007764')]:
    im=Image.open(work/f'{arm}{height}.png').convert('RGBA')
    canvas=Image.new('RGB',im.size,'white')
    canvas.paste(im,(0,0),im)
    d=ImageDraw.Draw(canvas)
    site=Image.open(work/f'{arm}site{height}.png').convert('RGBA')
    size=pt(300,300)
    site=site.resize(size,Image.Resampling.LANCZOS)
    mask=Image.new('L',size)
    ImageDraw.Draw(mask).ellipse((0,0,size[0]-1,size[1]-1),fill=255)
    patch=Image.new('RGB',size,'white')
    patch.paste(site,(0,0),site)
    canvas.paste(patch,pt(76,140),mask)
    d.ellipse([pt(76,140),pt(376,440)],outline=color,width=round(1.5*scale))
    label(226,490,'m',f'Epitope {arm}',f'CD276 {res}',color)
    label(703,603,'l','B7-H3','Human 4Ig ectodomain','#A75808',582)
    label(674,846,'l',f'Fab {arm}',name,color,368 if arm=='A' else 585)
    canvas.save((out/f'11_06_panel_{panel}.png' if height==4800 else work/f'{panel}_preview.png'),dpi=(600,600))
if height==4800:
    shutil.copyfile(out.parent/'11_05_b7h3_tfr1/11_05_b7h3_tfr1_labeled.png',out/'11_06_panel_A.png')
    sheet=Image.new('RGB',(9600,9600),'white')
    for letter,x,y in [('A',0,0),('B',5760,0),('C',5760,4800)]:
        img=Image.open(out/f'11_06_panel_{letter}.png')
        assert img.size==(3840,4800)
        if letter=='A':
            # Enlarge the left panel for the overview only.
            img=img.resize((5760,7200),Image.Resampling.LANCZOS)
            sheet.paste(img,(0,1200))
        else:
            sheet.paste(img,(x,y))
        ImageDraw.Draw(sheet).text((x+120,y+100),letter,font=font(46,True),fill='#36495C')
    sheet.save(out/'11_06_three_panels.png',dpi=(600,600))
    sheet.resize((1440,1440),Image.Resampling.LANCZOS).save(out/'11_06_preview.png')
