# txt.py FILE : numbered lines of speech; txt.py FILE < new : replaces them (N|text)
import re,sys
D='/home/user/game/scripts/';R=re.compile(r'"((?:[^"\\]|\\.)*)"')
def find(s):
    o=[]
    for ln in re.finditer(r'[^\n]*\n?',s):
        L=ln.group()
        for m in R.finditer(L):
            x=m.group(1)
            if (' ' in x and len(x)>9) or '|' in x:o.append((ln.start()+m.start(1),ln.start()+m.end(1),x))
    return o
if __name__=='__main__':
    f=sys.argv[1];s=open(D+f+'.gd').read();L=find(s)
    if len(sys.argv)>2:
        N={}
        for l in open(sys.argv[2]).read().split('\n'):
            if l.strip():k,v=l.split('~',1);N[int(k)]=v
        import collections
        bad=0
        for k,v in N.items():
            a=L[k][2]
            if sorted(re.findall(r'%[sd%]|%\.\df|\{\w+\}',a))!=sorted(re.findall(r'%[sd%]|%\.\df|\{\w+\}',v)):print('FORMAT',k,a,'=>',v);bad=1
            if re.search(r'(?<!\\)"',v):print('QUOTE',k,v);bad=1
            ma,mv=a.split('|')[0] if '|' in a else None,v.split('|')[0] if '|' in v else None
            if ma!=mv:print('WHO',k,a,'=>',v);bad=1
        if bad:sys.exit('nothing written')
        for k in sorted(N,reverse=True):a,b,_=L[k];s=s[:a]+N[k]+s[b:]
        open(D+f+'.gd','w').write(s);print('replaced',len(N),'of',len(L))
    else:
        for i,(_,_,x) in enumerate(L):print(f'{i}~{x}')
