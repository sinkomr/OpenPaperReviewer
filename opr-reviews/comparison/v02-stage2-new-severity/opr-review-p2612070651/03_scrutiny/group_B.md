# Group B: What each probe measures

### B-01: (0 0 9) shift gives the c-axis lattice constant

**Check.** Bragg's law with q = 2π l / c gives 2π × 9 / 25.11 Å = 2.252 Å^-1, which agrees with the (0 0 9) peak position in Fig. 1d (about 2.25 Å^-1). A shift Δq maps to Δc/c = -Δq/q. The statement is a standard relation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Bragg's law; the recomputed q matches Fig. 1d.

### B-02: Superlattice intensity as a probe of charge order

**Check.** The superlattice reflections are forbidden in the charge-disordered structure and arise from Fe2+/Fe3+ ordering, which the paper attributes to resonant scattering in ref. 16 (record only; not opened, C-011). The paper states in the next sentences that the same structure factor is also sensitive to the structurally coupled ionic displacement, so the claim as written is the weaker one: the intensity is a probe of charge order that also contains a displacement term. No calculation separates the terms (P-23). Standard practice for separating them is resonant diffraction at the Fe K edge, which the paper lists as future work (p. 22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True qualitatively, and the paper states that the intensity also contains a displacement term.

### B-03: Fundamental shifts, superlattice loses intensity

**Check.** The (0 0 9) half is shown by Fig. 1d and SI Figs. 4-5: position shifts, height and width change by less than the 2-3% per-point uncertainty (XFEL) and at most a percent-level reduction in the SR data. The superlattice half has two parts. Intensity loss is plain (Fig. 1e). "Little change in peak position" is not constrained: SI Fig. 5d shows Δq scatter of about +-2e-3 to 5e-3 Å^-1, and the shift expected if the (1/3 1/3 14.5) peak followed the same 0.05-0.06% c-axis strain is about 2e-3 Å^-1 (q = 3.83 Å^-1), so the data cannot tell. SI p. 10 states "at most a small negative shift (≲2e-3 Å^-1)". The claim holds for the fundamental reflection and for the superlattice intensity but not for the superlattice position at the resolution shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 5d; SI p. 10
- **Would settle it:** A fit of the superlattice peak position with an uncertainty small compared with 2e-3 Å^-1, or a statement that the position is unconstrained.
- **Summary:** The position claim for the superlattice peak is within the noise of the expected strain shift.

### B-04: SHG "directly probes the in-plane polarization"

**Claim (verbatim).** "The second-harmonic signal, which directly probes the in-plane polarization" (Abstract)

**Internal evidence.** The SHG is measured in the d11 configuration (pump and probe parallel to a, SH analyzed in the a direction; Methods p. 27) after earlier work established the Cm tensor form (SI Fig. 3, refs. 22, 36). The SHG intensity is proportional to |χ(2)|² and so to the square of a tensor element that vanishes without inversion-symmetry breaking; it is a symmetry-sensitive proxy for the polar order, not a polarization measurement. The paper's own main text says the in-plane SHG collapse is not "a loss of the polarization as a whole" (p. 14) and that SHG "couples predominantly to the valence-ordering pattern, η" (p. 21). The two statements are not the same claim as "directly probes the in-plane polarization". The measured effect is a 25% intensity change (Fig. 2c plateau about -0.24, which saturates at -0.26 for fluences of 3 mJ cm^-2 and more, SI Fig. 6c), about 13% in amplitude, and in LuFe2O4 the tensor components fall by about 14% together (C-002). The SHG is detected in reflection from a volume set by the optical penetration of the 1.3 µm fundamental and the 650-nm second harmonic, which the paper does not give; ref. 25 reports about 50 nm for 3.1 eV light (C-001), a different wavelength, while the X-rays see the whole 100-nm film. No error bars are shown on the SHG traces (SI p. 14).

**Literature.** Refs. 22 and 25 relate the SHG intensity to polar order, and ref. 25 finds it follows the c-axis correlation length of the charge order above 400 K, which is a different variable from the in-plane order the paper assigns it to here (C-001, see B-05).

**Alternatives.** The SHG change can come from a change in the susceptibility of the lattice or of the electronic structure (carrier excitation changes the resonance conditions at 1.3 µm and 650 nm), from interference between domains or layers (ref. 22 attributes its own c-axis SHG increase to this), and from changes in the probed volume. The paper excludes none of these by measurement; only the Cm symmetry of the static film is checked.

**Standard practice.** A polarization-sensitive probe is normally calibrated against the quantity it claims to track: SHG polarimetry before and after excitation (done for the crystal in ref. 22, not for this film), probe-wavelength dependence, or a comparison with an independent polarization measurement (P-25). Here the film's static polarimetry is shown but not the pumped state.

**Strongest reading.** The SHG intensity in the d11 configuration is a symmetry-sensitive probe of the in-plane polar order of the optically probed part of the film, and it falls by about 25% within the pump-probe resolution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 14, p. 21, SI Fig. 6c; C-001; C-002
- **Would settle it:** Rotational-anisotropy SHG of the pumped film at a fixed delay, as in ref. 22 Fig. 3b, with the probe wavelength varied, to show which tensor components change.
- **Summary:** SHG is a symmetry-sensitive proxy for in-plane polar order, not a direct polarization measurement, and the paper itself says so on p. 14.

### B-05: SHG collapse reflects melting of "the same in-plane charge order" as the superlattice

**Claim (verbatim).** "its immediate collapse reflects the partial melting of the same in-plane charge order, η, tracked by the superlattice reflection, corresponding to the loss of order within each W-layer sheet" (p. 14)

**Internal evidence.** What supports it is argument. Both signals drop promptly (Fig. 2b,c). Against it, taken from the paper's own figures: (i) amplitudes differ by a factor of three to four at 3-4 mJ cm^-2 (superlattice about -0.07 to -0.10; SHG about -0.25 to -0.35); (ii) they scale differently with fluence: the superlattice is linear to 4.0-5.1 mJ cm^-2 with a zero intercept, the SHG is linear to about 2.4 mJ cm^-2 and flat at about -0.26 above 3 mJ cm^-2 (SI Fig. 6b,c); if both were functions of one η, saturation should appear in both; (iii) the paper itself says the superlattice intensity also contains an ionic displacement term (p. 12), which SHG is said not to follow, so the two cannot track "the same" quantity by the paper's own account; (iv) SHG is detected at 3.2 mJ cm^-2, the XRD at 3.7 mJ cm^-2, with a 100-fs and a 30-fs pump, different incidence geometry and different probed depths; the delay origin of the three setups is not described. The in-plane SHG response of LuFe2O4 at about 0.12 ps (C-002) is similar in time to what is reported here.

**Literature.** Ref. 25 correlates SHG with the c-axis correlation length of the charge order and finds the SHG nearly unchanged between 300 and 400 K while the c-axis correlation is unchanged (C-001); it does not show SHG tracking the in-plane order parameter η independently of the superlattice intensity.

**Alternatives.** (a) Different observables: the SHG falls by a fraction that is nearly independent of fluence above 3 mJ cm^-2, which would fit a saturated, partial change in a tensor element or a fraction of the probed volume, not a continuous melting of η; (b) the superlattice intensity change is partly displacement (the paper's own term); (c) the depth difference between the probes. None is excluded by a measurement.

**Standard practice.** To identify two probes with one order parameter, the same quantity should be shown to scale and time-evolve the same way, or a model should predict both from one η (P-23, P-25). Neither is done.

**Strongest reading.** Both the superlattice intensity and the in-plane SHG fall promptly after excitation, consistent with a partial loss of in-plane Fe2+/Fe3+ order; that they track one and the same η is assumed, not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2b,c; SI Fig. 6b,c; p. 12
- **Would settle it:** A calculation of the structure-factor and SHG tensor dependence on η and uIS, or SHG and diffraction measured with the same fluence, pump and geometry and compared quantitatively.
- **Summary:** Both signals fall promptly, but their different amplitudes and fluence scaling argue against a single order parameter.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 and B-05 (F-04, F-06, G-04, H-01)
- Registry changes made in this phase: none
