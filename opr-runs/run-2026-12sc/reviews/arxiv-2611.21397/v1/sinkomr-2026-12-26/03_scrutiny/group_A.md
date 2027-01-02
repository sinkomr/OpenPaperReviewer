# Group A: Device, setup and theory

### A-01: Field amplitude sets Rabi frequency

**Check.** Textbook dipole-drive relation; SM B.4 uses it consistently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard dipole-drive relation.

### A-02: Six transmons on one chip

**Check.** Fig. 1(a), Table 1 and the SM figures show all six devices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 1 and Table 1.

### A-03: Common power reference plane

**Claim (verbatim).** "We emphasize that we thoroughly checked that for the two measurement cases, the same power was obtained at the reference plane" (SM A)

**Internal evidence.** No measured values, instrument, date or uncertainty of the check are given. LP and HP signals come from different sources and LP adds 40 dB after the VNA.

**Literature.** None cited.

**Alternatives.** A mismatch at REF would appear as an LP-HP offset in A_L.

**Standard practice.** A table of measured power at REF for both sources with the power meter uncertainty (P-4).

**Strongest reading.** The authors state that the check was made.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Sec. A, Fig. A1
- **Would settle it:** Report the measured power at REF for both source chains with its uncertainty.
- **Summary:** Check asserted; no values or uncertainty given.

### A-04: Non-radiative relaxation neglected

**Claim (verbatim).** "Furthermore, by considering strong coupling to the waveguide, we can neglect non-radiative terms, i.e., Γ1 ≈ Γ1D ." (SM B.3, p. S5)

**Internal evidence.** Only on-resonance transmission and linewidth are measured. They fix Γ1D/(2Γ2)=r and Γ2, with Γ2 = Γ1/2 + Γφ. Γ1 (total) and Γφ are not separable. The fitted "Γφ" (0.19-0.32e6 s^-1) may be all or partly Γnr/2. Then P_sat scales as Γ1/Γ1D and A_L falls by 10 log10(Γ1/Γ1D). Upper bound Γnr = 2Γ2 - Γ1D: 0.64e6 s^-1 for LP2, giving 1.2 dB (LP1 at 6 GHz 1.5 dB, LP3 1.0 dB). Refit of the 34 LP2 points of Fig. 2(c): A_L = 74.28 dB at Γnr = 0 and 73.12 dB at Γnr = 0.64e6, with identical residual rms (0.0193).

**Literature.** [18] (C-003) takes Γ1 and Γφ from fits of the same kind; it cross-checks four qubits but does not remove a common radiative fraction.

**Alternatives.** A small Γnr is plausible: Γ1D exceeds typical transmon internal loss (the HP3 T1 = 28 µs, SM C.5, gives Γ1 = 0.036e6 s^-1). If the LP qubits are similar, the bias is under 0.1 dB and Γφ is true dephasing. No LP-qubit measurement of this is shown.

**Standard practice.** A separate measurement of Γnr (off-coupled T1 on a witness qubit, or elastic and inelastic power balance).

**Severity.** SM C.5 (Fig. C6, pp. S16-S17) reports T1 = 28 µs for HP3 at 7.16 GHz on the same chip, a total relaxation rate near 0.04e6 s^-1, about 2 % of the LP Γ1. If LP qubits are alike, the shift in A_L is under 0.1 dB and no conclusion changes; a statement and a caveat are what is missing.

**Strongest reading.** Γnr is likely small compared with Γ1D, by analogy with the HP qubit T1; this is not measured for the LP design, and the data allow up to about 0.3 of Γ1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Eq. B22, Fig. 2(c)
- **Would settle it:** Measure Γnr for an LP-type qubit, or the emitted power balance on these qubits.
- **Summary:** Not measured on LP qubits; the formal bound allows 1.5 dB, on-chip T1 suggests far less.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
