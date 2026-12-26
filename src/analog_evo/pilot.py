"""Run OTA/PGA/BG analytic pilot; writes results/pilot_results.json."""
import json, pathlib
from .evolve import evolve
STARTS={
 "ota":({"ibias_uA":12,"ccomp_pF":0.5,"minput":8,"mcas":4},{"ibias_uA":2,"ccomp_pF":0.25,"minput":2,"mcas":2}),
 "pga":({"rf_ratio":1.01,"sw_w":1.0,"boost_v":0.0,"iref_uA":12.5},{"rf_ratio":0.0025,"sw_w":0.25,"boost_v":0.3,"iref_uA":2.5}),
 "bg":({"r_ratio":1.01,"trim_code":32,"c_nb_pF":0.0,"throttle_mohm":0.0},{"r_ratio":0.0025,"sw_w":0,"boost_v":0,"iref_uA":0} if False else {"r_ratio":0.0025,"trim_code":4,"c_nb_pF":1.0,"throttle_mohm":2.0}),
}
def main():
    results=[evolve(b,s,st,budget=80) for b,(s,st) in STARTS.items()]
    out=pathlib.Path(__file__).resolve().parents[2]/"results"/"pilot_results.json"
    out.parent.mkdir(exist_ok=True); out.write_text(json.dumps(results,indent=2)+"\n")
    for r in results: print(r["block"],r["status"],"evals",r["evals"],"params",r["params"],"violations",r["violations"])
if __name__=="__main__": main()
