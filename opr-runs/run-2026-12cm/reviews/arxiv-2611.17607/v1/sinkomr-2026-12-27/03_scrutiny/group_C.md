# Group C: Circuit design and analysis method

### C-01: schematic of the built circuit

**Claim (verbatim).** "Schematic diagram of the experimental circuit with a domain wall" (Fig. 5 caption, p. 13)

**Internal evidence.** Page 12 states that the DW node is coupled to both neighbours by C1 and that each end node has C2 to ground. Fig. 5 draws C2 from the DW node to both neighbours, and C1 from each end node to ground with C2 to its neighbour. Simulating both 27-node circuits: the text version puts the DW-node gap resonance at 21.8 kHz (C3=33 nF) and 27.6 kHz (C3=10 nF); the drawn version puts its lowest DW-node resonance near 12 to 13 kHz. Fig. 6 shows 22.8 and 28.2 kHz. So the circuit measured is evidently the one in the text.

**Literature.** None needed.

**Alternatives.** The built circuit could have followed the drawing; the measured frequencies exclude this.

**Standard practice.** Schematic and netlist should agree (P-7).

**Strongest reading.** The circuit of the text was measured; the labels in Fig. 5 are interchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; p. 12; Fig. 6
- **Would settle it:** A corrected schematic or netlist.
- **Summary:** Fig. 5 puts C2 where the text puts C1 and the reverse; the data agree with the text, not the drawing.

### C-02: C3 sets the gate potential

**Check.** Recomputed: -4 nF, -27 nF and 963 nF for C3 = 33 nF, 10 nF and 1 µF, as the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Kirchhoff's law gives eps_G = C3 + C1 - C2 with E = 1/(omega^2 L) for the circuit of the text.

### C-03: resistor term in the effective model

**Claim (verbatim).** "The resistors introduce a constant, pure imaginary on-site energy ϵR" (Sec. IV, p. 13)

**Internal evidence.** The grounding branch admittance is 1/(R + i omega L). Divided by i omega it is -1/[omega^2 L (1 + R/(i omega L))]. For R much less than omega L this is -E + i s R/(omega^3 L^2), with E = 1/(omega^2 L) and s a sign set by convention. Units: ohm s^3 / H^2 = F. At 20 kHz with R=1 ohm the term is 0.50 nF; the printed 1/(omega R) is 8 µF, about 16000 times larger, and grows as R is reduced. It also varies as omega^-3, so it is not constant.

**Literature.** Appendix A, Eq. (A8), gives the normalisation used.

**Alternatives.** A typographical slip for another expression; no reading of i/(omega R) gives the correct limit R to 0.

**Standard practice.** Check limits and units (P-7).

**Strongest reading.** Series resistance makes the effective model non-Hermitian with a small, frequency-dependent imaginary part. No figure uses the printed formula.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, Eq. (A8); derivation
- **Would settle it:** Restating the term.
- **Summary:** A series resistor gives a frequency-dependent term of size R/(omega^3 L^2), not i/(omega R).

### C-04: 1 ohm resistors provide the broadening

**Claim (verbatim).** "a spectral broadening mechanism is introduced by adding R = 1 Ω ± 1% resistors in series" (Sec. IV, p. 13)

**Internal evidence.** In Fig. 7 the peak is about 90 ohm at 5 kHz. An ideal simulation with R=1 ohm gives about 960 ohm; with 10 ohm, 103 ohm. Below 1 kHz the measured |Z| is about 10 ohm, where |R + i omega L| with R=1 ohm would be about 4 ohm. Traces of Fig. 6(c) are reproduced reasonably with 11 to 14 ohm and a 4 to 6% frequency scale.

**Literature.** [C-002] reports checking the resistance of its own elements.

**Alternatives.** Inductor winding resistance and core loss are the likely source; capacitor loss and contacts may add. The paper gives no measurement of any.

**Standard practice.** Measure and report element losses (P-9, P-10).

**Strongest reading.** Resistors were added and the circuit shows broadened resonances; most of the loss is from elsewhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a; recomputation
- **Would settle it:** LCR-meter values of the inductors' series resistance.
- **Summary:** The measured heights and low-frequency impedance imply about 9 to 14 ohm per inductor branch, so unreported losses dominate over the 1 ohm resistor.

### C-05: LDOS broadening value

**Claim (verbatim).** "The term η = 1e−8 is a small, positive number that introduces an artificial non-hermiticity that broadens the LDOS peaks." (Sec. IV, p. 14, Eq. 6)

**Internal evidence.** The energies are capacitances of order 1 to 100 nF. Computing Eq. (6) for C3=10 nF at the bulk node with eta = 1e-8 F (10 nF) gives no separate maxima between 100 and 250 kHz. With eta = 1e-10 F the two maxima of Fig. 6(d) appear at 176 and 210 kHz. If instead energies were in nF, eta = 1e-8 would make the peaks far narrower than plotted.

**Literature.** None needed.

**Alternatives.** A different internal unit would reconcile the number; the paper names none.

**Standard practice.** State units of eta (P-7).

**Strongest reading.** The LDOS curves are reproducible with a broadening near 0.1 nF.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (6), Fig. 6b,d; recomputation
- **Would settle it:** The value and unit of eta used in the code.
- **Summary:** With eta = 1e-8 F the LDOS of Fig. 6 has no resolved peaks; the plotted widths correspond to about 1e-10 F.

### C-06: graph rules give a practical route

**Check.** Eqs. (A7) to (A11) follow from Kirchhoff's current law; the same mapping underlies [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The rules are the standard nodal-admittance construction and reproduce the circuit's Heff.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
