# Phase 3: Group C, Dephasing mechanisms

### C-01: low-frequency noise dominates

**Check.** T2E/T2R ≈ 11 in the quoted data; refocusing by one π pulse removes quasi-static frequency offsets [C-016].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3E–F
- **Summary:** An echo time about 11 times the Ramsey time is the standard signature of slow noise.

### C-02: non-refocusable channels remain

**Check.** Pure echo dephasing Tφ ≈ 26 µs follows from the averages (B-08). The wording is hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** T2E ≈ 21 µs is well below 2T1 ≈ 110 µs.

### C-03: calculated 0–3 dispersion

**Check.** Diagonalizing Eq. (1) reproduces both values and the crossing near 5.49 GHz at ng = 0.25, provided EC is not rounded to 0.13 (A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4A; reviewer calculation
- **Summary:** Recomputed: 5.510–5.515 GHz and 44 MHz with EC ≈ 0.134 GHz.

### C-04: measured fluctuations match dispersion

**Check.** The sweep covers only the upper branch (stated on p. 12); the line stays within it and reaches both edges. Agreement is visual, with no fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Summary:** The tracked line wanders between about 5.49 and 5.515 GHz, the calculated upper branch.

### C-05: T2R follows offset charge

**Claim (verbatim).** "near 𝑛g ≈ 0.25 the Ramsey time 𝑇2R increases to ∼ 6 µs, whereas near 𝑛g ≈ 0 or 0.5 it remains short, 𝑇2R ∼ 1–2 µs" (p. 12, Fig. 4B–C)

**Internal evidence.** In the shaded intervals of Fig. 4C, T2R sits near 1.5 µs when the line is at 5.515 GHz and reaches about 3–7 µs when it is near 5.49 GHz; intermediate frequencies give intermediate values. The S6 scatter plot is not available, but Fig. 4 itself shows the correlation.

**Literature.** Parity-induced beating in Ramsey data is established [C-008].

**Alternatives.** A slow common drift of another parameter is unlikely to track ng repeatedly over 4 h.

**Standard practice.** In situ monitoring is done well (P-12).

**Strongest reading.** As written; 6 µs is the upper part of the range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4B–C
- **Summary:** The interleaved traces show short T2R in every interval at 5.515 GHz and long T2R in intervals near 5.49 GHz.

### C-06: Ramsey limited by quasiparticle tunneling

**Claim (verbatim).** "indicating that Ramsey coherence is limited by quasiparticle tunneling" (p. 12; Fig. 4 caption)

**Internal evidence.** At ng = 0 the slope df01/dng vanishes, so ordinary charge drift is weakest there, while the parity splitting (about 160 kHz) is largest; T2R is shortest there. Quasi-static parity averaging gives a Ramsey envelope |cos(π δf t)|; with δf = 160 kHz this alone reaches 1/e at 2.4 µs, and with a further 6 µs exponential it reaches 1/e near 2 µs, matching the data.

**Literature.** Ristè et al. show double Ramsey frequencies from parity tunneling [C-008]; Serniak et al. treat the parity Hamiltonian [C-007].

**Alternatives.** Parity of a transmon island changes by quasiparticle tunneling; no competing ordinary process gives a splitting that vanishes at ng = 0.25. The statement holds near ng = 0 and 0.5, not at 0.25.

**Standard practice.** A parity-resolved Ramsey or parity switching-rate measurement would be direct; it is not needed for the statement.

**Strongest reading.** Near integer and half-integer ng, parity splitting sets T2R.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-008
- **Summary:** Short T2R occurs where parity splitting is largest and offset-charge slope is zero, which points to parity switching.

### C-07: low Ramsey time due to charge noise

**Claim (verbatim).** "The relatively low Ramsey time is primarily attributable to an enhanced sensitivity to charge noise consistent with the realized device parameters" (Abstract)

**Internal evidence.** Fig. 4 (fourth cooldown) shows the ng dependence; the estimate under C-06 gives about 2 µs at ng = 0 from the device parameters. At ng = 0.25 T2R rises three- to four-fold, so charge sensitivity accounts for most of the dephasing rate at other points. The average of 1.9 µs comes from a different cooldown, assumed to behave alike.

**Literature.** Charge dispersion versus EJ/EC is established [C-006].

**Alternatives.** The second cooldown's T2R of 0.17 µs (Fig. 3G) cannot come from a 160 kHz splitting and needs another cause; the claim is about the quoted average.

**Standard practice.** An ng-resolved measurement is the right test (P-4) and was done.

**Strongest reading.** As written for the fourth and fifth cooldown values.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; reviewer estimate
- **Summary:** In the monitored cooldown T2R tracks offset charge, and the calculated 160 kHz parity splitting gives a decay of the observed size.

### C-08: not a fundamental limitation

**Claim (verbatim).** "The observed charge-noise-induced dephasing is not fundamental to vdW qubits, but instead arises from a relatively low 𝐸 J /𝐸 C ratio." (Conclusion; abstract)

**Internal evidence.** Scaling junction area by √(50/32) to reach EJ/EC ≈ 50 at the same f01 (EJ = 5.28, EC = 0.106 GHz) gives δf01 ≈ 4 kHz by my diagonalization, about 36 times smaller than now.

**Literature.** Koch et al. show the exponential suppression [C-006].

**Alternatives.** Parity splitting is removed with the dispersion. It does not address the other channels in C-02.

**Standard practice.** The demonstration would be a device with larger EJ/EC; the theory is secure enough for the claim.

**Strongest reading.** Charge-parity dephasing can be designed out.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006; paper: Eq. (1)
- **Summary:** Charge dispersion falls exponentially with EJ/EC, a standard result.

### C-09: echo time insensitive to offset charge

**Check.** Most T2E points lie at 10–17 µs at all ng. One interval near 2.4–2.7 h reaches about 20 µs, so a weak dependence is not excluded, which the word "strong" allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Summary:** T2E stays mostly near 12–15 µs across the intervals, with a modest rise in one long parity-insensitive interval.

### C-10: photon temperature needed

**Claim (verbatim).** "Explaining the observed echo dephasing would require an effective resonator temperature of approximately 636 mK" (p. 12–13)

**Internal evidence.** Using Γφ = κχ²/(κ²+χ²) × n(n+1), κ/2π = 454 kHz, a needed Γφ = 1/26 µs and fres = 6.27 GHz: χ/2π = 34 kHz gives n ≈ 1.1 and T ≈ 0.47 K; χ/2π = 68 kHz gives n ≈ 0.4 and T ≈ 0.25 K; the form linear in n gives about 0.87 K. I did not reproduce 636 mK.

**Literature.** The definition of χ01 is not stated.

**Alternatives.** Not applicable.

**Standard practice.** State the expression (P-8).

**Strongest reading.** The required temperature is several hundred mK.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** The expression used in Fig. S7.
- **Summary:** The formula and convention are in the missing supplement; my estimates give 0.25–0.9 K depending on them.

### C-11: photon shot noise unlikely

**Check.** Even the lowest estimate under C-10 (0.25 K) is well above the 35 mK effective qubit temperature reported by Jin et al. [C-005] on a related setup, though that paper measured qubit population, not resonator temperature, and the present setup was not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 12–13; C-005
- **Summary:** Every convention I tried needs at least about 0.25 K, far above usual dilution-refrigerator photon temperatures.

### C-12: control-line thermal photons unlikely

**Claim (verbatim).** "the control lines and qubit environment are nominally identical to other superconducting qubit experiments performed by the group and therefore thermal photons are not a likely candidate" (p. 13)

**Internal evidence.** No echo data from other experiments or from the on-chip Al transmon are given.

**Literature.** None cited.

**Alternatives.** A chip-specific or cooldown-specific filtering fault would not be excluded by nominal identity, and Fig. 3G shows large unexplained cooldown changes.

**Standard practice.** The co-fabricated Al transmon's T2E in the same cooldown is the natural control (P-3).

**Strongest reading.** The setup is expected to be adequate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, Fig. 1D
- **Would settle it:** T2E of the on-chip Al transmon in the same cooldown.
- **Summary:** Similarity of setups makes it plausible, but no control measurement is shown, although an Al transmon sits on the same chip.

## Group C summary

- Verdicts: 10 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
