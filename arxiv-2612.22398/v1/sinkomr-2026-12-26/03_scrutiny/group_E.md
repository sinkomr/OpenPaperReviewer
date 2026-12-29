# Phase 3, group E: DFT+U calculations

### E-01: Intralayer exchange

**Check.** The sign agrees with neutron scattering; the fitted neutron value is 1.27 meV in magnitude [C-001], in a convention that may differ by counting factors. The values cannot be checked without the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Supplemental tables with the Hamiltonian convention, code and settings.
- **Summary:** Method settings and tables are in the missing supplement.

### E-02: Competing interlayer exchange network

**Claim (verbatim).** "DFT+U calculations reveal a microscopic interlayer exchange network containing competing FM and AFM contributions" (Abstract; Sec. III, p. 5–6)

**Internal evidence.** Jz1 = −0.596 and Jz3 = −0.183 meV (AFM), Jz2 = +0.169 meV (FM) at 105 K. The main text does not define which neighbours these are; Jz1 is presumably the nearest. Coordination numbers are not given, so the net interlayer coupling, and whether the calculation gives the observed FM ground state, cannot be computed; unweighted the three sum to −0.61 meV. The text asserts that FM couplings establish a FM ground state.

**Literature.** Neutron fits give ferromagnetic interlayer terms [C-001, C-002]. An earlier DFT study found AF stacking favoured and noted the conflict with experiment [C-005].

**Alternatives.** DFT+U interlayer couplings of this size depend on U, functional and dispersion correction.

**Standard practice.** Coordination numbers, total FM–AFM stacking energy, and comparison with neutron values (P-16). (checklist P-9, P-16)

**Strongest reading.** In the stated DFT+U setup, interlayer paths of both signs occur.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-001; C-002
- **Would settle it:** Report z-weighted net coupling and compare each term with neutron scattering.
- **Summary:** It holds as the output of this calculation; neutron fits give only ferromagnetic interlayer terms, while the calculation's largest one (Jz1) is AFM.

### E-03: Balance shifts toward AFM on cooling

**Claim (verbatim).** "with the balance shifting toward a stronger AFM component as the temperature decreases." (Abstract; Sec. III, p. 6)

**Internal evidence.** Ratios recomputed: |Jz3| +59%, |Jz1| +7%, Jz2 −20%, as stated. All three signed values move toward AFM (by −0.042, −0.033 and −0.108 meV), so the net shift is toward AFM for any coordination numbers. The paper states that the temperature labels refer to experimental lattice parameters and strain, with static calculations (p. 6).

**Literature.** The lattice parameters at 105 and 28 K come from Casto et al. [C-009].

**Alternatives.** The differences (0.03 to 0.11 meV) may be comparable with the method's sensitivity to settings; no convergence information is in the main text.

**Standard practice.** Convergence tests (P-16). Optional for the direction as stated.

**Strongest reading.** For the two input structures, the calculated couplings are more AFM for the 28 K cell. This says nothing about the sign of the material's net coupling (E-02) or about agreement with experiment (E-06).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Summary:** As a statement about the calculation, all three interlayer couplings move toward AFM between the two input structures; the paper states what its temperature labels mean.

### E-04: Trend robust to U and spin-orbit relaxation

**Check.** Tables S4, S5 and Fig. S8 are missing; the second U value is not stated in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6
- **Would settle it:** The missing tables.
- **Summary:** The tables are not supplied.

### E-05: Agreement with Zhang et al.

**Check.** The abstract supports ferromagnetic superexchange [C-010]; no numbers could be compared.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** Quote the values of [8] next to the present ones.
- **Summary:** Only the abstract of [8] could be read, and it gives no exchange values.

### E-06: Experiment and calculation agree

**Claim (verbatim).** "Importantly, both experiment and calculations indicate an increasing importance of AFM interlayer interactions upon cooling." (Sec. III, p. 6; Conclusion)

**Internal evidence.** The experimental trend is a growing line separation (D-06). The calculated changes are modest, while the separation grows fourfold from 50 to 6 K.

**Literature.** Measured interlayer coupling is ferromagnetic [C-001].

**Alternatives.** A common trend with temperature is expected of any quantity that follows the magnetization or the lattice.

**Standard practice.** A quantitative prediction of HE from the Jz with coordination numbers (P-16). (checklist P-8, P-16)

**Strongest reading.** The calculation shows its own trend with structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Figs. 2, 4, p. 6; C-001
- **Would settle it:** As for D-01 and E-02.
- **Summary:** The experimental half is not established, and the paper itself says the ESR field cannot be identified with any calculated coupling.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
