# Group F: Suppression of Tc

Re-read before this group: Sec. IV (p. 7), Eq. (7), Fig. 1(b), Table I, S2, S7, S8. References read for this group: [17] (C-001, full text), [10] (C-003), [50] (C-005), [51] (C-004), abstracts.

### F-01: Tc 41% and 61% below bulk 5.4 K

**Check.** 3.189/5.4 = 0.591 (41% below); 2.125/5.4 = 0.394 (61% below). The abstract of Ref. [50] (C-005) gives Tc = 5.379 K for its sample and an intrinsic Tc estimated at 5.414 K, so 5.4 K is a fair bulk value.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Fluctuations and homogeneous disorder cannot account for the suppression

**Check.** Fluctuations: E-01, E-02 (about 1 mK). Disorder: recomputed r = e²R□/(2π²ħ) = 1.2 × 10⁻⁴ for 10 Ω, as S8 says. For τ between 10⁻¹⁵ and 10⁻¹³ s at Tc ≈ 2.1 K, ħ/(kBTcτ) runs from about 3600 to 36, so ln³(…) runs from about 550 to 46, and δTc/Tc = (r/6) ln³(…) ≈ 0.1–1.1%; "at most about 1%" holds, against the 41–61% to be explained. If the V-layer sheet resistance is up to 2.8 times R□ (S2), the estimate rises proportionally and stays far below the suppression. The Finkel'stein formula [18] (C-011) was not opened; the conclusion survives any factor-of-a-few error in it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-03: Cooper-limit Tc of 1.0 and 0.6 K; η = 0.32 and 0.43

**Check.** Recomputed Eq. (7) with 1.13θD/Tc0 = 1.13 × 380/5.4 = 79.5 (ln = 4.376). 122 Å: (0.96 × 48/122) × 4.376 = 1.653, Tc = 5.4/e^1.653 = 1.03 K. 90 Å: (0.96 × 47/90) × 4.376 = 2.194, Tc = 0.60 K. η = ln(5.4/3.189)/1.653 = 0.319 and ln(5.4/2.125)/2.194 = 0.425. All agree. The ratio NPd/NV = 0.96 uses the γ of Kittel [6] (9.26 mJ mol⁻¹ K⁻² for V, S7); the abstract of Ref. [50] (C-005) reports 9.82 mJ mol⁻¹ K⁻² for V, which would give NPd/NV ≈ 0.90 and η ≈ 0.34 for the 122 Å film. This moves η by about 6% and changes no conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: Reduced coupling expected (finite dV/ξS and interface resistance)

**Claim (verbatim).** "A reduced coupling is expected for two reasons. The V layer is not much thinner than the coherence length of the proximity effect ... ≈ 14 nm ... A finite resistance of the V/Pd interface reduces the coupling further [17]." (Sec. IV, p. 7)

**Internal evidence.** ξS = [ħD/(2πkBTc)]^1/2 = (2/π)ξ(0) follows algebraically from Eqs. (1) and (2) (ξS²/ξ(0)² = 4/π²); (2/π) × 22.4 nm = 14.3 nm; dV/ξS = 0.86 and 0.64, as stated. ξS uses the bilayer D (B-08), not the V-layer D; with a lower V-layer D (the V layer is more resistive than the bilayer), ξS would be shorter and dV/ξS larger, strengthening the first reason.

**Literature.** Ref. [17] (C-001, full text read) treats thin dirty S/N bilayers with the Usadel equations and shows that the proximity effect is governed by the interface resistance: in the Cooper limit (perfect interface) the pairing is averaged over the layers, and "In the opposite limit of an opaque interface, the behavior of the system is in many respects close to the BCS predictions" (abstract), i.e. weaker suppression. This supports the interface reason. The paper [17] assumes a thin S layer, so it does not itself supply the first reason (dV comparable to ξS); that reason is standard but rests here on the paper's own argument.

**Alternatives.** None needed; the claim is that a reduction is expected, not by how much.

**Standard practice.** P-56 (ad hoc): the reasons are given qualitatively; no interface resistance is measured and no Usadel calculation is made, so η is not predicted.

**Strongest reading.** As written, qualitatively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 7; C-001

### F-05: With bulk Tc for uncapped V, the Pd proximity effect accounts for Tc of the thicker film

**Claim (verbatim).** "If the uncapped V had the bulk Tc, the proximity effect of the Pd cap would account for the Tc of the thicker film." (Abstract)

**Internal evidence.** The account is Eq. (7) with η fitted to that same film (η = 0.32, F-03). With one free parameter and one data point, any Tc between the Cooper-limit value (1.0 K) and bulk (5.4 K) would be "accounted for". The claim acquires content only if η ≈ 1/3 is independently plausible. The paper gives two qualitative reasons (F-04) but no quantitative estimate, no measured interface resistance and no Usadel calculation for dV/ξS ≈ 0.86. The conclusions state the claim in its accurate form: "with about one third of the Cooper-limit coupling". The abstract omits that qualifier.

**Literature.** Ref. [17] (C-001) supports that a finite interface resistance reduces the suppression, which allows η < 1; it does not fix η for this system. Ref. [15] (C-013) could not be read beyond a generic abstract.

**Alternatives.** The same Tc would follow from a lower Tc0 of uncapped V and a stronger coupling, or from any combination; the paper says as much for the thinner film (F-13), and the same applies to the thicker one. Without a measurement of an uncapped (or differently capped) 122 Å V film, the premise "if the uncapped V had the bulk Tc" is untested.

**Standard practice.** P-56: η is fitted, not estimated. P-11: no independent measurement.

**Strongest reading.** The Tc of the 122 Å film is consistent with Cooper-limit proximity suppression from the Pd cap if the uncapped V had bulk Tc and the coupling is reduced to about one third of the Cooper limit, a reduction for which there are qualitative reasons but no independent estimate.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (7), Sec. IV p. 7, Sec. V; C-001
- **Would settle it:** Tc of a 122 Å V film on MgO capped with an insulator (or with different Pd thicknesses), or a measured V/Pd interface resistance fed into a Usadel calculation, giving η without fitting.

### F-06: One coupling factor cannot describe both films

**Check.** With η = 0.32: 90 Å, exponent 0.32 × 2.194 = 0.702, Tc = 5.4/2.018 = 2.68 K; 75 Å, (0.96 × 51/75) × 4.376 = 2.857, × 0.32 = 0.914, Tc = 2.16 K. Both match. The 75 Å prediction (2.2 K) is above 1.9 K while that film shows no transition (Table I), a second inconsistency for a constant η with bulk Tc0. The statement is conditional on that model, as the paper makes clear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-07: Additional suppression of Tc in the thinner film

**Claim (verbatim).** "The thinner film has an additional suppression of Tc" (Abstract)

**Internal evidence.** Relative to a thickness-independent coupling with bulk Tc0, the 90 Å film is 0.58 K below the Cooper-limit form (2.68 vs 2.125 K) and 0.3 K below the inverse-thickness law (S8: d0 = 50 Å from the 122 Å film gives 2.40 K). Recomputed d0 = 122 × (1 − 3.189/5.4) = 49.9 Å and 90 × (1 − 2.125/5.4) = 54.6 Å, as in S8. Both models put the 90 Å film below the constant-coupling prediction, and the 75 Å film also falls below it (F-06). The "additional" suppression is model-relative: the paper itself says that a coupling growing as dV decreases is "expected" (Sec. IV), which would make part of this suppression ordinary proximity physics. The abstract does not say "relative to a thickness-independent coupling"; Sec. V does.

**Alternatives.** Sample-to-sample scatter (one film per thickness; the paper notes c scatter of 0.055 Å between similar films) could contribute; there is no replicate.

**Standard practice.** P-48: no replicate films. P-45: the two model forms are compared, a good practice.

**Strongest reading.** The Tc of the 90 Å film lies 0.3–0.6 K below what a thickness-independent coupling with bulk Tc0 predicts from the 122 Å film. That is what "additional" means in this paper, and it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (7), S8, Table I

### F-08: Tc0 = 4.4 K for the 90 Å film with η = 0.32

**Check.** Solved ln(Tc0/2.125) = 0.32 × 0.5013 × ln(429.4/Tc0): at Tc0 = 4.4 K the left side is 0.728 and the right side 0.735, so Tc0 ≈ 4.4 K; 4.4/5.4 = 0.815, 19% below. Agrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-09: Hydrostatic estimate of 0.1 K, an order of magnitude too small

**Check.** Coherent unit-cell volumes recomputed from as² c with as = 2.978 Å: 27.32 Å³ (122 Å) and 27.48 Å³ (90 Å) against 27.74 Å³ for bulk: −1.5% and −0.9%, difference 0.6%, as in S8. 0.6% × 157 GPa = 0.94 GPa; at 0.1 K/GPa, 0.09 K. The abstract of Ref. [10] (C-003) states dTc/dP = 0.1 K/GPa up to 120 GPa with onset 17.2 K at the maximum pressure, matching the value used. The required change (5.4 → 4.4 K, F-08) is 1.0 K, ten times larger. The bulk modulus used (157 GPa) is close to the abstract of Ref. [51] (C-004: 159.8 GPa at 4.2 K). The sign also agrees: the 90 Å film is less compressed, so the hydrostatic picture lowers its Tc, but by too little.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-10: Lattice contribution more likely from tetragonal distortion or interface

**Claim (verbatim).** "The response to biaxial strain can differ from the hydrostatic one, and a lattice contribution is more likely to come from the tetragonal distortion or from a modified structure near the interface." (Sec. IV, p. 7)

**Internal evidence.** The first half is general and true. For "more likely", no evidence specific to V is offered: no calculation of Tc or of the density of states versus tetragonal ratio (1.034 vs 1.041, S8), and no structural measurement of the interface. The supporting example [52] concerns magnetic moments in Fe on MgAl2O4, a different property and system.

**Alternatives.** Not applicable; the claim is a comparative judgement without a test.

**Standard practice.** P-9, P-35: no interface or intermixing measurement.

**Strongest reading.** The hydrostatic estimate does not exclude a lattice contribution; whether it comes from the tetragonal distortion or the interface is a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p. 7, S8
- **Would settle it:** a first-principles or tight-binding estimate of the change in N(EF) and electron-phonon coupling for c/a = 1.034 vs 1.041, or films with the same dV on substrates of different misfit.

### F-11: Higher sheet resistance of the 90 Å film comes from its V layer

**Check.** With the bilayer sheet resistances, ρ90/ρ122 = (9.98 × 90)/(3.10 × 122) = 2.4, while the thickness ratio is only 1.36. S2 shows the ratio rises to 5.4 (2.9 with the diagonal rows) when the Pd bound is applied, and that equal V resistivities would need ρPd ≤ 2.7 µΩ cm, below the bound of 7.7 µΩ cm. The argument assumes the two caps are comparable (similar thickness and the same deposition), which the paper states as the condition. Supported on that stated condition.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-12: No sign of stronger coupling in the effective density of states

**Check.** S7: d* = 13.3 nm (1.09 dV) and 6.3 nm (0.70 dV) with edge rows, 16.2 nm and 9.0 nm with diagonal rows, against dV + dPd = 17.0 and 13.7 nm for full Pd participation. For the 90 Å film d* stays well below dV + dPd with both rows, which is the basis of "no sign". The paper qualifies it ("cannot be excluded") and S7 states that the comparison depends on the geometric factors (B-02). The statement is as cautious as the evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-13: The two explanations cannot be separated by transport

**Check.** Sec. IV shows that a stronger coupling (η = 0.43) and a lower Tc0 (4.4 K) each reproduce the 90 Å Tc, and nothing in the transport data distinguishes them. The statement is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group F summary

- Verdicts: 11 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-07 (G-05)
- Registry changes made in this phase: none
