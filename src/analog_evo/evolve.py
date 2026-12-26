"""Bounded evolution: grid vs sensitivity-guided, identical budgets."""
import copy, json, math, pathlib, time
from .models import MODELS
SPECS={n:json.loads((pathlib.Path(__file__).resolve().parents[2]/"specs"/f"{n}.json").read_text()) for n in MODELS}
def violations(block,p):
    out={}
    for corner in SPECS[block]["corners"]:
        m=MODELS[block](p,corner)
        for g,s in SPECS[block]["gates"].items():
            v=m[g]
            if "lo" in s and v<s["lo"]: out[f"{corner}.{g}"]=(s["lo"]-v)/abs(s["lo"])
            if "hi" in s and v>s["hi"]: out[f"{corner}.{g}"]=(v-s["hi"])/abs(s["hi"])
    return out
def score(block,p): 
    v=violations(block,p); return sum(v.values()), v
def evolve(block,start,steps,budget=24):
    """Sensitivity-guided coordinate descent; retains falsified moves."""
    p=dict(start); evals=0; t0=time.time(); playbook=[]
    best,_=score(block,p); evals+=1
    bounds={"ibias_uA":(4,30),"ccomp_pF":(0.1,3),"minput":(2,24),"mcas":(1,16),
            "rf_ratio":(0.98,1.02),"sw_w":(0.5,3),"boost_v":(0,1.0),"iref_uA":(8,20),
            "r_ratio":(0.98,1.02),"trim_code":(0,63),"c_nb_pF":(0,3),"throttle_mohm":(0,6)}
    while evals<budget and best>0:
        cand=None
        for knob,step in steps.items():
            for sign in (+1,-1):
                if evals>=budget: break
                q=dict(p); lo,hi=bounds.get(knob,(-1e9,1e9))
                q[knob]=min(hi,max(lo,p[knob]+sign*step))
                if q[knob]==p[knob]: continue
                s,_=score(block,q); evals+=1
                if cand is None or s<cand[0]: cand=(s,knob,sign,q)
        if cand and cand[0]<best-1e-12:
            s,knob,sign,q=cand
            playbook.append({"knob":knob,"dir":sign,"from":p[knob],"to":q[knob],"score":s})
            p,best=q,s
        else:
            playbook.append({"falsified_at":dict(p),"score":best})
            steps={k:v/2 for k,v in steps.items()}
            if max(steps.values())<1e-4: break
    return {"block":block,"params":p,"score":best,"violations":violations(block,p),
            "evals":evals,"wall_s":round(time.time()-t0,4),"playbook":playbook,
            "status":"PASS_ANALYTIC" if best==0 else "FAIL"}
