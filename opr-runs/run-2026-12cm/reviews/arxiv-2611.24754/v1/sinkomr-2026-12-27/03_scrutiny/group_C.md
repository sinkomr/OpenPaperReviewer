# Group C: dimer rotation

### C-01: rotation within a triangle

**Check.** Three current levels (Fig. 4a) and three orientations next to a fixed marker (Fig. 4b, S11) match hops of one sulfur atom among three sites; the computed hollow-site path is the low one (Fig. 4e). Switching to other sites or changes of charge state would not give three rotated images.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4b, S11
- **Summary:** Three levels and three rotated images support the assignment.

### C-02: rate rises with current

**Check.** Fig. 4a traces and the log-log R(I) data of Fig. 4c show a monotonic rise at each bias; the S12 histogram (118 events in 300 s, 0.39 per s) matches the fitted lifetime 2.42 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4c, S12
- **Summary:** The data show the rate rising with current at every bias.

### C-03: switching off at low bias

**Check.** No trace at low bias, no threshold value and no duration are given (P-4). Imaging at 1.0 V and 5 pA (Fig. 4b) is consistent but has very low current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** A current trace at low bias and comparable current, with its duration.
- **Summary:** The observation is stated without data.

### C-04: rotation barrier from experiment

**Claim (verbatim).** "As electrons mainly remain in the WS2 conduction band after the inelastic tunneling process, we subtract the CBM…and obtain Erot = (1.14 ± 0.15) eV." (p. 8)

**Internal evidence.** Fig. 4d: N is about 4.9±1.4 at 1.6 V, 3.3 at 1.8 V, 2.2 at 2.0 V and 1.1 at 2.3 and 2.5 V. So the one-electron threshold lies between 2.0 and 2.3 V: (2.15±0.15) V - 1.01 V = 1.14±0.15 V, as quoted. The subtraction assumes each electron can give the lattice at most e(V - V_CBM). That premise is asserted. The defect has empty states down to 0.27 V (Fig. 2a) below the band edge. With the electron ending in LUDO the same data give 2.15 - 0.27 = 1.88±0.15 eV. The premise also sits uneasily with N: two electrons would supply 2×(1.6-1.01) = 1.18 eV at 1.6 V and 1.58 eV at 1.8 V, both above 1.14 eV, yet N is about 4.9 and 3.3. N above 2 is possible if only part of the energy reaches the reaction coordinate, but then e(V - V_CBM) is only an upper bound on the transfer.

**Literature.** The method is attributed to Stipe et al. [30, 31], which were not opened; their record is confirmed only [C-007, C-008].

**Alternatives.** Relaxation into the dimer's own states or into the substrate; heating by many low-energy vibrational quanta; a field or charge-state effect on the barrier. None is tested.

**Standard practice.** A justified final state for the electron, a threshold mapped at finer bias steps, and propagation of the band-edge uncertainty (P-3, P-14).

**Defence.** The paper states the premise openly (p. 8), and its separate DFT barrier (1.19 eV; 1.15 eV with zero-point correction, Fig. 4e, Note 3) agrees with it and not with 1.9 eV.

**Strongest reading.** The one-electron regime begins between 2.0 and 2.3 V bias; if the electron ends at the band edge, the barrier is 1.14±0.15 eV, consistent with DFT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 4c, 4d, p. 8
- **Would settle it:** Rates at several biases between 2.0 and 2.3 V on dimers, with a measurement or calculation of the electron's relaxation channel.
- **Summary:** The barrier holds only under the stated, untested assumption that electrons end at the band edge; DFT is consistent with it.

### C-05: DFT barrier

**Check.** Fig. 4e gives about 1.19 eV over the hollow site, 2.4 eV over the metal and 2.8 eV for a single vacancy; a 4x4 check with zero-point correction gives 1.15 eV (Note 3). The model is neutral and without substrate, as is usual.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, S14
- **Summary:** The calculation shows a much lower barrier for the hollow-site hop.

### C-06: agreement of barriers

**Check.** DFT (1.19 eV) matches the quoted 1.14 eV only under the assumption examined in C-04. The literature half could not be checked: the publisher refused access to [33] and no open copy was found [C-009].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 8, Fig. 4d,e; C-009
- **Would settle it:** The same as for C-04.
- **Summary:** Numerical agreement holds only if the experimental conversion of C-04 is right.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
