import sys,glob,subprocess,os
from PIL import Image, ImageDraw, ImageFont
code=sys.argv[1]; src=f'/home/claude/seapriilcuore/assets/social/{code}'
out=sys.argv[2] if len(sys.argv)>2 else f'{src}/reel.mp4'
G='/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrepagella-'
carta=(245,240,231); blu=(30,58,95); ambra=(143,82,15); filetto=(216,207,191)
W,H=1080,1920
lab=ImageFont.truetype(G+'regular.otf',34); sm=ImageFont.truetype(G+'regular.otf',40)
rub='D I G I T A L   F E N G   S H U I' if code.startswith('dfs') else 'D A L   M O N D O   D I   S A N T E'
pages=sorted(p for p in glob.glob(f'{src}/[0-9][0-9]*.jpg') if '-v' not in os.path.basename(p) or True)
# prefer -v2 versions
base={}
for p in pages:
    k=os.path.basename(p)[:2]
    if k not in base or '-v' in p: base[k]=p
pages=[base[k] for k in sorted(base)]
os.makedirs('fr',exist_ok=True)
for f in glob.glob('fr/*'): os.remove(f)
for i,p in enumerate(pages):
    im=Image.new('RGB',(W,H),carta); d=ImageDraw.Draw(im)
    pg=Image.open(p).convert('RGB'); pw=960; ph=int(pg.height*pw/pg.width); pg=pg.resize((pw,ph),Image.LANCZOS)
    x=(W-pw)//2; y=(H-ph)//2+10
    d.rectangle([x-2,y-2,x+pw+1,y+ph+1],fill=filetto); im.paste(pg,(x,y))
    def ct(t,f,yy,c):
        b=d.textbbox((0,0),t,font=f); d.text(((W-(b[2]-b[0]))//2,yy),t,font=f,fill=c)
    ct(rub,lab,y-90,ambra); ct('@seapriilcuore',sm,y+ph+45,blu)
    im.save(f'fr/{i:02d}.png')
n=len(pages); D=4.5; X=0.6
inp=[]; 
for i in range(n): inp+=['-loop','1','-t',str(D),'-i',f'fr/{i:02d}.png']
total=n*D-(n-1)*X
inp+=['-f','lavfi','-t',str(total),'-i','sine=f=196:sample_rate=44100','-f','lavfi','-t',str(total),'-i','sine=f=246.94:sample_rate=44100','-f','lavfi','-t',str(total),'-i','sine=f=293.66:sample_rate=44100','-f','lavfi','-t',str(total),'-i','sine=f=98:sample_rate=44100']
fc=''; prev='[0:v]'
for i in range(1,n):
    off=i*(D-X); o=f'[v{i}]'
    fc+=f'{prev}[{i}:v]xfade=transition=fade:duration={X}:offset={off}{o};'; prev=o
a=n
fc+=f'[{a}:a]volume=0.05,tremolo=f=0.15:d=0.5[a1];[{a+1}:a]volume=0.035,tremolo=f=0.11:d=0.6[a2];[{a+2}:a]volume=0.03,tremolo=f=0.1:d=0.7[a3];[{a+3}:a]volume=0.05[a4];[a1][a2][a3][a4]amix=inputs=4:normalize=0,lowpass=f=900,afade=t=in:d=2,afade=t=out:st={total-2.5}:d=2.5[a]'
cmd=['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',fc,'-map',prev,'-map','[a]','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','128k','-movflags','+faststart',out]
subprocess.run(cmd,check=True); print(out,n,round(total,1))
