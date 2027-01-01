import json,re,sys
DIR=sys.argv[3] if len(sys.argv)>3 else './'
it=json.load(open(DIR+'items.json'))
# 대표님이 지우신 물건(bo.json의 del)은 분석실처럼 지도에서도 뺀다
del_=set(json.load(open(DIR+'bo.json')).get('del') or []);it=[r for r in it if r[0][:10] not in del_]
C=json.load(open(DIR+'court7.json'));v=C['v']
def gk(k,ad,ct):
    if re.search('아파트|주상복합',k): return 'A'
    if ct and '오피스텔' in k: return 'O' if ('오피스텔' in ad or k=='오피스텔') else 'S'
    if '오피스텔' in k: return 'O'
    if re.search('다세대|연립|빌라|도시형|기타주거',k): return 'V'
    if re.search('단독|다가구|상가주택',k): return 'D'
    if re.search('근린|상가|판매|업무|상용|상업|사무실|숙박|사옥|모텔|위락',k): return 'S'
    if re.search('임야|^전|^답|대지|잡종지|도로|과수원|용지|토지|하천|목장|유지|구거|주택부지',k): return 'L'
    return 'E'
# 위험 표시: 새로 받은 법원은 risk.json(비고를 risk.py로 고른 것), 12월 26일 자료는 court7의 표시글자를 바꿔 쓴다. ''=비고 없음, '.'=비고는 있으나 걸리는 말 없음, None=모름
try: RK=json.load(open(DIR+'risk.json'))
except OSError: RK=json.load(open('/home/claude/up/raw/risk.json'))
def flag(r):
    if r[0] in RK: return RK[r[0]]
    if not r[14]: return None
    f=r[13] or '';o=set()
    if 'i' in f or (re.search('[or]',f) and 'h' not in f): o.add('b')
    for a,b in (('y','y'),('g','g'),('b','k'),('t','l'),('p','p'),('d','d'),('w','w'),('n','n'),('h','h')):
        if a in f: o.add(b)
    return ''.join(c for c in 'bygkljpdwnmth' if c in o)+'.'
cut=sys.argv[1]; R=[]
pk=json.load(open(DIR+'pick.json'));DX=set((pk.get('dx') or []))
for r in it:
    if r[8]>=cut and r[9]: R.append([1,r[0],r[1],r[3],gk(r[3],r[1],0),r[4],r[5],r[6],r[8],round(r[9],5),round(r[10],5),1 if r[7] else 0,r[18],{'압류':1,'신탁·기타':2}.get(r[2],3),r[14] or 0,r[15] or 0]+([1] if r[0] in DX else []))
for r in v:
    if r[5]>=cut and r[7]: R.append([0,r[0],r[6],r[1],gk(r[1],r[6],1),round(r[2]),round(r[3]),r[4],r[5],round(r[7],5),round(r[8],5),1 if r[9] else 0,r[11],0,r[10] or 0,0,0,flag(r)])
import os
N2=json.load(open(DIR+'ct.json')) if os.path.exists(DIR+'ct.json') else []
json.dump({'c':C['asof'],'c2':['2026-12-31','2027-01-14'],'n2':N2,'cto':max([r[5] for r in v if r[0].split()[0] not in N2] or ['']),'g':sys.argv[2],'r':R},open('data.json','w'),ensure_ascii=False,separators=(',',':'))
import collections;print(len(R),collections.Counter((r[0],r[4]) for r in R)); print(sum(1 for r in R if r[11]),sum(1 for r in R if not r[12]))
