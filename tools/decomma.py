import sys,re
p=sys.argv[1]; maxlen=int(sys.argv[2])
s=open(p,encoding='utf-8').read()
out=[];seg=0;removed=0
for i,ch in enumerate(s):
    if ch=='、':
        prev=s[i-1]; nxt=s[i+1] if i+1<len(s) else ''
        if prev in 'てでりはとがにもし' and seg<=maxlen and nxt not in '「…' and s[i-2:i] not in ('いや','ああ','うん','でも','けど','まあ'):
            removed+=1; seg+=0; continue
        seg=0
    elif ch in '。「」\n？！':
        seg=0
    else:
        seg+=1
    out.append(ch)
t=''.join(out)
open(p,'w',encoding='utf-8').write(t)
n=len(t.replace('\n',''));print(removed,n,round(t.count('、')*1000/n,1))
