import sys,re
L=[l.rstrip('\n') for l in open(sys.argv[1],errors='replace')]
seen={};i=0;out=[]
while i<len(L):
    l=L[i]
    if re.match(r'(SCRIPT )?ERROR|WARNING',l):
        blk=[l];i+=1
        while i<len(L) and re.match(r'\s+(at:|\[\d)|\s*GDScript back',L[i]):blk.append(L[i]);i+=1
        blk=[b for b in blk if 'backtrace' not in b][:6];k='\n'.join(blk)
        if k in seen:seen[k]+=1
        else:seen[k]=1;out.append(k)
        continue
    if l.strip() and not re.match(r'Godot Engine|Leaked|Orphan',l):out.append(l)
    i+=1
n=int(sys.argv[2])
for o in out[:n]:print(o[:420]+(f'   (x{seen[o]})' if o in seen and seen[o]>1 else ''))
