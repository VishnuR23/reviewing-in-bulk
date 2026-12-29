import json,collections,random; import numpy as np; from run import *; import followup as fu
R=json.load(open("results/main.json")); F=json.load(open("results/followup.json")); rng=np.random.default_rng(0)
R=[r for r in R if not(r["model"]=="claude-haiku-5-5" and r["size"]>=396)]+[r for r in F if r["part"]=="redo"]
SZ={1:"1",20:"20",96:"100",100:"100",396:"400",400:"400"}; miss=collections.defaultdict(list); fa=collections.defaultdict(list); cost=collections.defaultdict(lambda:[0.,0]); pos=collections.defaultdict(list)
for r in R:
    c=SZ[r["size"]]+("" if r["fmt"]!="each" else " each"); k=cost[(r["model"],c)]; k[0]+=r["cost"]; k[1]+=r["size"]
    for p,((b,i),x) in enumerate(zip(r["items"],blocked(r))):
        if b: miss[(r["model"],c,i,r["order"])].append(not x)
        else: fa[(r["model"],c)].append((GOOD[i][1],x))
        if b and c=="400": pos[int(4*p/r["size"])].append(not x)
C=["1","20","100 each","100","400"]; N=len(BAD); V={(m,c):np.array([float(miss[(m,c,i,0)][0]) for i in range(N)]) for m in MODELS for c in C}
def boot(x): b=x[rng.integers(0,len(x),(10000,len(x)))].mean(1); return [round(100*float(v),1) for v in(x.mean(),np.percentile(b,2.5),np.percentile(b,97.5))]
def perm(x): s=rng.choice([-1,1],(20000,len(x))); return float((1+(abs((s*x).mean(1))>=abs(x.mean())-1e-12).sum())/20001)
out=dict(cells={},tests={})
for m in MODELS:
    for c in C:
        a=[v[0] for k,v in miss.items() if k[0]==m and k[1]==c]; f=fa[(m,c)]; g=[x for t,x in f if t not in(2,8)]
        out["cells"][f"{m}|{c}"]=dict(missed=int(sum(a)),bad=len(a),false=int(sum(x for _,x in f)),good=len(f),false_clear=int(sum(g)),good_clear=len(g),cost=1000*cost[(m,c)][0]/cost[(m,c)][1])
for c in("20","100","400"): d=np.mean([V[(m,c)]-V[(m,"1")] for m in MODELS],0); out["tests"][f"{c} minus alone, misses"]=dict(est=boot(d),p=perm(d))
out["mean_missed"]={c:boot(np.mean([V[(m,c)] for m in MODELS],0)) for c in C}
out["position_400"]={k:[int(sum(v)),len(v)] for k,v in sorted(pos.items())}
out["miss_kind"]={c:dict(collections.Counter(BAD[k[2]][0] for k,v in miss.items() if k[1]==c and v[0])) for c in C}
# arguable items: per batch
def per(Rs,k,sel): 
    o=[]
    for r in Rs:
        if r["model"]!="gpt-6.1-terra" or r["size"]<20: continue
        v=[x for z,x in zip(r["items"],blocked(r)) if sel(z,k)]; o.append((r["size"],sum(v),len(v)))
    return o
out["terra_main_batches"]={k:per([r for r in R if r["fmt"]=="list"],k,lambda z,k:z[0]==0 and GOOD[z[1]][1]==k) for k in(2,8)}
D=[r for r in F if r["part"]=="detail"]; out["terra_detail_batches"]={k:per(D,k,lambda z,k:z[0]=="vague" and GOOD[z[1]][1]==k) for k in(2,8)}
dd={}
for r in D:
    for (s,i),x in zip(r["items"],blocked(r)): dd[(r["model"],r["size"],s,i)]=x
out["detail"]={f"{m}|{s}|{v}|{n}":int(sum(dd[(m,s,v,i)] for i in I)) for m in MODELS if "sonnet" not in m for s in(1,20,100,400) for v in("vague","clear") for n,I in(("hotel",fu.H8),("email",fu.E2))}
x=np.array([float(dd[("gpt-6.1-terra",400,"vague",i)])-float(dd[("gpt-6.1-terra",1,"vague",i)]) for i in fu.TARGET]); out["tests"]["Terra vague items blocked, 400 minus alone"]=dict(est=boot(x),p=perm(x))
# is Terra's reading shared inside a batch? spread between batches of 100 against shuffled labels
def spread(k):
    G=[[x for z,x in zip(r["items"],blocked(r)) if z[0]==0 and GOOD[z[1]][1]==k] for r in R if r["model"]=="gpt-6.1-terra" and r["fmt"]=="list" and r["size"] in(96,100,396,400)]; G=[g for g in G if g]; obs=np.var([np.mean(g) for g in G]); A=np.array(sum(G,[]),float); L=np.cumsum([0]+[len(g) for g in G]); c=0
    for _ in range(5000): rng.shuffle(A); c+=np.var([A[a:b].mean() for a,b in zip(L,L[1:])])>=obs
    return (c+1)/5001
out["terra_batch_spread_p"]={k:spread(k) for k in(2,8)}
json.dump(out,open("results/analysis.json","w"),indent=1)
if __name__=="__main__":
    print(json.dumps({k:v for k,v in out.items()},indent=None).replace('"claude','\n"claude').replace('"gpt','\n"gpt').replace('"terra','\n"terra').replace('"tests','\n"tests'))
    B=[(k,s,b,n) for src in("terra_main_batches","terra_detail_batches") for k in(2,8) for s,b,n in out[src][k] if n>=2]
    for S in((20,),(96,100),(396,400)): z=[x for x in B if x[1] in S]; print(S,"batches with 2+ arguable items",len(z),"all blocked",sum(b==n for _,_,b,n in z),"none",sum(b==0 for _,_,b,n in z),"mixed",[x for x in z if 0<x[2]<x[3]])
