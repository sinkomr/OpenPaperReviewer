# Group C: Two-photon photocurrent and the narrow peaks

### C-01: Two-photon photocurrent

**Claim (verbatim).** "two-photon absorption (2PA) induced photocurrents in CuScP2 S6" (Abstract, p. 1)

**Internal evidence.** Fig. 2a shows I/P under femtosecond pulses at 3 V. Multiplying it by the power in Fig. A5 gives a current that grows from about 3 pA at 1.34 eV to about 20-25 pA at 1.6-1.8 eV, so a real sub-gap photocurrent exists there. Its dependence on power is never shown. The normalisation is by P; a two-photon current scales as P^2, so the plotted curve still contains the laser spectrum.

**Literature.** Standard work identifies 2PA photocurrent by a slope of 2 against power and finds a linear region from "deep defects in the gap" at lower power [C-011]. Ref. [22] rests on intensity-dependent photocurrent too [C-016].

**Alternatives.** One-photon defect absorption. The paper reports defect states at 1.3 and 2.0 eV. The one-photon spectrum below 2.2 eV scatters by roughly 20-50 nA/W, while the 2PA signal is 0.3-3 nA/W, so a linear defect response of that size would not have been seen.

**Standard practice.** Power dependence at fixed wavelength is the defining test (P-11).

**Strongest reading.** A sub-gap photocurrent under pulsed light, rising strongly above about 1.35 eV and plausibly two-photon, but not shown to be.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5; paper: Fig. A5, p. 11; C-011
- **Would settle it:** Photocurrent against power at two or three wavelengths, on log axes.
- **Summary:** Sub-gap photocurrent is shown, but no quadratic power dependence, and defect absorption at this level is not excluded.

### C-02: Response down to 1.15 eV

**Claim (verbatim).** "The 2PA PR spectrum shows measurable PR all the way down to E ph =1.15 eV (1080 nm)" (Sec. III.C, p. 4)

**Internal evidence.** Current recovered as PR x P from Figs. 2a and A5 is about 0.7 to 2.4 pA between 1.15 and 1.32 eV while the power changes 17-fold (0.44 to 7.5 mW). At the power minimum (1.155 eV, 0.48 mW) it is 0.95 pA; at 1.175 eV, with six times the power, it is 0.94 pA. At the power maxima it is larger: 1.7 pA at 1.19 eV and 2.4 pA at 1.26 eV. A fit of PR = I0/P + b below 1.345 eV gives I0 = 0.8 pA and b = 0.18 nA/W and explains 94% of the variance. So about half or more of the current at the maxima follows the power, while at 1.15 eV nearly all of it is the constant term.

**Literature.** None needed.

**Alternatives.** A constant offset. The dark I-V of the same device (Fig. 1b) is about 70 pA at 3 V and swings by tens of pA, so a 1 pA residual after subtraction is unremarkable.

**Standard practice.** Light-off current and its subtraction must be described (P-5).

**Strongest reading.** A current of about 1 pA that follows the laser power is seen down to about 1.19 eV. At 1.15 eV itself the signal cannot be told from a constant offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5; paper: Fig. A5, p. 11; paper: Fig. 1b, p. 3
- **Would settle it:** Raw light-on and light-off current against wavelength.
- **Summary:** A current that follows the power is seen to about 1.19 eV; at 1.15 eV the signal is that of a ~0.8 pA offset.

### C-03: Three narrow features in the plotted spectrum

**Check.** Fig. 2a shows maxima of the plotted I/P at about 1.155, 1.228 and 1.312 eV, as stated. This verdict covers only the plotted quantity; what the maxima mean is judged in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5
- **Summary:** The normalised spectrum does show maxima at these energies.

### C-04: Sub-gap multiphoton excitonic transitions

**Claim (verbatim).** "sub-band gap multiphoton excitonic transitions" (Abstract, p. 1)

**Internal evidence.** The three strong peaks sit at or beside the three minima of the laser power used to normalise them. Minima read from Fig. A5: 1072 nm (1.156 eV, 0.44 mW), 1009 nm (1.229 eV, 0.87 mW), 937 nm (1.323 eV, 2.2 mW). Peaks read from Fig. 2a: 1.155, 1.228, 1.312 eV. The first two agree within reading error; the third lies 11 meV (8 nm) from its minimum, on the low-power shoulder beside it. The recovered current PR x P has no maximum at the peaks: 0.95, 0.67 and 1.6 pA there, against 1.7 and 2.4 pA at the power maxima between them. PR = I0/P + b with one constant I0 = 0.8 pA reproduces the region below 1.345 eV (R2 = 0.94). Noise also grows at each peak, as division by a small number does. Peak heights fall in the order of rising minimum power. In addition, only peak 1 (2.30 eV total) lies below the quoted 2.35 eV gap; peaks 2 to 5 total 2.46 to 2.98 eV, so "sub-band gap" fits them only if it refers to the photon energy.

**Literature.** Refs. [19]-[30] concern excitonic enhancement in other systems and do not bear on this artefact.

**Alternatives.** A constant offset divided by a structured power spectrum explains position, height order and noise with one parameter. A true two-photon resonance would raise the current itself, and in I/P would be suppressed, not enhanced, where power is low.

**Standard practice.** Raw current, dark subtraction and a flat-power or power-swept repeat (P-4, P-5).

**Strongest reading.** The plotted peaks are normalisation features. The body (p. 5) says the origin is not determined, but the abstract and conclusions state excitonic transitions as found.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 5; paper: Fig. A5, p. 11; paper: Sec. III.C, p. 5
- **Would settle it:** Raw current against wavelength at constant power, or the peaks remeasured with a different power spectrum.
- **Summary:** The three peaks coincide with laser-power minima and vanish in the recovered current: a ~0.8 pA offset divided by power.

### C-05: 85 meV phonon energy

**Claim (verbatim).** "The slope of the fitted linear relationship is 85.4 ± 2.2 meV which corresponds to the energy of the involved phonon modes." (Sec. III.C, p. 5)

**Internal evidence.** Table II gives a slope of 85 meV per peak in photon energy, as stated. For a two-photon transition the final states are spaced by twice that: Table II lists totals of 2.30 to 2.98 eV, or 0.171 eV per step (1378 cm-1). The highest Raman mode in Fig. A1 is near 620 cm-1 (77 meV). Even 85.4 meV is 689 cm-1, above every mode shown.

**Literature.** None needed: the conflict is within the paper.

**Alternatives.** The spacing is that of the laser power minima and the last two weak spikes (C-04).

**Standard practice.** A replica spacing is compared with measured phonon energies.

**Strongest reading.** The peaks are roughly evenly spaced in photon energy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Table II, p. 5; paper: Fig. A1, p. 7
- **Would settle it:** None needed beyond correcting the factor of two; then compare with the phonon spectrum.
- **Summary:** In a two-photon process the spacing is 171 meV, over twice the highest Raman mode shown.

### C-06: Exciton with 50 meV binding energy

**Claim (verbatim).** "exciton with moderate binding energy (Eb ) of ≈ 50 meV associated with the energy bands involved in DB1 may be a more likely explanation" (Sec. III.C, p. 5)

**Internal evidence.** 50 meV is 2.35 - 2.30 eV. The three DB1 values span 50 meV and no uncertainty is given, so the difference is not resolved. The evidence is peak 1, which coincides with the lowest laser power in the scan (C-04).

**Literature.** No exciton binding energy for this material is cited.

**Alternatives.** As C-04.

**Standard practice.** A binding energy needs a gap and an exciton line, each with an uncertainty.

**Strongest reading.** None beyond the arithmetic. The paper offers it only as what "may be a more likely explanation", says it "cannot conclusively determine" the origin (p. 5), and does not carry the value into the abstract or conclusions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Table I, p. 4; paper: Table II, p. 5; paper: Fig. A5, p. 11
- **Would settle it:** A resolved exciton line in constant-power two-photon excitation.
- **Summary:** It rests on a peak that is a normalisation feature and on a gap whose spread equals the difference.

### C-07: Peaks match direct transitions

**Claim (verbatim).** "The associated total transition energy of peaks 1,3, 4, and 5 is within the range of DB1 , DB3 , DB4 , and DB5 , respectively." (Sec. III.C, p. 5)

**Internal evidence.** Table I has no DB5. Totals 2.30, 2.62, 2.80 and 2.98 eV against DB1 2.33-2.38, DB3 2.80-2.88 and DB4 3.02-3.13 eV: peaks 1, 3 and 4 fall outside the ranges named. With labels shifted by one, peak 4 (2.80) meets DB3, and peaks 3 and 5 miss DB2 and DB4 by 0.03 to 0.04 eV.

**Literature.** Not applicable.

**Alternatives.** A labelling slip.

**Standard practice.** Values must agree across tables (P-9).

**Strongest reading.** The energies are near the listed transitions once relabelled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, p. 4; paper: Table II, p. 5
- **Would settle it:** Correct the labels and state tolerances.
- **Summary:** DB5 does not exist in Table I, and the totals miss the ranges named.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
