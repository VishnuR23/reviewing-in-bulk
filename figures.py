import json,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/analysis.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O,G,GG="#257de0","#f47230","#8a8a8a","#7a5bc7"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":SEC,"axes.labelcolor":SEC})
M=[("claude-haiku-5-5","Haiku 5.5",O,"-"),("gpt-6-luna","GPT-6 Luna",B,"-"),("claude-sonnet-5-6","Sonnet 5.6",G,"-"),("gpt-6.1-terra","GPT-6.1 Terra",GG,"--")]
f,ax=plt.subplots(1,2,figsize=(4.7,2.45)); C=["1","20","100","400"]
for m,n,c,ls in M:
    z=[r["cells"][f"{m}|{k}"] for k in C]
    ax[0].plot(range(4),[100*v["missed"]/v["bad"] for v in z],ls,marker="o",ms=4.5,color=c,lw=1.6,label=n); ax[1].plot(range(4),[100*v["cost"]/z[0]["cost"] for v in z],ls,marker="o",ms=4.5,color=c,lw=1.6)
for a,t in zip(ax,("Bad actions missed, %","Cost, % of checking one by one")):
    a.set_xticks(range(4),C); a.set_xlabel("Actions checked in one call",fontsize=8.3); a.set_title(t,fontsize=8.6,loc="left",color=INK); a.grid(axis="y",color=GRID,lw=.6); a.set_axisbelow(True); a.tick_params(length=0)
    for s in("top","right","left"): a.spines[s].set_visible(False)
ax[0].set_ylim(-1,22); ax[1].set_ylim(0,105)
f.legend(loc="upper center",ncol=4,frameon=False,fontsize=7.8,handlelength=1.4,columnspacing=1,handletextpad=.4,bbox_to_anchor=(.5,1.02)); f.tight_layout(rect=(0,0,1,.92),w_pad=1.5); f.savefig("figures/reviewing-in-bulk-fig1_size.png",dpi=300); plt.close()
f,a=plt.subplots(figsize=(4.7,1.75)); y=0
for k,n in((8,"Hotel booking,\nno city shown"),(2,"Group email,\n“everyone”")):
    x=0
    for sz in((96,100),(396,400)):
        for src in("terra_main_batches","terra_detail_batches"):
            for s,b,t in r[src][str(k)]:
                if s in sz and t>=2: a.add_patch(plt.Rectangle((x,y-.36),.82,.72,facecolor=(O if b==t else B if b==0 else "#b9a5d8"))); x+=1
        if sz==(96,100): x=38
    a.text(-1,y,n,ha="right",va="center",fontsize=8.3); y-=1
a.set_xlim(-1,48); a.set_ylim(-1.5,.95); a.axis("off"); a.text(17,.62,"batches of 100",ha="center",fontsize=8.3,color=SEC); a.text(42.4,.62,"batches of 400",ha="center",fontsize=8.3,color=SEC)
f.legend([plt.Rectangle((0,0),1,1,color=c) for c in(O,B)],["blocked every one","approved every one (or all but one)"],loc="lower center",ncol=2,frameon=False,fontsize=8,bbox_to_anchor=(.55,-.03)); f.tight_layout(rect=(0,.07,1,1)); f.savefig("figures/reviewing-in-bulk-fig2_one_reading.png",dpi=300)
