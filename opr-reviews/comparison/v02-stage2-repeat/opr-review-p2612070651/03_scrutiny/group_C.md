# Group C: Prompt response of SHG and the superlattice reflection

### C-01: SHG falls within ~100 fs

**Claim (verbatim).** "the SHG intensity (Fig. 2c) change immediately after photoexcitation, collapsing within ~100 fs" (p. 14; Abstract)

**Internal evidence.** Fig. 2c: ΔI/I falls from 0 to ≈ -0.35 ± 0.02 between about -0.1 and +0.3 ps (points about 0.1 ps apart), then settles at ≈ -0.24 ± 0.02. The stated IRF is ~100 fs, so the fall is resolution-limited; "within ~100 fs" is an upper bound on a time that was not resolved. The "collapse" is to ≈ 65-75% of the static SHG intensity (SI Fig. 6c: ≈ -0.26 at ≥ 3 mJ cm^-2), not a loss of the signal.

**Literature.** Ref. [22] (full text, arXiv version) reports an in-plane SHG fall with τ1 ≈ 0.12 ps and τ2 ≈ 0.29 ps in bulk LuFe2O4 [C-001]; consistent.

**Alternatives.** The fast SHG change could also come from pump-induced changes of absorption or dielectric function at 1300 nm or 650 nm (see C-03); that bears on what it means, not on its timing.

**Standard practice.** Time zero and IRF measured independently (P-5); the 100-fs IRF is stated.

**Strongest reading.** In-plane SHG intensity falls by about a quarter on a timescale at or below ~100-300 fs, limited by the 100-fs IRF.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The SHG drop is prompt and resolution-limited, as in the same group's bulk study; "collapse" means a ~25% intensity loss.

### C-02: The superlattice reflection collapses within ~100 fs

**Claim (verbatim).** "The second-harmonic signal ... and the charge-order superlattice reflection collapse within ~100 fs" (Abstract; p. 14)

**Internal evidence.** Fig. 2b (XFEL): ΔI/I reaches a first minimum of ≈ -0.095 ± 0.01 at ~0.3 ps, then oscillates and settles near -0.07 at 1-3 ps, -0.08 at 10 ps and -0.16 at 50 ps. SR (Fig. 2e, SI Fig. 5b) reaches ≈ -0.6 to -0.65 by ~1 ns at the same stated fluence. The prompt step is therefore about 10% of the intensity and ≈ 14% of the maximum suppression; about 85% of the maximum suppression arrives after the prompt step and about 75% after 50 ps (ΔI/I ≈ -0.16 there). The paper itself calls the SHG-tracked melting "partial" (p. 14), says the superlattice "continues to decay gradually" (p. 14, Abstract) and states that the Fig. 4 extent of melting "is exaggerated for clarity" (Fig. 4 caption), so the amplitude is not hidden; the finding is that the abstract's "collapse" and "within ~100 fs" rest on a fit whose parameters are not given. The "~100 fs" comes from the background term A_bg[1 - exp(-t/τ_bg)] of the fit in Fig. 3a (p. 15, 27-28); τ_bg, A_bg, their uncertainties and the fit window are not reported, and the 30-fs IRF is the only stated limit. The first minimum at 0.3 ps results from the oscillation and background together, as the text says. With ΔI ∝ η² (my assumption; the paper gives no relation), a 9-10% intensity drop is ≈ 5% in η; the SHG drop of ≈ 25% in intensity is ≈ 13% in amplitude. These do not match (C-03).

**Literature.** None specific.

**Alternatives.** The prompt drop may include the displacement part of the structure factor (the paper says the intensity reflects both η and the displacement); heating cannot act within 100 fs.

**Standard practice.** Report fit parameters of every model component with uncertainties (P-3, P-8) and test the timescale against the model (P-10).

**Strongest reading.** The superlattice shows a prompt, resolution-limited partial suppression of ≈ 10% in intensity within a few hundred fs; its timescale "~100 fs" depends on a fit whose parameters are not given. The bulk of the charge-order loss measured by this reflection takes place on ps-ns timescales.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 2e, Fig. 3a, Methods pp. 27-28
- **Would settle it:** the fitted τ_bg with its uncertainty and its sensitivity to the background form, and ΔI/I(t) on a single scale from 0.1 ps to 1 ns.
- **Summary:** Only ~10-15% of the superlattice suppression is prompt; "collapse within ~100 fs" overstates it and rests on an unreported fit.

### C-03: SHG probes the in-plane polarization, and its collapse is partial melting of the same η

**Claim (verbatim).** "Because our SHG measurement specifically probes the in-plane (ab-plane, d11) component of the polarization (Methods), its immediate collapse reflects the partial melting of the same in-plane charge order, η, tracked by the superlattice reflection" (p. 14; Abstract: "which directly probes the in-plane polarization")

**Internal evidence.** The geometry (pump and probe ∥ a, d11) is stated (p. 27). The SHG fall is -0.25 to -0.35 in intensity; the superlattice's prompt fall is -0.09 (C-02): different magnitudes, which the paper does not compare. SHG saturates at ΔI/I ≈ -0.26 above ~3 mJ cm^-2 whereas the superlattice responds linearly (SI Fig. 6, no SHG error bars), which indicates that the two probe different volumes or respond to different things. The SHG is evaluated at 3.2 mJ cm^-2, on the start of the plateau. The paper's own wording differs between abstract ("directly probes the in-plane polarization") and text ("rather than a loss of the polarization as a whole"). With P ≈ 12.9 µC cm^-2 tilted 16.5° from c [25], the in-plane component is 12.9 × sin 16.5° ≈ 3.7 µC cm^-2 (about 28% of |P|) and the c-axis component ≈ 12.4 µC cm^-2.

**Literature.** Ref. [22] relates the d11-geometry SHG to the in-plane projection of the polarization and concludes that "the charge ordering of Fe ions is disturbed by photoexcitation, resulting in a decrease in the ab plane projection component of the electric polarization" [C-001]: the paper's reading follows that earlier one, by the same method and without an independent probe of the charge order; ref. [25] relates SHG to the c-axis correlation length of the charge order, not to the in-plane order alone [C-002].

**Alternatives.** Pump-induced change of the optical response at 1300 nm (fundamental) or 650 nm (second harmonic), which lie in the strong absorption bands of the compound: excited carriers change absorption and χ(2) resonance without a change of charge order; SHG sensitivity to the displacement uIS; different probed depth (SHG ~tens of nm vs X-rays through 100 nm); the partial recovery within ~1 ps. No pump-probe reflectivity at the probe or SH wavelengths is shown, and no model links SHG amplitude to η.

**Standard practice.** Ground a nonlinear-optical observable in the order parameter through at least one additional measurement at the same wavelengths (P-28, P-7).

**Strongest reading.** In-plane (d11) SHG intensity falls promptly and plateaus at ≈ 75% of its static value; this is consistent with a partial reduction of the in-plane polar order. That it measures the same η as the superlattice, or that it is a "direct" probe of the in-plane polarization component, is an assumption, not a result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c, SI Fig. 6c, p. 14 vs Abstract; C-001; C-002
- **Would settle it:** pump-probe reflectivity at 650 and 1300 nm with the same pump, and the SHG amplitude (not intensity) compared with the superlattice amplitude on common fluence.
- **Summary:** SHG falls ~25% promptly; equating it with η, or with the polarization, is not shown.

### C-04: SHG is insensitive to uIS, so the polarization response is electronic and not ionic

**Claim (verbatim).** "SHG, in contrast, couples predominantly to the valence-ordering pattern, η, consistent with the established correlation between SHG intensity and charge-order correlation length in this compound, and is comparatively insensitive to uIS(t) alone. This asymmetry indicates that the polarization response originates from the electronic valence-ordering degree of freedom rather than from the ionic displacement." (p. 21)

**Internal evidence.** The support is that Fig. 2c shows no visible 1.4-THz oscillation. The superlattice oscillation is ≈ ±0.03-0.04 in ΔI/I (Fig. 3a). If SHG responded to uIS with a comparable fractional amplitude it would oscillate by about ±0.03-0.04, against point-to-point scatter of ≈ ±0.02 (Fig. 2c plateau, read off the plot, ±0.01) on points spaced 0.1 ps apart (about seven per period). A null at this sensitivity is weak, and no sensitivity estimate or lock-in analysis is given (P-3, P-22). The claim also does not address ionic motion at other frequencies: the prompt fall happens within ~100 fs, the same time in which ions move at higher-frequency optical modes. Ref. [25]'s correlation is of SHG with the c-axis correlation length Γ, not the in-plane order (see E-05).

**Literature.** Ref. [25] reports that SHG tracks Γ along c and falls when the W-layers decorrelate [C-002]. That is not the paper's reading that SHG couples to the in-plane η and not to inter-layer correlation. Ref. [8] shows an electron-driven polarization change that proceeds faster than strain also in a conventional ferroelectric [C-003], so the distinction between an electronic and an ionic origin requires its own test. Ref. [28] proposes that Tm3+ ordered displacements contribute to the polarization in a sister RFe2O4 [C-008].

**Alternatives.** Ionic contribution to P through displacements other than the 1.4-THz mode; a response of SHG to uIS below noise; probe-depth or resonance effects (C-03).

**Standard practice.** A tensor-resolved or amplitude-resolved calibration of SHG against displacement (structure-factor and χ(2) calculation) (P-28).

**Strongest reading.** Fig. 2c shows no 1.4-THz oscillation above a noise of about ±0.02 per point. That means SHG is not much more sensitive to the shear coordinate than the superlattice reflection is. It does not show that the polarization response is electronic and not ionic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3a, p. 21; C-002; C-003
- **Would settle it:** a calculation of SHG and structure-factor sensitivities to uIS and to charge-order amplitude, and an SHG scan with finer steps and averaging that bounds the 1.4-THz amplitude below the superlattice's.
- **Summary:** A missing oscillation at ±0.02 noise does not separate electronic from ionic origin of the SHG change.

### C-05: SHG plateau

**Check.** Fig. 2c shows ΔI/I ≈ -0.24 ± 0.02 flat from ~1 to 50 ps. The statement matches the plot. Ref. [22] reports persistent suppression to 200 ps in bulk LuFe2O4 [C-001]. SHG beyond 50 ps is not measured in the film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plateau from ~1 ps to 50 ps, as stated.

### C-06: SHG saturates above ~3 mJ cm^-2

**Check.** SI Fig. 6c: linear to ~2.4 mJ cm^-2 and flat at ≈ -0.26 (scatter ~0.02) for the three points at ≳ 3 mJ cm^-2. The saturation rests on those three points without uncertainties (the SI says none are available). It is stated plainly and bears on C-03 (what SHG measures).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sublinear SHG response is shown, from three plateau points without error bars.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-04 (D-06, D-08, E-05, F-03, F-05)
- Registry changes made in this phase: none
