# Phase 3: Group E: Memory outlook and prior work

### E-01: Dissipation far below earlier values

**Claim (verbatim).** "Applying this method, we measure dissipation orders of magnitude below those achieved in previous works, reaching levels below Landauer" (Introduction p. 2)

**Internal evidence.** Fig. 5 reaches about 2e-24 J per cycle at weak drive; the largest value anywhere is about 3e-20 J.

**Literature.** 4e-19 J measured at 400 mK [C-005] and about 1 aJ computed for a Josephson junction [C-006]; these are different processes (vortex expulsion, junction write).

**Alternatives.** Low average work at weak drive reflects rare hops; the paper states that it is not erasure (p. 8).

**Standard practice.** P-12.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5; C-005; C-006
- **Summary:** Measured 1e-24 to 3e-20 J per cycle against 4e-19 J and about 1e-18 J in the cited works; sub-limit values are not erasures.

### E-02: No earlier quantitative estimate

**Check.** Read [13], [14], [17], [19] in open copies: none gives an energy per vortex per cycle [C-001–C-004]. [15], [16], [18] were not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-001; C-002; C-003; C-004
- **Summary:** The four works opened report phase lag or susceptibility but no energy per vortex; three of the cited group were not read.

### E-03: Shuttling time and 250 MHz

**Claim (verbatim).** "which we estimate at 4 ns, corresponding to 250 MHz" (Discussion p. 9; Supp. Note 6)

**Internal evidence.** v = W/(4ηd l_Ω) with 3e-21 J, 9e-8 kg/(m s), 55 nm, 10 nm is 15 m/s, not 5 m/s; 20 nm then takes 1.3 ns. The note's 300 MHz for #1 follows from the same formula. For #2 the note states no inputs; values read from Fig. 3 (about 1e-20 J, 25 nm) give about 0.4 GHz, not 833 MHz. Also l_Ω for #3 is 10 nm here, 18 nm in Note 1 and 17 nm in Fig. 5a. Fig. 3c,f do not show 3e-21 J for #3.

**Literature.** The finite-time term quoted matches the lower bound of [C-010], which holds for fully optimised control.

**Alternatives.** None.

**Standard practice.** P-17.

**Strongest reading.** Viscous transit takes of order nanoseconds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Note 6
- **Would settle it:** Recompute Note 6 with one set of values per well.
- **Summary:** A nanosecond scale follows from viscous drag, but the note's arithmetic does not: its own inputs give 15 m/s and 1.3 ns for #3.

### E-04: About ten times the limit at those frequencies

**Claim (verbatim).** "These operational frequencies should be achieved with an energy cost" (Discussion p. 9)

**Internal evidence.** No simulation or measurement above 150 kHz exists. The nearest basis is the paper's ÷4 rule (p. 9) applied to the measured #3 plateau (1.58e-21 J at 150 kHz, Fig. 5c), which gives 9.8 k_BT ln2; p. 9 calls saturation at higher frequency "reasonable to assume". That carries one well over three decades in frequency, with no error rate. By the same rule #4 gives about 20, and the 3e-21 J per cycle of Supp. Note 6 for #3 gives 19. The simulated #3 single-shot cost is 11.8 at 100 kHz and still rising (Fig. 6b). In the review's two-state model with the stated #3 parameters, 174 fN at 250 MHz leaves the wrong state occupied with probability 0.50, and reliable reset needs about 350 fN and 27–29 k_BT ln2; this depends on a potential that C-05 questions.

**Literature.** Finite-time bounds do not forbid a low cost [C-010]; they do not show that this device achieves it.

**Alternatives.** A shaped pulse that lowers the barrier could do better than a tilt; none is analysed.

**Standard practice.** A projection over more than three decades in frequency needs a model or data there (P-14).

**Strongest reading.** About 10 is an extrapolation of one well's measured plateau, not an established cost at hundreds of MHz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; Fig. 6b; p. 9; Supp. Table 1; Supp. Note 6
- **Would settle it:** Simulate switching with finite intrawell relaxation at 10 to 500 MHz and report cost and error rate.
- **Summary:** The value extrapolates one well's plateau over three decades in frequency; nothing is measured or simulated there, and other wells and estimates in the paper give higher values.

### E-05: Highly efficient memory elements

**Claim (verbatim).** "These findings open possibilities for creating highly efficient memory elements that could be integrated with cryogenic quantum circuits" (Abstract; Discussion p. 9)

**Internal evidence.** Rates of 3–7 kHz give a memory time 1/(2r_k) of 70–170 µs for #3 and #4, so the near-limit values do not come with retention. But #2 has a simulated undriven rate of 1e-6 Hz (p. 7), days of retention, and its measured work of about 1e-20 J per cycle (Fig. 3b) is about 2.5e-21 J per erasure by the ÷4 rule, some 160 times below the 4e-19 J quoted in the Introduction. Read and write of this device are not shown.

**Literature.** Read and write of a vortex cell are attributed by the paper to other work, which this review did not check. The force scale comes from a thin-strip formula [C-008, abstract only].

**Alternatives.** Engineered pinning could change both retention and switching energy.

**Standard practice.** A memory element is judged by write energy, error rate and retention together (P-29); this is a caveat on a statement about possibilities.

**Strongest reading.** As written: a possibility. It does not imply a retaining bit near the Landauer limit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 3b; p. 9; C-008
- **Would settle it:** One well showing retention over a useful time and its switching energy.
- **Summary:** As a possibility it stands: well #2 should retain for days and switches with zeptojoules; the near-limit wells themselves hold a bit for under a millisecond.

### E-06: Use as topological qubits

**Check.** The sample is a conventional Nb film and the bit is a classical position. The Discussion (p. 9) says this calls for experiments on other materials. Removing the phrase changes no result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** Data on a topological superconductor.
- **Summary:** Nothing measured concerns quantum states or a topological superconductor; the Discussion itself defers this to future materials.

### E-07: SOT thermometry cannot see this dissipation

**Check.** 1e-21 J × 1.5e5 s⁻¹ = 1.5e-16 W against 40 fW [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; C-007
- **Summary:** 1e-21 J at 150 kHz is 1.5e-16 W, several hundred times below the quoted 4e-14 W.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04
- Registry changes made in this phase: none
