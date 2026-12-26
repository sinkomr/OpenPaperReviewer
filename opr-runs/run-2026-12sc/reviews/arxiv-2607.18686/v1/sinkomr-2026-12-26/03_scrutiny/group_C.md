# Phase 3: Group C, NMR and field directions

### C-01: As(2) NMR splitting

**Claim (verbatim).** "the NMR spectrum at the As(2) site splits in the AFM state by approximately 370 kHz in H ∥ c" (p.3, Fig. 3(a))

**Internal evidence.** The 0.06 K spectrum is a central line with flat shoulders. The dashed As(2) Gaussians (near 8.655 and 9.045 MHz) lie well below the data, so a background is implied but not described; their separation reads as about 390 kHz.

**Literature.** None needed.

**Alternatives.** Shoulders of a different shape or centre could give another splitting.

**Standard practice.** State fit function, background and errors. (P-7, P-11)

**Strongest reading.** As(2) intensity spreads over several hundred kHz, compatible with the zero-field splitting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a), S4(a)
- **Would settle it:** Fit with stated background and uncertainties, or longer averaging.
- **Summary:** No split peaks are resolved; the value rests on Gaussians fitted to broad shoulders without a background.

### C-02: As(2) peak shift

**Check.** Read from Fig. 3(b): 9.548 MHz at 0.6 K, 9.491 MHz at 0.1 K, a shift of 57 ± 5 kHz. The low-temperature line also has a shoulder to higher frequency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Summary:** Peak moves from 9.548 to 9.491 MHz.

### C-03: Shift-derived field of 25 mT

**Claim (verbatim).** "The shift gives an internal field of 25 mT along the c-axis, which is the same value as estimated from the splitting of the NQR spectrum" (p.3)

**Internal evidence.** Exact diagonalization of the I = 3/2 Hamiltonian (νQ = 10.75 MHz, 0.8 T along [110]) gives a shift of -12 kHz for 16 mT, -30 kHz for 25 mT and -32 kHz for 26 mT along c. The shift goes as the square of the field, so 57-60 kHz needs about 35 mT. The paper's Fig. S4(b) simulation, with this structure, moves the peak only from 9.545 to about 9.517 MHz (28 kHz); SM IV calls this 'slightly smaller'.

**Literature.** The same group's method gave 11.5 kHz for 16 mT [C-002], which the recalculation reproduces.

**Alternatives.** The other 30 kHz could come from a Knight-shift or νQ change. The earlier work reported an As(2) shift larger than expected from pairing alone [C-002].

**Standard practice.** Show the conversion of shift to field (P-15). (P-10, P-15)

**Strongest reading.** The low-frequency sign of the shift agrees with a c-axis field; its size does not give 25 mT. The 25 mT itself comes independently from the zero-field splitting (p.2, Fig. 2(d)), and the conclusion (p.5) rests on that, so only this cross-check is lost.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(b); C-002
- **Would settle it:** The authors' conversion from shift to field, and a measurement of the normal-state Knight shift and νQ change below TSC.
- **Summary:** A 25 mT c-axis field gives about 30 kHz, half the observed shift, as the paper's own simulation also shows.

### C-04: Superconducting Knight shift small

**Check.** Ogata et al. estimate δKspin of about 0.03% at As(2) from the Pauli limit [C-002], about 3 kHz here. The same work observed a far larger As(2) decrease than that estimate, so the figure is an expectation, not a measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The earlier estimate of the pairing contribution is a few kHz.

### C-05: Internal field directions

**Claim (verbatim).** "these results indicate that the internal field is mainly oriented along the c-axis direction for the As(2) site and within the ab plane direction for the As(1) site" (p.3)

**Internal evidence.** As(1) broadens by about 35 kHz for H||c and about 200 kHz for H||[110]. With effective γ of 7.29 and about 13.5 MHz/T [C-002] these correspond to about 2 and 7 mT, so the ordering survives the conversion. As(2) splits for H||c and only shifts for H||[110].

**Literature.** The early sample gave the same As(2) direction [C-002].

**Alternatives.** Superconducting diamagnetic broadening adds to all widths.

**Standard practice.** Widths carry no errors; As(1) 0.065 K spectrum is noisy. (P-8)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a-c); C-002
- **Summary:** Field-direction dependence of the widths supports this, with noisy baselines.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
