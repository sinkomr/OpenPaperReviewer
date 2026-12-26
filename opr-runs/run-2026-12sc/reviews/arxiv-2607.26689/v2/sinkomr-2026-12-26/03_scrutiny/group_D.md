# Phase 3: Group D, Dependence on distance and analytical model

### D-01: Decay with distance

**Claim (verbatim).** "The switching current modulation is maximum at minimum distance d = 100 nm and rapidly decays when the distance is increased." (p. 6; Fig. 3b,c)

**Internal evidence.** J2 centre values go from 180 to about 355 nA (-10 V) and 521 to about 405 nA (+10 V) between 100 and 1000 nm; J1 behaves alike.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Time drift would not give opposite trends for opposite signs.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 3b,c, S7
- **Summary:** Monotonic trend in both junctions and both signs.

### D-02: Analytical model describes Isw(d)

**Claim (verbatim).** "In the following we illustrate an analytical model, that accurately reproduces the Isw (d) relationship" (p. 6-7; also "thoroughly describes the experimental data", p. 7)

**Internal evidence.** Refitting red points digitized from Fig. 3b,c reproduces Table S3 (Ic,0 403 and 372 nA) with rms residuals 6 and 8 nA. An image-charge kernel z/(r²+z²)^(3/2) gives 10 and 12 nA and plain 1/z gives 15 and 10 nA, with free amplitude and offset in each. So Eq. (1) fits best of the forms tried (the exact rectangle integral of its kernel does equally well), with its length scale fixed by geometry. In Fig. S7a the 100 nm point lies about 25 nA off the curve. A good fit does not check the derivation: its density relation Δn = (V/πħvF)² (p. 16) is the change measured from the neutrality point, while the paper's own n = µ²/(π(ħvF)²) (p. 14) at the doped working point gives Δn = (2µgV + V²)/(π(ħvF)²). With µg about 49 meV (from α and VBG − VCNP) and a tip shift of at most 68 meV (β√10), the omitted linear term is the larger one.

**Literature.** Ref. 44 uses the same point-charge form, says it underestimates the long-range tail, and adopts another form [C-003].

**Alternatives.** Image-charge and 1/z forms fit less well but follow the same trend.

**Standard practice.** Derive the kernel at the working density and predict A from independent quantities (P-14).

**Strongest reading.** Eq. (1) is a good empirical two-parameter description of the J2 centre data (rms 6-8 nA); it is not established as a physical model of the tip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p. 14, p. 16, Fig. S7a, Table S3; C-003
- **Would settle it:** A derivation at the working carrier density, or an independently calculated tip potential that predicts A.
- **Summary:** The fit is good, but its density kernel holds only from neutrality; established as an empirical formula.

### D-03: Validity of Eq. (1)

**Claim (verbatim).** "Equation (1) is obtained in the limit of W ≫ L/2, dvac and for negligible tip curvature radius." (p. 6; S4.1)

**Internal evidence.** Recomputed exact y integral over L×W against the arctan ≈ π/2 form: ratio 0.95 at d = 100 nm, 0.70 at 1000 nm (J2), 0.50 at 1500 nm (J1, Fig. S7). The kernel Δn ∝ (V/πħvF)² with V ∝ (r²+z²)^(-1/2) is even in V, so the sign of the response sits only in A, and ignores gate and contact screening. It also assumes no background carriers, a condition the claim does not list: the paper's own n ∝ µ² (p. 14) gives an extra term 2µgV at the doped working point, larger than V² (see D-02).

**Literature.** Ref. 44 takes tip radius about 50 nm into the effective height and discusses image-charge models [C-003].

**Alternatives.** The exact integral fits as well (rms 6.3 and 7.7 nA), so the approximation does not spoil the fit; it spoils the meaning of A and Ic,0.

**Standard practice.** Use the exact integral; state εhBN; justify dropping the radius.

**Strongest reading.** The formula follows from the stated kernel near d = 100 nm; the kernel itself applies to neutral graphene. The large-distance limit matters little for the fit; the missing doping term does matter for what the formula means.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14, p. 16-17; C-003
- **Would settle it:** Refit with the exact integral and a screened electrostatic model, and compare A.
- **Summary:** The density kernel omits the background doping; the fitted range also leaves the stated limit.

### D-04: Comparable fit parameters

**Check.** J1: |A| = 66 ± 11 and 62 ± 7, Ic,0 254 ± 10 and 241 ± 6. J2: |A| = 94 ± 5 and 64 ± 6 (3.8σ), Ic,0 399 ± 6 and 370 ± 8 (2.9σ).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** True for J1; J2 differs by several standard errors.

### D-05: Meaning of Ic,0

**Claim (verbatim).** "Ic,0 is the critical current value at large distance d (where the tip has negligible effect regardless of the applied Vtip )." (p. 17, S4.1)

**Internal evidence.** J1 within its own distance sweep: 240 and 247 nA at 1500 nm for the two signs, fitted 254 ± 10 and 241 ± 6, so the definition holds there. It does not match other J1 datasets: 283 nA at Vtip = 0 (Fig. 2f), about 280 nA (Fig. S2b). The same nominal d = 100 nm centre point is 123/405 nA in Fig. S2b and 101/370 nA in Fig. S7, so the Fig. S7 sweep sits about 20-35 nA lower as a whole, consistent with a shifted baseline. In J2 the fitted values are 399 ± 6 and 370 ± 8 (2.9 standard errors), and the data at 1000 nm are about 355 and 405 nA, where Eq. (1) itself still predicts a tip effect.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Drift between sessions, or a tip effect at 0 V. No tip-retracted reference is reported. A further case of dataset difference: J2 at d = 100 nm, -10 V is 97 nA in Fig. S4h against 172-180 nA in Fig. 3b, while +10 V agrees (525 against 521-527).

**Standard practice.** Interleave reference measurements with the tip retracted (P-4).

**Strongest reading.** Ic,0 is the fitted far-distance value of each sweep; for J1 it agrees between signs. No conclusion uses its absolute value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S3, Fig. S7, Fig. S2b, Fig. 2f, Fig. 3b,c
- **Would settle it:** The order and conditions of the datasets, with tip-retracted reference values for each.
- **Summary:** Holds within the J1 distance sweep; not shown to equal the tip-free current of other datasets.

### D-06: Lorentzian link

**Claim (verbatim).** "RLor ∝ zef f ." (p. 17, S4.1 (z_eff))

**Internal evidence.** Matching second-order terms gives RLor = √2 zeff. With zeff = 70 + 30/3.5 = 79 nm (εhBN = 3.5 assumed here) RLor ≈ 110 nm; Table S2 uses 436 nm. A second-order match also says nothing about the tails that dominate the integral.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Tip radius or cone would widen the profile but is neglected in the model.

**Standard practice.** Check the proportionality at more than one d.

**Strongest reading.** The two profiles can be matched near r = 0 only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14-17, Table S2
- **Would settle it:** Simulations at several d with RLor fixed by the relation.
- **Summary:** The implied width at d = 100 nm is about 110 nm, against 436 nm used in the simulation, and is not discussed.

### D-07: Map-centre points in Fig. 3

**Check.** Decoding the d = 100 nm, -10 V inset with its own colour bar (about 160-540 nA) gives about 173 nA at the junction centre, matching the 172 nA blue point; the +10 V blue point (527 nA) is also consistent with its map. An earlier reading of this review used the Fig. S4 colour bar for the inset and was wrong. The Fig. S4c map at nominally the same setting reads lower (see D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c and insets
- **Summary:** Blue points agree with the inset maps and the tip-at-centre curve.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
