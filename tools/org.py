"""python3 tools/org.py og.json  : og.json({번호:[기관, 공고번호]})을 org.json에 더한다. 이름에 「신탁」이 있어야만 신탁공매(2), 아니면 그 밖(4)."""
import json,re,sys,datetime
O=json.load(open(sys.argv[1]));R=json.load(open('data.json'))['r'];old=json.load(open('org.json'));og=old['og'];o={}
nm=lambda s:re.sub(r'\s+',' ',re.sub(r'주식회사|\(주\)|（주）','',s)).strip().replace('케이비부동산','KB부동산')
for r in R:
    if r[0]!=1 or r[13]==1: continue
    k=r[1]
    if k in old['o']: o[k]=old['o'][k];continue
    if k in O:
        n=nm(O[k][0]);e=[n,2 if '신탁' in n else 4]
        if e not in og: og.append(e)
        o[k]=[og.index(e),O[k][1]]
json.dump({'at':str(datetime.date.today()),'og':og,'o':o},open('org.json','w'),ensure_ascii=False,separators=(',',':'));print(len(o),'모름',sum(1 for r in R if r[0]==1 and r[13]==2 and r[1] not in o))
