# Group C: Charge-order and SHG response in the first picosecond

### C-01: SHG falls within ~100 fs

**Check.** Fig. 2c (3.2 mJ cm-2): the SHG ΔI/I falls from 0 to ≈ -0.32 ± 0.03 within ≈ 0.15-0.2 ps (digitised in Phase 7: points -0.32 to -0.35 at 0.12-0.22 ps, spaced ≈ 0.05 ps there), then recovers to ≈ -0.29 at 0.45 ps and ≈ -0.25 to -0.27 by 0.7-0.9 ps and stays between -0.23 and -0.27 to 50 ps. The stated IRF is 100 fs (pump-limited), so "within ~100 fs" is an upper bound on a resolution-limited rise, which is how the paper uses it. SI Fig. 6c shows that the suppression saturates at ΔI/I ≈ -0.26, so "collapse" means a 25-33% reduction (the paper says "partial" on p. 14); bulk LuFe2O4 showed a comparable ≈ -0.27 minimum [C-001]. No per-point uncertainties are given for the SHG data (SI p. 14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The in-plane SHG intensity drops by about a quarter to a third within the ~100-fs instrument response and then plateaus.

### C-02: The superlattice collapses within ~100 fs (after removing the oscillation)

**Claim (verbatim).** "both the (1/3 1/3 14.5) superlattice reflection (Fig. 2b) … change immediately after photoexcitation, collapsing within ~100 fs. For the superlattice reflection, this timescale is obtained after separating the coherent oscillation discussed below (Fig. 3a)." (p. 14)

**Internal evidence.** In the raw XFEL trace (Fig. 2b; Fig. 3a pink points; 30-fs steps) ΔI/I starts to fall at t ≈ 0 and reaches its first minimum (-0.10 ± 0.01) at ≈ 0.25-0.3 ps; the paper says this slow descent is the sum of an abrupt background step and the first half-cycle of the oscillation (p. 15). The ~100-fs figure is therefore a result of the fit, but the fitted background time constant τbg and its uncertainty are not reported (only T, τ and φ are). The background model is a single monotonic exponential (Methods p. 28). The SHG trace of the same sample (Fig. 2c) has a dip and a partial recovery (≈ 10% of the dip by 0.45 ps, ≈ 20-25% by 0.7-0.9 ps), which the paper itself attributes to η (p. 18); a monotonic background cannot describe such a recovery, so part of an electronic recovery would be assigned to the "oscillation" and the fitted step time would change. Raw data alone establish a start of the fall within the first ~100-200 fs and a first minimum by ~0.3 ps.

**Literature.** None needed beyond the paper.

**Alternatives.** A slower exponential rise (~100-150 fs) with a different oscillation amplitude and phase would give a similar trace; nothing shown rules it out.

**Standard practice.** Fit robustness to the background model and parameters reported with uncertainty (P-8, P-10, P-27).

**Strongest reading.** The superlattice intensity begins to fall within the first ≈ 0.1-0.2 ps and has reached its first minimum by ≈ 0.3 ps (raw data); a step within the 30-fs response is the fit's result and is not shown to be model independent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 3a; Methods p. 28
- **Would settle it:** The fitted τbg with its uncertainty and the fit repeated with a background that allows a partial recovery.
- **Summary:** The sub-100-fs step comes from an unreported fit parameter of a monotonic-background model; the raw trace shows a first minimum at ~0.3 ps.

### C-03: The electronic responses precede the lattice shift

**Internal evidence.** Both the SHG (Fig. 2c) and the superlattice (Fig. 2b) reach a large fraction of their changes by ≈ 0.3 ps, whereas Δq (Fig. 2a) is ≈ 0 (≤ 0.15e-3 Å-1, within the band) until ≈ 3 ps and reaches its extremum at ≈ 16 ps. The ordering holds for any value of the collapse time up to a few hundred fs, so it does not depend on the fit of C-02. It holds as written for "the fundamental reflection" (the film-averaged c-axis peak position).

**Literature.** Consistent with the standard picture that an optical pump launches a stress pulse of coherent longitudinal phonons at the surface [C-043, abstract; propagation through a film at the sound velocity is not stated in the abstract]; in BaTiO3 film the SHG fell within 350 fs before significant atomic movement, with strain changes on a ps timescale [C-050].

**Alternatives.** The only lattice coordinate tracked is the film-averaged c-axis spacing, which for a 100-nm film cannot change faster than the acoustic transit time irrespective of the mechanism; a local, ionic or optical-phonon response is not probed by the (0 0 9) shift (see F-01). This does not affect the claim, which is about the fundamental reflection.

**Standard practice.** Position, intensity and width of (0 0 9) are shown (SI Fig. 4).

**Strongest reading.** The prompt SHG and superlattice changes precede the film-averaged c-axis shift of (0 0 9) by more than an order of magnitude in time.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a-c
- **Summary:** Both the SHG and superlattice changes are essentially complete by ~0.3 ps while the (0 0 9) shift starts after ~3 ps.

### C-04: The SHG collapse is the partial melting of the same in-plane charge order tracked by the superlattice

**Claim (verbatim).** "its immediate collapse reflects the partial melting of the same in-plane charge order, η, tracked by the superlattice reflection, corresponding to the loss of order within each W-layer sheet, rather than a loss of the polarization as a whole." (p. 14)

**Internal evidence.** Both signals fall promptly on the same excitation, which is consistent with a common electronic origin. Against equating them: (a) magnitude: at ~3.2-3.7 mJ cm-2 the SHG intensity falls by 0.26-0.32 and the superlattice by 0.089-0.10 (SI Fig. 6b gives -0.024 per mJ cm-2, i.e. -0.089 at 3.7). If both intensities depend on η through the same power, the fractional changes should match; they differ by a factor of about 3, and the paper does not give a relation. (b) fluence dependence: SHG saturates above ≈ 3 mJ cm-2 (SI Fig. 6c) while the superlattice is linear to 4-5 mJ cm-2 (SI Fig. 6b), so the two are not the same function of fluence. (c) No control for the pump-induced change of the linear reflectance/absorption at 1300 nm and 650 nm, which also changes the detected SH intensity without any change of order, is shown; ref. 22 mentions only a probe-wavelength reflectance check (below 3%, in a supplement the sub-agent could not see, for the bulk crystal) [C-001]. (d) The two probes sample different depths (SH light at 650 nm in reflection vs a diffraction signal through ~100 nm).

**Literature.** Ref. 25 (bulk YbFe2O4; the sub-agent's reading of its figures) reports that the SHG intensity follows the c-axis correlation of the charge order, while the in-plane order persists above the 3D transition and gives "partial cancelation" of the polarization; its SHG shows "a minor change between 300 and 400 K" and falls above 400 K, where the 3D order is lost [C-010]. Ref. 8 (BaTiO3 film) writes I_SHG ∝ |χ(2)|² ∝ |Ps|² and says this "gives direct access to the magnitude of the spontaneous polarization", while also stating that χ(2) is determined "mostly" by the electric susceptibility and to a smaller extent by structure, and in the same experiment the probe-wavelength reflectivity rose by 7% within 350 fs against a 10% SHG drop, so linear-optical changes at the probe are not negligible there [C-050]. Ref. 22 treats I_SH as ∝ |P|² and reads d11 as the in-plane polarization, without measuring charge order, and for the bulk crystal checked the 1300-nm reflectance change (below 3%) [C-001]. The identification of the SHG response with η is therefore an inference in the literature as well; the proportionality to |P|² is the usual working assumption (the authors' best reply), and the finding stands on the missing linear-optics control and the η-equivalence, not on that assumption.

**Alternatives.** (i) A transient change of the linear optical constants at 650/1300 nm. (ii) Resonant changes of χ(2) from excited carriers without a change of order. (iii) A different weighting of order amplitude vs. polar stacking correlations in the SHG and the superlattice. None is tested.

**Standard practice.** A control measuring the transient reflectivity at the probe wavelengths, or a model relating I_SH and I_SL to η (P-6, P-7, P-26).

**Strongest reading.** The in-plane SHG intensity (-0.26 to -0.32) and the superlattice intensity (-0.09) both fall within ≈ 0.3 ps, consistent with a prompt reduction of the polar charge-ordered state. That they measure the same η is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; SI Fig. 6b,c; C-010; C-050
- **Would settle it:** Transient reflectivity at 650 and 1300 nm under the SHG pump conditions, and SHG and superlattice measured on the same sample at the same fluences with a stated relation to η.
- **Summary:** The SHG and superlattice drops differ threefold in size and in fluence dependence, and no control excludes a linear-optics origin.

### C-05: The SHG signal "directly probes the in-plane polarization"

**Claim (verbatim).** "The second-harmonic signal, which directly probes the in-plane polarization" (Abstract)

**Internal evidence.** The SHG configuration is pump and probe ∥ a, the d11 component, in reflection (Methods p. 27; SI Note 2). The intensity measured is ∝ |χ(2)|², not the polarization, and no calibration to a polarization value is given. The paper's own p. 14 text says that the collapse "reflects the partial melting of the same in-plane charge order ... rather than a loss of the polarization as a whole", and Fig. 4b,c describes the polarization vector as an inferred quantity (E-04). The title and abstract nonetheless present the SHG as a direct polarization response.

**Literature.** Ref. 22 interprets I_SH ∝ |P|², d11 and d33 as the in-plane and c-axis polarization, as its own inference [C-001]; ref. 8 uses the same proportionality ("direct access to the magnitude of the spontaneous polarization") but states that χ(2) is mostly set by the electronic susceptibility and less by structure, so the SHG drop is not a pure structural or order-parameter readout [C-050]. Fiebig et al. 2005 (abstract only: a review of SHG in magnetically ordered crystals, where charge and spin arrangements both determine the symmetry) does not decide the point [C-054].

**Alternatives.** See C-04: the d11 intensity reports on the symmetry-breaking polar charge order through |χ(2)|², and on the linear optical response of the probe light.

**Standard practice.** SHG is an accepted probe of polar order; calling it a direct measure of polarization requires a stated relation and a control (P-26).

**Strongest reading.** The d11 SHG intensity is a symmetry-allowed, polar-order-sensitive probe of the charge-ordered state whose in-plane component it reflects; it is a proxy for, not a measurement of, the in-plane polarization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 14; Methods p. 27; C-001; C-050
- **Would settle it:** A measured relation (or a model) between I_SH and the polar order, with the transient reflectivity control of C-04.
- **Summary:** SHG intensity ∝ |χ(2)|² is a proxy for polar order, as refs. 8 and 22 also use it; the paper itself says its drop is not a loss of the polarization as a whole, and no linear-optics control is shown.

### C-06: SHG plateau consistent with the persistent in-plane suppression in bulk LuFe2O4

**Check.** Ref. 22's text states that the in-plane SH intensity "hardly returns ... even after 200 ps"; its figures in the arXiv version run to 3 ps [C-001]. The plateau at -0.23 to -0.27 in Fig. 2c (to 50 ps) is consistent with that statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work states that the in-plane SHG stays suppressed to 200 ps, as the plateau in Fig. 2c suggests.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (D-08, E-02, E-03, E-04), C-02 (D-07)
- Registry changes made in this phase: none
