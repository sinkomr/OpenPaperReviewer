# Group E: conclusions and outlook

### E-01: agreement with a nuclear-spin-free projection

**Check.** The cited study sets the 73Ge noise to zero and projects a Hahn echo time of about 0.4 ms at 10 mT, described there as an upper limit for isotopic purification, from noise measured on other qubits [C-008] (read as arXiv:2411.11526v2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source projects about 0.4 ms at 10 mT.

### E-02: charge noise is the remaining limit

**Claim (verbatim).** "magnetic-field alignment already unlocks much of the coherence expected from isotopic purification, while combining both approaches promises further gains since charge noise becomes the remaining limit" (Conclusions)

**Internal evidence.** For the echo, 396 µs matches the projection. For T2*, Fig. 6a shows no clear dependence from 10 to 50 mT, whereas noise entering through beta scales with |B| and would change T2* about five-fold. Q2's beta-weighted prediction at 30 mT (27 µs) scales to about 80 µs at 10 mT, against 18 µs measured. The echo exponent is about 0.7 (D-04).

**Literature.** The same source projects a charge-limited T2* of 44 µs at 10 mT for its devices [C-008], above the 18 µs here.

**Alternatives.** Residual hyperfine coupling (|nz'| about 0.14), magnet or field drift, or other noise may remain.

**Standard practice.** A noise budget at the operating point (P-20).

**Strongest reading.** The echo time at 10 mT is comparable with the nuclear-spin-free projection, so the first half of the sentence holds for the echo. The rest is an outlook ("promises further gains"); the Supplement names other channels (field drift, higher-order noise; Sec. 5.2). No result of the paper depends on it, so a caveat is enough.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b; Supp. Sec. 5; C-008
- **Would settle it:** noise spectroscopy (CPMG) at (90.25°, 33°) at two or more fields.
- **Summary:** Echo agreement stands; that charge noise alone remains is not shown and T2* argues otherwise.

### E-03: uniformity consistent with Ge-wafer growth

**Check.** The statement is one of consistency. It rests on a single pair; the material results it cites show a more uniform strain and lower noise [C-001] [C-008]. It cannot attribute the uniformity to the substrate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Worded as consistency only; one pair cannot establish cause.

### E-04: basis for larger devices

**Check.** The two-site result motivates the extension, and the Conclusions state that the distance over which common sweet spots persist is still to be established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A modest outlook, with its limit stated.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
