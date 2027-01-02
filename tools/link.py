"""python3 tools/link.py lk.json : 온비드 바로가기 번호({물건번호:[재산종류,물건,공고,회차,조건]})를 link.json에 더한다. 지도에서 빠진 물건은 지운다."""
import json,sys,datetime
N=json.load(open(sys.argv[1]));R=[r[1] for r in json.load(open('data.json'))['r'] if r[0]==1]
assert N and all(len(v)==5 and all(v) for v in N.values()),'번호가 모자랍니다'
o=json.load(open('link.json'))['o'];o.update(N);o={k:o[k] for k in R if k in o}
json.dump({'at':str(datetime.date.today()),'o':o},open('link.json','w'),ensure_ascii=False,separators=(',',':'));print(len(o),'모름',sum(1 for k in set(R) if k not in o))
