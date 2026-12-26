# Group B: Polarization magnitude

### B-01: About one quarter of the MM potential retained

**Claim (verbatim).** "the heterostructure retains roughly one-quarter of the polarization-induced interlayer potential of bilayer MoS2" (Abstract; p. 6)

**Internal evidence.** KPFM: 30/112 = 0.268. Graphene sensor, separate devices: 32.8/124.5 = 0.263. The two methods agree.

**Literature.** Theory with unstrained hBN gives 30 to 40% of bilayer MoS2 [C-001]; an earlier calculation gave no reduction [C-002].

**Alternatives.** KPFM could be affected by surface charge or tip averaging, but graphene sensing does not share those errors and agrees. Domains wider than the probe are used.

**Standard practice.** No uncertainties, and one sample per method and system (P-3, P-16). The hBN orientation of K1 and P2 is unknown, so the value may be specific to it.

**Strongest reading.** The measured MBM steps are about a quarter of MM in two independent devices and methods.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1g,h, 4a,b
- **Summary:** Two independent methods give 26 to 27%.

### B-02: MM KPFM value agrees with literature

**Check.** Published values: about 120 mV (2ΔV) by KPFM [C-005], 2 x 55 mV by graphene sensing [C-004] and 2 x 58 mV optically [C-006]. 112 mV agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches three published measurements.

### B-03: Transport agrees with KPFM

**Claim (verbatim).** "2ΔVP is estimated to be 124.5 mV for MM and 32.8 mV for MBM, in reasonable agreement with our KPFM results" (pp. 8-9; Fig. 4a,b)

**Internal evidence.** 124.5/112 = 1.11 and 32.8/30 = 1.09. Peak separation in bottom-gate voltage equals 2ΔV_P independent of capacitances (ED Fig. 7). A further check by the reviewer: the top-gate peak separation in Fig. 4d,e should be 32.8 mV x (d_top/ε)/(d_bottom/ε + d_FE/ε_FE) = 32.8 x 8.44/1.97 = 141 mV; read from the maps it is about 120 to 130 mV.

**Literature.** The read-out relation is the one used for bilayer TMDs [C-004].

**Alternatives.** Charge trapping could also give hysteretic peak shifts, but it would not be expected to match the KPFM steps.

**Standard practice.** One device each (P-16).

**Strongest reading.** Transport and KPFM steps agree to about 10%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b; ED Fig. 7; C-004
- **Summary:** Agreement to about 10% between two methods.

### B-04: Exponential decay estimate

**Claim (verbatim).** "This exponential decay would predict an interlayer potential less than 0.1% of that in MM, much smaller than observed" (p. 8)

**Internal evidence.** Added gap 9.5 - 6.2 = 3.3 Å; exp(-3.3/0.45) = 6.5e-4, or 0.07%. Recomputed and agrees.

**Literature.** The source gives an exponential law with q = 2.22 Å^-1 (1/q = 0.45 Å) for MoS2 bilayers across vacuum [C-003].

**Alternatives.** The law is for a vacuum gap. A passive dielectric with states that mediate tunnelling could decay more slowly, so the estimate alone does not show that hBN generates polarization. The sentence is conditional on hBN acting only as added separation, which keeps it correct.

**Standard practice.** Order-of-magnitude argument; adequate as stated.

**Strongest reading.** Simple separation of the two MoS2 layers cannot give the observed step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-003
- **Summary:** Arithmetic and source agree; it rules out only pure separation.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
