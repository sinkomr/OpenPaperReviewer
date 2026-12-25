# Group B: Thermodynamics and magnetometry

### B-01: Two heat-capacity anomalies

**Claim (verbatim).** "the specific heat of single-crystal Rb2Ni(SeO3)2 exhibits two distinct anomalies: a sharp λ-shaped peak at TN = 6.2 K and a broad hump centered around Th,1 = 7.1 K" (Results, Specific heat, p.3; Fig. 2(a))

**Internal evidence.** Fig. 2(a) and its inset show a small spike at 6.2 K, about as high as the broad maximum near 7 K on which it sits.

**Literature.** [C-001] reports a peak at 6.59 K with a broad hump slightly above it, so the two-feature shape is reproduced and TN differs by 0.4 K.

**Alternatives.** Sample inhomogeneity could broaden part of the transition into the hump; the field dependence (B-02) argues against the hump being the transition itself.

**Standard practice.** Adequate for an observation (P-7).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); C-001
- **Summary:** Both features are visible; an independent group sees the same pair.

### B-02: Field dependence

**Check.** The inset of Fig. 2(a) shows this; [C-001] Fig. 6 shows a similar suppression for H‖c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** The inset shows the spike disappearing while the hump changes little.

### B-03: Magnetic entropy

**Claim (verbatim).** "the recovered magnetic entropy reaches 97.6 ± 6.3% of R ln 3 at 100 K, close to the expected value for an S = 1 system" (Specific heat, p.3; Fig. 2(c))

**Internal evidence.** The lattice term is a two-Debye fit to the total Cp between 70 and 170 K, so magnetic heat capacity is set to about zero there by construction. The fitted Curie-Weiss temperatures are −71 to −86 K, so correlations need not be negligible in that window. The fitted weight c1 = 6.280 ± 0.037 is not 6 within its error.

**Literature.** No outside check.

**Alternatives.** Part of the recovery near R ln 3 can follow from how the lattice term absorbs or omits high-temperature magnetic weight.

**Standard practice.** Fit-window dependence or a non-magnetic analogue (P-15, P-16).

**Strongest reading.** Entropy consistent with S = 1 for this choice of lattice model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p.3
- **Would settle it:** Repeat the subtraction with other fit windows or a non-magnetic analogue and quote the spread.
- **Summary:** The value rests on a Debye fit that assumes no magnetic heat capacity in 70-170 K.

### B-04: Single-ion origin of the 28 K maximum

**Claim (verbatim).** "This feature may be associated with the splitting of the S = 1 spin manifold by single-ion anisotropy" (Specific heat, p.3)

**Internal evidence.** No estimate of D is given. Derivation by this review: for S = 1 with H = D Sz², the two excited states lie D above the ground state and the Schottky maximum is at T ≈ 0.38 D (≈ 0.45 D for the other sign), so 28 K needs |D| ≈ 60-75 K, comparable to the Curie-Weiss temperatures. The high-temperature expansion gives Θc − Θab = −D/2 for S = 1; the paper's own −15.5 K difference then gives |D| ≈ 31 K if the exchange is isotropic (Θc may also be biased, see B-06), which puts the maximum near 12-14 K. Exchange anisotropy of the opposite sign could loosen this.

**Literature.** [C-002] finds the K analogue close to a Heisenberg magnet with weak anisotropy.

**Alternatives.** Short-range correlations of the triangular-lattice antiferromagnet, or residue of the lattice subtraction. Neither is examined.

**Standard practice.** An estimate of D, or a calculation of C(T) for the exchange model.

**Strongest reading.** The maximum exists for this lattice subtraction; its origin is open. The sentence is hedged and no conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, p.4 (Curie-Weiss temperatures)
- **Would settle it:** Measure D (inelastic neutrons or ESR) and compare with a calculation of C(T) including exchange.
- **Summary:** An anisotropy large enough for a 28 K maximum is hard to reconcile with the paper's Weiss temperatures if the exchange is isotropic.

### B-05: Power law below TN

**Claim (verbatim).** "Cmag ∝ T α (α = 2.92(2)), suggesting the presence of low-energy, nearly gapless magnetic excitations" (Specific heat, p.3; Fig. 2(d))

**Internal evidence.** The fit line covers about 2-5.5 K, less than half a decade, and the range is not stated in the text.

**Literature.** No outside check.

**Alternatives.** A small gap or the tail of the transition can raise an apparent exponent. For static, decoupled layers with gapless linear magnons one would expect T², so the near-cubic law is not itself support for decoupled layers; the paper says it does not imply 3D order.

**Standard practice.** State the fit range (P-20).

**Strongest reading.** As written, a suggestion of low-energy excitations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d)
- **Summary:** The data follow a near-cubic law over the plotted range; the paper states the dimensionality caveat.

### B-06: Curie-Weiss moments and temperatures

**Claim (verbatim).** "The fits yield effective magnetic moments of µeff,ab = 3.46(2) µB and µeff,c = 3.43(2) µB , respectively." (DC susceptibility, p.3-4)

**Internal evidence.** χ0 is in the fit but not reported. Reading Fig. 3 and using the quoted µeff and Θ, χ0 = χ − µeff²/8(T − Θ) is about −2.6e-4 emu/mol for H‖ab and −8.7e-4 emu/mol for H‖c. The second is several times the size expected of core diamagnetism alone (review estimate, of order −2e-4). µeff corresponds to g ≈ 2.4. Quoted errors are statistical only.

**Literature.** [C-012] notes that a temperature-independent term changes Curie-Weiss behaviour. [C-001] fits the same compound over 100-300 K and finds µeff = 3.56 and 3.89 µB, Θ = −74 and −90 K: similar temperatures, different moments.

**Alternatives.** Background from the sample holder or a mass error in Sample A; correlation between χ0, C and Θ.

**Standard practice.** Report χ0 and fit-window dependence (P-25).

**Strongest reading.** Antiferromagnetic Weiss temperatures of order −70 to −90 K and moments above spin-only; the second decimal is not meaningful.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b), p.3-4; C-012; C-001
- **Would settle it:** Report χ0, repeat on Sample B up to 300 K, and vary the fit window.
- **Summary:** The unreported constant term implied for H‖c is about −9e-4 emu/mol, so these fit values carry large systematic error.

### B-07: Isotropy of the paramagnetic response

**Claim (verbatim).** "The relatively small difference between the two values suggests a nearly isotropic paramagnetic response." (DC susceptibility, p.4)

**Internal evidence.** µeff values agree, but the plotted χ at 300 K is ≈3.8e-3 (ab) against ≈2.9e-3 (c), a ratio near 1.3 that the fits absorb into χ0 and Θ. Sample B at low temperature gives a smaller ratio, about 1.05-1.1, and its H‖c values are about 20% above Sample A's.

**Literature.** [C-001] finds the opposite sign of anisotropy.

**Alternatives.** A background or normalisation error in one orientation or sample.

**Standard practice.** Same crystal measured in both orientations with background stated (P-3, P-17).

**Strongest reading.** Anisotropy of order 10-30% or less, not well determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a-f)
- **Would settle it:** Remeasure both orientations on one crystal with a measured holder background.
- **Summary:** Fitted moments agree but the measured Sample A susceptibilities differ by 20-30% at 300 K.

### B-08: Frustration parameters

**Check.** 70.7/6.2 = 11.4 and 86.2/6.2 = 13.9. The conclusion survives a 30% error in Θ, and [C-001] reports about 11 and 14.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.4; C-001
- **Summary:** Θ/TN above 10 is robust to the fit uncertainties.

### B-09: Weak easy-plane anisotropy

**Claim (verbatim).** "the isothermal magnetization curves [Fig. 3(c,d)] exhibit only weak magnetic anisotropy with a slight easy-plane character" (DC susceptibility, p.4)

**Internal evidence.** Sample B M(H) and χ are slightly larger for H‖ab, by about 5-10%. Sample A gives a larger difference, and the two samples differ from each other by as much as the anisotropy (B-07).

**Literature.** The concurrent study [C-001], cited as [46], reports χc > χab (easy-axis) on the same compound, in low- and high-field data and on more than one batch. Its own absolute values are also uncertain: its g factors from two methods disagree. The K analogue is easy-plane [C-002, C-003].

**Alternatives.** Orientation or background error in either study; a real sample dependence.

**Standard practice.** Independent determination (ESR g factors, torque, or one crystal in both orientations) (P-8, P-12).

**Strongest reading.** The anisotropy is small; the data here favour easy-plane, but the sign is in dispute.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c-f), p.4; C-001
- **Would settle it:** ESR or torque magnetometry on crystals from this growth, and a comparison with the sample of [46].
- **Summary:** Weak anisotropy is shown; its easy-plane sign is contradicted by a cited study of the same compound, which the paper does not mention.

### B-10: Broad susceptibility maximum

**Check.** Only the 0.1 T H‖c curve peaks near 7.5 K. The 1-7 T curves peak near 8.5-9.5 K, Sample A near 10 K, and the 0.1 T H‖ab curve of Sample B is a plateau below 7 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a,b,e,f)
- **Would settle it:** Quote the maximum per curve.
- **Summary:** Most curves peak nearer 8.5-10 K, and one is flat below 7 K.

### B-11: Derivative peaks

**Check.** Fig. 3(f) shows peaks near 6 K at 0.1 and 1 T. In Fig. 3(e) the 0.1 T derivative has no pronounced peak at 6 K. TN is independently marked by Cp and µSR, so nothing else changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e,f)
- **Would settle it:** Say that the statement applies to H‖c.
- **Summary:** The peaks are clear for H‖c, not for the 0.1 T H‖ab curve.

### B-12: Precedents for broad anomalies

**Check.** [C-005] reports a broad susceptibility maximum from short-range correlations in Cs2CuCl4; [C-004] reports specific-heat critical behaviour persisting far above TN in PdCrO2. Abstracts only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Summary:** Both abstracts report short-range correlation signatures, in different observables.

## Group B summary

- Verdicts: 5 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09
- Registry changes made in this phase: none
