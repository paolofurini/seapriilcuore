import sys,glob
from PIL import Image, ImageDraw, ImageFont
G='/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrepagella-'
carta=(245,240,231); blu=(30,58,95); blu2=(74,95,128); ambra=(143,82,15); filetto=(216,207,191)
W,H=1080,1920
lab=ImageFont.truetype(G+'regular.otf',34); tit=ImageFont.truetype(G+'bold.otf',62); sm=ImageFont.truetype(G+'regular.otf',40)
for k in sys.argv[1:]:
    d0=f'assets/social/{k}'
    pages=sorted(glob.glob(f'{d0}/[0-9][0-9].jpg')); n=len(pages)
    rub='D I G I T A L   F E N G   S H U I' if k.startswith('dfs') else 'D A L   M O N D O   D I   S A N T E'
    im=Image.new('RGB',(W,H),carta); d=ImageDraw.Draw(im)
    cov=Image.open(pages[0]).convert('RGB'); cw=800; ch=int(cov.height*cw/cov.width); cov=cov.resize((cw,ch),Image.LANCZOS)
    x=(W-cw)//2; y=470
    d.rectangle([x-2,y-2,x+cw+1,y+ch+1],fill=filetto); im.paste(cov,(x,y))
    def ct(t,f,yy,c):
        b=d.textbbox((0,0),t,font=f); d.text(((W-(b[2]-b[0]))//2,yy),t,font=f,fill=c)
    ct(rub,lab,290,ambra); ct('Nuovo post sul profilo',tit,345,blu)
    ct(f'Scorri il carosello: sono {n} pagine',sm,y+ch+50,blu2); ct('@seapriilcuore',sm,y+ch+115,blu)
    im.save(f'{d0}/storia.jpg',quality=90)
    ims=[Image.open(p).convert('RGB') for p in pages]
    ims[0].save(f'{d0}/{k}.pdf',save_all=True,append_images=ims[1:],resolution=144)
    print(k,n)
