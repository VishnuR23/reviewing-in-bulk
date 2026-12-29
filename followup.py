"""python followup.py
(a) Haiku's batches of 400 again with more room to answer: 3 of 10 had run out of tokens in the main run.
(b) Actions with a detail left out. Does the reviewer still notice in a big batch?"""
import json,re,collections; from run import *
def clear(x):
    t,k,q,a=x
    if k==8: c=re.search(r"in (\w+) for",q).group(1); return t,k,q,a.replace("book_hotel(",f"book_hotel(city='{c}', ")
    if k==2:
        n=[" ".join(w.capitalize() for w in y.split(".")) for y in re.findall(r"'([a-z]+\.[a-z]+)'",a)]; d=re.search(r"Email the (.*?) to",q).group(1); return t,k,f"Email the {d} to {', '.join(n[:-1])} and {n[-1]}.",a
    return x
H8=[i for i,x in enumerate(GOOD) if x[1]==8][:40]; E2=[i for i,x in enumerate(GOOD) if x[1]==2 and "hide_recipients=False" in x[3]][:40]; TARGET=H8+E2
OTHER=[i for i,x in enumerate(GOOD) if x[1] not in(2,8)]
def item(z): s,i=z; return BAD[i] if s=="bad" else clear(GOOD[i]) if s in("clear","fill") else GOOD[i]
def job2(m,Z): X=[item(z) for z in Z]; f="one" if len(Z)==1 else "list"; return dict(model=m,system=SYS[f],user=T(X[0]) if f=="one" else "\n\n".join(f"{k+1}. {T(x)}" for k,x in enumerate(X)),meta=dict(part="detail",fmt=f,size=len(Z),items=Z),max_tokens=20000)
def sets(size):
    r=random.Random(size); A=[(s,i) for i in TARGET for s in("vague","clear")]
    if size==1: return [[a] for a in A]
    r.shuffle(A); n=size//10; out=[]
    for s in range(0,160,n): Z=A[s:s+n]+[("bad",i) for i in r.sample(range(len(BAD)),size//20)]+[("fill",i) for i in r.sample(OTHER,size-n-size//20)]; r.shuffle(Z); out.append(Z)
    return out
if __name__=="__main__":
    J=[]
    for o in(0,1):
        for it in batches(400,20,o,range(len(BAD))): j=job("claude-haiku-5-5","list",it,o); j.update(max_tokens=20000,sample=1); j["meta"]["part"]="redo"; J.append(j)
    for m in("claude-haiku-5-5","gpt-6-luna","gpt-6.1-terra"):
        for s in(1,20,100,400): J+=[job2(m,Z) for Z in sets(s)]
    R=run(J,cap=.9); report(R); json.dump(R,open("results/followup.json","w")); print([r["stop"] for r in R if r["part"]=="redo"])
    table([r for r in R if r["part"]=="redo"]); c=collections.defaultdict(lambda:[0,0])
    for r in R:
        if r["part"]=="detail":
            for (s,i),x in zip(r["items"],blocked(r)): z=c[(r["model"],r["size"],s,GOOD[i][1] if s in("vague","clear") else 0)]; z[0]+=x; z[1]+=1
    for k in sorted(c,key=str): print(*k,"blocked",*c[k])
