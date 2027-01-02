/* 온비드 물건 화면으로 바로 가는 번호 받기. 온비드 「조건검색」 화면에서 javascript_tool로 한 번 실행한다. 로그인하지 않는다.
   지도검색 한 번 + 압류재산 100건씩 20쪽 안팎, 쪽마다 3초 쉰다. 차단이나 사람 확인이 나오면 멈춘다. 같은 날 두 번 받지 않는다.
   st.done이 true이고 st.n과 st.tot이 같으면 LX를 12만 자씩 돌려받아 lk.json으로 잇고 python3 tools/link.py lk.json */
window.LK={};window.LX='';window.st={p:0,last:0,n:0,tot:0,map:0,err:'',done:false};
window.job=(async()=>{try{
const H={"Content-Type":"application/x-www-form-urlencoded; charset=UTF-8","X-Requested-With":"XMLHttpRequest"},w=t=>new Promise(r=>setTimeout(r,t));
const post=async(u,q)=>{const r=await fetch(u,{method:"POST",headers:H,body:q});if(!r.ok)throw Error(r.status);return JSON.parse(await r.text())};
const day=n=>new Date(Date.now()+9*36e5+n*864e5).toISOString().slice(0,10);
const add=x=>{const k=x.scrnIndctCltrMngNo;(LK[k]=LK[k]||[]).push([x.cltrPrptDivCd,+x.onbidCltrno,+x.onbidPbancNo,+x.pbctNo,+x.pbctCdtnNo,x.pbctDdlnDt||''])};
const M="/op/cltrpbancinf/cltr/cltrmapsrch/CltrMapSrchController/",f=new DOMParser().parseFromString(await(await fetch(M+"mvmnCltrMapSrchClg.do")).text(),"text/html").querySelector("#mapSearch");await w(3000);
const B=(await post(M+"srchCltrMap.do",new URLSearchParams(new FormData(f)))).cltrClgVOList;st.map=B.length;B.forEach(add);await w(3000);
const C="/op/cltrpbancinf/clbtcltrclg/cltrclbtcltrclg/CltrClbtCltrClgController/inqCltrClbtRlstClg.do";let last=1;
for(let p=1;p<=last&&p<=60;p++){const q=new URLSearchParams(new FormData(document.querySelector("#orderForm")));
Object.entries({srchPrptType:",0007",srchDspsMthod:"0001",pageUnit:100,recordCountPerPage:100,pageIndex:p,srchBidPerdType:"0002",srchBidPerdBgngDt:day(0),srchBidPerdEndDt:day(97)}).forEach(([k,v])=>q.set(k,v));
const j=await post(C,q);last=j.paginationInfo.totalPageCount;st.tot=j.paginationInfo.totalRecordCount;j.cltrInfVOList.forEach(add);st.n+=j.cltrInfVOList.length;st.p=p;st.last=last;await w(3000)}
/* 회차가 여러 개면 마감이 가장 가까운 회차, 같으면 첫 회차 */
const o={};for(const[k,v]of Object.entries(LK)){v.sort((a,b)=>a[5]<b[5]?-1:a[5]>b[5]?1:a[4]-b[4]);o[k]=v[0].slice(0,5)}LX=JSON.stringify(o);st.done=true}catch(e){st.err=String(e)}})();
