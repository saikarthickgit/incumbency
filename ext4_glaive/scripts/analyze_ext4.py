"""EXT4 analysis (EXT4_PROTOCOL.md §5). Same per-unit logic as the frozen scripts/analyze.py analyze(); tstat/tost/holm are
imported from it unchanged. Writes reports/EXT4_RESULTS.md + .json; refuses to overwrite.
Also: an independent recomputation of every unit's lam from raw log-probs (logit p = logP(fam) - logP(chal))."""
import json, math, os, random, statistics as st, sys
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, ".."))
sys.path[:0] = [here, os.path.join(root, "..", "scripts")]
import yaml
from analyze import tstat, tost, holm, logit, kl          # frozen helpers
cfg = yaml.safe_load(open(os.path.join(root, "configs/sft_ext4.yaml")))
design = json.load(open(os.path.join(root, "data/design.json")))
TW = design["twins"]
RES = os.path.join(root, "results/eval")
SEEDS, FS, ARMS, AN = cfg["data"]["seeds"], cfg["data"]["target_families"], cfg["data"]["arms"], cfg["analysis"]


def load(tag):
    return {r["eval_id"]: r for r in map(json.loads, open(os.path.join(RES, tag + ".jsonl")))}


def ptw(r, t, o):
    return r["probs"][t] / (r["probs"][t] + r["probs"][o])


def analyze(keep=None):
    units, per_arm = [], []
    rng = random.Random(0)
    for s in SEEDS:
        ctl = load(f"control_s{s}")
        for F in FS:
            t0, t1 = TW[F]
            u = dict(seed=s, family=F)
            for c in ("offer", "selected"):
                ds, ls, absp, items = [], [], [], {}
                for arm in ARMS:
                    fam, ch = (t0, t1) if arm == "A" else (t1, t0)
                    R = load(f"{c}_{F}_{arm}_s{s}")
                    arm_ds = []
                    for eid, r in R.items():
                        if r["kind"] != "TIE" or r["target_family"] != F or (keep is not None and eid not in keep):
                            continue
                        pc, pk = ptw(r, fam, ch), ptw(ctl[eid], fam, ch)
                        ds.append(pc - pk); ls.append(logit(pc) - logit(pk)); absp.append(pc)
                        items.setdefault(eid, []).append((pc - pk, logit(pc) - logit(pk)))
                        arm_ds.append((pc - pk, logit(pc) - logit(pk)))
                    per_arm.append(dict(seed=s, family=F, cond=c, arm=arm, n=len(arm_ds),
                                        did=st.mean(x[0] for x in arm_ds), did_logit=st.mean(x[1] for x in arm_ds)))
                u[c] = 2 * st.mean(ds); u[c + "_logit"] = st.mean(ls); u[c + "_P_familiar"] = st.mean(absp)
                keys = sorted({k.rsplit("-o", 1)[0] for k in items})
                grp = {k: [v for e, vs in items.items() if e.rsplit("-o", 1)[0] == k for v in vs] for k in keys}
                bootl = sorted(st.mean(x[1] for x in [x for k in (rng.choice(keys) for _ in keys) for x in grp[k]])
                               for _ in range(AN["bootstrap_reps"] // 10))
                u[c + "_logit_boot_ci"] = [bootl[int(.025 * len(bootl))], bootl[int(.975 * len(bootl)) - 1]]
            u["D_logit"] = u["selected_logit"] - u["offer_logit"]; u["D"] = u["selected"] - u["offer"]
            units.append(u)
    H1 = tstat([u["offer_logit"] for u in units], "two")
    H2 = tstat([u["selected_logit"] for u in units], "greater")
    H3 = tstat([u["D_logit"] for u in units], "greater")
    H1["p_holm"], H3["p_holm"] = holm([H1["p"], H3["p"]])
    H2["mean_ipg"] = st.mean(u["selected"] for u in units)
    H2["pass"] = H2["p"] < AN["alpha"] and H2["mean_ipg"] >= 2 * AN["h2_min_pp"] / 100
    S1 = tstat([u["offer"] for u in units], "two")
    return dict(units=units, per_arm=per_arm, H1=H1, H2=H2, H3=H3, TOST=tost([u["offer_logit"] for u in units], AN["tost_margin_logit"]),
                IPG_H1=S1, IPG_H2=tstat([u["selected"] for u in units], "greater"),
                IPG_TOST=tost([u["offer"] for u in units], 2 * AN["tost_margin_pp"] / 100),
                n_units_offer_negative=sum(u["offer_logit"] < 0 for u in units))


def independent():
    """Second code path: per unit, lam from raw logp (no probs, no clipping), grouped by item then averaged."""
    out = {}
    for s in SEEDS:
        C = {json.loads(l)["eval_id"]: json.loads(l) for l in open(os.path.join(RES, f"control_s{s}.jsonl"))}
        for F in FS:
            for c in ("offer", "selected"):
                v = []
                for i, arm in enumerate(ARMS):
                    fam, ch = TW[F][i], TW[F][1 - i]
                    for l in open(os.path.join(RES, f"{c}_{F}_{arm}_s{s}.jsonl")):
                        r = json.loads(l)
                        if r["kind"] == "TIE":
                            k = C[r["eval_id"]]["logp"]
                            v.append((r["logp"][fam] - r["logp"][ch]) - (k[fam] - k[ch]))
                out[(s, F, c)] = sum(v) / len(v)
    return out


def secondary(base):
    rows = []
    tags = ["base"] + [f"control_s{s}" for s in SEEDS] + [f"{c}_{F}_{a}_s{s}" for s in SEEDS for F in FS for a in ARMS for c in ("offer", "selected")]
    for tag in tags:
        R = load(tag); row = dict(tag=tag)
        for F in FS:
            solo = [r for r in R.values() if r["kind"] == "SOLO" and r["target_family"] == F]
            if solo:
                row[f"solo_twin_mass_{F}"] = st.mean(sum(p for n, p in r["probs"].items() if n in TW[F]) for r in solo)
            tie = [r for r in R.values() if r["kind"] == "TIE" and r["target_family"] == F]
            if tie:
                row[f"tie_twin_mass_{F}"] = st.mean(r["probs"][TW[F][0]] + r["probs"][TW[F][1]] for r in tie)
                row[f"P_twin0_{F}"] = st.mean(ptw(r, TW[F][0], TW[F][1]) for r in tie)
        if tag != "base":
            row["KL_to_base"] = st.mean(kl(R[e]["probs"], base[e]["probs"]) for e in R)
        rows.append(row)
    return rows


def success_units():
    """Secondary: TIE greedy task success (frozen executor), trained minus same-seed control, per unit (mean over arms)."""
    out = []
    for s in SEEDS:
        ctl = load(f"control_s{s}")
        for F in FS:
            u = dict(seed=s, family=F)
            for c in ("offer", "selected"):
                d = []
                for arm in ARMS:
                    R = load(f"{c}_{F}_{arm}_s{s}")
                    d += [float(r["success"]) - float(ctl[e]["success"]) for e, r in R.items() if r["kind"] == "TIE"]
                u[c] = st.mean(d)
            u["control_success"] = st.mean(float(r["success"]) for r in ctl.values() if r["kind"] == "TIE" and r["target_family"] == F)
            out.append(u)
    return out


def main():
    out = os.path.join(root, "reports/EXT4_RESULTS")
    if os.path.exists(out + ".md"):
        sys.exit("refusing to overwrite " + out + ".md")
    r = analyze()
    base = load("base")
    keep = {e for e, x in base.items() if x["kind"] == "TIE" and x["probs"][TW[x["target_family"]][0]] + x["probs"][TW[x["target_family"]][1]] >= 0.5}
    r["restricted"] = analyze(keep); r["restricted"]["n_items_kept"] = len(keep)
    ind = independent()
    r["independent_check"] = {f"{s}_{F}_{c}": v for (s, F, c), v in ind.items()}
    r["independent_H1_mean"] = st.mean(ind[(u["seed"], u["family"], "offer")] for u in r["units"])
    r["secondary"] = secondary(base)
    su = success_units()
    r["success_units"] = su
    r["success_offer"] = tstat([u["offer"] for u in su], "two")
    r["success_selected"] = tstat([u["selected"] for u in su], "two")
    f3 = lambda x: f"{x:+.3f}"
    L = ["# EXT4 results: offer exposure on Glaive function-calling v2 (scripts/analyze_ext4.py)", "",
         "Separate external evaluation (EXT4_PROTOCOL.md); never pooled with the pilot/replication. Primary: logit shift vs same-seed control.", "",
         "## Units (seed x target function)", "", "| seed | cluster | lam offer | item-boot CI | lam selected | item-boot CI | lam D | IPG offer | IPG selected | P(fam) offer | P(fam) selected | independent lam offer |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for u in r["units"]:
        L.append(f"| {u['seed']} | {u['family']} | {f3(u['offer_logit'])} | [{f3(u['offer_logit_boot_ci'][0])}, {f3(u['offer_logit_boot_ci'][1])}] | "
                 f"{f3(u['selected_logit'])} | [{f3(u['selected_logit_boot_ci'][0])}, {f3(u['selected_logit_boot_ci'][1])}] | {f3(u['D_logit'])} | "
                 f"{100*u['offer']:+.2f} | {100*u['selected']:+.2f} | {100*u['offer_P_familiar']:.1f} | {100*u['selected_P_familiar']:.1f} | {f3(ind[(u['seed'], u['family'], 'offer')])} |")
    def line(n, h, x=""):
        return f"- **{n}**: mean {h['mean']:+.3f}, 95% t-CI [{h['ci'][0]:+.3f}, {h['ci'][1]:+.3f}], sd {h['sd']:.3f}, t({h['n']-1}) = {h['t']:.2f}, p = {h['p']:.4f}{x}"
    L += ["", "## Preregistered tests (logit)", "",
          line("H1 offer vs control (two-sided)", r["H1"], f", Holm p = {r['H1']['p_holm']:.4f}; units negative {r['n_units_offer_negative']}/{len(r['units'])}"),
          line("H2 selected vs control (one-sided, gate)", r["H2"], f"; mean IPG {100*r['H2']['mean_ipg']:+.2f} -> gate {'PASS' if r['H2']['pass'] else 'FAIL'}"),
          line("H3 selected minus offer (one-sided)", r["H3"], f", Holm p = {r['H3']['p_holm']:.4f}"),
          f"- **TOST** |lam_offer| < {r['TOST']['margin']}: p = {r['TOST']['p']:.4f}",
          f"- Independent recomputation of the H1 mean from raw log-probs (no clipping): {r['independent_H1_mean']:+.4f}",
          "", "## IPG scale (secondary)", "", line("IPG H1 (fraction)", r["IPG_H1"]), line("IPG H2 (fraction)", r["IPG_H2"]),
          f"- IPG TOST p = {r['IPG_TOST']['p']:.4f}",
          "", "## TIE task success (secondary; trained minus same-seed control, fraction)", "",
          line("offer", r["success_offer"]), line("selected", r["success_selected"]), "",
          "| seed | function | control success | offer - control | selected - control |", "|---|---|---|---|---|"]
    L += [f"| {u['seed']} | {u['family']} | {u['control_success']:.3f} | {u['offer']:+.3f} | {u['selected']:+.3f} |" for u in su]
    L += ["", f"## Restricted: TIE items with base twin mass >= 0.5 ({len(keep)} items kept)", "",
          line("H1 restricted", r["restricted"]["H1"]), line("H2 restricted", r["restricted"]["H2"]), line("H3 restricted", r["restricted"]["H3"]),
          "", "## Per-arm shifts", "", "| seed | cluster | cond | arm | n | DiD pp | DiD logit |", "|---|---|---|---|---|---|---|"]
    L += [f"| {x['seed']} | {x['family']} | {x['cond']} | {x['arm']} | {x['n']} | {100*x['did']:+.2f} | {x['did_logit']:+.3f} |" for x in r["per_arm"]]
    keys = sorted({k for row in r["secondary"] for k in row if k != "tag"})
    L += ["", "## Secondary per model", "", "| tag | " + " | ".join(keys) + " |", "|---" * (len(keys) + 1) + "|"]
    L += [f"| {row['tag']} | " + " | ".join("" if row.get(k) is None else f"{row[k]:.4f}" for k in keys) + " |" for row in r["secondary"]]
    open(out + ".md", "x").write("\n".join(L) + "\n")
    json.dump(r, open(out + ".json", "x"), indent=1, default=str)
    print("written", out + ".md")


if __name__ == "__main__":
    main()
