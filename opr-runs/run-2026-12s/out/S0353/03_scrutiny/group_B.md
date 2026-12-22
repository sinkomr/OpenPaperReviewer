# Group B: Architecture and design targets

### B-01: no overlap with underlying structures

**Check.** The paper gives sub-nanometre gates, contacts more than 5 µm away and an antenna offset by hundreds of nanometres. This supports the layout argument. No roughness measurement on a stacked device is shown, so "preventing" is a design expectation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The stated geometry makes overlap unlikely; it is a design argument.

### B-02: electron dephasing matters little for nuclear data qubits

**Claim (verbatim).** "the data qubits are nuclear spin qubits, while the electron spins are used only as ancilla qubits. Consequently, the impact of electron spin dephasing on the nuclear spin data qubits is indirect and mitigated." (p.5)

**Internal evidence.** No dephasing time or noise model is given. The design needs about 0.45 to 1 mT/nm (Fig. 2c).

**Literature.** Gradient-induced dephasing is a recognized design constraint [C-011]. Electron spins do carry the multi-qubit gates here, so their coherence enters gate error.

**Alternatives.** The same gradient couples charge noise into CZ and Toffoli gates through the electron.

**Standard practice.** Estimate T2* from the simulated dephasing gradient and a charge-noise spectrum (P-12).

**Strongest reading.** Idle nuclear memory is largely insensitive to electron Zeeman noise; gates are not shown to be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, p.5; C-011
- **Would settle it:** A CZ error estimate with the simulated gradient and a measured charge-noise level.
- **Summary:** Holds for idle nuclear memory; electron-mediated gates are not evaluated.

### B-03: mitigation by dynamical decoupling

**Claim (verbatim).** "we can mitigate the negative impact of introducing magnetic field gradients on spin qubits by combining with dynamical decoupling techniques" (p.6)

**Internal evidence.** None.

**Literature.** [28] uses dynamical decoupling on a micromagnet qubit and finds coherence limited partly by noise possibly coupled through the gradient [C-014]. [27] is "Quantum Storage of Orbital Angular Momentum Entanglement in an Atomic Ensemble", which contains nothing on decoupling [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Decoupling extends idle coherence; it does not protect a resonant gate in the same way.

**Strongest reading.** Decoupling can extend idle coherence under gradient noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-014
- **Would settle it:** A decoupling source for micromagnet-coupled noise in place of [27].
- **Summary:** The technique is real for idle qubits, but one of its two citations is unrelated.

### B-04: 654 MHz and 23.4 mT

**Claim (verbatim).** "We may use AΣ = 654 MHz as the median for estimation, which corresponds to a magnetic field shift of ∆B0 = AΣ /γe ≈ 23.4 mT." (p.6)

**Internal evidence.** 654/27.97 = 23.38 mT, correct. But 654 = (258 + 1050)/2: it is the midpoint of the quoted range, not a median of a distribution.

**Literature.** The full text of [29] could not be reached, so the range is unverified [C-004].

**Alternatives.** Not applicable.

**Standard practice.** State the distribution, or call it the midrange.

**Strongest reading.** A representative value of 654 MHz equals 23.4 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** The distribution of AΣ from [29].
- **Summary:** The conversion is right; 654 MHz is the midrange, not a median.

### B-05: required gradient 0.45 mT/nm

**Check.** Four columns at 13 nm give a 52 nm period; 0.45 × 52 = 23.4 mT = 654 MHz. The arithmetic holds. The 13 nm spacing is confirmed as 13(1) nm in [11] [C-007]. Whether a one-AΣ shift between units suffices is judged in E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic and spacing check.

### B-06: 163.5 MHz between columns

**Check.** 27.97 GHz/T × 0.45 mT/nm × 13 nm = 163.6 MHz, correct for electron spins. The same step is 17.23 MHz/T × 5.85 mT ≈ 0.10 MHz for the 31P nuclei, which the paper does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 163.6 MHz for electrons.

### B-07: the gradient shifts each electron or nucleus by position

**Claim (verbatim).** "To overcome this problem, we propose introducing on-chip micromagnets that generate a magnetic field gradient … shifting the resonant frequency of each electron or nucleus confined to the cluster according to its position." (p.5)

**Internal evidence.** The design field varies along x only; the paper calls the y gradient of By negligible (C-02). The unit has 3 or 2 clusters in each column along y, so clusters in one column get nearly the same shift: By at y = ±13 nm differs from y = 0 by at most about 0.4 mT (about 11 MHz for electrons, 7 kHz for nuclei; calculation), and symmetric rows ±y not at all. Nuclear (data-qubit) lines move by about 0.10 MHz per column and 1.7 to 2.5 MHz over 222 nm (design floor to full calculation), against 2.8 to 4 GHz for electrons. NMR Rabi rates reported for donor registers are a few to about 18 kHz [C-007], at which a 0.1 MHz step can be resolved; and nuclear lines also differ through Ai (p.2). No NMR frequency budget is given.

**Literature.** 17.23 MHz/T and 27.97 GHz/T are the paper's own constants.

**Alternatives.** NMR selectivity may come mostly from differing Ai, which needs no magnet.

**Standard practice.** A line list and collision count for both ESR and NMR (P-14).

**Strongest reading.** The gradient separates ESR lines between columns; it moves nuclear lines by about 0.1 MHz per column, possibly enough at kHz drive rates, and adds little within a column.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2, p.3, p.5–7; C-007
- **Would settle it:** An NMR and ESR line budget for a ten-cluster unit including same-column clusters with similar Ai.
- **Summary:** Position shifts act mainly on electrons between columns; nuclear shifts are about 0.1 MHz per column and little differs within a column.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
