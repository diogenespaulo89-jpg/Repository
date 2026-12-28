import sys,glob; from PIL import Image
fs=sorted(glob.glob(sys.argv[1])); n=int(sys.argv[3]); w=int(sys.argv[4]); a,b=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>5 else (0,len(fs)); fs=fs[a:b]
im=[Image.open(f).convert('RGB') for f in fs]; im=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in im]; h=im[0].height
S=Image.new('RGB',(n*(w+8),-(-len(im)//n)*(h+8)),'#888')
for k,i in enumerate(im): S.paste(i,((k%n)*(w+8),(k//n)*(h+8)))
S.save(sys.argv[2])
