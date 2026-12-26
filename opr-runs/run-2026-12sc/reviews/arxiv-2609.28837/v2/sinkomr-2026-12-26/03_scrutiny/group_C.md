# Group C: classical model

### C-01: EJ ≥ ρs ≫ Tc,Al over nearly all parameter space

**Claim (verbatim).** "In our arrays, EJ (T )/kB ≥ ρs (T ) ≫ Tc,Al > Tc,φ over nearly all of the experimental parameter space." (p. 8)

**Internal evidence.** Every curve in Figs. 2 and 3a falls to zero below Tc,Al, so ρs(T) is below Tc,Al over part of every sweep. Reanalysis [C-010] of (Vg, T) points with T < 1.9 K and ρs0 > 0.2 K: 47% have ρs above 1.9 K and 26% above 5.7 K. Of gate settings with ρs0 > 0.1 K, 78% have ρs0 > 1.9 K and 55% > 5.7 K.

**Literature.** Not needed.

**Authors' best reply.** The argument that thermal fluctuations are too weak does not rest on this sentence alone; the Monte Carlo (pp. 8–9) carries it, hence Minor.

**Alternatives.** Read with ρs0 in place of ρs(T), "greater than Tc,φ" holds for most gate settings, though "≫ Tc,Al" still does not.

**Standard practice.** P-12.

**Strongest reading.** At low temperature, ρs0 is well above Tc,φ for most gate settings. EJ(T) near Tc,φ is large only according to the model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3a; C-010
- **Would settle it:** Restate with ρs0 and give the fraction of the parameter space.
- **Summary:** ρs(T) is not far above Tc,Al over most of the measured (Vg,T) points.

### C-02: suppression beyond thermal phase fluctuations

**Claim (verbatim).** "the diamagnetic critical temperature Tc,φ is suppressed more strongly than can be explained solely by thermal phase fluctuations" (Abstract)

**Internal evidence.** With EJ(T) from Eqs. 1–3, the XY curves of Fig. 3c sit far above the data (≈1.8 K against ≈1.5 K at ρs0 = 18 K, and a factor of about 1.5 or more below ρs0 ≈ 3 K). At b = 200 nm peak, ρs(1.2 K) = 4.1 K against roughly 9 K for the XY curve. The exclusion is of thermal fluctuations acting on this EJ(T).

**Literature.** For diffusive S-N-S junctions the critical current is limited by the smaller of Δ and the Thouless energy [C-001]; longer junctions have a different EJ(T).

**Alternatives.** (i) A single-junction EJ(T) that falls faster than Eqs. 1–3 (intermediate or long junction, different induced-gap temperature dependence, inverse proximity). This needs no phase fluctuations. A-05 makes short junctions likely at peak density for small b; it does not cover low density or b = 400–500 nm. At equal ρs0 = 6 K the 400 and 500 nm arrays have Tc,φ 1.00 and 1.08 K against 1.14–1.21 K for the others (reanalysis), a weak hint confounded with cooldown. (ii) Spatial disorder: the paper cites that it does not change the shape qualitatively.

**Standard practice.** P-15: measure IcRN(T) of a single junction of the same wafer and length.

**Authors' best reply.** The text states the condition: "assuming a CPR resembling Eq. 1 and an induced gap resembling Eq. 2" (p. 9), and Methods (p. 15) argues for short junctions at Vg,peak. The abstract's sentence on thermal fluctuations omits the condition, and the short-junction argument does not cover all gate values.

**Strongest reading.** If EJ(T) has the short-junction form, thermal XY fluctuations are far too weak to produce the observed Tc,φ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1–3, Fig. 3, p. 8–9; C-001
- **Would settle it:** Measured EJ(T) or IcRN(T) of isolated junctions with the same b and gating.
- **Summary:** Holds given the assumed EJ(T), which is not measured.

### C-03: independent of γB

**Check.** Fig. S7 shows γB = 0, 2.75 and 4; the XY Tc,φ(ρs0) curves stay well above the data, and ρs0 bounds γB from above. Within the model family this holds; it is not a statement about other junction models.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds within Eqs. 1–3 for the values shown.

### C-04: inconsistent with standard junction models

**Claim (verbatim).** "These results are inconsistent with a classical XY description within standard junction models" (Abstract)

**Internal evidence.** One junction model is simulated: short junction, Eq. 1, with the induced gap of Eq. 2.

**Literature.** Long and intermediate diffusive junctions are standard and have their own EJ(T) [C-001]; they are not simulated.

**Alternatives.** As in C-02(i). The linear ρs0 ∝ σN seen below the peak (Fig. 3b) favours short-junction scaling at T → 0 for b = 200 and 300 nm, but does not fix the temperature dependence, and no transport exists for b = 500 nm.

**Standard practice.** P-15.

**Strongest reading.** Inconsistent with a classical XY model using the short-junction EJ(T) of Eqs. 1–3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1–5, Fig. S7; C-001
- **Would settle it:** XY simulations with measured or long-junction EJ(T), per array.
- **Summary:** Only the short-junction member of the standard models is tested.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
