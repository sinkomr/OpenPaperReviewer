# Group C: Femtosecond response of the superlattice reflection and SHG

### C-01: Superlattice and SHG signals "collapse" within about 100 fs

**Claim (verbatim).** "both the (1/3 1/3 14.5) superlattice reflection (Fig. 2b) and the SHG intensity (Fig. 2c) change immediately after photoexcitation, collapsing within ~100 fs" (Results, p. 14; also in the Abstract and Introduction, p. 9)

**Internal evidence.** The sizes and timing, read from the figures:
- Superlattice, Fig. 2b (3.7 mJ cm-2): ΔI/I reaches about -0.10 at 0.28 ps (including the coherent oscillation); the background step fitted in Fig. 3a is about -0.065 and is completed in about 0.07 ps. The suppression at 1 ns is about -0.6 (Fig. 2e, SI Note 3: -0.65). The fast step is therefore about 11% (-0.065) to 17% (-0.10) of the eventual drop and about 7 to 10% of the initial intensity. In the measured trace itself (not the fitted background) the fall is from 0 at about 0 ps to about -0.06 at about 0.1 ps (Fig. 3a).
- SHG, Fig. 2c (3.2 mJ cm-2): ΔI/I reaches about -0.35 at about 0.25 ps and settles at about -0.25; SI Fig. 6c shows it saturating near -0.26 above about 3 mJ cm-2, so the intensity is reduced to about 75% and no further (amplitude reduced by about 14%). That is a partial reduction, not a loss of the signal.
- Timing: the SHG response is limited by the 100-fs pump (Methods) and is resolved only as "within about 0.25 ps". For the superlattice the response is limited by a 30-fs response (A-08), and the abstract's "~100 fs" is not a fitted number: the fit has a background time constant τbg (Methods, p. 28) whose value and uncertainty are not reported, while the figure shows a step completed in under 0.1 ps. The Introduction's "within our ~100-fs instrument response" (p. 9) matches the SHG response, not the XFEL one.
- The sizes at 150 fs agree across figures: SI Fig. 6b gives ΔI/I = -0.024 × 3.7 = -0.089 at 150 fs against about -0.085 read from Fig. 2b.

**Literature.** Ref. 22 [C-001] found for bulk LuFe2O4 an in-plane SHG decrease with a time constant of about 0.12 ps and a total amplitude reduction of about 14% (intensity about 29% at 10.7 mJ cm-2), consistent in character with the SHG trace here.

**Alternatives.** The SHG intensity can fall because of a transient change of the linear optical response at 650 nm or 1300 nm (absorption changes after a charge-transfer excitation), without a change in polar order. Ref. 22 bounded the 1300 nm reflectance change at below 3% for the bulk crystal [C-001]; no such control is given for this film or at 650 nm. The fast X-ray step could include a Debye-Waller or electronic contribution; the superlattice structure factor is sensitive to both charge and displacement (p. 11), and the paper does not separate them.

**Standard practice.** An IRF-limited timescale is reported as an upper bound with a fit value and uncertainty (P-3, P-9). The magnitude should be stated beside "collapse" (P-14). A linear-optics control belongs with TR-SHG (P-27).

**Strongest reading.** Both the in-plane SHG intensity and the superlattice intensity start to fall within the instrument response, within roughly 0.1 to 0.25 ps: the SHG intensity by about 26 to 35% and the superlattice intensity by about 7 to 10%, against a nanosecond-scale suppression of about 60% for the superlattice. The initial response is a fast partial reduction, not a collapse; the superlattice timescale is an upper bound read from a figure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c, 3a, SI Fig. 6b, 6c; C-001
- **Would settle it:** the fitted τbg and its uncertainty for the superlattice and the SHG trace, with a linear-reflectivity trace at 1300 nm and 650 nm for the film.
- **Summary:** fast IRF-limited drops are seen, but they are partial (superlattice about 7 to 10%, SHG about 26 to 35%), not a collapse, and the ~100 fs is not a fitted value.

### C-02: SHG "directly probes the in-plane polarization"

**Claim (verbatim).** "The second-harmonic signal, which directly probes the in-plane polarization" (Abstract)

**Internal evidence.** The SHG measured is the reflected d11 channel at about 650 nm for a 1300-nm probe with both polarizations ∥ a (Methods, p. 27). SHG intensity is proportional to |χ(2)|²; the polarimetry (SI Fig. 3) shows that the film's signal has Cm tensor form. The signal is a nonlinear susceptibility of the whole crystal, which in a polar structure depends on polar order, but it is not a measurement of the polarization magnitude or direction, and the ratio of SHG change to polarization change is not established. SI Note 4 shows the SHG change saturates near -0.26 at fluences ≳ 3 mJ cm-2, which a polarization that is simply reduced in proportion to excitation would not do. No reflectivity or absorption control at the probe and SH wavelengths is given for the film.

**Literature.** Ref. 25 [C-002] says SHG is sensitive to the polar structure and, in bulk YbFe2O4, tracks the c-axis correlation length of the charge order rather than the crystal symmetry alone. Fiebig et al. [C-014, abstract only] present SHG as a probe of the symmetry of charge and spin arrangements. Ref. 22 [C-001] bounded the reflectance change at 1300 nm for bulk LuFe2O4.

**Alternatives.** Resonant changes of χ(2) or of the SH absorption caused by the excited carriers; depth weighting (ref. 25 [C-002] gives about 50 nm as the penetration depth of 3.1 eV light in YbFe2O4; the depth sampled by the reflected 1.9 eV SH light is not stated in the paper, whereas the X-rays sample the full 100 nm); and the d11 channel's sensitivity to both in-plane ordering and the c-axis stacking correlation.

**Standard practice.** Time-resolved SHG is normally supported by the linear-optics change and a polarimetry of the pumped state (P-27); ref. 22 did the polarimetry of the pumped state in the bulk crystal.

**Strongest reading.** The in-plane (d11) SHG intensity is a signal of the polar charge-ordered state of the film and changes by about 25% under excitation; it is a sensitive indicator of in-plane polar order and not a direct measure of the in-plane polarization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 27, SI Note 2, SI Fig. 6c; C-001, C-002
- **Would settle it:** the transient linear reflectivity at 1300 nm and 650 nm for the film, and the pumped-state polarimetry as in ref. 22.
- **Summary:** SHG tracks polar order, but "directly probes the in-plane polarization" is stronger than an intensity change with no linear-optics control can show.

### C-03: SHG and the superlattice reflect "the same" in-plane charge order η

**Claim (verbatim).** "its immediate collapse reflects the partial melting of the same … charge order, η, tracked by the superlattice reflection" (Results, p. 14)

**Internal evidence.** Asserted, with no test. Against it: the superlattice change is linear in fluence (SI Fig. 6b, to 4 mJ cm-2) while the SHG change is linear only to about 2.4 mJ cm-2 and then flat (SI Fig. 6c); at about 3.2 to 3.7 mJ cm-2 the superlattice ΔI/I is about -0.08 to -0.09 against the SHG's about -0.27, a ratio of about 3.5, and the two respond with different shapes in the first picosecond (superlattice dip -0.10 then back to -0.06, SHG dip -0.35 then back to -0.25). The paper itself says the superlattice structure factor "can, in principle, reflect changes in both η and the structurally coupled displacement" (p. 11).

**Literature.** Ref. 25 [C-002] reports that the bulk SHG follows the c-axis correlation length of the charge order, and stays nearly constant between 300 and 400 K while the superlattice peaks weaken; it does not establish SHG as a measure of the in-plane order parameter that the superlattice intensity measures.

**Alternatives.** The two observables share a symmetry origin but need not be proportional; the SHG sees a different depth, a different order of the susceptibility and a different fluence response.

**Standard practice.** Two probes of one order parameter are shown to scale together (P-13), here across the amplitude, the fluence dependence and the time dependence.

**Strongest reading.** Both signals fall at the earliest times; their relation to one common η is not shown, and the fluence dependences differ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 6b, 6c, Fig. 2b, 2c, p. 11; C-002
- **Would settle it:** the SHG and superlattice measured on the same sample position and fluence, with the SHG fluence below saturation, and the ratio ΔI/I shown against fluence and delay.
- **Summary:** the two signals have different fluence dependences and sizes; equality of the underlying η is asserted, not shown.

### C-04: Linear fluence scaling

**Claim (verbatim).** "responses reported here, including the coherent oscillation discussed below, scale linearly in amplitude with pump fluence over the investigated range, without any accompanying change in their dynamics" (Results, p. 12)

**Internal evidence.** SI Fig. 6a,b: Δq at +15 ps (0.5 to 5.1 mJ cm-2) and the superlattice ΔI/I at 150 fs (0.5 to 4.0 mJ cm-2) are linear with intercepts consistent with zero. SI Fig. 7: three superlattice delay scans (0.93, 1.86, 3.7 mJ cm-2) to 3 ps collapse onto one curve when divided by fluence, including the oscillation. The SR data (Figs. 2d, 2e) are taken at one fluence, 3.7 mJ cm-2, so the nanosecond dynamics have no fluence dependence in the paper, and the dynamics of Δq beyond 15 ps are not shown at more than one fluence. SI Note 4 says the conclusion "applies equally" to the SR data because they were taken at the same fluence, which does not follow. Also the SHG, described as part of the "responses", saturates (C-03).

**Literature.** Not applicable.

**Alternatives.** A slow, thermally driven response would be linear in energy at small excitation and become nonlinear near the transition; the check at one fluence cannot tell.

**Standard practice.** The fluence check applied to each timescale on which a conclusion is drawn (P-8, P-21).

**Strongest reading.** The Δq amplitude at 15 ps and the superlattice amplitude at 150 fs scale linearly with fluence, and the first 3 ps of the superlattice trace has fluence-independent dynamics. The nanosecond amplitude and time constant have no fluence dependence in the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. 6, SI Fig. 7, SI Note 4
- **Would settle it:** the SR superlattice trace at two or three fluences.
- **Summary:** linearity is shown for two amplitudes and the first 3 ps, not for the ns data it is extended to.

### C-05: Continuing decay of the superlattice, unlike the lattice

**Check.** Fig. 2b: about -0.075 at 3 ps, about -0.095 at 10 ps, about -0.16 at 50 ps, monotonic; Fig. 2a shows the lattice trace rising to -1.1 × 10-3 and partly recovering. The statement is a direct reading of the two traces and is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b
- **Summary:** the superlattice keeps falling over 3 to 50 ps while the lattice trace peaks and recovers.

### C-06: SHG plateau

**Check.** Fig. 2c: about -0.25 from about 1 to 50 ps with scatter of about ±0.02. The SHG was measured at 3.2 mJ cm-2, at the start of the saturation of SI Fig. 6c, so a plateau at this fluence could hide a further decrease that the saturated response cannot show. The plateau is observed as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, SI Fig. 6c
- **Summary:** flat at about -0.25 over 1 to 50 ps; measured near saturation.

### C-07: Bulk LuFe2O4 in-plane SHG suppression persists over about 200 ps

**Check.** Ref. 22 [C-001] (arXiv version, full text read): "even after 200 ps Iaba hardly returns to the value before photoexcitation".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** the cited paper reports no recovery of the in-plane SHG within 200 ps.

### C-08: The LuFe2O4 TR-SHG precedent

**Check.** Ref. 22 [C-001] (arXiv version): the in-plane component steeply decreases with τ1 ≈ 0.12 ps, then recovers slightly (τ2 ≈ 0.29 ps); the c-axis polarized SHG decreases and then increases after about 0.2 ps, with d33 about 3% above the ground-state value. The review's use of "collapses" matches the paper's word, although the reported tensor components fall by about 14% (intensity about 29% at 10.7 mJ cm-2). The arXiv version, not the published one, was read in full; the published abstract is the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** the cited paper reports a fast in-plane SHG decrease and a transient c-axis SHG increase after about 0.2 ps.

### C-09: Same photoexcited state "within a single self-consistent time frame"

**Claim (verbatim).** "This combined approach allows us to track the charge order, lattice, and macroscopic polarization responses of the same photoexcited state within a single self-consistent time frame" (Introduction, p. 9)

**Internal evidence.** The SHG is measured in a separate optical set-up (reflection, 1300 nm probe, 100-fs pump, 1 kHz, probe spot about 100 µm, pump spot about 300 µm) at 3.2 mJ cm-2. The XRD data come from two facilities with different pump angles (1° and 15°), spot sizes (pump 500 µm versus 1500 × 800 µm) and 3.7 mJ cm-2. The paper gives neither the absorbed fluence nor the relative time zero between the three set-ups, and the SHG is a reflection measurement whose probed depth is not stated while the X-rays integrate over the film thickness. There is no SHG in the nanosecond window. The two X-ray data sets at the same nominal fluence differ in the lattice response (D-04).

**Literature.** Not applicable.

**Alternatives.** The excitation density, depth profile and relative time zero may differ between the three experiments.

**Standard practice.** Matched excitation conditions, or the absorbed energy density quoted for each (P-5, P-16).

**Strongest reading.** The three signals are measured on the same film at similar nominal fluences, in three separate experiments. A comparison of timescales between them is sensitive to time zero and excitation density only at the level of tens to hundreds of fs; for the comparisons at 15 ps and 1 ns it is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 25-27, SI Fig. 6
- **Would settle it:** the absorbed fluence and the relative time zero for each set-up, and the SHG at the XFEL fluence on the same position.
- **Summary:** same film and nominal fluence only; three set-ups with different geometry, depth sampling and fluence, and no SHG beyond 50 ps.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-03), C-02 (F-02, F-04), C-03 (E-08, F-04), C-06 (D-08), C-09
- Registry changes made in this phase: none
