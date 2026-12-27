# Group D

### D-01: Spectrum evolves with field

**Claim (verbatim).** "High-field measurements up to 41.5 T reveal ... a pronounced evolution of the SdH frequency spectrum."

**Internal evidence.** Fig. 4(a) inset shows different peak sets in three equal 1/B windows. The review extracted the Fig. 4(a) trace from the PDF vector paths and recomputed the spectra: low window 340, 462 T; middle 345, 510 T; high 346, 557, 230, 499, 702 T (reanalysis/output.txt). The changes are reproducible with a different background and window function.

**Literature.** Field-dependent spectra are common in magnets [C-006, C-011].

**Alternatives.** Amplitude growth with field (Dingle damping) makes weak orbits visible only at high field; this explains some new peaks but not the move of the ~460 T peak to ~555 T.

**Standard practice.** Shown with three windows and a spectrogram (P-7, P-8); only φ = 50° is analysed in this way, with Fig. 2 showing high-field differences at other angles.

**Strongest reading.** The frequency content at φ = 50° clearly depends on the field window.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(c), 2, 4
- **Summary:** Reproduced from the plotted trace.

### D-02: γ(ε) shifts, δ stays

**Check.** Reanalysis with 0.0215, 0.030 and 0.043 T⁻¹ Hann windows shows the upper branch rising from about 455–465 T at the low-field end to about 560 T near 1/B = 0.044–0.048 T⁻¹, not strictly monotonically, and the lower one staying at 338–352 T down to 0.044 T⁻¹ (reanalysis/output.txt).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproduced across window widths.

### D-03: χ rises and merges with δ

**Check.** A Hann window of 0.0215 T⁻¹ reproduces the feature, but it depends on that choice: with 0.030 T⁻¹ the lower component stays at 234–242 T from centre 0.056 to 0.043 T⁻¹ and only at 0.040 does a point near 280 T appear; with 0.0215 it sits at 230–242 T until it blends with the 345 T peak, and the blended peak then lies at 300–332 T. Its separation from δ (~110 T) is comparable to the window resolution, so the apparent sweep may be interference of two nearly fixed frequencies (P-18). A real shift is not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b); reanalysis/output.txt
- **Would settle it:** Spectrogram at several window widths, or denser high-field data at several angles.
- **Summary:** The sweep of χ is not robust to window width.

### D-04: δ disappears and ψ emerges

**Claim (verbatim).** "At still higher fields (1/B ≲ 0.04 T−1 ), the δ branch disappears, while a new frequency ψ emerges near F ∼ 700 T."

**Internal evidence.** ψ is reproduced: 702–724 T in every upper-field window of the reanalysis. For δ, Fourier transforms of 1/B < 0.040 or 0.045 T⁻¹ show no separate 345 T peak or a weak one near 324 T, but those windows resolve only 64–86 T and the neighbour near 235 T is 110 T away. A least-squares fit with fixed frequencies gives the 345 T term an amplitude of 0.16–0.53 × 10⁻³ there, depending on window and background, against 0.33 at 15–22 T; dropping it raises the residual by only a few per cent to about 12 %. The residual is as large as or larger than the fitted term, so these amplitudes are poorly constrained. In 0.0215 T⁻¹ windows centred at 0.036–0.038 T⁻¹ a weak 342–354 T peak (0.17–0.23 × 10⁻³) is present, although those windows also take in fields below 25 T.

**Literature.** No outside source bears on this dataset.

**Alternatives.** Loss of amplitude by magnetic breakdown or beating, or poor resolution in a short window, can mimic disappearance. ψ ≈ 2 × 350 T is close to a second harmonic of δ, although harmonics without the fundamental would be unusual.

**Standard practice.** A claimed disappearance needs an amplitude limit and a window-width test (P-8, P-18); neither is given.

**Strongest reading.** A component near 700 T appears above about 22 T, and the 345 T component loses weight relative to the 555 and 700 T components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; reanalysis/output.txt
- **Would settle it:** Higher-field or lower-temperature sweeps giving an amplitude bound on δ, with its field dependence compared with the LK–Dingle expectation.
- **Summary:** ψ appears; complete loss of δ is not established.

### D-05: Stated STFT window

**Check.** The trace in Fig. 4(a) spans 1/B = 0.0244–0.1101, a total of 0.0857 T⁻¹ (P-12). A window of 0.0859 T⁻¹ is the whole record and could be placed only once, yet Fig. 4(b) has centres from about 0.035 to 0.099 with end regions removed. Those limits lie 0.0104 and 0.0108 T⁻¹ inside the ends of the record, which is half of a window of about 0.021 T⁻¹. A Hann window of 0.0215 T⁻¹, a quarter of the stated value, reproduces the figure's main features. The stated width is wrong; the true one sets how sharply the transition field is located.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b), p. 3
- **Would settle it:** State the window width, shape and step actually used.
- **Summary:** Stated window equals the whole 1/B record.

### D-06: Lifshitz transition

**Claim (verbatim).** "the disappearance of the δ frequency and the emergence of the new frequency ψ near F ∼ 700 T around 1/B ∼ 0.04 T−1 constitute clear evidence for a Lifshitz transition [20], i.e., a change in the topology of the Fermi surface."

**Internal evidence.** The evidence is a spectrogram at one angle of one sample. No field-dependent band calculation, magnetization, Hall or mass measurement at high field is shown. No temperature dependence or mass is given for ψ. The δ loss is itself only partly established (D-04), and the STFT window is misstated (D-05). The paper does not say which sheet changes topology or how.

**Literature.** Cited example studies add independent support. In CeIrIn5 the highest frequency vanishes, a new frequency appears with a measured heavy mass, and thermopower and torque show anomalies, although longitudinal magnetization does not [C-011]. In CeBiPt the Hall carrier number changes by about 30 % [C-010]. New frequencies can also arise from magnetic breakdown between bands [C-012].

**Alternatives.** Magnetic breakdown between the nearly degenerate spin-split sheets (Fig. S2) moves weight from small orbits to larger ones above a characteristic field without any topology change; field-induced continuous Fermi-surface distortion (the paper's own scenario for γ) changes areas without changing topology; harmonics or sum frequencies (2 × 350 ≈ 700 T). The paper does not discuss breakdown and excludes none of these.

**Standard practice.** A topology claim normally identifies the sheet, excludes breakdown (field and angle dependence of amplitudes, combination rules, masses) and has a second probe (P-6, P-9, P-16, P-17).

**Authors' best reply.** A vanishing frequency plus a new one is the dHvA signature on which the CeIrIn5 study [C-011] itself argues for a Lifshitz transition, and Fig. 2 shows high-field differences at other angles too. That study, however, found the loss at all measured field orientations, checked it with a second spectral method, measured the new frequency's mass, saw thermopower and torque anomalies and named the orbit expected to break up. None of these has a counterpart here, and Fig. 2 is not a field-resolved test of a loss.

**Strongest reading.** The SdH spectrum at φ = 50° is redistributed above about 20–25 T in a way that could come from a Fermi-surface reconstruction; it could also come from breakdown or continuous deformation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-012; C-010; C-011
- **Would settle it:** Mass and temperature dependence of ψ and high-field amplitudes versus angle, tested against a breakdown network, plus magnetization or Hall data and a field-polarized band calculation.
- **Summary:** Frequency changes at one angle do not show a change of topology; breakdown is not addressed.

### D-07: Derivative maximum near 23 T

**Check.** The smoothed curve in Fig. 4(c) has a broad maximum in the low-to-mid 20s of tesla. The smoothing method is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in Fig. 4(c).

### D-08: Background feature linked to the transition

**Check.** A broad curvature change in a multiband metal's magnetoresistance has ordinary causes, and no control angle without a transition is shown (P-5). The link rests on D-06 and coincidence of field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** dρ/dB at angles with and without the spectral change.
- **Summary:** Coincidence in field is the only link.

### D-09: Rarity of the transition

**Check.** Carrier density of NbMnP is neither measured nor computed here, and the survey of prior work is one reference. Depends on D-06.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Carrier density, and an established transition.
- **Summary:** Carrier density is not given and the transition is not established.

### D-10: Heavy-fermion examples

**Check.** CeIrIn5 [C-011] fits. Ref. [21] studies CeBiPt, which it calls a semimetal with very low carrier concentration, not a heavy-fermion system [C-010]. Refs. [22], [24] were not read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-010
- **Would settle it:** Move ref. [21] to the low-carrier examples.
- **Summary:** CeBiPt is a low-carrier semimetal.

### D-11: Role of spin splitting

**Check.** No calculation or comparison varies the spin splitting; hedged with 'likely'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Band calculation under field-induced canting.
- **Summary:** Asserted without a test.

### D-12: Deformation scenario

**Check.** A ferromagnet analogy with no estimate of the moment change or area change; it does not say why δ should be fixed and γ(ε) move, so either behaviour could be accommodated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Fixed-moment or constrained-canting calculation giving dF/dB per orbit.
- **Summary:** Qualitative argument that does not predict which branch moves.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
