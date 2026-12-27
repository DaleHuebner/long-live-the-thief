"""graph.py: puts the ways out and the doors of every place into data/graph.json, the way the markers follow them. Run it after maps.py"""
import json
D='/home/user/game/data/';g=json.load(open(D+'graph.json'))
J=lambda m:json.load(open(D+'maps/%s.json'%m))
for k,to in (('in_keep','keep'),('in_library','library'),('in_tower','towers')):
    if k not in g:j=J(k);g[k]={'name':j['name'],'area':j['area'],'kind':'inside','ex':[[to,0,0]],'foes':[]};g[to]['ex'].append([k,0,0])
if not any(e[0]=='longshot' for e in g['d5']['ex']):g['d5']['ex'].append(['longshot',0,0])
for m,v in g.items():
    v['foes']=sorted({s for q in J(m)['groups'] for s in q[2]}) if v['kind'] in('wild','dungeon') else []
    j=json.load(open(D+'maps/%s.json'%m));E={e['to']:(e['x']-.5*e['dx'],e['z']-.5*e['dz']) for e in j['exits']};S=j['spots']
    for d in ('heal','home','shop','a','b','c'):
        if 'door_'+d in S:E[{'heal':'in_heal','home':'in_home','shop':'in_shop1'}.get(d,'in%d_%s'%(v['area'],d))]=S['door_'+d]
    for d,t in (('keep','in_keep'),('lib','in_library'),('tower','in_tower')):
        if 'door_'+d in S:E[t]=S['door_'+d]
    for e in v['ex']:
        n=E.get(e[0]) or (S.get('door') if e[0]=='d%d'%v['area'] else None)
        if n is None:print('  not found',m,e);continue
        n=[round(float(x),2) for x in n]
        if abs(n[0]-e[1])+abs(n[1]-e[2])>.6:print(m,e[0],e[1:],'->',n)
        e[1:]=n
    for t in E:
        if t not in [e[0] for e in v['ex']]:print('  not in graph',m,t,E[t])
json.dump(g,open(D+'graph.json','w'),separators=(',',':'))
