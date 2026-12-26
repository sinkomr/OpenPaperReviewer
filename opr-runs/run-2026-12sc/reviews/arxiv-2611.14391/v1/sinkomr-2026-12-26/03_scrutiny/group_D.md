# Phase 3: Group D, Leakage removal

### D-01: Leakage removed on one qubit

**Claim (verbatim).** "We further demonstrate efficient leakage removal from the |f ⟩ state, reducing its residual population to 0.51%." (Abstract, sentence 7)

**Internal evidence.** P(f|f) falls 77.54 -> 0.51% (about 21 of 4096 shots) with a classifier trained without LR. The same clouds move mostly to |e> (81.13%). No false-|f> rate from |g> or |e> preparation is given, so 0.51% may include classification error, which would make the true value lower. One qubit; the conclusion says Q0.

**Literature.** Kim et al. (C-004) report 0.285% residual with confusion-matrix correction.

**Alternatives.** State-dependent drift or classifier boundary effects; neither plausibly produces a drop of this size.

**Standard practice.** Report for more qubits; give the confusion matrix (P-9, P-7).

**Strongest reading.** On Q0 a 400 ns pulse removes nearly all assigned |f> population.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 4
- **Summary:** Shown on one qubit, as the conclusion states; 0.51% is a classifier fraction.

### D-02: Leakage removal over multiple qubits

**Claim (verbatim).** "we experimentally demonstrate a scalable approach to qubit reset and leakage removal over multiple transmon qubits" (Abstract, sentence 3)

**Internal evidence.** Sec. on p. 4: 'We extend the protocol to leakage removal from |f> on Q0'; Fig. 4 and the conclusion likewise. No multi-qubit leakage data appear in the paper or SM.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Scope of abstract should match the data (P-5).

**Strongest reading.** Reset over 20 qubits and leakage removal on one of them. Scalability itself is judged under E-02.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 4, conclusion
- **Would settle it:** Leakage-removal results for the other 19 qubits, or an abstract limited to one qubit.
- **Summary:** Reset is shown on 20 qubits; leakage removal on one.

### D-03: Where the f population goes

**Check.** 18.95 -> 81.13% for |e>, matching the loss from |f>.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** 81% assigned to |e> after the pulse.

### D-04: Origin of the ground-state rise

**Claim (verbatim).** "may reflect additional relaxation during the pulse sequence. Possible contributions include residual Purcell-mediated |e⟩ → |g⟩ decay and other dissipative channels encountered during flux tuning" (p. 4-5)

**Internal evidence.** P(g|f) rises 3.52 -> 18.36%. Nearly all population leaves |f>, so losing about 15 points from |e> in 400 ns needs an e-g lifetime near 2.4 us. At a detuning of an anharmonicity (about 200 MHz, assumed; not stated) Eq. (2) with the Fig. 2a fit (g/2pi 5.9, kappa_r/2pi 8.6 MHz) gives about 20 us, so about 2% decay; the measured +/-200 MHz lifetimes in Fig. S7 (4.5-24 us across the 20 qubits, median about 15 us) give a few percent.

**Literature.** Not applicable.

**Alternatives.** The defect-like feature near 4.0 GHz in Fig. 2a, pulse edges, or direct |f> to |g> processes could supply the rest.

**Standard practice.** Simulate the three-level pulse, or vary pulse length (P-8).

**Strongest reading.** Additional relaxation beyond the dissipator's off-resonant Purcell rate occurs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. S7
- **Would settle it:** P(g|f) and P(e|e) versus leakage-removal pulse length and frequency.
- **Summary:** Extra relaxation is likely; the dissipator Purcell term alone is too small.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
