# Group B: ambient-pressure lineshape

### B-01: lineshape changes below 150 K

**Check.** Fig. 1(c,d) shows growing width and weight away from a single Lorentzian on cooling, and Fig. 2(e) the fitted widths. Residuals are not shown, and a small Gaussian is already drawn at 150 K although the caption puts it below 150 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Broadening and asymmetry of the La(2) lines near and below 150 K are visible.

### B-02: short-range order near 150 K

**Claim (verbatim).** "Short-range DW orders are observed near 150 K, well above the development of long-range DW orders at around 139 K." (Abstract)

**Internal evidence.** The evidence is the need for a Gaussian component below about 150 K (Fig. 1c,d) and a gradual rise of 1/T1T (Fig. 2c). The G-component weight versus temperature, fit residuals and a comparison with a single asymmetric line are not given. 1/T1T already rises at 160 K, and T* comes from two hand-drawn lines.

**Literature.** Wang et al. independently report La(2) satellite widths growing gradually below about 150 K, attributed to short-range spin order, and a short-range charge order below about 150 K seen at La(1) [C-002]. Dou et al. see the single-crystal La(2) line change abruptly only below about 133 K [C-001].

**Alternatives.** Critical fluctuations or a spread of local environments (for example oxygen non-stoichiometry) could broaden the line above T_DW without static short-range order; nothing in the paper excludes this.

**Standard practice.** Component weights, residuals and a single-line alternative (P-18); a reference line without the anomaly (P-5).

**Strongest reading.** La(2) lines broaden asymmetrically below roughly 150 K, above the 139 K transition, consistent with another group's report of precursor order.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(c,d), 2(c); C-001; C-002
- **Would settle it:** G-component spectral weight versus temperature with T2 correction, fit residuals, and the same analysis on a second crystal.
- **Summary:** A precursor broadening is seen; its identification as static short-range order with onset 150 K rests on an unvalidated decomposition.

### B-03: incommensurability from no splitting

**Claim (verbatim).** "we did not observe any peak splitting in our NQR spectra at all temperatures, which implies that the DW orders are incommensurate" (Sec. III A)

**Internal evidence.** The data shown are almost all above T_DW, where no long-range order exists and no splitting is expected, and the signal is lost below T_DW. So these spectra cannot test commensurability.

**Literature.** Incommensurate order is established by diffraction [C-007] and by broadened, unsplit La(2) NQR lines below T_DW [C-001].

**Alternatives.** A commensurate order setting in below the last visible spectrum would look the same here.

**Strongest reading.** The order is incommensurate, as others have shown; this data set does not add evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c,d); C-001; C-007
- **Would settle it:** La(2) spectra well below T_DW.
- **Summary:** The conclusion is established elsewhere, but the inference from these spectra does not work.

### B-04: cause of signal loss

**Claim (verbatim).** "the NQR signals become hardly distinguishable out of the background noise. This behavior is likely attributable to the magnetic wipe-out effect when approaching the SDW transition." (Sec. III A)

**Internal evidence.** No T2, echo delay or integrated intensity is reported. The frequency windows below T_DW are 0.4 to 0.6 MHz wide.

**Literature.** Two groups record La(2) signals below the transition: broadened and shifted lines down to 7 K [C-001], and broadened, asymmetric satellites [C-002].

**Alternatives.** Lines that shift and broaden to several hundred kHz would drop into the noise or leave the swept window; a long echo delay or coil sensitivity could do the same.

**Strongest reading.** The signal was lost below T_DW in this set-up.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-001; C-002
- **Would settle it:** a wide sweep below T_DW with short echo delay, and intensity corrected for T2.
- **Summary:** Others observe the signal below the transition, and no intensity or T2 data support wipe-out.

### B-05: linear frequency shift

**Check.** Fig. 2(a,b) shows smooth, nearly linear L-component frequencies with no kink at 150 K. The cited ref. [44] is a paper on a Cu2O NQR temperature sensor; only its abstract was read, so the attribution of the "Bayer-Kushida relation" to it is not checked [C-014].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** L-component frequencies are smooth and nearly linear in temperature.

### B-06: G-component frequency offset

**Claim (verbatim).** "The f2G and f3G, in contrast, exhibit small changes about T∗ with respect to the L counterparts" (Sec. III A)

**Internal evidence.** The insets show G centres 5 to 25 kHz below the L centres, against widths of 70 to 120 kHz. The offset exists wherever the G component exists; its appearance "at T*" is where the two-component fit begins.

**Alternatives.** A single asymmetric line decomposed into two peaks gives the same offset.

**Strongest reading.** The fitted two-component model places the broad component slightly lower in frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b)
- **Would settle it:** fits with a single asymmetric profile, compared by residuals.
- **Summary:** The offset is a property of the chosen two-peak model and is not shown to be a change at T*.

### B-07: asymmetry parameter

**Claim (verbatim).** "From the frequencies of f2L and f3L, the asymmetry parameter η ≈ 0.088 is derived at 180 K … Within the full temperature window of this work, η is essentially constant." (Sec. III A)

**Internal evidence.** Exact diagonalization gives f3/f2 = 1.5053 at η = 0.088, confirming the method; a ratio of 1.505 gives η = 0.086 and the quoted 15.53/10.31 = 1.5063 gives 0.096. Fig. S2(a) draws a second branch with a break near η = 0.11; the computed ratio is single-valued and smooth (1.5146 at 0.15, 1.5245 at 0.20), so the upper branch is wrong. No uncertainty is given.

**Literature.** Agrees with 0.10 [C-015] and 0.1 [C-001].

**Strongest reading.** η ≈ 0.09 ± 0.01 (reviewer's estimate from 10 kHz rounding) and no visible temperature dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2; C-015; C-001
- **Would settle it:** corrected Fig. S2(a) and an η uncertainty from the frequency errors.
- **Summary:** η is about right, but Fig. S2(a) contains a spurious branch and no uncertainty is given.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
