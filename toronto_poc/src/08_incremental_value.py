"""
THE decision-relevant test: is there infrastructure signal in cyclist-collision
SEVERITY that survives *after* you already condition on the postcode/territory?

Why this is the right question (vs. steps 05/06): territory (postcode) rating
already absorbs realized infrastructure through average loss experience. So an
explicit infrastructure factor only earns its keep on what the territory term
MISSES -- the WITHIN-territory variation. This script decomposes the severity
signal into:
  * BETWEEN territories  -> what postcode rating already captures (redundant), and
  * WITHIN territory     -> residual signal a separate factor could add (the prize).

Design (cross-sectional, pricing-relevant): one row per cyclist collision.
  outcome  y = injurious (injury or fatal) vs property-damage-only  (0/1)
  treat    prot/paint = crash AT a lane that was already BUILT at crash time
           (nearest segment of that class, <=R m, OCC_YEAR >= INSTALLED)
  control  territory fixed effects = a spatial grid cell (proxy for FSA/postcode)

We compare the prot/paint coefficient POOLED (no territory control) vs WITH
territory fixed effects. If the coefficient barely moves -> infra carries signal
ORTHOGONAL to postcode -> a case to price it separately. If it collapses toward
zero -> postcode already absorbs it -> a separate factor is redundant.

Estimator: linear probability model (coefficients = injurious-share POINTS, so
they read directly against the step-05 "-14 pts" result), with territory fixed
effects via within-demeaning and CLUSTER-ROBUST SEs by territory. A logistic
spec with territory+year dummies is run at the headline scale as confirmation.

NOTE ON SELECTION: protected lanes are built on busy arterials with HIGHER
baseline severity, which biases the cross-sectional contrast AGAINST finding a
protective effect -> a surviving negative coefficient is conservative.

Territory unit: a metric grid. Ontario auto-insurance territories are FSA-based
(~2-3 km across in Toronto), so the ~2.5 km scale is the "postcode" headline; we
sweep coarse->fine to show the between->within gradient.
"""
import os
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import geo

DATA = geo.DATA
PROT = {"Cycle Track", "Bi-Directional Cycle Track", "Cycle Track - Contraflow"}
PAINT = {"Bike Lane", "Bike Lane - Contraflow", "Bike Lane - Buffered"}
R = 30.0


def load():
    net = geo.load_network(); attrs = net[5]
    df = pd.read_csv(os.path.join(DATA, "collisions_joined.csv"))
    infra = df.seg_idx.map(lambda i: attrs[int(i)]["INFRA"])
    inst = pd.to_numeric(df.seg_idx.map(lambda i: attrs[int(i)]["INSTALLED"]), errors="coerce")
    df["infra"], df["inst"] = infra, inst
    df["y"] = df.injury_fatal.astype(int)
    built = df.inst.notna() & (df.OCC_YEAR >= df.inst) & (df.dist_m <= R)
    df["prot"] = (built & df.infra.isin(PROT)).astype(int)
    df["paint"] = (built & df.infra.isin(PAINT)).astype(int)
    x, ym = geo.project(df.LONG_WGS84.values, df.LAT_WGS84.values)
    df["x"], df["ym"] = x, ym
    return df


def terr_id(df, cell):
    return (np.floor(df.x / cell).astype(int) * 100003
            + np.floor(df.ym / cell).astype(int))


def lpm(df, X_cols, fe=None):
    """OLS LPM; optional within-demean by `fe`; cluster-robust SE by fe (or HC1).
    Returns dict col -> (beta, se)."""
    y = df["y"].to_numpy(float)
    X = df[X_cols].to_numpy(float)
    if fe is not None:
        g = df.groupby(fe)
        y = y - g["y"].transform("mean").to_numpy()
        for j, c in enumerate(X_cols):
            X[:, j] = X[:, j] - g[c].transform("mean").to_numpy()
        groups = df[fe].to_numpy()
    else:
        X = np.column_stack([np.ones(len(df)), X])  # intercept when pooled
        X_cols = ["const"] + list(X_cols)
        groups = df.index.to_numpy()  # ~ heteroskedastic-robust (every obs its own cluster)
    XtX = X.T @ X
    XtXinv = np.linalg.inv(XtX)
    beta = XtXinv @ (X.T @ y)
    e = y - X @ beta
    meat = np.zeros((X.shape[1], X.shape[1]))
    order = np.argsort(groups, kind="stable")
    gs = groups[order]; Xs = X[order]; es = e[order]
    bounds = np.flatnonzero(np.r_[True, gs[1:] != gs[:-1], True])
    for a, b in zip(bounds[:-1], bounds[1:]):
        s = Xs[a:b].T @ es[a:b]
        meat += np.outer(s, s)
    V = XtXinv @ meat @ XtXinv
    se = np.sqrt(np.diag(V))
    return {c: (beta[i], se[i]) for i, c in enumerate(X_cols)}


def fmt(b, se):
    z = b / se if se else 0
    star = "***" if abs(z) > 2.576 else "**" if abs(z) > 1.96 else "*" if abs(z) > 1.645 else ""
    return f"{100*b:+5.1f} pts (SE {100*se:3.1f}, z={z:+.1f}){star}"


def main():
    df = load()
    n = len(df)
    base = df.loc[(df.prot == 0) & (df.paint == 0), "y"].mean()
    print("=" * 74)
    print("INCREMENTAL VALUE OF INFRASTRUCTURE, NET OF POSTCODE (territory)")
    print("=" * 74)
    print(f"n = {n:,} cyclist collisions | outcome = P(injurious)")
    print(f"  crashes at a BUILT protected lane: {int(df.prot.sum()):,};  painted: {int(df.paint.sum()):,}")
    print(f"  baseline injurious share (away from built bike infra): {100*base:.1f}%")
    print(f"  injurious share at built protected: {100*df.loc[df.prot==1,'y'].mean():.1f}%"
          f" | painted: {100*df.loc[df.paint==1,'y'].mean():.1f}%")

    # ---- headline scale (~FSA): full dummies + logit confirmation ----
    cell = 2500.0
    df["terr"] = terr_id(df, cell)
    nt = df.terr.nunique()
    print("\n" + "-" * 74)
    print(f"HEADLINE  territory = {cell/1000:.1f} km grid (~Ontario FSA scale), {nt} cells")
    print("-" * 74)
    pooled = lpm(df, ["prot", "paint"], fe=None)
    fe = lpm(df, ["prot", "paint"], fe="terr")
    print("LPM (injurious-share points):")
    for c in ["prot", "paint"]:
        bp, sp = pooled[c]; bf, sf = fe[c]
        surv = bf / bp if bp else float("nan")
        print(f"  {c:5}  POOLED {fmt(bp,sp)}   +TERRITORY FE {fmt(bf,sf)}"
              f"   surviving: {100*surv:3.0f}%")

    # logistic confirmation (territory + year dummies, cluster-robust)
    try:
        d2 = df.copy()
        d2["terr"] = d2["terr"].astype("category")
        d2["yr"] = d2["OCC_YEAR"].astype("category")
        m_pool = smf.logit("y ~ prot + paint", d2).fit(disp=0)
        m_fe = smf.logit("y ~ prot + paint + C(terr) + C(yr)", d2).fit(
            disp=0, maxiter=200, method="bfgs")
        print("\nLogit odds ratios (injurious):")
        for c in ["prot", "paint"]:
            orp = np.exp(m_pool.params[c]); orf = np.exp(m_fe.params[c])
            pp, pf = m_pool.pvalues[c], m_fe.pvalues[c]
            print(f"  {c:5}  POOLED OR {orp:.2f} (p={pp:.3f})"
                  f"   +TERR+YEAR FE OR {orf:.2f} (p={pf:.3f})")
    except Exception as ex:
        print(f"\n(logit FE skipped: {ex})")

    # ---- between vs within decomposition (protected) ----
    g = df.groupby("terr")
    tm = pd.DataFrame({"y": g.y.mean(), "prot": g.prot.mean(), "nobs": g.size()})
    tm = tm[tm.nobs >= 5]
    if len(tm) > 3 and tm.prot.std() > 0:
        bcov = np.cov(tm.prot, tm.y, aweights=tm.nobs)
        bbeta = bcov[0, 1] / bcov[0, 0]
        print(f"\nBetween-territory slope (what postcode rating already sees): "
              f"{100*bbeta:+.1f} pts per unit protected-share")
    print("  -> WITHIN coefficient above is the part a separate factor could ADD.")

    # ---- multi-scale sweep ----
    print("\n" + "-" * 74)
    print("SCALE SWEEP (protected-lane coefficient, LPM, cluster-robust by territory)")
    print("-" * 74)
    print(f"{'territory':>12} {'#cells':>7}   {'POOLED':>26}   {'+TERRITORY FE':>26}  surv")
    bp0 = pooled["prot"][0]
    for cell in (5000., 2500., 1500., 800., 400.):
        df["terr"] = terr_id(df, cell)
        ncell = df.terr.nunique()
        pf = lpm(df, ["prot", "paint"], fe=None)["prot"]
        ff = lpm(df, ["prot", "paint"], fe="terr")["prot"]
        surv = ff[0] / pf[0] if pf[0] else float("nan")
        tag = f"{cell/1000:.1f} km"
        print(f"{tag:>12} {ncell:>7}   {fmt(*pf):>26}   {fmt(*ff):>26}  {100*surv:3.0f}%")

    print("\nReading: 'surviving' = within-territory effect / pooled effect. ~100% means")
    print("postcode does NOT absorb the infra signal (price it separately); ~0% means it")
    print("does (redundant). As cells shrink toward a single street the effect must")
    print("mechanically attenuate -- the decision-relevant scale is FSA (~2.5 km).")


if __name__ == "__main__":
    main()
