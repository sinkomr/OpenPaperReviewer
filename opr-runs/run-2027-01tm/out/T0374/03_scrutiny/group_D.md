# 03 Scrutiny, group D: Continuum model and exact diagonalization

### D-01: CFL-like manifold without B-layer potential

**Check.** Fig. 3h shows six low states (two at each M point, split by about 0.7 meV, next level about 0.6 meV higher). The splitting is comparable to the gap, but a CFL at this angle agrees with [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h; C-003
- **Summary:** A CFL at half filling near 3.7° is what independent ED finds.

### D-02: B-layer potential gives C = 1 TEC-like ground state

**Claim (verbatim).** "inclusion of the B-layer potential results in a quasi-fourfold degenerate ground state with a many-body Chern number C= 1, consistent with a TEC" (Abstract; p.7; Fig. 3h; ED Fig. 8a-d)

**Internal evidence.** ED Fig. 8a-d gives a total Berry phase of one for the states at momenta 0, 7, 14, 21, which ED Fig. 8e places at Γ and the three M points. No density structure factor, pair correlation, spin-polarization check, second cluster or V_B scan is shown. V_B = 1 meV appears only in captions.

**Literature.** [C-003] finds the same Γ + 3M manifold at ν = 1/2 for θ of about 4-5° and identifies it as a 2×2 charge-ordered QAH crystal using S(q) and g(r) on several cluster sizes.

**Alternatives.** A level crossing near the CFL-crystal boundary that depends on band dispersion as much as on wavefunctions; [C-003] places that boundary near 4.0° without any B layer.

**Standard practice.** S(q) or g(r), a second cluster and a parameter scan (P-26, P-27). The word TEC needs the first. (P-26, P-27)

**Defence pass.** The claim says only "consistent with a TEC" (abstract; p.7). Fig. 3h and its caption give the cluster and V_B, and ED Fig. 8a-e give C = 1 summed over momenta Γ and three M, the manifold [C-003] identifies as a 2×2 crystal. S(q), a second cluster and a V_B scan would strengthen it and are noted, but the claim as written does not assert that charge order was shown.

**Strongest reading.** For one parameter set on one 28-site cluster, adding V_B changes the low manifold to four states with total C = 1, consistent with a 2×2 crystal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h; ED Fig. 8; C-003
- **Summary:** The fourfold C = 1 manifold at Γ and three M points is consistent with a crystal; charge order and robustness are not tested.

### D-03: V_B degrades the trace condition

**Claim (verbatim).** "This picture is supported by our calculation of the trace condition of the first moiré band (Extended Data Fig. 8f), which shows that the trace condition is suppressed by VB" (Abstract; p.7; ED Fig. 8f)

**Internal evidence.** T = ∫[Tr g − Ω]/A_BZ rises linearly from about 3.447 at V_B = 1 meV to 3.712 at 20 meV; extrapolating, T(0) ≈ 3.433. The change between the two ED cases (0 and 1 meV) is about 0.014, or 0.4%. Even 20 meV gives only 8%. The abstract's 'further breakdown of ideal band geometry' is numerically true and very small.

**Literature.** None needed; read from the paper's plot.

**Alternatives.** The same V_B also changes bandwidth and dispersion, which is not reported.

**Standard practice.** Report T(0) and the concurrent change in bandwidth. (P-27)

**Strongest reading.** V_B makes the band slightly less ideal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 8f
- **Would settle it:** T and bandwidth at V_B = 0 and 1 meV.
- **Summary:** The direction is right but the change at the value used is about 0.4%.

### D-04: Berry curvature and metric variance

**Claim (verbatim).** "This intralayer potential redistributes Berry curvature and increases the variance of quantum metric elements across the Brillouin zone, driving the band geometry further away from the ideal limit." (p.7)

**Internal evidence.** ED Fig. 8a-d are many-body Berry phases over twist angles, not single-particle curvature in the Brillouin zone. Only the integrated trace deficit is plotted.

**Literature.** None.

**Alternatives.** Not applicable; the quantity is simply not shown.

**Standard practice.** Maps or variances with and without V_B. (P-14)

**Strongest reading.** The integrated trace deficit rises slightly (D-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 8
- **Would settle it:** Ω(k) and g(k) variance at V_B = 0 and 1 meV.
- **Summary:** Neither a curvature map nor a metric variance is shown.

### D-05: Origin and size of the remote-layer potential

**Claim (verbatim).** "the presence of the B-layer introduces an extra intralayer potential VB, originating from the moiré-periodic lattice relaxation in the B layer." (p.7, p.11-12; Fig. 3h)

**Internal evidence.** Methods writes V_B(r) with amplitude and phase but gives no value or phase for it and no fit to the DFT of Fig. 1d. 1 meV appears only in captions.

**Literature.** DFT fits in [C-005] for A-AB at 3.89° give unequal A-layer amplitudes (18.0 and 9.2 meV), so the extra layer does break the layer symmetry, by more than 1 meV in that parametrization; the two parametrizations are not directly comparable.

**Defence pass.** The paper words the potential as a consideration ("We consider that", p.7), and an asymmetry from the extra layer is plausible [C-005]. The value used is still not derived, and the model result behind the mechanism depends on it.

**Alternatives.** Dielectric screening, layer-asymmetric onsite energy or remote-band mixing.

**Standard practice.** Fit the model to the DFT bands and state all parameters. (P-2, P-27)

**Strongest reading.** The B layer perturbs the A-layer potential; 1 meV is an illustrative choice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.11-12; C-005
- **Would settle it:** A DFT-fitted A-AB model and the ED repeated with it.
- **Summary:** An asymmetry from the extra layer is plausible, but the value and phase used are not derived.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
