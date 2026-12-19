# Group C: Fast charge-order and SHG response

### C-01: superlattice and SHG change immediately, within ~100 fs

**Claim (verbatim).** "both the (1/3 1/3 14.5) superlattice reflection (Fig. 2b) and the SHG intensity (Fig. 2c) change immediately after photoexcitation, collapsing within ~100 fs" (p. 14). Judged here on timing; extent is C-02.

**Internal evidence.** Fig. 2c (SHG, 100-fs response): ΔI/I falls from 0 to about -0.3 within ~0.15-0.2 ps, with a minimum of about -0.35 at ~0.2 ps. Fig. 2b (XFEL): ΔI/I reaches about -0.05 at ~0.1 ps and about -0.1 at ~0.27 ps; the high-resolution fit of Fig. 3a puts the background drop at about -0.065 within the ~30-fs response. The raw superlattice trace is slower than the response function because of the oscillation (explained in the text, p. 15); the "~100 fs" for the superlattice is a fit result, with τbg not reported (Methods p. 27-28). The SHG number is limited by the 100-fs response, so it is an upper bound. In either case both changes are complete within about 0.3 ps, against a lattice (Δq) that is unchanged within ±0.3e-3 Å^-1 until ~3 ps (B-01): the ordering "SHG and superlattice before c-axis strain" is clear from the figures. Time zero is not defined for either experiment (Methods), but a possible offset of 100 fs does not matter for a ~15 ps comparison.

**Literature.** [C-002] reports for LuFe2O4 an in-plane SHG decrease with a fitted time constant of about 0.12 ps (preprint version, 30-fs pulses) and a plateau after ~200 ps; consistent in kind with the SHG here.

**Alternatives.** The ordering would be an artefact only if the XFEL and SHG clocks were offset by more than ~1 ps, which nothing suggests.

**Standard practice.** Fitted rise times with errors, and a measured cross-correlation or t0 reference, are normal (P-3, P-22). They are missing; the figures still bound the timing.

**Strongest reading.** Both signals change within ≲0.3 ps and the superlattice step is resolution-limited, all before any c-axis lattice change at the ≥3 ps level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c, 3a; C-002
- **Summary:** SHG and superlattice change within ~0.1-0.3 ps, long before the ~3-15 ps c-axis response.

### C-02: "collapse" (extent of the fast changes)

**Check.** The abstract says the SHG and the superlattice reflection "collapse". The figures show ΔI/I ≈ -0.09 to -0.10 for the superlattice at 3.7 mJ cm^-2 (Fig. 2b; Supp. Fig. 6b: -0.089 at 150 fs) and ΔI/I ≈ -0.25 to -0.35 for the SHG at 3.2 mJ cm^-2 (Fig. 2c), i.e. at most about a third of the intensity, and the SHG saturates at about -0.26 for fluences ≳3 mJ cm^-2 (Supp. Fig. 6c). The main text itself describes the SHG change as "partial melting" (p. 14). The word "collapse" in the abstract suggests loss of the order, which the data do not show; the superlattice only reaches -0.65 at 1 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b-c; Supp. Fig. 6b-c
- **Summary:** The fast changes are about -0.1 (XRD) and -0.25 to -0.35 (SHG) of the intensity, partial, not a collapse.

### C-03: SHG directly probes the in-plane polarization

**Check.** The configuration (pump and probe polarized along a) isolates the d11 element of the SHG tensor, a susceptibility whose square gives the intensity. In a polar crystal this is a standard sensitive probe of broken inversion symmetry [C-011] (abstract). It is not a direct measure of the polarization magnitude: χ(2) also depends on the electronic resonances at 1300 and 650 nm and on the linear optical response, and [C-001] reports that in bulk YbFe2O4 the SHG tracks the c-axis correlation length of the charge order. Pump-induced changes of reflectivity or absorption at 650 and 1300 nm were not measured on this film (Q-10); the same group's LuFe2O4 paper [C-002] did measure the pump-induced reflectance change at 1300 nm and found it below 3% (0.5% in the ac plane), small against the SHG change, which makes an optical artefact less likely for the fundamental but was neither done here nor covers the 650 nm harmonic or the Yb compound. The statement is acceptable as a description of what is monitored (d11); "directly probes the polarization" needs the qualification that intensity ∝ |d11|² is an indirect measure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** pump-induced reflectivity/absorption at the fundamental and SH wavelengths, or SHG at a second probe wavelength.
- **Basis:** paper: Methods p. 27; C-011; C-001
- **Summary:** d11 SHG tracks the in-plane polar order but intensity is an indirect measure and optical changes were not separated.

### C-04: SHG collapse is partial melting of the same charge order η the superlattice tracks

**Claim (verbatim).** "its immediate collapse reflects the partial melting of the same … charge order, η, tracked by the superlattice reflection" (p. 14)

**Internal evidence.** The text ties SHG and the superlattice to one order parameter η. Five things in the paper's own material fit this poorly. (1) Amplitude: ΔI/I(SHG) ≈ -0.26 to -0.35 at 3.2 mJ cm^-2 against ΔI/I(superlattice) ≈ -0.09 at 3.7 mJ cm^-2 at the same fast time (ratio about 3). The initial slopes per unit fluence differ by about 3.8 (SHG ≈ -0.09 per mJ cm^-2 up to 2.4, from Supp. Fig. 6c; XRD -0.024 per mJ cm^-2, Supp. Note 4). If both intensities scale as η², the relative changes should agree; the paper does not discuss the factor (a probe-depth weighting is possible: SHG in reflection weights the surface region, XRD averages the whole ~100 nm film). (2) Fluence dependence: SHG saturates at about -0.26 above ~3 mJ cm^-2 while both X-ray signals stay linear to 4-5 mJ cm^-2 (Supp. Fig. 6); a common η would give a common dependence. (3) The superlattice intensity at 10 and 15 keV is not resonant at the Fe K edge (7.11 keV), so its sensitivity to valence contrast is small; [C-006] states, for the (0 3 0) charge-order reflection of a charge- and orbital-ordered manganite (Pr0.5Ca0.5MnO3), that "the intensity off-resonance originates from the accompanying structural distortion", and [C-013], a review, describes the off-resonant intensity of a nickelate reflection as "sensitive to purely structural dynamics". Both are other compounds and other edges; they show what a charge-order reflection can measure off resonance, not what this one does. The paper itself says the superlattice reflects both η and the ionic displacement "in principle" (p. 11-12) but then treats the early drop as η. (4) [C-001] ties the SHG in bulk YbFe2O4 to the c-axis correlation length of the charge order, which is the degree of freedom the paper later says the SHG is insensitive to (E-07). (5) Optical-response changes at the SH and fundamental wavelengths are not separated (C-03).

**Literature.** See (3) and (4); no cited work shows that SHG and the superlattice in this class of material measure the same η after excitation.

**Alternatives.** (a) SHG change from pump-induced modification of the resonant optical response, with no change in order; (b) early superlattice change from ionic displacement coupled to the charge order (the paper's own uIS), not valence contrast; (c) different probed depths.

**Standard practice.** Disentangling charge and structure in a charge-order reflection uses diffraction at and below the relevant absorption edge [C-006]; cross-checking an optical probe uses a second wavelength and the pumped linear response (P-23, P-27). Neither was done; both are the field's usual route to this statement.

**Strongest reading.** Both signals respond within ≲0.3 ps and in the same direction; the SHG d11 intensity drops by about a quarter to a third and the superlattice by about 9% in this window. That both reflect the same electronic order parameter is a hypothesis consistent with, but not shown by, the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none (depends on C-01, C-03)
- **Would settle it:** time-resolved diffraction at the Fe K edge and below it (the Rettig method [C-006]), together with SHG at a second probe wavelength and the pump-induced reflectivity at 650 and 1300 nm.
- **Basis:** paper: Fig. 2b-c; Supp. Fig. 6; Methods p. 25-27; C-006; C-013; C-001
- **Summary:** Both respond in <0.3 ps, but a 3x amplitude difference, SHG saturation against linear XRD and non-resonant X-rays leave the common-η identification untested.

### C-05: X-ray responses scale linearly with fluence with unchanged dynamics

**Check.** Supp. Fig. 6a-b (p. 51): Δq(+15 ps) linear from 0.5 to 5.1 mJ cm^-2 and ΔI/I(150 fs) linear from 0.5 to 4.0 mJ cm^-2, slopes -3.0e-4 Å^-1 and -0.024 per mJ cm^-2, intercepts consistent with zero; Supp. Fig. 7 (p. 52): three fluences, 0.93-3.7, -0.6 to 3 ps, traces approximately collapse when divided by fluence. The linear arithmetic checks against Fig. 2a-b (B-05, extraction). This covers the amplitude at two delays and the first 3 ps. It does not cover the SR record: the ΔI/I of about -0.65 at ~1 ns (3.7 mJ cm^-2) is seven times the linear extrapolation of the 150 fs response, so the ns response is not in the linear regime of the early one, no fluence series was taken with SR (Supp. Note 4 says "this conclusion applies equally to both", which was not tested), and the oscillation's own fluence scaling is read off Supp. Fig. 7 only qualitatively (0.93 mJ cm^-2 trace is noisy). Two XFEL scans at the same nominal fluence also differ by 20-25% in dip depth (Fig. 2b about -0.10 against Supp. Fig. 7a about -0.08, ±0.005).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** the SR ΔI/I and Δq at ~1 ns for at least three fluences.
- **Basis:** paper: Supp. Figs. 6a-b, 7; Fig. 2b, 2e; Supp. Note 4 (p. 14)
- **Summary:** Linearity is shown for XFEL amplitudes at 150 fs and 15 ps and for the first 3 ps, not for the ns SR response.

### C-06: SHG saturation above ~3 mJ cm^-2

**Check.** Supp. Fig. 6c (p. 51): points to 2.4 mJ cm^-2 on a line, the three highest at about -0.26 to -0.27 (point scatter ~0.02); no per-point uncertainty. The reading is consistent with the text; the statistics are thin (three points define the plateau).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Supp. Fig. 6c shows a flat SHG response of about -0.26 for the three highest fluences, without error bars.

### C-07: SHG plateau after the initial drop

**Check.** Fig. 2c: after about -0.35 at 0.2 ps the signal relaxes to about -0.25 by ~1 ps, then stays at -0.24 ± 0.02 out to 50 ps, with small wiggles of about ±0.02 in 1-3 ps. The plateau description is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c shows a constant ΔI/I of about -0.25 from ~1 to 50 ps.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (F-01), C-04 (D-09, E-07, E-08, F-01), C-07 (E-07)
- Registry changes made in this phase: none
