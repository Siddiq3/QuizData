#!/usr/bin/env python3
"""Build Karnataka SSLC (10th) chapter quizzes for the 2026-27 syllabus. Maths, Science and part of English/Hindi grammar
reuse the AP/TS question files, because those chapters are the same. Run: python3 build_ka10.py"""
import json,random,sys
from pathlib import Path
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H.parent/'ap10_quizzes'))
import build_ap10 as A
T=A.T;OUT=H.parents[1]/'quizdata/karnataka/10thclass'

def read(n):
    ch={}
    for l in (H/n).read_text(encoding='utf-8').splitlines():
        if l.startswith('# '):c=l[2:].strip();ch[c]=[]
        elif l.strip():ch[c].append(l.split('|'))
    return ch
ap=dict(A.S);ae=ap['English']
en=read('english.txt');en.update({k:v for k,v in ae.items() if k.startswith(('Grammar','Spelling','Vocabulary'))})
hs=T.read('hindi.txt');hi=read('hindi.txt');hi.update({k:v for k,v in hs.items() if k!='कवि और लेखक'})
S=[('Mathematics',ap['Mathematics']),('Science',{**ap['Physical Science'],**ap['Biological Science']}),('Social Science',read('social.txt')),('English',en),('Hindi',hi),('Kannada',read('kannada.txt'))]
def main():
    tot=0;dump=lambda p,o:p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for s,chs in S:
        d=OUT/T.slug(s);d.mkdir(exist_ok=True);idx=[];k=0
        for i,(c,qs) in enumerate(chs.items(),1):
            n=T.slug(c) if s not in('Hindi','Kannada') else f'{T.slug(s)}-2027-{i}';seen=set();res=[]
            for q in qs:
                o=[x.strip() for x in q]
                if o[0] in seen:continue
                assert 4<=len(o)<=5 and all(o) and len(set(o[1:]))==len(o)-1,q;seen.add(o[0])
                res.append({'name':s,'subject':s,'chapter':c,'question':o[0],'correct_answer':o[1],'incorrect_answers':o[2:]})
            assert len(res)>=5,(c,len(res));dump(d/f'{n}.json',{'results':res});idx.append({'subject':s,'chapter':c,'slug':n,'file':f'{n}.json'});k+=len(res)
        dump(d/'chapters.json',{'results':idx});print(s,len(idx),k);tot+=k
    dump(OUT/'subjects.json',{'results':[{'name':s,'subject':s} for s,_ in S]});print('total',tot)
if __name__=='__main__':main()
