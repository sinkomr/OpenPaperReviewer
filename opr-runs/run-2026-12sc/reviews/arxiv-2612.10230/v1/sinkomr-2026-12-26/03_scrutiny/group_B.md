# Phase 3: Group B, Qubit performance and process

### B-01: Millisecond lifetimes and coherence

**Claim (verbatim).** "achieve millisecond-scale lifetimes and coherence times, with a maximum lifetime of 3.4 ms (quality factor Q = 2.8 × 10^7) and a maximum Hahn-echo coherence time of 1.6 ms." (Abstract)

**Internal evidence.** Q1 gives T1max 3.42 +/- 0.12 ms and T2Emax 1.56 +/- 0.06 ms; 2 pi (1.31 GHz)(3.42 ms) = 2.8e7. These are best single traces; 4 of 12 qubits have average T1 above 1 ms and the median is 0.88 ms. Table 1 also lists a higher maximum Q, 3.9e7 (qubit 9).

**Literature.** No outside source needed.

**Alternatives.** A maximum over many traces is biased upward; the paper labels it maximum and also gives averages.

**Standard practice.** Met.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Table 1
- **Summary:** Table 1 and Fig. 2c show the maxima with fit uncertainties.

### B-02: Average Q over twelve qubits

**Check.** The unweighted mean of the twelve Qavg entries is 1.57e7, which rounds to 1.6e7; the 5 % difference is within the per-qubit spread (P-10).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Table 1 averages to 1.57e7, agreeing to within rounding.

### B-03: Best qubit average Q

**Check.** Table 1 and 2 pi f T1avg for qubit 1 (2.07e7) agree.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Qubit 1 in Table 1: (2.1 +/- 0.3)e7.

### B-04: Average lifetime 0.86 ms

**Claim (verbatim).** "we observe an average lifetime (T1 ) of 0.86 ms" (p.2)

**Internal evidence.** 2.52, 1.93, 1.46, 0.37, 1.03, 0.92, 0.94, 0.58, 0.78, 0.83, 0.53, 0.50 ms sum to 12.39, mean 1.03 ms. The T2R and T2E averages of the same table reproduce the text. 0.86 ms is near the median (0.88), geometric mean (0.89) and average Q over average angular frequency (0.87).

**Literature.** None needed.

**Alternatives.** A pooled mean weighted by number of traces could give a lower value; the paper does not state any weighting.

**Standard practice.** State the estimator.

**Strongest reading.** The typical lifetime is about 0.9 ms (median); the arithmetic mean of Table 1 is 1.0 ms.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** State how 0.86 ms was computed.
- **Summary:** The mean of the twelve average T1 values in Table 1 is 1.03 ms.

### B-05: Average Ramsey and echo times

**Check.** Recomputed from Table 1 (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Table 1 means are 0.232 and 0.528 ms.

### B-06: On par with Al2O3-junction qubits

**Check.** The preprint of [8] reports a mean Qavg of 9.7e6 over 45 qubits and 1.5e7 for its best shown qubit [C-001]; the present qubits are not worse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Table 1
- **Summary:** Average Q of 1.6e7 is at or above the published Al2O3 set.

### B-07: Junction oxide is a minor part of relaxation

**Check.** [16] attributes 19.7 % of TLS loss to the Al leads and a further 6.8 % to the barrier [C-002]; its abstract figure for all Al interfaces is 27 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Ref. [16] gives 19.7 % for the leads.

### B-08: Ramsey time independent of EJ/EC

**Check.** EJ/EC recomputed from Table 1 matches Fig. 2b; Pearson r between it and T2R is -0.20 for n = 12, not distinguishable from zero (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Table 1
- **Summary:** No trend across twelve qubits (correlation -0.2); a weak test, stated as an observation.

### B-09: Compatible with current fabrication

**Check.** Methods show the same shadow-mask flow in the same evaporator with SiO2 added. The claim concerns process compatibility, not uniformity or yield.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p.11
- **Summary:** The process adds e-beam evaporation steps to a shadow-evaporation flow; yield at scale is not claimed.

### B-10: SiO2 step replaces oxidation

**Claim (verbatim).** "they merely require replacing the aluminum oxidation step with a SiO2 evaporation step in the same chamber" (p.3)

**Internal evidence.** p.11: SiO2 evaporation 'followed by a 15 minute oxidation step at 50 mbar of O2 ... in a separate oxidation chamber', and again after the cap. p.2 also says oxygen is flowed to remove pinholes.

**Literature.** These are the oxidation steps of the Al/AlOx recipe in [8] [C-001].

**Alternatives.** None.

**Standard practice.** Describe the process as added steps.

**Strongest reading.** SiO2 evaporation steps are added to the conventional double-oxidation flow. The paper states the O2 step openly (p.2, p.11), and compatibility with current fabrication (B-09) stands without this wording.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p.11; C-001
- **Would settle it:** Make junctions with the O2 steps omitted and report yield and Ic.
- **Summary:** Methods keep both Al oxidation steps (50 mbar 15 min, 10 mbar 20 min) after SiO2 evaporation.

### B-11: Freedom from electrode oxidation

**Claim (verbatim).** "eliminates the constraint of relying on the oxidation of the metal electrode and therefore allows for the utilization of alternative metals" (p.3)

**Internal evidence.** No junction without the O2 steps and no electrode metal other than Al is reported.

**Literature.** Deposited and epitaxial barriers exist in the literature the paper cites [18-24]; that does not show this SiO2 process works without oxidation.

**Alternatives.** Pinholes in unoxidised SiO2 may short the junction, which is why the step was added.

**Standard practice.** Demonstrate an unoxidised SiO2 junction (P-7).

**Strongest reading.** Deposited barriers could in principle widen the choice of metals; this process has not shown it. The sentence is an outlook remark on p.3; no result or headline claim rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.11
- **Would settle it:** Junctions without post-oxidation, ideally on a second metal.
- **Summary:** Every junction shown was oxidised after deposition; a barrier without that step was not made.

### B-12: SiO2 junctions stable in air

**Claim (verbatim).** "However, these devices are not air-stable, while the SiO2 -based junctions are stable in ambient." (SI p.26)

**Internal evidence.** No resistance or coherence measurement after timed air exposure appears.

**Literature.** None cited.

**Alternatives.** Slow oxidation through thin SiO2 could drift R and loss.

**Standard practice.** Ageing series.

**Strongest reading.** Not tested in the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p.26
- **Would settle it:** R0 and Q of the same devices after weeks in air.
- **Summary:** No ageing data for SiO2 junctions are shown.

## Group B summary

- Verdicts: 8 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
