# Group C

### C-01: Calculation against experiment

**Claim (verbatim).** "Green-function calculations reproduce the evolution" (abstract; p. 2)

**Internal evidence.** Both show low-energy weight near zero for short chains and end weight near zero for Cr12. At the Cr12 centre they differ: Fig. 2b has one of its strongest lines at about −0.11 meV, where Fig. 2a and Fig. S3 show a dip with maxima near ±0.25 mV. S7 gives a computed gap of 84 µeV at the αR = 1.8 eV·Å used, against 204 ± 50 µeV measured.

**Literature.** Ref. 23 [C-003] is the model; its J for this regime is a chosen value (A-03).

**Alternatives.** Agreement in end weight could come from any model with end-localized near-zero states.

**Standard practice.** Compare computed spectra broadened to the measured width with measured line cuts (P-15). Not done.

**Strongest reading.** The model reproduces near-zero weight and end-peaked zero-energy profiles, not the central gap energies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; S7; Fig. S3
- **Would settle it:** Overlay broadened computed and measured spectra at the same sites for each length.
- **Summary:** Qualitative agreement only; the central energies differ by a factor of two to three.

### C-02: Source of the remaining differences

**Claim (verbatim).** "The remaining differences between experiment and theory mainly reflect the broader experimental linewidths and the continuous tip trajectory in the measurements" (p. 2)

**Internal evidence.** No broadened calculation is shown. The computed Cr12 centre has its strong line at about −0.11 meV, with a weaker one near +0.12 meV; by this review's estimate (Gaussians of 0.2 meV width, weights 2:1) broadening them gives more weight at zero than at +0.12 meV, so no dip like the measured one. The difference in gap (84 against 204 µeV) is not a linewidth or tip-path effect.

**Literature.** No source cited.

**Alternatives.** Parameters (J, αR), band structure of the multiband substrate, or order-parameter suppression could each cause the mismatch.

**Standard practice.** Test the explanation by convolving the calculation with the resolution (P-15).

**Strongest reading.** Linewidth and tip path explain smoothness and sharpness differences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; S7
- **Would settle it:** Show the calculation convolved with the experimental resolution.
- **Summary:** Broadening cannot turn a near-zero computed line into the measured dip.

### C-03: computed transverse spin

**Check.** Fig. 3, upper row: at zero energy Cr8 and Cr12 have opposite-sign ⟨Sx⟩ near the two ends. Cr5 shows the same pattern, so it does not by itself separate the regimes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The computed panels show it.

### C-04: Electron–hole exchange in ⟨Sz⟩

**Claim (verbatim).** "these branches evolve continuously through zero energy, revealing an exchange of electron–hole character across the gap closing." (p. 2; abstract)

**Internal evidence.** Fig. 3, lower row: the strongest spin-down line at the chain centre lies near +0.02 meV for Cr4 and near −0.1 meV for Cr8 and Cr12. So a level of the model crosses zero. "Electron–hole character" is inferred from spin; no particle and hole weights are plotted, and no topological invariant or bulk spectrum is computed.

**Literature.** Ref. 23 [C-003] takes a similar spin reversal, driven by J in a 20-atom chain, as evidence of a transition.

**Alternatives.** A single YSR-derived level crossing zero in a finite chain (a parity change) gives the same reversal without a topological transition.

**Standard practice.** Compute an invariant, or the band inversion of the infinite chain, for the parameters used.

**Strongest reading.** In the model, a spin-down level moves from positive to negative energy between Cr4 and Cr8.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-003
- **Would settle it:** Bulk band structure and invariant of the infinite chain at J = 2.5 eV, αR = 1.8 eV·Å.
- **Summary:** A level crossing is computed; a topological transition is not demonstrated.

### C-05: Electron–hole balance at zero energy

**Claim (verbatim).** "At zero energy, the calculated end modes display the electron–hole balance expected for Majorana-like quasiparticles" (p. 2)

**Internal evidence.** No plotted quantity compares electron and hole weights at the end sites. Fig. 3 shows non-zero ⟨Sz⟩ at zero energy near the Cr12 ends.

**Literature.** Ref. 28 defines a Majorana polarization for this kind of test; it is not computed here.

**Alternatives.** Any BdG spectrum is particle–hole symmetric about zero, so a symmetric total spectrum at E = 0 does not identify a Majorana state.

**Standard practice.** Plot the local particle–hole or Majorana polarization.

**Strongest reading.** Zero-energy end states exist in the computed spectrum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Plot electron and hole components of the end states.
- **Summary:** The balance is stated but not shown.

### C-06: Rashba-driven transition

**Claim (verbatim).** "We can see that the Rashba coupling is instrumental in closing an reopening the gap, leading to a topological quantum phase transition." (S2)

**Internal evidence.** Fig. S2 samples αR = 0.5, 1.8, 2.5 and 3.6 eV·Å. Levels move with αR, and the zero-energy end lines seen at 1.8 and 2.5 are absent at 3.6. No closing is traced between 0.5 and 1.8 and no invariant is given; S4 says the critical value is difficult to determine.

**Literature.** S4 refers to the paper's ref. 26 for a non-trivial invariant at small αR in earlier work; no invariant is computed for the present parameters.

**Alternatives.** Level rearrangement in a 12-site problem need not mark a phase transition.

**Standard practice.** A finer αR scan with an invariant.

**Strongest reading.** The computed low-energy spectrum depends strongly on αR, with end states at zero for 1.8 and 2.5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, S4
- **Would settle it:** Invariant and gap of the infinite chain against αR.
- **Summary:** Four αR values without an invariant do not establish a quantum phase transition.

### C-07: Where the gap is largest

**Claim (verbatim).** "We find a maximum of the topological gap with αR close to the Rashba couplings estimated for the Bi2 Pd surface." (Fig. S2 caption)

**Internal evidence.** S7 quotes 84 µeV at αR = 1.8 and 146 µeV at 2.5 eV·Å; 1.8 is the Bi2Pd estimate used. Of the values given, the larger gap is away from the estimate, and four points do not locate a maximum.

**Literature.** Not needed.

**Alternatives.** The maximum may lie between samples.

**Standard practice.** Show gap against αR densely.

**Strongest reading.** The gap is non-monotonic in αR, with its largest quoted value at 2.5 eV·Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2 caption, S7
- **Would settle it:** A dense scan of gap against αR.
- **Summary:** Non-monotonic yes; a maximum at the estimated coupling is not shown.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
