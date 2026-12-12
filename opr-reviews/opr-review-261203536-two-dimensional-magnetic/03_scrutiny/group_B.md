# Group B: Thermodynamics

Re-read before writing: pp. 3–4, Fig. 2 (rendered at 220 dpi), Fig. 3 (rendered at 200 dpi), Methods (magnetic and specific-heat measurements); concurrent study [C-003] Figs. 2 and 6.

### B-01: λ peak at 6.2 K and hump at 7.1 K

**Check.** Fig. 2(a) and its inset show a sharp peak at 6.2 K and, above it, a shallow maximum near 7.1 K (zero field: about 5.15 J mol⁻¹ K⁻¹ at TN, a slight dip, then about 5.2 near 7 K). The hump is small in zero field and clearer at 7 T, where the λ peak is gone. The concurrent study of the same compound also reports "a broad hump in specific heat ... slightly above TN" [C-003], though its TN is 6.6 K rather than 6.2 K. No uncertainty is given for TN or Th,1 (P-21), and sample mass and addenda are not reported (P-29); neither changes the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: λ peak is the transition; hump is consistent with short-range correlations

**Claim (verbatim).** "The sharp peak signals a magnetic phase transition, whereas the broad hump is consistent with the development of short-range spin correlations above TN." (p. 3)

**Internal evidence.** The λ peak coincides with the onset of ZF-µSR oscillations (Fig. 4c–e) and magnetic Bragg scattering at 1.5 K (Fig. 5), so the transition assignment is well supported. The hump assignment rests on its shape and on its insensitivity to field (Fig. 2a).

**Literature.** Cited analogues: PdCrO2 shows critical specific heat "in an unusually wide temperature range above TN", implying correlations above TN [C-007]; Cs2CuCl4 shows a broad susceptibility maximum from short-range correlations [C-008]. Both support the general idea; neither is a separate hump 15% above TN.

**Alternatives.** (i) A spread of ordering temperatures in the crystal (the concurrent study finds TN = 6.6 K in another sample [C-003]); (ii) a second, weakly first-order or Kosterlitz–Thouless-like 2D transition of the layers, which a frustrated quasi-2D system can show; (iii) short-range correlations as proposed. Nothing in the paper separates these, but the claim is worded as "consistent with", which it is.

**Standard practice.** An entropy-resolved analysis of the hump or its field dependence compared with a model would make it more than consistent (P-43); optional for a claim worded this way.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 4(c–e); C-003; C-007

### B-03: Field suppresses the λ peak, not the hump

**Check.** In the Fig. 2(a) inset, the λ peak is visible to 5 T and absent at 7 T (H ∥ c); the hump keeps its position near 7.1 K but drops from about 5.2 to about 5.0 J mol⁻¹ K⁻¹, so "nearly unaffected" is fair for its position. The concurrent study sees the zero-field peak persist at 6 T and split above about 10 T for H ∥ c [C-003]; at 7–8 T its peak is also much weakened, so the two data sets are not in conflict at the fields measured here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Debye weights

**Check.** c1 = 6.280 ≈ 6 O atoms and c2 = 4.720 ≈ 5 heavy atoms (2 Rb + Ni + 2 Se) per formula unit, with c1 + c2 = 11 fixed. The statement holds as a description of the fit; the weights being near the atom counts is a plausibility check on the fit, not a test of the magnetic subtraction (see B-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Entropy 97.6 ± 6.3% of R ln 3 at 100 K

**Claim (verbatim).** "the recovered magnetic entropy reaches 97.6 ± 6.3% of R ln 3 at 100 K, close to the expected value for an S = 1 system." (p. 3)

**Internal evidence.** The two-Debye lattice model is fitted between 70 and 170 K (Fig. 2b). That range is comparable to |ΘCW| = 71–86 K (B-09), where magnetic heat capacity is generally not negligible, so the fit absorbs whatever magnetic contribution exists there: Fig. 2(c) shows Cmag at or slightly below zero from about 80 to 100 K. The magnetic entropy is therefore defined as the entropy released below about 70 K relative to this lattice model. The quoted ±6.3% appears to come from fit-parameter uncertainties; the systematic effect of the fit range, the two-Debye form and fixing c1 + c2 = 11 is not reported (P-16, P-22, P-30).

**Literature.** No source is cited for the entropy expectation beyond R ln(2S+1); none needed.

**Alternatives.** A different lattice estimate (a nonmagnetic analogue, or a fit range well above |ΘCW|) could move both the total and the 28 K feature.

**Standard practice.** T-SPECIFIC-HEAT 7 and 8 ask for the fit range and the sensitivity of the magnetic terms to it, and for an entropy balance; the balance is given but its model dependence is not.

**Strongest reading.** With this lattice model, an entropy of order R ln 3 is released below about 70 K, as expected for S = 1; the precision quoted does not include the model systematics.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c), p. 3
- **Would settle it:** The heat capacity of a nonmagnetic isostructural analogue (or the same fit repeated over several ranges ending well above 200 K), with the resulting spread in Smag(100 K).

### B-06: 28 K maximum from single-ion anisotropy

**Claim (verbatim).** "This feature may be associated with the splitting of the S = 1 spin manifold by single-ion anisotropy, which can introduce an additional energy scale and lead to a partial release of the magnetic entropy at intermediate temperatures." (p. 3)

**Internal evidence.** No analysis is given: no Schottky fit, no anisotropy constant, no field dependence of the 28 K feature (field data stop at 20 K). A Schottky-like maximum near 28 K that releases about half of R ln 3 (Fig. 2c) would need a zero-field splitting of tens of kelvin, comparable to the exchange scale (|ΘCW| ≈ 80 K). That is hard to reconcile with the paper's own description of "weak easy-plane anisotropy" and near-equal µeff (3.46 and 3.43 µB) along the two directions (B-09, B-11).

**Literature.** None cited.

**Alternatives.** (i) The broad maximum that short-range exchange correlations produce in a frustrated 2D antiferromagnet at a temperature of the order of the exchange constant (here roughly 20 K, from ΘCW); (ii) an artefact of the lattice subtraction (B-05). Neither is discussed.

**Standard practice.** A Schottky fit with the anisotropy constant compared with ESR or magnetisation anisotropy, or a comparison with a calculated Cmag(T) of the exchange model (P-9, P-30).

**Strongest reading.** Cmag, as extracted, has a broad maximum near 28 K; its origin is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), p. 3, p. 4 (µeff)
- **Would settle it:** Comparison of Cmag(T) with a high-temperature-series or numerical calculation for the S = 1 triangular Heisenberg model with J from ΘCW, and with a Schottky term using an independently measured single-ion anisotropy.

### B-07: Cmag ∝ T^2.92 below TN

**Check.** Fig. 2(d) shows a straight line on log–log axes from 1.8 K to about 5.5 K, giving α = 2.92(2). The range spans a factor of three and ends 0.7 K below TN, so critical fluctuations may influence the exponent, and the uncertainty is statistical only (P-19). The lattice term is small there (about 5% of Cp at 2 K by Fig. 2b). As a description of the data and a hedged suggestion of gapless excitations, it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: The T³ law does not imply 3D order

**Claim (verbatim).** "This nearly cubic temperature dependence does not necessarily imply 3D magnetic order, as the dimensionality of low-energy excitations need not directly reflect that of static magnetic correlations" (p. 3)

**Internal evidence.** As a logical statement it is correct: a heat-capacity power law cannot by itself fix the dimensionality of static correlations. But the paper uses it to set aside the T³ law without saying how it fits the proposed state. For linearly dispersing Goldstone modes, C ∝ T^d, so isolated 2D layers would give C ∝ T² at temperatures well below the gap-free scale; T³ points to excitations dispersing along c at energies of the order of the measuring temperatures (2–5 K). That implies interlayer coupling which is not negligible on that scale, which then has to be reconciled with static stacking disorder (for instance by a geometric cancellation of the interlayer exchange field, see E-05).

**Literature.** No source cited; the T^d argument is standard spin-wave counting and is given here as reasoning, not as a checked source.

**Alternatives.** An exponent near 3 can also arise from a crossover between a small anisotropy gap and 2D linear modes over a narrow range; the paper does not test this either.

**Standard practice.** Fitting T² and T³ forms (with a gap) over the same range and comparing, or measuring the dispersion along L by inelastic neutron scattering (P-9, P-47).

**Strongest reading.** Specific heat alone does not determine the dimensionality of static order; the observed T³ is in tension with fully decoupled layers and is left unexplained.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 3
- **Would settle it:** Inelastic neutron scattering of the magnon dispersion along (1/3,1/3,L), giving the interlayer bandwidth.

### B-09: Curie–Weiss parameters

**Check.** Curie–Weiss fits with χ0 over 150–300 K (about 2–4 |ΘCW|) are shown with inverse-susceptibility lines (Fig. 3a,b). The values are plausible for Ni²⁺; the concurrent study finds ΘCW = −74.1 and −90.2 K with the same ordering of the two directions [C-003]. Sample mass and holder background are not given (P-33).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-10: Frustration parameters

**Check.** Recomputed: 70.7/6.2 = 11.40 and 86.2/6.2 = 13.90. The quoted ±0.1 ignores the uncertainty of TN (P-22), a minor point. The concurrent study gives about 11 and 14 [C-003].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-11: Weak easy-plane anisotropy, near the Heisenberg limit

**Claim (verbatim).** "a spin-1 TLAF with weak easy-plane anisotropy, placing it close to the Heisenberg limit." (p. 2)

**Internal evidence.** χab exceeds χc below about 20 K (Fig. 3a,b,e,f) and M(7 T) is slightly larger for H ∥ ab (Fig. 3c,d); µeff is nearly equal along the two directions. The difference is small. The absolute susceptibility of Sample A and Sample B differs by more than the anisotropy: at 10 K and 0.1 T, χab ≈ 1.49 × 10⁻² (Sample A, Fig. 3a) against 1.66 × 10⁻² emu Oe⁻¹ mol⁻¹ (Sample B, Fig. 3e), and χc ≈ 1.25 × 10⁻² against 1.53 × 10⁻² at the maximum (Fig. 3b vs 3f), i.e. 11–20% between samples (P-33).

**Literature.** The concurrent study of the same compound reports the opposite sign: "The magnetic susceptibility of Rb2Ni(SeO3)2 exhibits an easy-axis anisotropy with gc > gab" [C-003], with M also larger for H ∥ c. The paper cites that study in its Note added but does not comment on the disagreement.

**Alternatives.** Mass or alignment errors of 10–20% would reverse the apparent sign; sample-dependent anisotropy is also possible.

**Standard practice.** Measuring both directions on the same crystal with stated mass and orientation error, or determining g-factors by ESR (P-33, P-52).

**Strongest reading.** The paramagnetic and magnetisation response is nearly isotropic, so near-Heisenberg behaviour is established; the sign of the weak anisotropy is not, given the sample-to-sample spread here and the opposite result in [C-003].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b,e,f); C-003
- **Would settle it:** ESR g-factors and angle-dependent magnetisation on one crystal of known mass.

### B-12: χ maximum at 7–8 K indicates short-range correlations

**Check.** χ(T) has a broad maximum (0.1 T: a plateau from about 3 to 8 K for H ∥ ab and a maximum near 8 K for H ∥ c; at 1–7 T maxima near 9 K; Fig. 3e,f). A broad susceptibility maximum above TN is the usual signature of short-range antiferromagnetic correlations [C-008]. "Around 7–8 K" slightly understates the field dependence of its position, which is a minor wording point.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-13: Field suppresses the χ anomaly at TN

**Check.** dχ/dT for H ∥ c shows a peak near 6 K at 0.1 and 1 T (Fig. 3f); at 4 and 7 T no anomaly is visible in χ(T). The observation matches B-03 and the µSR/neutron evidence for a magnetic transition.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-14: Short-range correlations below 7 K, then TN = 6.2 K (abstract)

**Claim (verbatim).** "Thermodynamic measurements reveal the development of short-range spin correlations below 7 K, followed by an antiferromagnetic (AFM) transition at TN = 6.2 K." (Abstract)

**Internal evidence.** The transition at 6.2 K is clear (B-01, B-13). The evidence for a distinct onset of short-range correlations "below 7 K" is a small Cp hump at 7.1 K (B-01) and a broad χ maximum at 7–9 K (B-12). But the same data show that correlations develop well above 7 K: Cmag has a large broad maximum near 28 K that releases about half of R ln 3 (Fig. 2c), and with |ΘCW| ≈ 80 K antiferromagnetic correlations are expected to build up from tens of kelvin (the Curie–Weiss fit is restricted to 150–300 K). So the thermodynamics show a feature near 7 K, not the start of correlations there.

**Literature.** The concurrent study sees a hump slightly above its TN = 6.6 K [C-003], which supports a reproducible feature above TN; its TN is 0.4 K higher, which shows that TN, and the TN–Th,1 separation, vary between samples.

**Alternatives.** A spread of TN in the sample, or a second transition of the layers (B-02), would also give a feature just above the λ peak.

**Standard practice.** Uncertainties on TN and Th,1, and a test of whether the hump survives in a second crystal (P-21, P-43, P-51).

**Strongest reading.** Thermodynamics show an AFM transition at 6.2 K preceded by a weak anomaly near 7 K that is consistent with (but not shown to be) the build-up of short-range correlations; correlations as such develop from much higher temperatures.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,c), Fig. 3(e,f); C-003
- **Would settle it:** Diffuse neutron scattering at (1/3,1/3,L) versus temperature from 20 K down to TN, giving the in-plane correlation length, together with Cp on a second crystal.

### B-15: Lower TN related to lattice expansion

**Claim (verbatim).** "The lower TN of Rb2Ni(SeO3)2 may be related to the lattice expansion induced by Rb substitution, particularly along the c axis, which could modify the interlayer magnetic coupling." (p. 3)

**Internal evidence.** TN is lower than in K2Ni(SeO3)2 (6.2 K here; 6.6 K in [C-003]; 7.1–7.25 K for K2Ni(SeO3)2 in [C-002] and [C-003]). No interlayer exchange is estimated for either compound, so the proposed cause is not tested. The statement is hedged ("may", "could").

**Literature.** For K2Ni(SeO3)2 a DFT estimate gives J′/kB = −0.01 K against J/kB = −19 K [C-001], already very small; the paper does not say what Rb substitution would change.

**Alternatives.** Changes in the in-plane exchange or anisotropy (the concurrent study reports a change in anisotropy between K and Rb [C-003]) could lower TN equally well.

**Standard practice.** A comparison of J and J′ for both compounds (DFT or inelastic neutron scattering).

**Strongest reading.** TN is lower in the Rb compound; the cause is open.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001; C-003
- **Would settle it:** Exchange constants (intra- and interlayer) for both compounds from the same method.

### B-16: K2Ni(SeO3)2 has a single λ anomaly near 7 K

**Check.** The abstract of [33] reports ordering at TN ≈ 7 K from χ and Cp [C-001]; Kim et al. report a transition at 7.1 K with a specific-heat signature [C-002]; the concurrent study's Fig. 6(a) shows a single sharp Cp/T peak near 7.25 K for K2Ni(SeO3)2 [C-003]. Supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 10 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-14 (E-03), B-08 (E-01 context), B-11 (D-11 context)
- Registry changes made in this phase: none
