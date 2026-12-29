import sys; from PIL import Image,ImageDraw
D,o,c,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); fs=sys.argv[6:]
O=Image.new('RGB',(c*w,-(-len(fs)//c)*h),'#888')
for i,n in enumerate(fs):
    a=Image.open(f'{D}/{n}.png').convert('RGBA'); b=Image.new('RGBA',a.size,'#eef0f2'); b.alpha_composite(a); b.thumbnail((w-6,h-6)); O.paste(b.convert('RGB'),((i%c)*w+3,(i//c)*h+3)); ImageDraw.Draw(O).text(((i%c)*w+8,(i//c)*h+6),n,fill='red')
O.save(o,quality=90)
