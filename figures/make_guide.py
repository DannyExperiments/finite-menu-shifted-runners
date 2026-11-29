"""Render the two clock-face views of the proof with Pillow and a local font."""
import argparse
import json
from fractions import Fraction
from math import cos, pi, sin
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
def smooth(v):
    for p in [2, 3, 5]:
        while v % p == 0:
            v //= p
    return v == 1

def make_frame(index, time, fixed, font_path):
    radius = Fraction(1, 72)
    ink, jade, coral = '#213a43', '#15766d', '#ce633e'
    im = Image.new('RGB', (860, 440), '#fbf8ee')
    d = ImageDraw.Draw(im)
    def label(x,y,text,size,color=ink):
        d.text((x,y),text,fill=color,font=ImageFont.truetype(font_path,size))
    rotation = 0.32 + 0.23*sin(index*2*pi/80)
    def point(x,rho=1,height=0):
        a=2*pi*float(x)+rotation
        return (224+175*rho*cos(a),214+93*rho*sin(a)-height)
    def curve(start,end,rho=1,height=0):
        return [point(start+(end-start)*i/120,rho,height) for i in range(121)]
    label(34,17,'Two circle views of the 72-runner certificate',31)
    label(35,61,'All even speeds' if not fixed else 'A rational witness for the fixed runners',22,jade)
    for height in [0,12,24]:
        d.line(curve(0,1,height=height),fill='#a5c6bb',width=2)
    for a in range(24):
        d.line([point(a/24),point(a/24,height=24)],fill='#c6d7cb',width=1)
    d.line(curve(-float(radius),float(radius),height=24),fill=coral,width=9)
    speed_list=[v for v in range(2,145,2) if not fixed or not(v%4==0 and smooth(v))]
    def distance(v):
        x=(v*time)%1
        return min(x,1-x)
    for v in sorted(speed_list,key=distance,reverse=True):
        u=(v*time)%1
        x,y=point(u,height=24)
        is_hit=distance(v)<radius
        r=5 if is_hit else 3
        d.ellipse([x-r,y-r,x+r,y+r],fill=coral if is_hit else jade)
    d.line([(424,106),(424,339)],fill='#d7d6c5',width=2)
    label(451,105,'Time  '+str(time),22)
    label(451,149,str(len(speed_list))+' marked positions',21)
    label(451,187,str(sum(distance(v)<radius for v in speed_list))+' inside the open arc',21,coral)
    label(451,239,'Least distance',18)
    label(451,271,str(min(map(distance,speed_list))),29,jade)
    label(34,351,'The orange arc consists of distances strictly below 1/72.',20)
    label(34,389,'A missing hit at a witness must be paid for by an optional runner.' if fixed else 'Two of 73 multiples of 2t have circular distance at most 1/73.',19)
    return im

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('font')
    args=p.parse_args()
    data=json.loads((HERE.parent/'certificates/certificate.json').read_text())
    witnesses=[Fraction(a,b) for a,b in data['points']]
    frames=[]
    for i in range(80):
        fixed=i>=40
        t=(witnesses[((i-40)//8)%5] if fixed else Fraction(100+i,14600))
        frames.append(make_frame(i,t,fixed,args.font))
    frames[0].save(HERE/'guide.gif',save_all=True,append_images=frames[1:],duration=170,loop=0,optimize=True)
if __name__=='__main__':
    main()
