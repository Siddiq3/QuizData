#!/usr/bin/env python3
"""Build Telangana 10th class chapter quizzes from the .txt question files here plus computed Maths.
Line format: question|correct|wrong|wrong|wrong. '# ' starts a chapter. Run: python3 build_ts10.py"""
import json,random,re,math
from fractions import Fraction as F
from math import gcd,sqrt
from pathlib import Path
H=Path(__file__).resolve().parent; OUT=H.parents[1]/'quizdata/telangana/10thclass'
r=random.Random(2027)
def slug(s): return re.sub(r'-+','-',re.sub(r'\s+','-',re.sub(r'[^\w\s-]','',s.strip().lower().replace('&',' and '),flags=re.A))).strip('-')
def read(f):
    ch={};c=None
    for l in (H/f).read_text(encoding='utf-8').splitlines():
        if l.startswith('# '): c=l[2:].strip(); ch[c]=[]
        elif l.strip(): ch[c].append(l.split('|'))
    return ch
fm=lambda x:(str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}') if isinstance(x,F) else str(x)
sg=lambda n,v='':('+ ' if n>=0 else '− ')+(f'{abs(n)}{v}' if not(v and abs(n)==1) else v)
neg=lambda s:str(s).replace('-','−')
def mk(gen,n=22):
    seen,o=set(),[]
    t=0
    while len(o)<n:
        t+=1; assert t<20000,gen
        q,a,w=gen()
        a=neg(fm(a)); ws=[]
        for x in w:
            x=neg(fm(x))
            if x!=a and x not in ws: ws.append(x)
        if len(ws)<3 or q in seen: continue
        seen.add(q); o.append([q,a,*ws[:3]])
    return o
R=r.randint
def pick(*g): return lambda:r.choice(g)()
lcm=lambda a,b:a*b//gcd(a,b)
def hcf():
    k=R(2,12);a,b=k*R(2,9),k*R(2,9)
    if a==b: b+=k
    g=gcd(a,b); return f'The HCF of {a} and {b} is',g,[g*2,g+1,lcm(a,b),g+3,1]
def lc():
    a,b=R(4,30),R(4,30)
    while a==b:b=R(4,30)
    l=lcm(a,b); return f'The LCM of {a} and {b} is',l,[l*2,a*b,gcd(a,b),l+a,l+b]
def lg():
    b=r.choice([2,3,5,10]);p=R(2,5); return f'The value of log₍{b}₎ {b**p}'.replace('₍2₎','₂').replace('₍3₎','₃').replace('₍5₎','₅').replace('₍10₎','₁₀')+' is',p,[p+1,p-1,b,p*2,b*p]
def hl():
    k=R(2,9);x,y=r.choice([(2,3),(3,4),(2,5),(3,5),(4,5),(5,7)]);a,b,l=k*x,k*y,k*x*y
    return f'The HCF of two numbers is {k} and their LCM is {l}. If one number is {a}, the other is',b,[a+k,b+k,l,k*(y+2),b*2]
def se():
    c=R(2,9);a,b=c+R(3,15),c+R(3,15); return f'If n(A) = {a}, n(B) = {b} and n(A∩B) = {c}, then n(A∪B) is',a+b-c,[a+b,a+b+c,abs(a-b)+c,a+b-2*c]
def se2():
    c=R(2,9);a,b=c+R(3,15),c+R(3,15); return f'If n(A) = {a}, n(B) = {b} and n(A∪B) = {a+b-c}, then n(A∩B) is',c,[a+b,c+2,c+1,abs(a-b)+c+3]
def se3():
    n=R(2,6); return f'The number of subsets of a set with {n} elements is',2**n,[2*n,n*n+1,2**n-1,2**(n+1)]
def se4():
    c=R(1,6);a=c+R(3,12);b=c+R(3,12); return f'If n(A) = {a}, n(B) = {b} and n(A∩B) = {c}, then n(A − B) is',a-c,[a-c+1,a+c,b-c if b!=a else b+c,abs(a-b)+a+c]
def po():
    a,b=R(-7,7),R(-7,7); 
    while a==0 or b==0 or a+b==0:a,b=R(-7,7),R(-7,7)
    return f'The sum of the zeroes of x² {sg(-(a+b),"x")} {sg(a*b)} is',a+b,[-(a+b),a*b,-a*b,a+b+1,a+b+2]
def po2():
    a,b=R(-7,7),R(-7,7)
    while a==0 or b==0 or a+b==0:a,b=R(-7,7),R(-7,7)
    return f'The product of the zeroes of x² {sg(-(a+b),"x")} {sg(a*b)} is',a*b,[-(a*b),a+b,-(a+b),a*b+1,a*b+2]
def po3():
    a,b,c,x=R(1,4),R(-6,6) or 2,R(-9,9) or 3,R(-3,3) or 2; v=a*x*x+b*x+c
    return f'If p(x) = {"" if a==1 else a}x² {sg(b,"x")} {sg(c)}, then p({neg(x)}) is',v,[v+2,a*x*x-b*x+c,-v if v else 5,v-3,v+7]
def le():
    x,y=R(1,9),R(1,9);return f'The solution of x + y = {x+y} and x − y = {x-y} is'.replace('= -','= −'),f'x = {x}, y = {y}',[f'x = {y}, y = {x}',f'x = {x+1}, y = {y-1}',f'x = {x-1}, y = {y+1}',f'x = {x+y}, y = {x}']
def le2():
    a,b,m,c=R(2,5),R(2,7),R(2,4),R(3,9); return f'For what value of k do {a}x + {b}y = {c} and {a*m}x + ky = {c*m+1} have no solution?',b*m,[b+m,b*m+1,b,b*m-1,a*m]
def le3():
    x,y=R(2,9)*5,R(1,9)*5;a,b=R(2,4),R(1,3)
    return f'{a} pens and {b} pencil{"s" if b>1 else ""} cost ₹{a*x+b*y}. One pencil costs ₹{y}. The cost of one pen is',f'₹{x}',[f'₹{x+5}',f'₹{x-5}' if x>5 else f'₹{x+15}',f'₹{x+10}',f'₹{x+20}']
def qu():
    a,b=R(1,9),R(1,9)
    while a==b:b=R(1,9)
    a,b=sorted((a,b)); return f'The roots of x² − {a+b}x + {a*b} = 0 are',f'{a} and {b}',[f'−{a} and −{b}',f'{a} and −{b}',f'{a+1} and {b+1}',f'1 and {a*b+1}']
def qu2():
    a,b,c=R(1,4),R(2,9),R(1,5);d=b*b-4*a*c; return f'The discriminant of {"" if a==1 else a}x² + {b}x + {c} = 0 is',d,[b*b+4*a*c,d+4,b*b-a*c,d-4,d+8]
def qu3():
    k=R(2,9); return f'If x² − {2*k}x + p = 0 has equal roots, then p is',k*k,[2*k,k,4*k*k,k*k+1]
def ap():
    a,d,n=R(1,15),R(2,9),R(8,30);t=a+(n-1)*d; return f'The {n}{"st" if n%10==1 and n!=11 else "nd" if n%10==2 and n!=12 else "rd" if n%10==3 and n!=13 else "th"} term of the AP {a}, {a+d}, {a+2*d}, ... is',t,[t+d,t-d,a+n*d+1,n*d]
def ap2():
    a,d,n=R(1,9),R(2,6),R(5,20);s=n*(2*a+(n-1)*d)//2; return f'The sum of the first {n} terms of the AP {a}, {a+d}, {a+2*d}, ... is',s,[s+d,s-a,a+(n-1)*d,s+n]
def gp():
    a,q,n=R(1,5),R(2,3),R(4,7);t=a*q**(n-1); return f'The {n}th term of the GP {a}, {a*q}, {a*q*q}, ... is',t,[t*q,t//q,t+q,a+(n-1)*q]
def sn():
    n=R(10,60);s=n*(n+1)//2; return f'The sum of the first {n} natural numbers is',s,[s+n,n*n,s-n,n*(n+1)]
T=[(3,4,5),(6,8,10),(5,12,13),(8,15,17),(9,12,15),(7,24,25)]
def co():
    p,q,h=r.choice(T);x,y=R(-5,5),R(-5,5); return f'The distance between ({x}, {y}) and ({x+p}, {y+q}) is'.replace('-','−'),h,[p+q,h+1,abs(q-p),h*2,h-2]
def co2():
    x,y,a,b=R(-6,6),R(-6,6),R(1,6),R(1,6); P=lambda u,v:f'({u}, {v})'
    return f'The midpoint of ({x}, {y}) and ({x+2*a}, {y+2*b}) is'.replace('-','−'),P(x+a,y+b),[P(x+a+1,y+b),P(2*x+2*a,2*y+2*b) if x+a or y+b else P(9,9),P(a,b),P(x+a,y+b+1),P(x+a+2,y+b-1)]
def co3():
    x,y,d=R(-5,5),R(-5,5),R(1,5);m=r.choice([-3,-2,-1,1,2,3,4]); return f'The slope of the line through ({x}, {y}) and ({x+d}, {y+m*d}) is'.replace('-','−'),m,[-m,m+1,m*d+5,m+2,m-1]
def co4():
    a,b=R(2,9)*2,R(2,9); return f'The area of the triangle with vertices (0, 0), ({a}, 0) and (0, {b}) is',f'{a*b//2} sq. units',[f'{a*b} sq. units',f'{a+b} sq. units',f'{a*b//2+a} sq. units',f'{a*b//2+1} sq. units']
def si():
    a,b,k=R(2,6),R(2,6),R(2,4)
    while a==b:b=R(2,6)
    c=R(1,5); return f'In △ABC, DE ∥ BC. If AD = {a} cm, DB = {a*k} cm and AE = {c} cm, then EC is',f'{c*k} cm',[f'{c+k} cm',f'{c*k+1} cm',f'{c} cm',f'{c*k+2} cm']
def si2():
    a,b=r.choice([(2,3),(3,4),(4,5),(3,5),(5,7),(2,5),(1,3),(5,6),(4,7),(1,2),(1,4),(3,7),(5,8)]); return f'The sides of two similar triangles are in the ratio {a} : {b}. The ratio of their areas is',f'{a*a} : {b*b}',[f'{a} : {b}',f'{b*b} : {a*a}',f'{2*a} : {b}',f'{a**3} : {b**3}']
def si3():
    p,q,h=r.choice(T);k=R(1,3); return f'The legs of a right triangle are {p*k} cm and {q*k} cm. Its hypotenuse is',f'{h*k} cm',[f'{(p+q)*k} cm',f'{h*k+1} cm',f'{h*k+2} cm',f'{q*k-1} cm']
def ta():
    p,q,h=r.choice(T);k=R(1,3);p,q=r.choice([(p,q),(q,p)]); return f'A point is {h*k} cm from the centre of a circle of radius {p*k} cm. The length of the tangent from it is',f'{q*k} cm',[f'{p*k} cm',f'{(h-p)*k if (h-p)!=q else q+3} cm',f'{q*k+1} cm',f'{q*k+3} cm',f'{q*k+2} cm']
def ta2():
    a=r.choice([40,50,60,70,80,90,100,110,120]); return f'Two tangents from a point meet at an angle of {a}°. The angle between the radii to the points of contact is',f'{180-a}°' if a!=90 else '90°',[f'{a}°' if a!=90 else '45°',f'{360-a}°',f'{a//2}°' if a!=120 else '30°',f'{(180-a)//2}°',f'{200-a}°']
def ta3():
    R_=r.choice([7,14,21,28]);an=r.choice([90,180,60,120,360]); A=F(an,360)*F(22,7)*R_*R_; f=lambda x:(str(x.numerator) if x.denominator==1 else f'{float(x):.2f}')+' cm²'
    return f'The area of a sector of radius {R_} cm and angle {an}° is (take π = 22/7)',f(A),[f(A*2),f(A/2),f(A+R_),f(A+22)]
def me():
    a=R(2,15);return f'The total surface area of a cube of side {a} cm is',f'{6*a*a} cm²',[f'{4*a*a} cm²',f'{a**3} cm³ × 1',f'{12*a} cm²',f'{6*a*a+6} cm²'][0:1]+[f'{6*a*a+6} cm²',f'{12*a*a} cm²',f'{5*a*a} cm²']
def me2():
    k,h=R(1,4)*7,R(2,20);v=22*k*k*h//7; return f'The volume of a cylinder of radius {k} cm and height {h} cm is (π = 22/7)',f'{v} cm³',[f'{2*22*k*h//7} cm³',f'{v*2} cm³',f'{v+k*h} cm³',f'{v//2+3} cm³']
def me3():
    k,h=R(1,3)*7,R(1,6)*3;v=22*k*k*h//21; return f'The volume of a cone of radius {k} cm and height {h} cm is (π = 22/7)',f'{v} cm³',[f'{3*v} cm³',f'{v*2} cm³',f'{v+22} cm³',f'{v+44} cm³']
def me4():
    p,q,h=r.choice(T);k=R(1,3); return f'A cone has radius {p*k} cm and height {q*k} cm. Its slant height is',f'{h*k} cm',[f'{(p+q)*k} cm',f'{h*k+1} cm',f'{h*k+3} cm',f'{h*k-1} cm']
def me5():
    k=r.choice([7,14,21]);return f'The surface area of a sphere of radius {k} cm is (π = 22/7)',f'{4*22*k*k//7} cm²',[f'{2*22*k*k//7} cm²',f'{3*22*k*k//7} cm²',f'{22*k*k//7} cm²']
def tr():
    p,q,h=r.choice(T);p,q=r.choice([(p,q),(q,p)]);A,B=r.sample(['sin','cos','tan'],2);v={'sin':F(p,h),'cos':F(q,h),'tan':F(p,q)}
    return f'If {A} A = {fm(v[A])} and A is acute, then {B} A is',v[B],[1/v[B],v[A],F(h,q),F(q,p),F(p,h),F(p+1,h+2)]
def pr():
    s=R(2,12);n=6-abs(s-7);return f'Two dice are thrown. The probability that the sum is {s} is',F(n,36),[F(n+1,36),F(1,6) if n!=6 else F(1,12),F(n+3,36),F(1,s+7),F(n+6,36)]
def pr2():
    a,b,c=R(2,8),R(2,8),R(2,8);t=a+b+c;x=r.choice([('red',a),('blue',b),('green',c)]);return f'A bag has {a} red, {b} blue and {c} green balls. The probability of drawing a {x[0]} ball is',F(x[1],t),[F(t-x[1],t),F(1,x[1]),F(x[1]+1,t),F(x[1],t+2),F(1,t)]
def pr3():
    k=R(1,19);p=F(k,20);return f'If P(E) = {float(p):g}, then P(not E) is',f'{float(1-p):g}',[f'{float(1+p):g}',f'{float(p)+.05:g}' if abs(float(p)+.05-float(1-p))>1e-9 else '0',f'{float(1-p)+.05:.2f}',f'{float(p)/2:g}']
def stt():
    n=R(4,6);d=[R(2,20) for _ in range(n)];s=sum(d)
    d[-1]+=(n-s%n)%n;s=sum(d);return f'The mean of {", ".join(map(str,d))} is',s//n,[s//n+1,s//n-1,s,s//n+2]
def st2():
    d=r.sample(range(2,40),r.choice([5,7]));m=sorted(d)[len(d)//2];return f'The median of {", ".join(map(str,d))} is',m,[d[len(d)//2],sorted(d)[len(d)//2+1],sorted(d)[len(d)//2-1],max(d)]
def st3():
    d=r.sample(range(2,30),4);m=d[0];x=d+[m,m];r.shuffle(x);return f'The mode of {", ".join(map(str,x))} is',m,d[1:]
def st4():
    m=R(10,40);n=R(10,40);return f'If the mean is {m} and the median is {n}, the mode by the empirical formula (Mode = 3 Median − 2 Mean) is',3*n-2*m,[3*m-2*n if m!=n else m+5,m+n,3*n+2*m,3*n-2*m+2]
Z='''# Real Numbers
Which of these is an irrational number?|√5|√16|0.75|3/7
Which of these has a terminating decimal expansion?|7/20|5/12|4/15|2/7
The product of a non-zero rational number and an irrational number is|irrational|rational|zero|an integer
log a + log b is equal to|log ab|log (a + b)|log a/b|log (a − b)
log 1 to any valid base is|0|1|10|not defined
# Sets
A set with no elements is called|the empty set|a universal set|an infinite set|a singleton set
If A ⊂ B, then A ∪ B is|B|A|∅|A − B
If A and B are disjoint, then A ∩ B is|∅|A|B|A ∪ B
Which of these is a finite set?|Months of a year|Natural numbers|Even numbers|Points on a line
# Polynomials
The degree of a quadratic polynomial is|2|1|3|0
The graph of a quadratic polynomial is a|parabola|straight line|circle|hyperbola
The maximum number of zeroes of a cubic polynomial is|3|2|1|4
# Pair of Linear Equations in Two Variables
If two lines are parallel, the pair of equations has|no solution|one solution|two solutions|infinitely many solutions
A pair of equations with at least one solution is called|consistent|inconsistent|parallel|quadratic
If two lines coincide, the pair of equations has|infinitely many solutions|no solution|one solution|two solutions
# Quadratic Equations
A quadratic equation has equal roots when its discriminant is|0|positive|negative|1
If the discriminant is negative, the equation has|no real roots|two equal real roots|two different real roots|only one real root
# Progressions
In an AP, the difference between consecutive terms is|constant|increasing|decreasing|always 1
In a GP, the ratio of consecutive terms is|constant|zero|always 2|increasing
# Coordinate Geometry
The slope of the x-axis is|0|1|not defined|−1
Every point on the y-axis has x-coordinate|0|1|equal to y|−1
The point where the medians of a triangle meet is the|centroid|incentre|orthocentre|circumcentre
# Similar Triangles
Which figures are always similar?|Two circles|Two rectangles|Two rhombuses|Two trapeziums
The Basic Proportionality Theorem is also known as|Thales' theorem|Pythagoras' theorem|Euclid's lemma|Heron's formula
# Tangents and Secants to a Circle
The angle between a tangent and the radius at the point of contact is|90°|60°|45°|180°
A line that cuts a circle at two points is a|secant|tangent|radius|diameter only
The number of tangents from a point outside a circle is|2|1|0|infinitely many
The number of tangents from a point inside a circle is|0|1|2|4
# Mensuration
The volume of a sphere of radius r is|(4/3)πr³|4πr²|(2/3)πr³|πr³
The curved surface area of a cone is|πrl|2πrh|πr²h|2πr²
The volume of a cone is what part of a cylinder of the same base and height?|1/3|1/2|2/3|1/4
# Trigonometry
The value of sin 30° is|1/2|√3/2|1|1/√2
The value of tan 45° is|1|0|√3|1/√3
The value of cos 60° is|1/2|√3/2|0|1
The value of sin 90° is|1|0|1/2|√3/2
The value of tan 60° is|√3|1/√3|1|2
The value of cos 0° is|1|0|1/2|not defined
sin²A + cos²A is equal to|1|0|2|tan²A
sec²A − tan²A is equal to|1|0|−1|2
1 + cot²A is equal to|cosec²A|sec²A|tan²A|sin²A
sin (90° − A) is equal to|cos A|sin A|tan A|sec A
sin A × cosec A is equal to|1|0|tan A|cos A
The value of sin 60° cos 30° + cos 60° sin 30° is|1|0|1/2|√3/2
# Applications of Trigonometry
The angle between the horizontal and the line of sight to an object above is the angle of|elevation|depression|incidence|refraction
The angle of elevation of the Sun when a pole's shadow equals its height is|45°|30°|60°|90°
As the Sun rises higher in the morning, the length of a shadow|decreases|increases|stays the same|doubles
The line from the eye of the observer to the object is the|line of sight|horizontal line|normal|altitude
# Probability
The probability of an impossible event is|0|1|1/2|−1
Which of these cannot be a probability?|1.5|0.7|2/3|0
The probability of getting a king from 52 cards is|1/13|1/52|1/4|4/13
A coin is tossed once. The probability of a head is|1/2|1|0|1/4
A die is thrown once. The probability of a prime number is|1/2|1/3|2/3|1/6
# Statistics
The value that occurs most often in data is the|mode|mean|median|range
The median of grouped data can be found from|ogives|a pie chart|a pictograph|a tally mark
The mid-value of the class 10-20 is|15|10|20|30'''
(H/'maths_concepts.txt').write_text(Z+'\n',encoding='utf-8')
def at():
    k=R(2,20)*3; c=r.choice([1,2,3,4])
    if c==1: return f'From a point {k} m from the foot of a tower, the angle of elevation of the top is 45°. The height of the tower is',f'{k} m',[f'{k}√3 m',f'{k//3}√3 m',f'{2*k} m']
    if c==2: return f'From a point {k} m from the foot of a tower, the angle of elevation of the top is 60°. The height of the tower is',f'{k}√3 m',[f'{k} m',f'{k//3}√3 m',f'{2*k} m']
    if c==3: return f'From a point {k} m from the foot of a tower, the angle of elevation of the top is 30°. The height of the tower is',f'{k//3}√3 m',[f'{k}√3 m',f'{k} m',f'{k+3} m']
    return f'A ladder {2*k} m long makes an angle of 30° with the ground. The height it reaches on the wall is',f'{k} m',[f'{k}√3 m',f'{2*k} m',f'{k+3} m']
M=read('maths_concepts.txt')
G={'Real Numbers':(hcf,lc,lg,hl),'Sets':(se,se2,se3,se4),'Polynomials':(po,po2,po3),'Pair of Linear Equations in Two Variables':(le,le2,le3),'Quadratic Equations':(qu,qu2,qu3),'Progressions':(ap,ap2,gp,sn),'Coordinate Geometry':(co,co2,co3,co4),'Similar Triangles':(si,si2,si3),'Tangents and Secants to a Circle':(ta,ta,ta2,ta3),'Mensuration':(me,me2,me3,me4,me5),'Trigonometry':(tr,),'Applications of Trigonometry':(at,),'Probability':(pr,pr2,pr3),'Statistics':(stt,st2,st3,st4)}
for c in M: M[c]+=mk(pick(*G[c]),20)
S=[('Mathematics',M),('Physical Science',read('physics.txt')),('Biological Science',read('biology.txt')),('Social Studies',read('social.txt')),('English',read('english.txt')),('Telugu',read('telugu.txt')),('Hindi',read('hindi.txt'))]
def main():
    tot=0;dump=lambda p,o:p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for s,chs in S:
        d=OUT/slug(s);d.mkdir(exist_ok=True);idx=[]
        for i,(c,qs) in enumerate(chs.items(),1):
            n=slug(c) if s not in('Telugu','Hindi') else f'{slug(s)}-2027-{i}'
            seen=set();res=[]
            for q in qs:
                o=[x.strip() for x in q];assert len(o)==5 and all(o),q;assert len(set(o[1:]))==4,q;assert o[0] not in seen,q;seen.add(o[0])
                res.append({'name':s,'subject':s,'chapter':c,'question':o[0],'correct_answer':o[1],'incorrect_answers':o[2:]})
            dump(d/f'{n}.json',{'results':res});idx.append({'subject':s,'chapter':c,'slug':n,'file':f'{n}.json'});tot+=len(res)
        dump(d/'chapters.json',{'results':idx});print(s,len(idx),sum(map(len,chs.values())))
    dump(OUT/'subjects.json',{'results':[{'name':s,'subject':s} for s,_ in S]});print('total',tot)
if __name__=='__main__': main()
