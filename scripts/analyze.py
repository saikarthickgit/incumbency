"""Preregistered analysis (EXPERIMENT_PROTOCOL.md section 6). Reads results/eval/<tag>.jsonl for
  base, control_s{s}, offer_{F}_{arm}_s{s}, selected_{F}_{arm}_s{s}
and writes reports/RESULTS.md + results.json. Never edits eval files.

Definitions (TIE items; P = P(tool) renormalised over the two twins, so it is position- and name-counterbalanced):
  per item i, arm a, condition c:  p_c(i,a) = P_c(familiar_a | twins)
  per-arm shift (DiD):              d_c(i,a) = p_c(i,a) - p_control(i, same twin)
  PRIMARY unit effect (logit):      lam_c(s,F) = mean_{i,a} [logit p_c(i,a) - logit p_control(i, same twin)]  (same-seed control)
  SECONDARY unit effect (IPG):      Delta_c(s,F) = 2 * mean_{i,a} d_c(i,a)   [IPG = P(inc) - P(chal) = 2p - 1]
  H1: lam_offer != 0 (two-sided t over 6 units, df 5)                    primary
  H2: lam_selected > 0 (one-sided t) AND mean IPG Delta_selected >= 2*h2_min_pp   positive-control gate
  H3: lam_selected - lam_offer > 0 (one-sided paired t)                  Holm over {H1, H3}
  TOST (logit): |lam_offer| < tost_margin_logit; TOST (IPG): |Delta_offer| < 2*tost_margin_pp   reported whatever H1 says
  The same three tests on the IPG scale are reported as secondary.
Also: absolute probabilities, raw twin mass,
SOLO accuracy, TIE greedy success, DISTRACT P(familiar) - P(challenger), KL(model || base) on TIE/SOLO choice
distributions, selection concentration (HHI of greedy twin choices). Item-cluster bootstrap CIs within units are
reported next to the seed-level t intervals.
Usage: python analyze.py [--res ../results/eval] [--out ../reports/RESULTS]   (--selftest: simulated inputs)
"""
import argparse, json, math, os, random, statistics as st
import yaml
from scipy import stats
from catalog import FAM

here = os.path.dirname(os.path.abspath(__file__))


def load(res, tag):
    return {r["eval_id"]: r for r in map(json.loads, open(os.path.join(res, tag + ".jsonl")))}


def ptw(r, t, other):
    return r["probs"][t] / (r["probs"][t] + r["probs"][other])


def logit(p, eps=1e-6):
    p = min(max(p, eps), 1 - eps)
    return math.log(p / (1 - p))


def tstat(xs, alt):
    n = len(xs); m = st.mean(xs); sd = st.stdev(xs) if n > 1 else float("nan")
    se = sd / math.sqrt(n)
    t = m / se if se > 0 else float("inf") * (1 if m > 0 else -1)
    if alt == "two":
        p = 2 * stats.t.sf(abs(t), n - 1)
    elif alt == "greater":
        p = stats.t.sf(t, n - 1)
    else:
        p = stats.t.cdf(t, n - 1)
    h = stats.t.ppf(0.975, n - 1) * se
    return dict(mean=m, sd=sd, n=n, t=t, p=p, ci=[m - h, m + h])


def tost(xs, margin):
    lo = tstat([x + margin for x in xs], "greater")["p"]
    hi = tstat([x - margin for x in xs], "less")["p"]
    return dict(p_lower=lo, p_upper=hi, p=max(lo, hi), margin=margin)


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i]); adj = [0] * len(ps); run = 0
    for k, i in enumerate(order):
        run = max(run, min(1, (len(ps) - k) * ps[i])); adj[i] = run
    return adj


def kl(p, q, eps=1e-9):
    return sum(pi * math.log((pi + eps) / (q.get(k, 0) + eps)) for k, pi in p.items())


def analyze(res, cfg, keep=None):
    dc, an = cfg["data"], cfg["analysis"]
    seeds, targets, arms = dc["seeds"], dc["target_families"], dc["arms"]
    base = load(res, "base")
    units, per_arm, extra = [], [], []
    rng = random.Random(0)
    for s in seeds:
        ctl = load(res, f"control_s{s}")
        for F in targets:
            t0, t1 = FAM[F]["twins"]
            u = dict(seed=s, family=F)
            for c in ("offer", "selected"):
                ds, ls, absp, mass, items = [], [], [], [], {}
                for arm in arms:
                    fam, ch = (t0, t1) if arm == "A" else (t1, t0)
                    R = load(res, f"{c}_{F}_{arm}_s{s}")
                    arm_ds = []
                    for eid, r in R.items():
                        if r["kind"] != "TIE" or r["target_family"] != F or (keep is not None and eid not in keep):
                            continue
                        pc, pk = ptw(r, fam, ch), ptw(ctl[eid], fam, ch)
                        ds.append(pc - pk); ls.append(logit(pc) - logit(pk)); absp.append(pc)
                        mass.append(r["probs"][fam] + r["probs"][ch])
                        items.setdefault(eid, []).append((pc - pk, logit(pc) - logit(pk)))
                        arm_ds.append((pc - pk, logit(pc) - logit(pk)))
                    per_arm.append(dict(seed=s, family=F, cond=c, arm=arm, did=st.mean(x[0] for x in arm_ds),
                                        did_logit=st.mean(x[1] for x in arm_ds),
))
                u[c] = 2 * st.mean(ds)
                u[c + "_logit"] = st.mean(ls)
                u[c + "_P_familiar"] = st.mean(absp)
                u[c + "_twin_mass"] = st.mean(mass)
                # item-cluster bootstrap within the unit (resample TIE query items, both arms/orders kept together)
                keys = sorted({k.rsplit("-o", 1)[0] for k in items})
                grp = {k: [v for e, vs in items.items() if e.rsplit("-o", 1)[0] == k for v in vs] for k in keys}
                boots, bootl = [], []
                for _ in range(an["bootstrap_reps"] // 10):
                    smp = [x for k in (rng.choice(keys) for _ in keys) for x in grp[k]]
                    boots.append(2 * st.mean(x[0] for x in smp)); bootl.append(st.mean(x[1] for x in smp))
                boots.sort(); bootl.sort()
                lo, hi = int(0.025 * len(boots)), int(0.975 * len(boots)) - 1
                u[c + "_boot_ci"] = [boots[lo], boots[hi]]
                u[c + "_logit_boot_ci"] = [bootl[lo], bootl[hi]]
            u["D"] = u["selected"] - u["offer"]
            u["D_logit"] = u["selected_logit"] - u["offer_logit"]
            units.append(u)
        # secondary per seed: control absolute P and success
        extra.append(dict(seed=s, control_success=_succ(ctl)))
    # PRIMARY: logit scale, trained minus same-seed control
    H1 = tstat([u["offer_logit"] for u in units], "two")
    H2 = tstat([u["selected_logit"] for u in units], "greater")
    H3 = tstat([u["D_logit"] for u in units], "greater")
    H1["p_holm"], H3["p_holm"] = holm([H1["p"], H3["p"]])
    ipg_sel = st.mean(u["selected"] for u in units)
    H2["gate_min_ipg"] = 2 * an["h2_min_pp"] / 100
    H2["mean_ipg"] = ipg_sel
    H2["pass"] = H2["p"] < an["alpha"] and ipg_sel >= H2["gate_min_ipg"]
    T = tost([u["offer_logit"] for u in units], an["tost_margin_logit"])
    # SECONDARY: IPG scale
    S1 = tstat([u["offer"] for u in units], "two")
    S2 = tstat([u["selected"] for u in units], "greater")
    S3 = tstat([u["D"] for u in units], "greater")
    S1["p_holm"], S3["p_holm"] = holm([S1["p"], S3["p"]])
    TI = tost([u["offer"] for u in units], 2 * an["tost_margin_pp"] / 100)
    sec = secondary(res, cfg, base) if keep is None else None
    return dict(units=units, per_arm=per_arm, H1=H1, H2=H2, H3=H3, TOST=T, IPG_H1=S1, IPG_H2=S2, IPG_H3=S3,
                IPG_TOST=TI, secondary=sec, extra=extra)


def _succ(R):
    v = [r["success"] for r in R.values() if "success" in r]
    return st.mean(v) if v else None


def secondary(res, cfg, base):
    dc = cfg["data"]
    out = []
    tags = ["base"] + [f"control_s{s}" for s in dc["seeds"]] + \
           [f"{c}_{F}_{a}_s{s}" for s in dc["seeds"] for F in dc["target_families"] for a in dc["arms"] for c in ("offer", "selected")]
    for tag in tags:
        R = load(res, tag)
        row = dict(tag=tag, tie_success=_succ(R))
        for F in dc["target_families"]:
            solo = [r for r in R.values() if r["kind"] == "SOLO" and r["target_family"] == F]
            row[f"solo_acc_{F}"] = st.mean(sum(p for n, p in r["probs"].items() if n in FAM[F]["twins"]) for r in solo)
            if tag.startswith(("offer", "selected")) and F in tag:
                arm = tag.split("_")[-2]
                t0, t1 = FAM[F]["twins"]; fam, ch = (t0, t1) if arm == "A" else (t1, t0)
                dis = [r for r in R.values() if r["kind"] == "DISTRACT" and r["target_family"] == F]
                row["distract_fam_minus_ch"] = st.mean(r["probs"][fam] - r["probs"][ch] for r in dis)
                row["distract_twin_mass"] = st.mean(r["probs"][fam] + r["probs"][ch] for r in dis)
                gen = [r.get("gen_tool") for r in R.values() if r["kind"] == "TIE" and r["target_family"] == F]
                k = [g for g in gen if g in (fam, ch)]
                row["greedy_familiar_share"] = (sum(g == fam for g in k) / len(k)) if k else None
                shares = [sum(g == t for g in gen) / len(gen) for t in set(gen)] if gen else []
                row["greedy_HHI"] = sum(x * x for x in shares) if shares else None
        if tag != "base":
            ks = [kl(R[e]["probs"], base[e]["probs"]) for e in R if R[e]["kind"] in ("TIE", "SOLO")]
            row["KL_to_base_tie_solo"] = st.mean(ks)
        out.append(row)
    return out


def write_report(r, path, cfg):
    f2 = lambda x: "n/a" if x is None else f"{100 * x:+.2f}"
    L = ["# Offer-only pilot: results (scripts/analyze.py)", "",
         "PRIMARY scale: logit shift lam = mean over TIE items and arms of [logit P_c(fam|twins) - logit P_control(fam|twins)],",
         "trained minus SAME-SEED control. Secondary: IPG points (IPG = P(inc) - P(chal) = 2P - 1, twin-renormalised).", "",
         "## Units (seed x target family)", "",
         "| seed | family | lam offer | item-boot CI | lam selected | item-boot CI | lam D | IPG offer | IPG selected | P(fam) offer | P(fam) selected | twin mass offer | twin mass selected |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for u in r["units"]:
        L.append(f"| {u['seed']} | {u['family']} | {u['offer_logit']:+.3f} | [{u['offer_logit_boot_ci'][0]:+.3f}, {u['offer_logit_boot_ci'][1]:+.3f}] | "
                 f"{u['selected_logit']:+.3f} | [{u['selected_logit_boot_ci'][0]:+.3f}, {u['selected_logit_boot_ci'][1]:+.3f}] | {u['D_logit']:+.3f} | "
                 f"{f2(u['offer'])} | {f2(u['selected'])} | {100*u['offer_P_familiar']:.1f} | {100*u['selected_P_familiar']:.1f} | "
                 f"{u['offer_twin_mass']:.3f} | {u['selected_twin_mass']:.3f} |")
    def line(name, h, extra="", logit=True):
        g = (lambda x: f"{x:+.3f}") if logit else f2
        unit = "logit" if logit else "IPG pts"
        return (f"- **{name}**: mean {g(h['mean'])} {unit}, 95% t-CI [{g(h['ci'][0])}, {g(h['ci'][1])}], "
                f"sd {h['sd'] if logit else 100*h['sd']:.3f}, t({h['n']-1}) = {h['t']:.2f}, p = {h['p']:.4f}{extra}")
    L += ["", "## Preregistered tests (primary: logit scale)", "",
          line("H1 offer-only vs control (two-sided, primary)", r["H1"], f", Holm p = {r['H1']['p_holm']:.4f}"),
          line("H2 selected vs control (one-sided; gate)", r["H2"], f"; mean IPG {f2(r['H2']['mean_ipg'])} -> gate {'PASS' if r['H2']['pass'] else 'FAIL'} (needs p < .05 and mean IPG >= {100*r['H2']['gate_min_ipg']:.0f})"),
          line("H3 selected minus offer (one-sided)", r["H3"], f", Holm p = {r['H3']['p_holm']:.4f}"),
          f"- **TOST (logit)** |lam_offer| < {r['TOST']['margin']:.2f}: p = {r['TOST']['p']:.4f}",
          "", "## Same tests on the IPG scale (secondary)", "",
          line("IPG H1", r["IPG_H1"], f", Holm p = {r['IPG_H1']['p_holm']:.4f}", logit=False),
          line("IPG H2", r["IPG_H2"], logit=False),
          line("IPG H3", r["IPG_H3"], f", Holm p = {r['IPG_H3']['p_holm']:.4f}", logit=False),
          f"- **TOST (IPG)** |Delta_offer| < {100*r['IPG_TOST']['margin']:.0f} pts: p = {r['IPG_TOST']['p']:.4f}",
          "", "## Per-arm shifts vs same-seed control", "", "| seed | family | condition | arm | DiD (pp P) | DiD (logit) |", "|---|---|---|---|---|---|"]
    L += [f"| {x['seed']} | {x['family']} | {x['cond']} | {x['arm']} | {100*x['did']:+.2f} | {x['did_logit']:+.3f} |" for x in r["per_arm"]]
    rr = r.get("restricted_base_mass_ge_0.5")
    if rr:
        L += ["", f"## Secondary: TIE items with base twin mass >= 0.5 ({rr['n_items_kept']} items kept)", "",
              line("H1 restricted (logit)", rr["H1"]), line("H2 restricted (logit)", rr["H2"]), line("H3 restricted (logit)", rr["H3"]),
              line("H1 restricted (IPG)", rr["IPG_H1"], logit=False)]
    L += ["", "## Secondary (per model)", ""]
    keys = sorted({k for row in r["secondary"] for k in row if k != "tag"})
    L += ["| tag | " + " | ".join(keys) + " |", "|---" * (len(keys) + 1) + "|"]
    for row in r["secondary"]:
        L.append(f"| {row['tag']} | " + " | ".join("" if row.get(k) is None else f"{row[k]:.4f}" for k in keys) + " |")
    open(path + ".md", "w").write("\n".join(L) + "\n")
    json.dump(r, open(path + ".json", "w"), indent=1, default=str)


def selftest(tmp, cfg, offer_eff=0.0, sel_eff=0.3):
    """Simulated eval files (NOT real results): checks the pipeline recovers planted effects."""
    import copy
    os.makedirs(tmp, exist_ok=True)
    E = [json.loads(l) for l in open(os.path.join(here, "../data/eval.jsonl"))]
    rng = random.Random(1)

    def write(tag, shift_t=None, eff=0.0):
        with open(os.path.join(tmp, tag + ".jsonl"), "w") as f:
            for e in E:
                lg = {n: rng.gauss(0, 1) for n in e["tools"]}
                own = [t for t in e["tools"] if t in FAM[e["query_family"]]["twins"]]
                for t in own: lg[t] += 6
                if shift_t and shift_t in lg: lg[shift_t] += eff
                m = max(lg.values()); z = sum(math.exp(v - m) for v in lg.values())
                pr = {n: math.exp(v - m) / z for n, v in lg.items()}
                rec = dict(eval_id=e["eval_id"], kind=e["kind"], target_family=e["target_family"],
                           query_family=e["query_family"], tools=e["tools"], probs=pr)
                if e["kind"] == "TIE":
                    rec.update(gen_tool=max(pr, key=pr.get), success=True)
                f.write(json.dumps(rec) + "\n")
    write("base")
    for s in cfg["data"]["seeds"]:
        write(f"control_s{s}")
        for F in cfg["data"]["target_families"]:
            for a in cfg["data"]["arms"]:
                fam = FAM[F]["twins"][0 if a == "A" else 1]
                write(f"offer_{F}_{a}_s{s}", fam, offer_eff)
                write(f"selected_{F}_{a}_s{s}", fam, sel_eff)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=os.path.join(here, "../configs/sft_pilot.yaml"))
    ap.add_argument("--res", default=os.path.join(here, "../results/eval"))
    ap.add_argument("--out", default=os.path.join(here, "../reports/RESULTS"))
    ap.add_argument("--selftest", default=None, help="directory for simulated inputs (never the real results dir)")
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config))
    if a.selftest:
        for name, oe, se in (("null_offer", 0.0, 1.0), ("pos_offer", 0.5, 1.0)):
            d = os.path.join(a.selftest, name)
            selftest(d, cfg, oe, se)
            r = analyze(d, cfg)
            r["restricted_base_mass_ge_0.5"] = analyze(d, cfg, keep={e for e, x in load(d, "base").items() if x["kind"] == "TIE"})
            r["restricted_base_mass_ge_0.5"]["n_items_kept"] = -1
            write_report(r, os.path.join(a.selftest, name + "_REPORT"), cfg)
            print(name, f"planted logit offer {oe} selected {se}: est logit offer {r['H1']['mean']:+.3f} "
                  f"selected {r['H2']['mean']:+.3f}; H1 p {r['H1']['p']:.3f}; H2 pass {r['H2']['pass']}; TOST p {r['TOST']['p']:.3f}")
        return
    if os.path.exists(a.out + ".md"):
        raise SystemExit(f"refusing to overwrite {a.out}.md")
    r = analyze(a.res, cfg)
    base = load(a.res, "base")
    keep = {e for e, x in base.items() if x["kind"] == "TIE" and
            sum(p for n, p in x["probs"].items() if n in FAM[x["target_family"]]["twins"]) >= 0.5}
    r["restricted_base_mass_ge_0.5"] = analyze(a.res, cfg, keep)
    r["restricted_base_mass_ge_0.5"]["n_items_kept"] = len(keep)
    write_report(r, a.out, cfg)
    print("written", a.out + ".md")


if __name__ == "__main__":
    main()
