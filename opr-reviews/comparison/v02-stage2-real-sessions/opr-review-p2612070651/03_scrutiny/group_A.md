# Group A: Sample, excitation and measurement conditions

### A-01: SHG polarimetry confirms Cm symmetry

**Check.** SI Fig. 3 shows four-lobed patterns for both analyzer settings with the expected in-plane mirror orientation (lobes along a and b for analyzer ∥ a; along the diagonals for analyzer ∥ b); fits give A = 0.168 ± 0.004, B = -0.176 ± 0.004 (R² = 0.82) and d26-equivalent 0.169 ± 0.003 (R² = 0.77). The film ratio 1 : -1.05 : 1.01 is called comparable to the literature 1 : -1.1 : 1.5; ref. 25 gives a bulk ratio of 1 : -1.1 : 1.2 (read by the sub-agent from the source, [C-010]); the d26 difference is 16-33%, which is not a mismatch of the kind that changes the symmetry assignment. The wording "confirms ... the same ... point-group symmetry" is stronger than an in-plane polar plot at one geometry can give, but the pattern is what a mirror-symmetric in-plane tensor predicts and the paper does not build on more than that. The abstract of ref. 36 says the film's SHG pattern is almost identical to bulk [C-011, abstract only].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The polarimetry patterns and fitted ratios are those of an in-plane mirror-symmetric, polar film like bulk YbFe2O4.

### A-02: Growth process gives single-domain films free of 60°-rotated twins

**Check.** The abstract of ref. 35 says the process gives "twin-free" epitaxial YbFe2O4 films on YSZ(111) (abstract only; growth details and phase content not reached [C-014]). The paper's own SI Fig. 1b shows weak peaks at the 60°-offset positions "from a minority fraction of the 60°-rotated twin domain", and SI p. 4 says the film is "nearly, but not perfectly, single-domain"; SI Fig. 1a shows Fe3O4 and hexagonal YbFeO3 peaks. Neither the twin fraction nor the secondary-phase fractions are quantified. The main-text sentence is accurate about the cited process and is corrected by the SI for this film; no conclusion depends on the twin or impurity fractions unless the minority phases contribute to the SHG or to the 3.8 Å-1 scattering, which is not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 1b; SI p. 4; C-014
- **Would settle it:** The twin and secondary-phase volume fractions of this film from the φ and θ-2θ scans.
- **Summary:** The film is predominantly single-domain with an unquantified minority twin fraction and secondary phases, which the main text does not state.

### A-03: Film thickness ~100 nm

**Check.** The Methods give "~100 nm" without a method or uncertainty; X-ray fluorescence is cited only for the Fe/Yb ratio. The thickness enters the strain-velocity comparison (B-02) and the acoustic-frequency argument (D-04), and the interpretation of the ~15 ps lattice time. Nothing in the paper lets a reader check it (no reflectivity or Laue-fringe data).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 24
- **Would settle it:** X-ray reflectivity or Laue-fringe thickness with uncertainty.
- **Summary:** The thickness is asserted with no measurement method or uncertainty.

### A-04: Pump at the Fe2+ → Fe3+ intersite charge-transfer energy

**Internal evidence.** The pump is 1.55 eV (800 nm). The paper gives no absorption or reflectance spectrum of this film. It cites refs. 22, 36 and 53 for the excitation.

**Literature.** Ref. 53 (full text of the arXiv version, bulk LuFe2O4, equilibrium optics) assigns the Fe2+ → Fe3+ charge transfer to a feature at about 1.1 eV (bracket spanning ≈ 0.6-1.45 eV in its Fig. 2a) and the on-site excitations to ≈ 1.9-3 eV (its partial sum rule uses 2-3 eV); the real conductivity at 1.55 eV (≈ 240 Ω-1 cm-1, read from its Fig. 2a in Phase 7, ± 30) lies between the two bands, and it does not mention YbFe2O4 [C-002]. Ref. 22 (full text of the arXiv version, bulk LuFe2O4) labels an optical-conductivity peak at about 1.5 eV (about 250 Ω-1 cm-1) as Fe2+ → Fe3+ d-d and uses the same 800-nm pump, citing Xu et al. (ref. 53 of the paper) for the assignment although that source puts the charge transfer at 1.1 eV [C-001, C-002]. The two sources therefore differ on where the intersite transfer lies, and neither is the YbFe2O4 film.

**Alternatives.** Excitation of on-site or higher-lying transitions, or O 2p → Fe charge transfer, would also be an electronic excitation but not a direct perturbation of valence ordering.

**Strongest reading.** The 1.55-eV pump excites electronic transitions of Fe in the charge-ordered state, with the intersite character assumed from LuFe2O4 work. This does not change the finding that the early response is electronic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 25; C-001; C-002
- **Would settle it:** The absorption/reflectance spectrum of this film at 1.55 eV and its assignment.
- **Summary:** The pump energy is not shown to be the intersite charge-transfer energy of this film; the two cited sources place it at about 1.1 and about 1.5 eV.

### A-05: Linear fluence scaling "without any accompanying change in their dynamics"

**Check.** SI Fig. 6a,b gives amplitudes at one delay each (+15 ps for Δq; 150 fs for the superlattice), linear with intercepts consistent with zero over 0.5-5.1 and 0.5-4.0 mJ cm-2. SI Fig. 7 gives full delay scans for the superlattice at 0.93, 1.86 and 3.7 mJ cm-2, but only from -0.6 to 3 ps; after division by fluence the curves collapse "approximately". No delay scan at any fluence covers 3 ps to 100 ns, so the dynamics beyond 3 ps are untested, including the slow ~1 ns decay (Fig. 2e, SR) on which E-01 to E-03 rest. The SI nevertheless says the conclusion "applies equally" to the SR measurements because they were taken at the same fluence (SI p. 14); the same fluence does not test linearity. The static intensity falls by 60% between 300 and ~340 K (SI Fig. 2b), so a response that is linear for the 9% change at 150 fs need not be linear for the 60% change at 1 ns.

**Strongest reading.** The XRD amplitudes at 150 fs and 15 ps are linear in fluence, and the superlattice delay dependence over -0.6 to 3 ps does not change shape between 0.93 and 3.7 mJ cm-2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. 6, SI Fig. 7, SI Note 4 (p. 14)
- **Would settle it:** The SR delay scan to 100 ns at three or more fluences, normalised by fluence.
- **Summary:** Linearity and fluence-independent dynamics are shown only to 3 ps (and at two delays), not for the nanosecond response.

### A-06: Charge order below ~400 K; 12.9 μC cm-2 tilted 16.5°

**Check.** Ref. 25 (full text, bulk YbFe2O4) gives T_CO(3D) = 400 K, a point-charge-model polarization of 12.9 μC cm-2 and a 16.5° tilt from c (quoted by the sub-agent; the 400 K is a crossover between two neutron temperatures, 390 and 440 K) [C-010]. The paper states them as model values, as the source does.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The three numbers are those of the cited YbFe2O4 study and are described as point-charge-model values.

### A-07: SHG polarimetry and neutron diffraction establish a polar Cm ground state

**Check.** Ref. 25 concludes from SHG tensor analysis together with neutron diffraction that the charge-ordered state is polar with Cm symmetry [C-010]. The paper's "directly established ... ground state" repeats that conclusion; the source's own wording on directness was not separately weighed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited study reports a polar Cm charge-ordered state from SHG plus neutron diffraction.

### A-08: Prior fs SHG results on bulk LuFe2O4

**Check.** Ref. 22 (full text of the arXiv version; bulk LuFe2O4; 800-nm, ~30-fs pump at 3.6-10.7 mJ cm-2) reports that the in-plane SH intensity is "greatly reduced", by about 29% at 10.7 mJ cm-2 (Fig. 3a: minimum ≈ -0.275, plateau ≈ -0.235 from ≈ 1 ps), with time constants of about 0.12 and 0.29 ps; that the c-polarised SH dips by about 2%, crosses zero at ≈ 0.1-0.2 ps ("increase after ≈ 0.2 ps"; d33 about 3% above equilibrium at 0.2 ps) and peaks at ≈ +7% at ≈ 0.3-0.4 ps (Fig. 4a, 4.2 mJ cm-2; read from the plot), decaying with 4.5 ps [C-001]. So "collapses" overstates a 29% reduction of intensity (14% for the tensor elements). The paper's "transiently increases beyond its equilibrium value within ~0.2 ps" is fair for the onset of the increase (the maximum is later); the first-pass criticism of that timing is withdrawn (Phase 7). The direction of both effects is as described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited work shows a ~29% in-plane intensity reduction, not a collapse, and the transient out-of-plane increase the paper describes.

### A-09: Film "deep within the charge-ordered phase" at room temperature

**Check.** SI Fig. 2b: the (1/3 1/3 14.5) intensity at ~300 K is ≈ 11.5e3 ± 1e3, against 29-31e3 below 140 K (≈ 38% of saturation), and it falls to ≈ 0 at 390 K, so the experiment starts on the steep part of the curve, about 90-100 K below the loss of the superlattice. "Deep within" is not how SI Fig. 2b reads; the correct statement is that the charge order is present but already partly thermally reduced at room temperature. This matters for E-02 (the film is close enough to melting for a modest temperature rise to change the intensity strongly).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. 2b
- **Summary:** The charge order is present at 300 K but the superlattice intensity is only ~38% of its low-temperature value.

## Group A summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-01, B-02), A-05 (E-02), A-09 (E-02)
- Registry changes made in this phase: none
