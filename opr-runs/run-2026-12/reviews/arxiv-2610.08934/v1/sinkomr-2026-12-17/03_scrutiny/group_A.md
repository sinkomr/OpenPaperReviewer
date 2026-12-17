# Group A: Samples and group-velocity measurement

### A-01: Sample and its Tc

**Claim (verbatim).** "A 385 nm thick CrSBr crystal is placed on top of a 187 nm thick BSCCO flake that was exfoliated from a bulk underdoped sample with transition temperature Tc = 62 K." (p. 2)

**Internal evidence.** Thicknesses are said to be measured by atomic force microscopy (p. 4); no AFM image or height trace is shown. The Tc of 62 K is asserted in the text and in the Fig. 1 caption ("The 187 nm thick underdoped BSCCO flake has its Tc at 62 K"). No resistance, susceptibility or other characterization of the flake or of the bulk crystal is shown, although electrical characterization of exfoliated flakes is credited under Author contributions (p. 7). The velocity data are consistent with a transition near 62 K: the heterostructure velocity departs from the bare flake below about 62 to 67 K (Fig. 2d, read to ±2 K). The doping level is given only as "underdoped".

**Literature.** Not needed; no outside source is cited for the sample.

**Alternatives.** The 62 K could be the bulk value, and the 187 nm flake could differ (thinning, surface degradation). The velocity onset near 62 K is indirect support that it does not differ by more than a few K.

**Standard practice.** A transition temperature that carries a quantitative comparison (the dashed line in Fig. 4 is (2/π)T) is normally shown by a measurement on the flake used (P-3, P-5). The thickness values enter Eq. 4 and are not given uncertainties.

**Strongest reading.** The stack geometry stands as described; Tc of the flake is inferred from the onset of the velocity change near 62 K, which agrees with the stated value to a few K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption; p. 2; p. 7 Author contributions; Fig. 2d
- **Would settle it:** a transport or mutual-inductance Tc curve of the flake used, with the zero-field and in-field transition widths.
- **Summary:** Geometry stated; the flake's Tc is asserted, not shown, and only indirectly corroborated.

### A-02: Earlier arrival on the superconductor

**Check.** Fig. 1c and 1d show 13 separations each for the heterostructure and the bare flake, and the arrival of the envelope is visibly earlier in 1c at each separation; 1f and 1g show the front reaching farther in the heterostructure at equal delay. The comparison is in situ on one flake (the foci are moved from CrSBr to CrSBr/BSCCO), which is a direct control (P-6). Panels c and d show different traces with different noise (P-19). The word "suggesting" is correctly weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct, controlled observation in Fig. 1c to g.

### A-03: 6.6 to 8.6 km/s, a 30% enhancement

**Claim (verbatim).** "The slope increases from 6.6±0.1 km/s measured in CrSBr alone to 8.6±0.2 km/s in CrSBr/BSCCO corresponding to a 30% enhancement." (p. 2)

**Internal evidence.** Fig. 1e, read at 300 dpi: purple points run from (0.72 ns, 4.05 µm) to (2.15 ns, 16.6 µm), slope 8.8 ± 0.3 km/s; orange from (0.76 ns, 4.05 µm) to (2.68 ns, 16.6 µm), slope 6.5 ± 0.2 km/s. Both agree with the printed values within the reading uncertainty, and 8.6/6.6 = 1.30. The points lie close to straight lines. The measurement is at 3 K and 0.3 T by the arrival time of the maximum amplitude. The bare-flake velocity is not the same elsewhere: about 5.5 km/s in Fig. 2d (0.25 T, correlation method), about 6.4 km/s in Fig. 2e, f (0.2 T), 5.90 km/s at 59 K and 0.3 T in the SI (Q-2). These come from different fields, temperatures and a different estimator, and the paper does not discuss the differences; the 30% figure is specific to the arrival-time method at 3 K.

**Literature.** Not needed.

**Alternatives.** The peak-amplitude method is sensitive to wavepacket distortion; the same method is used for both curves, so the comparison is fair, and the paper later moves to the correlation method.

**Standard practice.** Error bars on the points and a statement of how the ± values were obtained would be usual (P-3); the quoted uncertainties are plausible for a 13-point linear fit.

**Strongest reading.** At 3 K and 0.3 T, the arrival-time velocity rises from about 6.5 to about 8.7 km/s, a rise of about 30%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; p. 2
- **Summary:** Values and ratio reproduce from Fig. 1e within reading uncertainty; the bare value differs by method and field elsewhere.

### A-04: Correlation estimator for the averaged group velocity

**Claim (verbatim).** "the group velocity averaged over the wavevector distribution of the wavepacket can be measured by the relation" … "where τmax is the arrival-time difference at which the envelope of C(τ, ∆s) reaches its maximum" (p. 2, Eqs. 1 and 2)

**Internal evidence.** SI Sec. 4 derives that C(τ) is weighted by |A|²|P|²/|v_g|, expands the envelope to second order, and obtains a validity criterion (S116) and a correction (S120, S121). Fig. S2a shows the Δs used (about 4.1 µm) below the bound (9 µm or more). Fig. S2b shows ⟨v_g⟩/v_meas between 0.935 (ρs = 0) and about 1.036 (near 20 K), falling to about 0.966 at 125 K, so the relation holds only to within about 7%. The worked example (SI p. 24) sets ⟨v_g⟩ = Δs/τmax = 7.62 km/s without the ratio, and the bare 5.90 km/s is used directly as ⟨v_g0⟩ in Eq. S130; the paper does not say whether the ratio is applied to Fig. 4. By my recomputation (C-01), 1% in velocity near the step is about 7% in ρs, so a 2 to 6% bias matters for D-03.

**Literature.** Not needed; a derivation within the paper.

**Alternatives.** Dispersion nonlinearity and beam shape distort the envelope; the paper models both.

**Standard practice.** A new estimator is validated on synthetic data of known velocity and its bias carried into the final uncertainty (P-4, P-24). Fig. S2 does the first; the second is missing.

**Strongest reading.** The relation recovers the averaged group velocity to within about ±6.5% for the separations used, with a bias that depends on ρs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a, S2b; SI Eqs. S116, S120, S121; SI p. 24
- **Would settle it:** whether the S2b ratio is applied to v_meas and to the bare value, and the resulting uncertainty on ρs.
- **Summary:** Derived and bounded, but the bias of up to 6.5% is not propagated; its effect on ρs is taken up in D-03.

### A-05: "Precise determination" of the group velocity

**Claim (verbatim).** "enables optical excitation and detection of magnon wavepackets and precise determination of their group velocity" (Abstract 3)

**Internal evidence.** Reproducibility: the bare-flake velocity scatters by about ±0.2 km/s (about 3.5%) point to point in Fig. 2d; neighbouring points in Fig. 4a, c differ by 0.1 to 0.2 km/s; the Fig. 1e slopes carry ±0.1 and ±0.2 km/s. The steps of interest are 1 to 2 km/s. Accuracy is a different matter (A-04).

**Literature.** See A-06.

**Alternatives.** None for a statement of precision.

**Standard practice.** Precision should be stated with the number of repeats (P-3, P-23); no repeats are described.

**Strongest reading.** Velocities are reproducible to a few percent, which suffices to see steps of 1 to 2 km/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Few-percent scatter shown in Figs. 1e and 2d; accuracy is judged in A-04.

### A-06: Citation: CrSBr spin-exciton coupling and coherence

**Check.** [1] Bae et al.: opened as an arXiv abstract (C-011): strong magnon-exciton coupling in CrSBr, coherent travel beyond 7 µm, coherence time above 5 ns. This supports "strong spin-exciton coupling and long magnon coherence time". [2] Sun et al. (record title "Dipolar spin wave packet transport in a van der Waals antiferromagnet"; the arXiv preprint of the same work, arXiv:2309.03278, is titled "Universal spin wavepacket transport in van der Waals antiferromagnets") was opened at the abstract in Phase 7 (C-012): in CrSBr "strong spin-exciton coupling enables readout of magnon density and propagation using photons of visible light" and the propagation mechanism is dipolar coupling. The abstract does not say "high-precision", which is the paper's own characterization. The statement is applied within the conditions of the cited work (same material).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [1] abstract supports the coupling and the coherence; [2] abstract supports optical readout of magnon propagation through spin-exciton coupling.

### A-07: Contactless, no electrical contacts

**Check.** The setup (Figs. 1b, 2a; SI Sec. 6.1) is free-space pump and probe beams steered by galvo mirrors; no contacts or microwave structures are used for excitation or detection. The statement is a description of the apparatus and is correct as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The apparatus is all-optical as described.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-01), A-04 (C-01, D-03), A-07 (C-09)
- Registry changes made in this phase: none
