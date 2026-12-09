from PIL import Image, ImageDraw, ImageFont, ImageFilter
import segno, io, os

SP   = "/tmp/claude-0/-home-user-Ary-reyes/b2100343-fc43-556e-a1aa-6abdb3c79990/scratchpad"
F    = SP + "/fonts"
REPO = "/home/user/Ary_reyes"
URL  = "https://robersus.github.io/Ary_reyes/"

LIENZO=(251,245,245); TINTA=(44,26,37); TINTA_SUAVE=(107,80,88)
CIRUELA=(92,42,79); LILA=(156,107,170); ROSA=(231,162,182); ROSA_HUMO=(217,191,198)

W,H = 1748,2480                       # A5 a 300 dpi
def fnt(n,s): return ImageFont.truetype(f"{F}/{n}.ttf", s)

F_EYE  = fnt("Jost-500",26)
F_NAME = fnt("CormorantGaramond-500i",190)
F_TAG  = fnt("Jost-300",27)
F_SRV  = fnt("Jost-400",31)
F_CTA  = fnt("CormorantGaramond-500i",76)
F_SUB  = fnt("Jost-300",25)
F_IG   = fnt("Jost-400",32)
F_TEL  = fnt("Jost-500",35)

card = Image.new("RGB",(W,H),LIENZO)
glow = Image.new("RGB",(W,H),LIENZO); gd=ImageDraw.Draw(glow)
gd.ellipse([int(W*.40),int(-H*.12),int(W*1.55),int(H*.40)], fill=(246,222,231))
gd.ellipse([int(-W*.50),int(H*.58),int(W*.55),int(H*1.15)], fill=(238,227,243))
card = Image.blend(card, glow.filter(ImageFilter.GaussianBlur(200)), .85)

# ---- foto, encuadrada en la mirada y disuelta hacia abajo -------------
PH = 570
photo = Image.open(f"{REPO}/img/hero.jpg").convert("RGB")
ph = photo.resize((W,int(photo.height*W/photo.width)), Image.LANCZOS)
ph = ph.crop((0, int(ph.height*.245), W, int(ph.height*.245)+PH))
m = Image.new("L",(W,PH),255); md=ImageDraw.Draw(m)
for yy in range(PH):
    t=yy/(PH-1)
    md.line([(0,yy),(W,yy)], fill=255 if t<.48 else int(255*(1-((t-.48)/.52))**1.3))
card.paste(ph,(0,0),m)
d = ImageDraw.Draw(card)

def h_de(t,f):  b=d.textbbox((0,0),t,font=f); return b[3]-b[1]
def centrado(y,t,f,col):
    d.text((W/2 - d.textlength(t,font=f)/2, y), t, font=f, fill=col)
def track(y,t,f,col,tr):
    w=sum(d.textlength(c,font=f)+tr for c in t)-tr
    x=W/2-w/2
    for c in t: d.text((x,y),c,font=f,fill=col); x+=d.textlength(c,font=f)+tr
    return w
def punto(x,y,r,col): d.ellipse([x-r,y-r,x+r,y+r],fill=col)

H_NAME = h_de("Ary Reyes",F_NAME)
H_CTA  = h_de("Escanea y agenda tu cita",F_CTA)

# ---- se calcula el alto total antes de dibujar y se ajusta el QR ------
def stack(QS, pad=46):
    g = []                                  # (etiqueta, alto)
    g += [("hueco", 52), ("eyebrow", F_EYE.size), ("hueco", 62)]
    g += [("nombre", H_NAME), ("hueco", 54)]
    g += [("lema", F_TAG.size), ("hueco", 76)]
    g += [("srv1", F_SRV.size), ("hueco", 24), ("srv2", F_SRV.size), ("hueco", 72)]
    g += [("qr", QS+pad*2), ("hueco", 74)]
    g += [("cta", H_CTA), ("hueco", 34), ("sub", F_SUB.size), ("hueco", 56)]
    g += [("filete", 3), ("hueco", 62)]
    g += [("ig", F_IG.size), ("hueco", 44), ("tel", F_TEL.size)]
    return g, PH + sum(a for _,a in g)

QS, pad = 620, 46
while True:
    g, total = stack(QS, pad)
    if total <= H - 150 or QS <= 460: break
    QS -= 20
print(f"QR {QS}px ({QS/300*2.54:.1f} cm impreso) | alto usado {total} de {H}")

y = PH
for etiqueta, alto in g:
    if etiqueta == "hueco":
        y += alto; continue

    if etiqueta == "eyebrow":
        ew = track(y,"BELLEZA & BIENESTAR",F_EYE,CIRUELA,11)
        for dx in (-ew/2-46, ew/2+46): punto(W/2+dx, y+F_EYE.size*.60, 7, ROSA)

    elif etiqueta == "nombre":
        b=d.textbbox((0,0),"Ary Reyes",font=F_NAME); nw=b[2]-b[0]
        lay=Image.new("L",(W,int(F_NAME.size*1.8)),0)
        ImageDraw.Draw(lay).text((W/2-nw/2-b[0], -b[1]),"Ary Reyes",font=F_NAME,fill=255)
        grad=Image.new("RGB",(W,lay.height)); gg=ImageDraw.Draw(grad)
        for x in range(W):
            t=min(1,max(0,(x-(W/2-nw/2))/max(nw,1))); k=1-abs(t-.52)/.52
            gg.line([(x,0),(x,lay.height)],
                    fill=tuple(int(CIRUELA[i]+(LILA[i]-CIRUELA[i])*k) for i in range(3)))
        card.paste(grad,(0,y),lay); d=ImageDraw.Draw(card)

    elif etiqueta == "lema":
        track(y,"BELLEZA CON CALMA, DETALLE CON PROPÓSITO",F_TAG,TINTA_SUAVE,7)

    elif etiqueta in ("srv1","srv2"):
        fila = ["Uñas","Pedicura","Masajes"] if etiqueta=="srv1" else ["Pestañas","Mascarillas","Depilación"]
        anc=[d.textlength(s,font=F_SRV) for s in fila]; sep=44
        x=W/2-(sum(anc)+sep*2*2)/2
        for i,s in enumerate(fila):
            d.text((x,y),s,font=F_SRV,fill=TINTA_SUAVE); x+=anc[i]
            if i<2: punto(x+sep, y+F_SRV.size*.52, 3, ROSA); x+=sep*2

    elif etiqueta == "qr":
        qr=segno.make(URL,error="h"); buf=io.BytesIO()
        qr.save(buf,kind="png",scale=26,border=0,dark="#2C1A25",light="#FFFFFF"); buf.seek(0)
        qim=Image.open(buf).convert("RGB").resize((QS,QS),Image.NEAREST)
        px=W//2-(QS+pad*2)//2
        sh=Image.new("RGBA",card.size,(0,0,0,0))
        ImageDraw.Draw(sh).rounded_rectangle([px,y+12,px+QS+pad*2,y+QS+pad*2+12],radius=26,fill=(92,42,79,70))
        card=Image.alpha_composite(card.convert("RGBA"),sh.filter(ImageFilter.GaussianBlur(24))).convert("RGB")
        d=ImageDraw.Draw(card)
        d.rounded_rectangle([px,y,px+QS+pad*2,y+QS+pad*2],radius=26,fill=(255,255,255))
        card.paste(qim,(px+pad,y+pad))
        cl,ct,ox=60,5,32; x2=px+QS+pad*2; y2=y+QS+pad*2
        for cx,cy,sx,sy in [(px-ox,y-ox,1,1),(x2+ox,y-ox,-1,1),(px-ox,y2+ox,1,-1),(x2+ox,y2+ox,-1,-1)]:
            d.line([cx,cy,cx+cl*sx,cy],fill=ROSA,width=ct); d.line([cx,cy,cx,cy+cl*sy],fill=ROSA,width=ct)

    elif etiqueta == "cta":  centrado(y,"Escanea y agenda tu cita",F_CTA,CIRUELA)
    elif etiqueta == "sub":  track(y,"CONOCE TODOS NUESTROS SERVICIOS",F_SUB,TINTA_SUAVE,7)
    elif etiqueta == "filete": d.line([W/2-70,y,W/2+70,y],fill=ROSA_HUMO,width=3)

    elif etiqueta == "ig":
        s=int(F_IG.size*.92); t="@bodyspa_aryreyes"; tw=d.textlength(t,font=F_IG)
        x0=W/2-(s+20+tw)/2; iy=y+int(F_IG.size*.10)
        d.rounded_rectangle([x0,iy,x0+s,iy+s],radius=int(s*.29),outline=CIRUELA,width=3)
        c=s*.5; d.ellipse([x0+c-s*.21,iy+c-s*.21,x0+c+s*.21,iy+c+s*.21],outline=CIRUELA,width=3)
        punto(x0+s*.75, iy+s*.25, s*.055, CIRUELA)
        d.text((x0+s+20,y),t,font=F_IG,fill=CIRUELA)

    elif etiqueta == "tel":
        t="+52 322 216 5029"; tw=d.textlength(t,font=F_TEL)
        x0=W/2-(14+22+tw)/2
        punto(x0+7, y+F_TEL.size*.55, 7, ROSA)      # mismo punto que usa el sitio
        d.text((x0+14+22,y),t,font=F_TEL,fill=TINTA)

    y += alto

print("termina en y =", y, "| margen inferior =", H-y)
out=SP+"/ary-qr-cartel.png"; card.save(out,"PNG")
print("guardado:", out, card.size, os.path.getsize(out)//1024,"KB")
