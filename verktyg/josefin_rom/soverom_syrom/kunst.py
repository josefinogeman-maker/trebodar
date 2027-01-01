import numpy as np,sys
from PIL import Image,ImageOps,ImageFilter
i=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/2f4dca15-image.jpg')).convert('RGB')
q=[(353,448),(354,1172),(889,1164),(879,448)]
t=i.transform((840,1130),Image.QUAD,[c for p in q for c in p],Image.BICUBIC);t=Image.fromarray(np.clip(np.asarray(t)*np.array([1.235,1.235,1.25]),0,255).astype('uint8'));
from PIL import ImageEnhance
z=np.asarray(t).astype(float);z=235*(z/235)**1.75;t=ImageEnhance.Color(Image.fromarray(np.clip(z,0,255).astype('uint8'))).enhance(.95);t.save('k_hennes.png')
a=np.asarray(t).astype(float);print(a[10:40,100:700].mean((0,1)),a[:, :].mean((0,1)))
rs=np.random.default_rng(5);W,H=840,1130
def st(s,f=1):
    o=np.zeros((H,W))
    for k,w in((4,.5),(12,.3),(50,.25),(200,.15)):
        n=Image.fromarray((rs.random((int(k*H/W)+2,k+2))*255).astype('uint8')).resize((W,H),Image.BICUBIC);o+=(np.asarray(n)/255-.5)*w
    return o[...,None]*s*f
Y,X=np.mgrid[0:H,0:W];hx=lambda c:np.array([int(c[j:j+2],16) for j in(1,3,5)],float)
def motiv(navn,topp,mid,bunn,former):
    u=np.clip((Y-60)/(H-150),0,1)[...,None];c=np.where(u<.5,hx(topp)*(1-u*2)+hx(mid)*u*2,hx(mid)*(2-u*2)+hx(bunn)*(u*2-1))+st(44)
    for f,col in former: m=np.asarray(Image.fromarray((f*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)))[...,None]/255;c=c*(1-m)+(hx(col)+st(60))*m
    pl=(X>66)&(X<774)&(Y>62)&(Y<1040);p=np.full((H,W,3),hx('#e9e5da'))+st(5);c=np.where(pl[...,None],c,p);Image.fromarray(np.clip(c,0,255).astype('uint8')).save(navn)
# to egne motiver i samme toner: bue over horisont i salviegroent, og stein med skygge i sand og graatt
r1=np.hypot(X-300,Y-1040);motiv('k_gronn.png','#d9d6c6','#c3c6b0','#9aa184',[(((r1<470)&(r1>400)&(X>300)).astype(float),'#77806a'),(((X>232)&(X<300)&(Y>420)).astype(float),'#8f9690')])
r2=np.hypot(X-500,Y-520);motiv('k_sand.png','#d8d1c6','#dccab6','#c6a78f',[((Y>760).astype(float)*.55,'#b99c88'),((r2<120).astype(float),'#8d9193'),((((X-430)/250)**2+((Y-790)/26)**2<1).astype(float)*.8,'#9a8d88')])

W,H=1400,900;Y,X=np.mgrid[0:H,0:W]
def bred():
    u=(Y/H)[...,None];c=hx('#e3dccf')*(1-u)+hx('#d9c8b6')*u+st(36)
    for k,(z,a,col) in enumerate(((430,26,'#a9b0a4'),(560,40,'#9aa184'),(700,30,'#c2a48d'))):
        kant=z+a*np.sin(X/W*(4+k*1.7)+k*2)+14*np.sin(X/W*13+k);m=np.clip((Y-kant)/3,0,1)[...,None]*(.75 if k==0 else .9);c=c*(1-m)+(hx(col)+st(46))*m
    Image.fromarray(np.clip(c,0,255).astype('uint8')).save('k_bred.png')
bred()
