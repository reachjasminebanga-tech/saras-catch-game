import base64,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
f=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b(p)}) format('woff2')}}\n" for n,w,p in [('Londrina Solid',900,'Londrina900.woff2'),('Barlow Semi Condensed',500,'Barlow500.woff2'),('Barlow Semi Condensed',700,'Barlow700.woff2')])
h=open('game.html').read().replace('/*FONTS*/',f).replace('<!--SPRITES-->',open('sprites.svg').read()).replace('/*PACK*/','data:image/webp;base64,'+b('pack.webp'))
open('../index.html','w').write(h);print(len(h)//1024,'KB')
