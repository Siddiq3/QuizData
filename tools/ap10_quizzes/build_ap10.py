#!/usr/bin/env python3
"""Build AP 10th chapter quizzes. '@TS chapter:1-5,7' pulls lines from ../ts10_quizzes. Official BSE AP question bank
(quizdata/ssc100) supplies the preposition and spelling questions. Run: python3 build_ap10.py"""
import json,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H.parent/'ts10_quizzes'))
import build_ts10 as T
Q=H.parents[1]/'quizdata';OUT=Q/'andhra-pradesh/10thclass'
def read(f,ts=None):
    ch={};src=T.read(ts) if ts else {}
    for l in (H/f).read_text(encoding='utf-8').splitlines():
        if l.startswith('# '): c=l[2:].strip();ch[c]=[]
        elif l.startswith('@'):
            n,rg=l[1:].rsplit(':',1)
            for p in rg.split(','):
                a,b=(p.split('-')+[p])[:2];ch[c]+=src[n][int(a)-1:int(b)]
        elif l.strip(): ch[c].append(l.split('|'))
    return ch
M=read('maths_concepts.txt')
def midp():return T.co2()
G={'Real Numbers':(T.hcf,T.lc,T.hl),'Polynomials':(T.po,T.po2,T.po3),'Pair of Linear Equations in Two Variables':(T.le,T.le2,T.le3),'Quadratic Equations':(T.qu,T.qu2,T.qu3),'Arithmetic Progressions':(T.ap,T.ap2,T.sn),'Triangles':(T.si,T.si3),'Coordinate Geometry':(T.co,T.co2),'Introduction to Trigonometry':(T.tr,),'Applications of Trigonometry':(T.at,),'Circles':(T.ta,T.ta,T.ta2),'Areas Related to Circles':(T.ta3,),'Surface Areas and Volumes':(T.me,T.me2,T.me3,T.me4,T.me5),'Statistics':(T.stt,T.st2,T.st3,T.st4),'Probability':(T.pr,T.pr2,T.pr3)}
N={'Areas Related to Circles':10,'Circles':14}
for c in M:
    have={q[0] for q in M[c]}
    M[c]+=[q for q in T.mk(T.pick(*G[c]),N.get(c,20)) if q[0] not in have]
items={i['id']:i for i in json.load(open(Q/'ssc100/english.json',encoding='utf-8'))['items']}
A=dict(p.split('=') for p in '178=at 179=along 180=against 182=on 184=by 185=of 186=across 187=by 188=for 190=between 194=into 196=besides 197=to 198=up_to 201=since 202=by 203=on 204=to 205=at 206=of 207=of 208=into 209=for 210=in 211=with'.split())
prep=[]
for k,a in A.items():
    s=re.sub(r'\s+',' ',items[f'english-{int(k):04d}']['question']);m=re.search(r'\(([^)]*)\)\s*$',s);a=a.replace('_',' ')
    op=[x.strip() for x in re.split(r'[,.]',m[1]) if x.strip()];assert a in op,(s,op)
    t=re.sub(r'\s*(?:[…_.]{3,}|…+)[\s….]*',' ... ',s[:m.start()].strip()).strip();t=re.sub(r'(\S)\.\.\. ','\\1 ... ',t).replace('Pencil','pencil').replace('paders','bakers')
    prep.append([f"Choose the right preposition: '{t}'",a,*[x for x in op if x!=a]])
bad='vally predected exlaimed suddenely hillsyde solitery consciense immediatly correspondance imposible confidance currancy ampitheatre extraordnary priviledge deprivasion discriminaton loyality overwelmed generocity desparate exhuasted narrater breakfest experiance unfortunatly ingenuty rediculous profesion fragrence peculier profitible religous'.split()
sp=[]
for i in items.values():
    if 'wrongly spelt' not in i['chapter']: continue
    for part in re.split(r'i{1,2}\)',i['question']):
        w=re.findall(r'[A-Za-z]+',part);x=[y for y in w if y in bad]
        if len(w)==4 and len(x)==1: sp.append([f"Which word is wrongly spelt: {', '.join(w)}?",x[0],*[y for y in w if y!=x[0]]])
en=read('english_new.txt');en['Spelling: Find the Mistake']=sp
eg=read('english_grammar.txt');tse=T.read('english.txt')
E_={**{k:v for k,v in en.items() if not k.startswith('Spelling')},**eg,'Grammar: Prepositions':prep,'Spelling: Find the Mistake':sp,'Vocabulary: Synonyms and Antonyms':[q for q in tse['Vocabulary: Synonyms, Antonyms and Spelling'] if 'spelling' not in q[0]]+[
 ["The synonym of 'liberate' is",'free','bind','punish','divide'],["The antonym of 'courage' is",'cowardice','bravery','strength','valour'],["The synonym of 'exhausted' is",'very tired','fresh','angry','excited'],["The antonym of 'profitable' is",'unprofitable','useful','gainful','costly gift']]}
ts=T.read('telugu.txt');te={k:ts[k] for k in('సంధులు','సమాసాలు','ఛందస్సు')};te['అలంకారాలు']=ts['అలంకారాలు, పదజాలం'][:5];te.update(read('telugu_extra.txt'))
hs=T.read('hindi.txt');hi=read('hindi_extra.txt','hindi.txt');hi.update({k:v for k,v in hs.items() if k!='कवि और लेखक'})
bio=read('biology.txt','biology.txt');phy=read('physics.txt','physics.txt')
S=[('Mathematics',M),('Physical Science',phy),('Biological Science',bio),('Social Studies',read('social_new.txt')),('English',E_),('Telugu',te),('Hindi',hi)]
def main():
    tot=0;dump=lambda p,o:p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for s,chs in S:
        d=OUT/T.slug(s);d.mkdir(exist_ok=True);idx=[];k=0
        for i,(c,qs) in enumerate(chs.items(),1):
            n=T.slug(c) if s not in('Telugu','Hindi') else f'{T.slug(s)}-2027-{i}';seen=set();res=[]
            for q in qs:
                o=[x.strip() for x in q]
                if o[0] in seen: continue
                assert 4<=len(o)<=5 and all(o),q;assert len(set(o[1:]))==len(o)-1,q;seen.add(o[0])
                res.append({'name':s,'subject':s,'chapter':c,'question':o[0],'correct_answer':o[1],'incorrect_answers':o[2:]})
            assert len(res)>=5,(c,len(res));dump(d/f'{n}.json',{'results':res});idx.append({'subject':s,'chapter':c,'slug':n,'file':f'{n}.json'});k+=len(res)
        dump(d/'chapters.json',{'results':idx});print(s,len(idx),k);tot+=k
    dump(OUT/'subjects.json',{'results':[{'name':s,'subject':s} for s,_ in S]});print('total',tot)
if __name__=='__main__': main()
