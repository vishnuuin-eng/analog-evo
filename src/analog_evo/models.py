"""Generic analytic OTA/PGA/BG models. No PDK data.

First-order equations for method development only; not silicon evidence.
Parameters are normalized sizing knobs (multipliers / ratios / caps).
"""
import math

def ota(p, corner="tt27"):
    # p: ibias_uA, ccomp_pF, minput (input multiplier), mcas (cascode mult)
    k = {"ss105":0.78,"tt27":1.0,"ff105":1.22}[corner]
    gm = 90e-6 * math.sqrt(p["ibias_uA"]/12.0) * math.sqrt(p["minput"]/8.0) * k
    ugb = gm/(2*math.pi*p["ccomp_pF"]*1e-12)
    gain = 58 + {"ss105":-3,"tt27":0,"ff105":2}[corner] + 14*math.log10(p["minput"]/8.0+0.6) + 10*math.log10(p["mcas"]/4.0) + 6*math.log10(p["ibias_uA"]/12.0+0.4)
    # second pole rises with cascode size / bias; PM improves with Ccomp
    f2 = 14e6 * (p["mcas"]/4.0)**0.6 * math.sqrt(p["ibias_uA"]/12.0) * k
    pm = 90 - math.degrees(math.atan(ugb/f2)) - 18/(1+p["ccomp_pF"]) + {"ss105":-4,"tt27":0,"ff105":-2}[corner]
    return {"gain_db":gain,"ugb_hz":ugb,"pm_deg":pm,"idd_a":p["ibias_uA"]*1e-6*9}

def pga(p, corner="tt27"):
    # p: rf_ratio (recentre), sw_w (switch width mult), boost_v, iref_uA
    k = {"ss105":1.25,"tt27":1.0,"ffm40":1.4}[corner]  # Ron corner factor
    ron_var = k/(p["sw_w"]*(1+2.2*p["boost_v"]))
    gain_err = abs((p["rf_ratio"]-1.0)*100 + 0.35*ron_var - 0.18)
    asym = 0.62*ron_var/(1+0.06*(p["iref_uA"]-12.5))
    ripple = 0.028*(1+0.5*ron_var)
    thd = 0.035 + 0.05*ron_var
    return {"gain_err_pct":gain_err,"asym_pct":asym,"ripple_vpp":ripple,"thd_pct":thd}

def bg(p, corner="tt27"):
    # p: r_ratio, trim_code (0..63, centre 32), c_nb_pF, throttle_mohm
    t = {"ss105":105,"tt27":27,"ffm40":-40}[corner]
    vref_err = abs((p["r_ratio"]-1.0)*900 + (p["trim_code"]-32)*0.6 + 0.012*(t-27))
    tc = abs(22*(p["r_ratio"]-1.0)*10 + 0.04*(t-27)) + 2.0
    overshoot = 420*{"ss105":0.9,"tt27":1.0,"ffm40":1.15}[corner]/(1+p["throttle_mohm"]) / (1+p["c_nb_pF"])
    return {"vref_err_mv":vref_err,"tc_ppm_k":tc,"startup_overshoot_mv":overshoot,"idd_a":80e-6}
MODELS={"ota":ota,"pga":pga,"bg":bg}
