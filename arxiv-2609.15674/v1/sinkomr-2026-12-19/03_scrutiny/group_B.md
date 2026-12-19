# Group B: Detection of resonances in SOI

### B-01: Two overlapping peaks in sample A

**Check.** Fig. 3a shows a main peak at about 150 µeV with a clear shoulder at higher energy and a visibly different profile at 342 mT (Fig. 3b), which is what a heavy-hole/light-hole doublet with the stated width would give; "two closely overlapping peaks" is how the fit decomposes it. The curve is a decomposition into Lorentzians, not two resolved maxima, but the sentence only says they overlap closely. Phase response, not magnitude, is plotted and the interpretation of phase as proportional to photoconductivity is not argued (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3a shows a peak with a shoulder consistent with two overlapping features.

### B-02: Resonances in all three samples

**Claim (verbatim).** "Measurements on samples A, B and C all reveal optoelectrical resonances near the donor bound exciton (D0 X) transition wavelength, as shown in Fig. 2." (p. 2)

**Internal evidence.** Fig. 2a shows a clear peak for A. Fig. 2b and Fig. 4 show a peak for B at ≈1700 ± 50 µeV (peak about 0.9 above a baseline of 0.2–0.3 with ripple of about ±0.1) and for C at ≈2650 ± 50 µeV (peak 1.0, noisier, with a dip near 2000 µeV). Fig. 4a and 4c show the same peaks after normalisation. The peaks stand clearly above the visible noise in both films, so the existence of a photoconductive resonance is shown. "Near the D0X wavelength" is loose for B and C (1.7 and 2.7 meV away, i.e. 1.5 and 2.5 nm), where the assignment is treated in B-03.

**Literature.** The wavelength region matches the P D0X line at 1078 nm used by Refs 12, 13 [C-001, C-002].

**Alternatives.** For the existence of a resonance, none that matter (laser-power fringes would be periodic; the peaks are single and reproduced in Fig. 4 at several fields).

**Standard practice.** Raw versus filtered spectra for B (P-9) and a demonstration that the signal depends on the laser (the resonance itself is that demonstration).

**Strongest reading.** Each of the three samples shows a laser-wavelength-dependent photoconductive resonance within a few nm of the bulk D0X line.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b, Fig. 4; C-001; C-002
- **Summary:** Clear resonances in all three samples in Figs. 2 and 4; their identity is handled in B-03.

### B-03: First D0X detection in SOI, including 28Si layers

**Claim (verbatim).** "Here we demonstrate first ensemble opto-electronic measurements of donor bound excitons in SOI material, including isotopically purified 28 Si device layers." (Abstract, p. 1)

**Internal evidence.** For sample A (natural Si, 5×10^15 cm^-3) the identification is well supported: the peak is 100–165 µeV from the bulk D0X line, with a field-dependent profile that the Pikus–Bir model reproduces with a plausible strain (Fig. 3; see D-01 for the limits of this). For B and C, which carry the 28Si-layer part of the claim, the line is 1.7 and 2.7 meV away from the bulk line with a width of order 300 µeV, and the sole identification is spectral proximity plus doping. There is no field dependence (D-05, as the model predicts, so the field data do not discriminate), no polarisation or power dependence, no donor-species or doping series beyond two implant doses, and no sample without implanted P or without the 28Si layer. The dose series (shift 1.7 meV at 10^17, 2.7 meV at 10^18 cm^-3) also moves in step with doping, which is equally compatible with a doping or implantation-damage effect on the line position, as the authors themselves list (p. 3). The readings of widths are in Fig. 2b and Fig. 4.

**Literature.** Ref 17 [C-003] and Ref 12 [C-001] establish D0X identification through the Zeeman and stress patterns in low-strain material. Electric-field shifts reported by Lo et al. are about 33 µeV per V/µm, so 2 meV would need roughly 60 V/µm, which makes interface fields an unlikely sole cause (calculation, my reading of Ref 12's coefficient). Heating shifts lines to lower energy, so it would not give the observed blue shift (recalled, unverified; Ref 13 found no heating effect, [C-002]).

**Alternatives.** (i) Another impurity or damage-related bound exciton in the implanted layer; (ii) P D0X shifted by doping or implantation damage rather than strain; (iii) P D0X in the natural-Si layer below if donors diffuse. Nothing in the paper excludes (i)–(iii); the paper's own discussion (p. 3) lists damage and impurities as possible contributors to the shift.

**Standard practice.** A control without donors, or a doping series at fixed geometry, and a second fingerprint of the line (P-6, P-12, P-21).

**Strongest reading.** Photoconductive resonances are seen in all three films; the one in the 1 µm natural-Si film is identified as P D0X with a moderate shift and broadening; the 1.7 and 2.7 meV shifted features in the 80 nm 28Si layers are plausibly P D0X but the assignment, and so the part of the claim about 28Si layers, is not demonstrated. "First" is addressed in B-04.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 2b, 4, p. 3 (list of possible shift mechanisms); C-001; C-003
- **Would settle it:** the same spectra on a non-implanted 80 nm 28Si/SOI control and on a sample implanted with a different species (As), or Zeeman/polarisation data at fields large enough (>1 T) to split the lines beyond the width.
- **Summary:** D0X in sample A is shown; for the shifted features in the 28Si layers the assignment rests on proximity and doping alone.

### B-04: Priority over earlier bulk-only experiments

**Claim (verbatim).** "All prior D0 X detection experiments have been performed on bulk silicon substrates." (Introduction, p. 1)

**Check.** Conti et al. (Ref 14, opened) state that electrical D0X readout "has been limited to bulk crystals or relatively large bulk doped devices" [C-004], and Lo et al. (Ref 12) demonstrate the local-electrode method on epitaxial layers on bulk substrates [C-001]. My search of arXiv and Crossref for electrical detection of D0X on SOI found no earlier report, but this search was limited, and the cited photoluminescence work on implanted P in thin silicon layers (Ref 25) is optical detection in thin layers, so the sentence is accurate only if "detection" is read as electrical detection (as the next sentences do). I did not find an earlier SOI electrical measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref 14 and my search support bulk-only electrical D0X detection; the scope word "electrical" is implied.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-02), B-03 (G-01, G-03), B-01 (D-01)
- Registry changes made in this phase: none
