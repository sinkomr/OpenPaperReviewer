# Group E: Context, comparison and significance

### E-01: value quoted from [3]

**Check.** The preprint of [3] lists SiNx values of 8e-4 to 1e-3 (ion-beam sputtered, room temperature) and 2e-4 to 1.1e-3 (PECVD, 100 °C), with no elevated-temperature SiNx near 1e-5 [C-003]; the published version was not opened. The statement itself holds from [13]: about 2.5e-5 at 300 °C [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Would settle it:** Cite [13] or another source that reports the value.
- **Summary:** The value is real, but the preprint of [3] does not report it.

### E-02: hillock limit

**Check.** The abstract of [4] says hillocks form when stresses relax "at elevated temperature (≥90 °C)" [C-004]. Hillocks above 150 °C is therefore true, but the source does not mark 150 °C as a safe ceiling. Film thickness and alloy matter. This does not affect the loss results.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Hillock inspection of the actual Al film after a 150 °C ICPCVD run.
- **Summary:** Ref. [4] puts onset at 90 °C or above, so 150 °C is not shown to be safe.

### E-03: position among dielectrics

**Claim (verbatim).** "Our 150 ◦ C ICPCVD-deposited films, in particular the samples deposited with increased RF-bias, represent some of the lowest tan δ values reported for dielectrics deposited at this temperature" (Sec. IV, p. 4)

**Internal evidence.** The paper's Fig. 4 shows a-Si:H at 100 °C near 1.0e-5 and a-Ge at room temperature near 1.1e-5 to 1.3e-5, about ten times below the best SiNx here (1.04e-4) and five times below this paper's a-Si:H (6.0e-5). No literature point is plotted at exactly 150 °C.

**Literature.** [C-008] gives a-Ge 1.1e-5 to 1.3e-5 at single-photon power. [C-007] gives a-Si:H below 1e-5 at 100 °C, but only at 1e5 photons, where TLS are partly saturated; its authors draw no conclusion about low-power loss, so the comparison rests on a-Ge.

**Alternatives.** Reading "at this temperature" as exactly 150 °C leaves nothing in Fig. 4 to rank against. At or below 150 °C, the present a-Si:H and best SiNx do rank next after those points, so "some of the lowest" is loose rather than reversed. The Conclusion (Sec. V) limits the ranking to SiNx and the abstract makes none, so correcting this sentence leaves the paper's conclusions standing.

**Strongest reading.** The best biased film is low for SiNx at or below 150 °C; it is not among the lowest for deposited dielectrics made at or below 150 °C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-007; C-008
- **Would settle it:** Restate as a SiNx comparison, with measurement method and power regime given for each point.
- **Summary:** Fig. 4 shows lower-temperature dielectrics with about ten times lower loss than the best SiNx.

### E-04: among the lowest SiNx

**Claim (verbatim).** "These values are among the lowest reported for SiNx deposited at or below 150 ◦ C" (Sec. V, p. 5)

**Internal evidence.** The sentence follows the RF-bias result ("allowing us to reach tan δ = 1.04 × 10−4"), and "These values" is read here as the loss reached with bias, not all five SiNx films (the unbiased 3.3e-3 is the highest SiNx point in Fig. 4). Against the SiNx literature points of Fig. 4 at or below 150 °C (2e-4, 8e-4, 1e-3, 1.1e-3), 1.04e-4 is below all and the other biased value, 3.7e-4, below all but one.

**Literature.** [C-003] gives 2e-4 (Si-rich, 100 °C). Ref. [12], cited by the paper only for the index, reports ICPCVD SiNx at 75 °C with Fδ of 4.0e-5 to 1.49e-4 over nine resonators (six of them 1.29e-4 to 1.49e-4), summarised there as 1e-4 [C-002]. It is comparable with the best film here and is not in Fig. 4. Aluminium parallel-plate devices differ from these microstrips.

**Alternatives.** Reading "these values" as all the SiNx films would make the claim false for the unbiased ones; the context does not require that reading.

**Strongest reading.** The loss reached with bias, above all 1.04e-4, is among the lowest reported; it is not shown to be lower than ICPCVD SiNx at 75 °C. Naming the value and adding ref. [12] to Fig. 4 would make this plain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Table I, Fig. 4; C-002; C-003
- **Summary:** The bias results rank low for SiNx; a comparable 75 °C result [12] is missing from Fig. 4.

### E-05: practical process parameters

**Claim (verbatim).** "These results identify precursor ratio and substrate bias as practical process parameters for improving low-temperature SiNx for superconducting detector circuits." (Abstract)

**Internal evidence.** Both knobs change tan δ by large factors at 150 °C (C-01, D-01).

**Alternatives.** Detector lines work near 100 GHz and above; measurements here are at 4.5 to 6.5 GHz. Pan et al. found SiNx loss at 150 GHz about twice or more that at about 1 GHz [C-009], so absolute values should not be carried over. Stress more than doubles with bias, which matters for integration.

**Strongest reading.** As written: they are parameters that improve microwave loss; millimetre-wave performance remains to be measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; C-009
- **Summary:** Large measured effects support the two parameters; mm-wave loss is untested.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
