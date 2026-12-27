import subprocess,re,sys
GD='/home/user/godot/bin/Godot_v4.8-stable_linux.x86_64'
for it in range(14):
    t=''
    for A in (['--import'] if it==0 else []),['--','--parse']:
        if A: o=subprocess.run([GD,'--headless','--path','/home/user/game']+A,capture_output=True,text=True,errors='replace',timeout=60);t+=o.stdout+o.stderr
    L=t.split('\n');n=0;other=[]
    for i,l in enumerate(L):
        m=re.search(r'Cannot infer the type of "(\w+)" variable',l)
        a=re.search(r'res://([\w/.]+):(\d+)',L[i+1]) if i+1<len(L) else None
        if m and a:
            p='/home/user/game/'+a.group(1);s=open(p).read().split('\n');k=int(a.group(2))-1
            new=re.sub(r'\bvar %s:='%m.group(1),'var %s='%m.group(1),s[k])
            if new!=s[k]: s[k]=new;open(p,'w').write('\n'.join(s));n+=1
        elif 'Parse Error' in l or 'Compile Error' in l:
            if 'depended' not in l: other.append(l.replace('SCRIPT ERROR: ','')+'  '+(a.group(0) if a else ''))
    if n==0:break
print('fixed rounds',it);print('\n'.join(dict.fromkeys(other)) or 'no errors')
