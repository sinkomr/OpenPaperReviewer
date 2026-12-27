# Group B: In-gap bound states and the magnetic-field test

### B-01: In-gap resonances at the dumbbell defects

**Claim (verbatim).** "Tunneling spectra taken at the center of dumbbell defects show strongly suppressed coherence peaks as well as pronounced resonance peaks inside the superconducting gap" (p. 4)

**Internal evidence.** Fig. 1e (type A): coherence peaks at the defect are reduced relative to the away-from-defect spectrum and a sharp peak sits at −2.7 meV (read ±0.3 meV); a weak feature at about +3 meV. Fig. 1f (type B): a peak at −8.3 meV (read ±0.3 meV), about 2 meV inside the inner coherence peak seen at about −10 meV away from the defect. Fig. 2e (another type A defect): peak at −4.4 meV. Fig. 3d: −1.92, −5.04, −7.44 meV for three further type A defects, and the histogram of 70 defects (Fig. 3f). So the observation is repeated over many defects. The type B state at −8.3 meV is close to the gap edge, as the paper says ("near the inner coherence peak"), so it is not unambiguously "inside the gap" by more than the peak width; the paper's own introduction notes that states near the edge are hard to separate from coherence peaks.

**Literature.** Compatible with ref. 21, which reports an in-gap state at about 3 meV below E_F on a dumbbell defect on the same system [C-006].

**Alternatives.** An unrelated defect resonance of the normal state shifted into the gap by the lock-in smearing is excluded by the shape (a narrow peak inside a clean gap, Fig. 1e black curve). Tip effects are not excluded in the main text, but the repetition over defects and the independent ref. 21 report make them unlikely.

**Standard practice.** Spectra at several defects with the gap spectrum away from them (P-3, P-19). Temperature and modulation of Fig. 1e-f are not stated in the caption (P-5).

**Strongest reading.** Fe-site dumbbell defects of types A and B carry a conductance resonance below E_F inside the gap (type A) or near its inner edge (type B).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e-f, Fig. 2e, Fig. 3d, f; C-006
- **Summary:** The resonances are shown in several figures and on many defects; type B's is near the gap edge.

### B-02: Resonance up to three times the normal-state conductance

**Check.** Fig. 2e shows a peak of about 3.5 a.u. against about 0.65 a.u. at −20 meV and about 1.0 a.u. at +20 meV (read ±0.1 a.u.), i.e. a ratio of 3.5 to 5. "Normal state conductance" is not defined (the 77 K spectrum, S9, is missing). Within that ambiguity the statement "up to three times" is of the right size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2e gives a ratio of 3.5 to 5, depending on the reference level; the reference is undefined.

### B-03: No shift or splitting in field (4.3 K spectra)

**Claim (verbatim).** "no shift or splitting of these peaks are observed up to 9 T out-of-plane or 2 T in-plane fields" (p. 5)

**Internal evidence.** Fig. 1e: the type A peak sits at −2.7 meV at 0, 2 T (in-plane) and 9 T (out-of-plane), on the dashed guide line; reading the 300 dpi crop gives a position change below 0.3 meV (about 1-2 px at 6.2 px/meV). Fig. 1f: the type B peak stays at −8.3 meV within 0.3 meV. The FWHM of the type A peak is about 2.5 ± 0.5 meV at 0 T and similar at 9 T. One spectrum per field per defect; the temperature, the modulation and whether the same tip state was kept are not stated in the caption. The paper's Methods give 0.5 mV rms as the default modulation: its broadening is about 2.5 V_rms ≈ 1.2 meV, to be added to the thermal broadening at 4.3 K of about 3.5 k_B T ≈ 1.3 meV; quadrature sum about 1.8 meV (calculation, ±0.3 meV, standard rules of thumb for lock-in and Fermi-function smearing; not from a source opened in this run). The observed FWHM of 2.5 meV is therefore close to the instrumental one.

**Literature.** For a Zeeman shift of a spin-1/2 bound state of g ≈ 2, E = E0 + g μB B S gives about 0.52 meV at 9 T (μB = 0.0579 meV/T); ref. 31 measured exactly this linear shift in KFe2Se2 at 0.4 K, slope about 0.06 meV/T [C-004]. A shift of that size would be seen as about 1.5 px against the dashed lines in Fig. 1e; none larger than about 0.3 meV is present.

**Alternatives.** Peak pinning by a gap edge (not applicable to the type A state, well inside the gap); a different defect or tip state at each field (not excluded; only one defect per type shown in the main text).

**Standard practice.** A fit of peak position versus B with uncertainty (P-25), and the same test on a known magnetic defect (done in ref. 31, not here).

**Strongest reading.** For one type A and one type B defect, the resonance energies do not move by more than about 0.3 meV between 0 and 9 T, within the plot-reading uncertainty; no splitting is visible, with the caveat that a splitting of about 1 meV is smaller than the 2.5-4 meV linewidth.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e-f; C-004
- **Summary:** The 9 T spectra of one defect of each type show no shift above about 0.3 meV; the number of defects tested and the fit are not given.

### B-04: Resolution at 400 mK

**Claim (verbatim).** "tunneling spectroscopy measurements at 400 mK with improved energy resolution of 0.36 meV, as determined by measuring the superconducting gap of a well-known superconductor Pb (Supplementary Fig. S5)" (p. 5)

**Check.** The only evidence is S5 (missing). A resolution of 0.36 meV needs a thermal broadening of 3.5 k_B T ≈ 0.12 meV at 0.4 K and a lock-in modulation of at most about V_rms ≈ 0.1 meV (calculation, as in B-03); the Methods state a default modulation of 0.5 mV rms, so the modulation for S6 must be different, and is not stated. The Zeeman splitting stated, "1 meV", matches g μB B = 1.04 meV at 9 T for g = 2 (a splitting between the two spin branches); a single branch shifts by half of that (B-03).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, S5 not available; p. 11 (modulation)
- **Would settle it:** S5 and the modulation amplitude for S6
- **Summary:** The 0.36 meV resolution rests on S5 and implies a modulation well below the stated 0.5 mV default.

### B-05: No shift or splitting at 400 mK, 9 T

**Check.** The evidence is S6 (missing). The text says fluctuations in energy within resolution and no linear dependence, with no values or fit.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: p. 5, S6 not available
- **Would settle it:** S6 with peak positions against field and a fit slope with uncertainty
- **Summary:** The higher-resolution field series is in missing material.

### B-06: The defects are not magnetic

**Claim (verbatim).** "These results show unambiguously that the dumbbell defects, both type A and type B, are not magnetic." (p. 5)

**Internal evidence.** B-03 shows no linear Zeeman shift above about 0.3 meV up to 9 T for one defect of each type (Fig. 1e-f); B-05 (400 mK) is in missing material. The comparison case is KFe2Se2 where a linear shift of a sharp (about 1 meV wide) resonance was resolved [C-004].

**Literature.** A shift-free resonance excludes a free spin-1/2 moment of g ≈ 2 that is polarised by the field, as in ref. 31 [C-004]. It does not exclude moments that do not polarise this way: a Kondo-screened or S = 0 state, or a moment with an anisotropic or small g. The framework in ref. 21, which the paper cites, says that in the sign-changing scenario a nonmagnetic bound state is "doubly degenerate" and a field "should split the resonance peak as long as" the potential scattering is nonzero, and that in the sign-preserving scenario with magnetic scattering the field "shifts the peak without splitting" [C-006]. So for a nonmagnetic spin-degenerate bound state the same Zeeman energy g μB B = 1.04 meV at 9 T (calculation) should split the line; Fig. 1e-f show neither a shift nor a visible broadening. The data therefore match neither prediction in the form given; a splitting of about 1 meV would widen a 2.5 meV line by roughly 15-25% (two equal lines 1.04 meV apart: 2.5 meV becomes about 2.8 meV for Gaussian and about 3.1 meV for Lorentzian shapes; Phase 7 recomputation), which a one-spectrum comparison does not rule out. The paper does not discuss this.

**Alternatives.** (a) A local moment that does not follow a free-spin Zeeman law (screened, small g). (b) A nonmagnetic scatterer that is Zeeman-split by an amount hidden in the linewidth at 4.3 K, so that the test cannot discriminate. (c) A bound state of magnetic origin whose energy is set by the exchange coupling and shifts little (a classical-spin YSR state). The text excludes (a) and (c) only by the null result itself, and (b) only by S6, which is missing.

**Standard practice.** A magnetic/non-magnetic discrimination by field needs the expected shift for each case, a fit with uncertainty, and a calibration on a known magnetic case on the same instrument (P-24, P-25). Only the first part is in the main text, in words.

**Strongest reading.** For one type A and one type B defect, a free spin-1/2 moment with g ≈ 2 is excluded by the absence of a shift above about 0.3 meV up to 9 T; this is evidence for, not a proof of, a defect without a polarisable moment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1e-f; p. 5; C-004; C-006
- **Would settle it:** S6 with fitted slopes, plus a calculation (or a spin-polarised measurement) of the local moment of the Fe-vacancy defect
- **Summary:** The null Zeeman shift excludes a free spin-1/2 moment but not other magnetic scenarios, and "unambiguously" is not shown.

### B-07: Contrast with KFe2Se2

**Claim (verbatim).** "where the Zeeman shift of ≈ 1 meV (at 9 T) is resolved at 400 mK, as well as a clear linear magnetic field dependence of the energy position of the bound states." (p. 5)

**Check.** Ref. 31 (opened, full text) reports a linear field dependence E = E0 + g μB B S with g = 2.07 ± 0.07 at 0.4 K, up to 11 T, on Fe-vacancy bound states of KFe2Se2 [C-004]. From Fig. 3G of ref. 31 the type B vacancy resonance goes from about 1.7 meV at −9 T to about 2.8 meV at 11 T (about 0.06 meV/T) and the type A from about 2.5 to 1.2 meV; so the shift of one resonance at 9 T is about 0.55-0.6 meV (read ±0.1 meV), and the separation between the two vacancy types at 9 T is about 1.2-1.3 meV (data points 2.70 and 1.41 meV; the fitted lines give about 1.2 meV). The paper's "≈ 1 meV (at 9 T)" matches the latter (or g μB B), not the shift of a single resonance. The linear dependence and the resolution at 0.4 K are confirmed. Ref. 31 also reports the resonances as sharp (about 1 meV wide) [C-004].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; C-004
- **Summary:** Ref. 31 shows the linear shift at 0.4 K; the single-resonance shift at 9 T is about 0.6 meV, not 1 meV.

### B-08: "Consistent with a sign-changing order parameter"

**Claim (verbatim).** "The bound states exhibit no energy shift or splitting under an applied magnetic field, consistent with a sign-changing order parameter." (p. 1)

**Internal evidence.** The field data (B-03) bear on whether the defect carries a polarisable moment, not on the sign of the gap; the link to sign change runs through the premise F-01 (a nonmagnetic defect gives in-gap states only if the gap changes sign), which is itself qualified (F-01).

**Literature.** See B-06: the cited framework [C-006] expects a field to split a nonmagnetic bound state in a sign-changing state, so "no shift or splitting" is not what that scenario predicts at face value.

**Alternatives.** A sign-preserving state with a resonant nonmagnetic defect (F-01) is equally consistent with a null field response.

**Standard practice.** The statement is hedged ("consistent with") but sits in the abstract as support.

**Strongest reading.** The null field response is consistent with the defect being nonmagnetic, which together with F-01 is compatible with a sign-changing gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1e-f; C-006; C-001
- **Would settle it:** the same as B-06, and a model of the bound state in the sign-preserving, resonant-scatterer case
- **Summary:** The null field response speaks to magnetism, not to the sign of the gap.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
