# Scrutiny: group E, Implications

### E-01: Alternative reading of qubit harmonics

**Claim (verbatim).** "can equally arise from non-ergodic scaling within the junction itself" (p10)

**Internal evidence.** For HAR A and B, the sets with a fixed short side like the devices of Ref. [21], tau_e/16 is about 5e-4 at most and is flat from about 0.4 to 0.62 um2 (Fig. 3b). HAR C, which varies both sides, reaches about 1.6e-3.

**Literature.** Kim et al. [C-004] measure EJ2/EJ1 rising linearly over junctions of about 0.2 to 1.2 um2, fit a series inductance of 10 +/- 1 pH that matches an independent electromagnetic simulation (10.2 to 10.7 pH), and bound the intrinsic part below 0.1 %. 10 pH at EJ1/h = 231 GHz gives EJ2/EJ1 = EJ1/(4 EL) = 0.35 % (EL/h = 16 THz), about seven times this paper's largest HAR A or B value and twice the largest HAR C value.

**Alternatives.** Series inductance, verified independently there. Different fabrication could change the junction part, but not the simulated inductance.

**Standard practice.** Match size, slope and range (P-15).

**Headline status.** A discussion claim: the abstract and the closing conclusion do not depend on it, so it is not marked headline.

**Strongest reading.** A junction contribution below 0.1 % that varies with area may add to the inductive term and should not be assumed constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; paper: Fig. 3b
- **Would settle it:** Transport and spectroscopy on junctions from one wafer.
- **Summary:** The junction term is several times too small and flat where the cited trend is linear.

### E-02: Magnitude similar to earlier work

**Claim (verbatim).** "These values are of similar magnitude to those in earlier work" (p10)

**Internal evidence.** The paper's |EJ2/EJ1| is 1e-4 to 2e-3.

**Literature.** Kim et al. total values are a few 0.1 % [C-004], comparable. Willsch et al. report a few percent [C-003], 10 to 100 times larger.

**Strongest reading.** Similar to [21], far below [16].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** State the difference from [16].
- **Summary:** True for one of the two works cited.

### E-03: Subgap screen for harmonics

**Claim (verbatim).** "geometry- and process-agnostic screen for the harmonic content intrinsic to Josephson" (p12)

**Internal evidence.** DC subgap measurement is indeed unaffected by series inductance. That I2 measures the intrinsic harmonic is open (A-03), and no comparison with a harmonic measurement is made.

**Strongest reading.** A dc diagnostic insensitive to series inductance, not yet validated against harmonics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p4, p12
- **Would settle it:** Same-wafer comparison with spectroscopy.
- **Summary:** Not validated against a direct harmonic measurement.

### E-04: Only remedy is uniform oxide

**Claim (verbatim).** "The only way to eliminate these channels is to reduce oxide thickness variability" (p11)

**Internal evidence.** No other remedy is tested, and the paper's own large junctions have lower tau_e, so geometry also matters. The model is the only basis.

**Strongest reading.** Reducing thickness variation would reduce them within the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p11, Fig. 3e
- **Would settle it:** Compare processes and geometries.
- **Summary:** Exclusivity is not shown.

### E-05: Rare junctions in large processors

**Claim (verbatim).** "designers will need to account for those atypical junctions" (p11)

**Internal evidence.** Follows from an independent-channel fat-tail model, whose predicted scatter the measured junctions do not show (D-06).

**Strongest reading.** Designers should check the spread of subgap current across many junctions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: p33, Fig. S8
- **Would settle it:** Wafer-scale statistics of I2.
- **Summary:** Depends on the sampling mechanism that is not established.

### E-06: Geometric and size trade-offs

**Claim (verbatim).** "reveals unexpected geometric and size-related trade-offs for scaling superconducting qubit systems" (Abstract)

**Internal evidence.** Strong area dependence of the subgap ratio is measured in several batches. That it carries over to qubit harmonics, and that aspect ratio (not batch and area range) matters, is not shown (A-03, B-05).

**Literature.** Kim et al. found the harmonic scaling in their devices dominated by inductance [C-004].

**Alternatives.** As in A-03.

**Standard practice.** A harmonic measurement against geometry.

**Strongest reading.** The dc subgap ratio depends strongly on junction size in these processes and should be checked when junction size is chosen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-004
- **Would settle it:** Harmonic spectroscopy against junction geometry on one process.
- **Summary:** The size dependence is measured; its consequence for qubits is not.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
