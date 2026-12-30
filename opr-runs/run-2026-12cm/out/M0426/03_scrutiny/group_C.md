# Group C: Lattice-modulation spectroscopy

### C-01: Spectroscopy of the RMI

**Claim (verbatim).** "We probe its excitation spectrum via lattice modulation spectroscopy" (Abstract)

**Internal evidence.** The inset of Fig. 3(b) (J⊥/J∥ = 27) shows a resolved resonance: baseline R ≈ 0.46-0.48, minimum 0.37. The depths are those of the RMI point of Fig. 2(b), where R ≈ 0.75. The baseline is lower, but the Fig. 3 data keep 6-16 atoms "on the 16 rungs", and the paper defines R as the mean over the N rungs of a ladder (p. 2). An isolated-rung estimate by this review (harmonic offsets of Sec. A IV) gives R over 16 rungs of 0.52-0.58 at 11 atoms and 0.34-0.64 over 6-16 atoms for T = 7.9-12 J∥, against 0.65-0.78 over the central eight at 11 atoms. So 0.47 need not mean the ladders left the RMI.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Heating by the drive or hold could lower R as well. The averaging region of Fig. 3 is not stated, and no unmodulated reference after the same hold is shown.

**Standard practice.** A reference spectrum and response versus amplitude and duration (P-11, P-12) would strengthen it; optional for this claim.

**Strongest reading.** As written: modulation spectroscopy of ladders prepared under RMI conditions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset; paper: Fig. 3 caption; paper: p. 2 definition of R
- **Summary:** A resonance is measured under RMI conditions; the low baseline fits averaging over 16 rungs, though the region and an unmodulated reference are not given.

### C-02: Resonance above the gap

**Claim (verbatim).** "We find that the measured resonance frequency increases with J⊥ /J∥ , but lies systematically above the excitation gap predicted by the DMRG calculations" (p. 3, Fig. 3(b))

**Internal evidence.** Read from Fig. 3(b) (±5 Hz): centres 61, 90, 113, 153, 182 Hz at J⊥/J∥ = 4, 6, 10, 16, 27, against gaps of about 20, 38, 63, 97, 137 Hz (Table I: 22.5, 39.5, 65, 100, 135 Hz). Every centre is above. The plotted bars are resonance widths, not uncertainties of the centre, and only one spectrum is shown.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** A leg bias, confinement offsets, thermal broadening or the drive can each shift the centre upward; the claim is only that it is shifted.

**Standard practice.** Centre uncertainties and the other four spectra should be given (P-11). Their absence does not change the ordering.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); paper: Table I
- **Summary:** All five centres lie above the calculated gap and rise with J⊥/J∥.

### C-03: Power broadening as cause of the shift

**Claim (verbatim).** "This difference is primarily caused by power broadening due to the finite modulation amplitude." (p. 3; Sec. B II 1)

**Internal evidence.** For L = 4 the weak drive (A = 1/16) shows three lines at about 107, 121 and 134 Hz, and the matrix elements in Fig. S5(f) are about 1.6, 1.9 and 1.4. Their squared-element centroid is about 120 Hz, already 13 Hz above the lowest (107 Hz) excitation and close to the strong-drive minimum (about 121 Hz) [estimate by this review from Fig. S5].

**Literature.** No outside source is needed for this verdict.

**Alternatives.** The shift is set by where the spectral weight lies (matrix elements); power broadening only makes the lines overlap.

**Standard practice.** An amplitude scan of the simulated centre at large L would separate the two (P-12).

**Strongest reading.** In the simulations, drive-broadened overlap of several transitions puts the single resonance above the lowest excitation, because the strongest couplings are to higher states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5(d,f); paper: Fig. S4
- **Would settle it:** Simulated centre versus A from A → 0 to 1/4 for L = 16.
- **Summary:** The weak-drive spectrum already has its weight above the lowest excitation; the drive merges lines rather than creating the shift.

### C-04: Agreement once a leg bias is included

**Claim (verbatim).** "Including the leg-dependent potential bias ϵB leads to a further shift of the resonance, bringing the simulations in good agreement with the experimental data for 0 < ϵB /J⊥ < 1.1." (p. 3-4, Fig. 3(b))

**Internal evidence.** The band spans 30-130 Hz at J⊥/J∥ = 4, 60-133 Hz at 6, 90-150 Hz at 10, 125-175 Hz at 16 and 165-200 Hz at 27 (read ±5 Hz). ε_B is not measured for any data set; its upper value in hertz runs from 22 Hz (J⊥ = 20 Hz) to 147 Hz (J⊥ = 134 Hz), although a stray-light bias has no stated reason to scale with J⊥. The band at J⊥/J∥ = 4 reaches 130 Hz while J⊥ = 20 Hz, ε_B ≤ 22 Hz and the gap is 22 Hz; the paper shows no simulated spectrum at 4, 6 or 27 that would explain that edge. The simulations are at zero temperature, while the measured gas is warm (kBT of order 10 J∥).

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Finite temperature, the harmonic offsets (about 0.6 J∥ per squared site, Sec. A IV), heating during the drive, or a fit of a broad feature can also move the centre.

**Standard practice.** Agreement is normally judged with one independently calibrated set of parameters and a stated uncertainty (P-4, P-13).

**Defence (Phase 7).** The Fig. S1 caption puts the largest positioning-error bias at about five times the 0.23 J⊥ confinement bias (about 1.15 J⊥), and Sec. B II 2 names its origin. No calculation or measurement is given for that figure. The leg imbalance below 0.1 (Sec. A IV) bounds only a run-averaged bias, so a large bias must vary between runs, while the simulations use a fixed one.

**Strongest reading.** The measured centres lie within the band spanned by simulations with a leg bias from 0 to 1.1 J⊥.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); paper: Fig. S3; paper: Table I; paper: Fig. S1 caption
- **Would settle it:** An independent calibration of ε_B per data set, and simulated spectra at the five ratios with T and ε_B fixed to measured values, overlaid on the data.
- **Summary:** The data lie inside a wide band spanned by an unmeasured bias scaled with J⊥; this shows compatibility, not agreement.

### C-05: Shift quantitatively explained

**Claim (verbatim).** "This behavior is quantitatively explained by our theoretical modelling, which incorporates the full driven dynamics and local offsets." (Conclusions, p. 5)

**Internal evidence.** The explanation combines a drive-dependent shift with a bias chosen as a range, 0 to 1.1 J⊥, that is not tied to a measurement (see C-04, C-06).

**Literature.** No outside source is needed for this verdict.

**Alternatives.** As for C-04.

**Standard practice.** A quantitative explanation needs parameters fixed independently of the data explained (P-13).

**Strongest reading.** Driven many-body simulations show that the resonance can lie above the gap, and a leg bias of plausible order can account for the rest.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); paper: Sec. B II
- **Would settle it:** As for C-04.
- **Summary:** The modelling gives shifts of the right sign and size range, with a free bias; 'quantitatively explained' is not shown.

### C-06: Size of the largest bias

**Claim (verbatim).** "The upper value of ϵB corresponds to an energy offset equal to ∼ 5% of the repulsive light potential on the neighboring site (∼ 3 U in the RMI regime)." (p. 4)

**Internal evidence.** From Table I at J⊥/J∥ = 27: 1.1 J⊥ = 1.1 × 134 Hz = 147 Hz; 0.05 × 3U = 0.05 × 3 × 548 Hz = 82 Hz. The bias used is 9% of 3U. Across the five data sets 1.1 J⊥ / 3U is 9.0%, 4.8%, 2.7%, 1.6% and 1.0%, so '∼5%' holds only at J⊥/J∥ = 16.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** The barrier could be set higher than 3U; that would need about 5.4U at J⊥/J∥ = 27, against the stated ∼3U.

**Standard practice.** The bias range should follow from the stated imperfection (P-9).

**Defence (Phase 7).** The Fig. S1 caption repeats a maximum positioning bias of about 1.15 J⊥ (0.23 J⊥ / 0.2) but not as a fraction of the barrier, so it does not repair the 5% figure.

**Strongest reading.** A bias of 1.1 J⊥ corresponds to about 9% of a 3U barrier at J⊥/J∥ = 27.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 3 caption; paper: Sec. A III
- **Would settle it:** The barrier height in hertz for each data set and the measured leakage fraction.
- **Summary:** 5% of 3U is 82 Hz at J⊥/J∥ = 27, while the upper bias 1.1 J⊥ is 147 Hz.

### C-07: Weak drive resolves the lines

**Check.** Fig. S5(d,e) shows this for L = 4. It is a simulation result; no amplitude scan was measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S5(d,e)
- **Summary:** Fig. S5(d,e) shows three lines at A = 1/16 and one broad feature at A = 1/4 for four rungs.

### C-08: What bounds the shaded band

**Claim (verbatim).** "we calculated the frequency resonance of a L = N = 16 ladder with ϵB = 0.56J⊥ and ϵB = 1.1J⊥ . The results define the boundaries of the red shaded region shown in Fig. 3." (Sec. B II 2)

**Internal evidence.** The Fig. 3 caption gives 0 < ε_B/J⊥ < 1.1 and the main text calls the lower line the zero-offset result. The zero-bias minima of Fig. S3 (about 91 Hz at J⊥/J∥ = 10 and 128 Hz at 16) match the lower edge of Fig. 3 (about 90 and 125 Hz).

**Literature.** No outside source is needed for this verdict.

**Alternatives.** The sentence may be left over from an earlier version of Fig. 3.

**Standard practice.** Model curves must be identified consistently (P-6).

**Strongest reading.** The band runs from ε_B = 0 to 1.1 J⊥.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption; paper: p. 3; paper: Fig. S3
- **Would settle it:** Correct the sentence or the figure.
- **Summary:** The caption, main text and Fig. S3 all put the lower edge at zero bias, not 0.56 J⊥.

### C-09: Gaps quoted under Fig. S3

**Claim (verbatim).** "The red dashed lines are the energy gaps predicted by the DMRG method, which are (a) ∆E ≈ 0.75J⊥ and (b) ∆E ≈ 0.49J⊥ ." (Fig. S3 caption)

**Internal evidence.** Table I: ΔE = 13.0 J∥ = 65 Hz at J⊥ = 49 Hz (1.33 J⊥) and 19.9 J∥ = 100 Hz at J⊥ = 80 Hz (1.24 J⊥). The dashed lines sit at about 64 and 99 Hz. 0.75 J⊥ and 0.49 J⊥ would be 37 and 39 Hz.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None: the three numbers cannot all hold.

**Standard practice.** Captions should agree with tables (P-6).

**Strongest reading.** The gaps are about 1.33 J⊥ and 1.24 J⊥.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3; paper: Table I
- **Would settle it:** Correct the caption.
- **Summary:** The plotted lines and Table I give about 1.3 J⊥ and 1.24 J⊥.

### C-10: Spectral response above the gap temperature

**Check.** Fig. 3(b) reports resonances at J⊥/J∥ = 4 and 6, where T/J∥ = 12 exceeds ΔE/J∥ = 4.5 and 7.9. The statement is one of possibility. Those two spectra are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. A II; paper: Fig. 3(b)
- **Summary:** Resonances are reported where T exceeds the gap; worded only as a possibility.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
