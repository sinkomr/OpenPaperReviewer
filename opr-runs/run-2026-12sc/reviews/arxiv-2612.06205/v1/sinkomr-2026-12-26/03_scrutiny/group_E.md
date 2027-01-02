# Group E: scope and significance

### E-01: protocols effective up to nth of about 1400

**Claim (verbatim).** "Our protocols are robust to the initial thermal state of the bosonic sensing mode and remained effective in experiment for nth up to approximately 1400" (abstract)

**Internal evidence.** Only the single-quadrature cat protocol with the smallest beta reaches 1400 (Figs. 2d, 11b). The intensity protocol was run to 74 (Figs. 3, 13). The classifier was run to about 1000, where it is at chance within error (D-05); its accuracy is clearly above chance to a few hundred. "Robust" holds for ideal gates (A-05); in experiment performance falls with nth.

**Literature.** Not needed.

**Alternatives.** "Up to" can be read as the maximum over the family of protocols, which the single-quadrature data support; the sentence speaks of the protocols without that limit.

**Standard practice.** Abstract scope should match the results (P-14).

**Strongest reading.** The single-quadrature protocol remained sensitive to the highest setting, about 1200–1400; the others were shown useful to about 74 and a few hundred.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3, 4c, 13
- **Would settle it:** stating the range for each task.
- **Summary:** the top of the range applies to one of three protocols

### E-02: substantial advantage for each of three tasks

**Claim (verbatim).** "We demonstrated three distinct displacement-sensing tasks; for each, our protocol achieves a substantial advantage over a conventional baseline protocol." (abstract)

**Internal evidence.** Even with the corrections of B-03, C-03 and D-06 the advantages are about 80 or more in rounds, about 100 or more in rounds, and about 4 in signal amplitude (about 14 points at nth near 10; about 3 if the baseline is rescaled to the paper's 90.4% level). The baselines are ideal, lossless measurements, which makes the comparison demanding.

**Literature.** For the estimation tasks the baselines are the no-ancilla optimum for thermal probes (App. D, E).

**Alternatives.** Squeezed probes or an ancilla mode could do better than the passive baselines; the paper discusses both (B-04, E-03).

**Standard practice.** Met in direction; the factors need uncertainties (P-3).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** advantages remain large after the corrections found

### E-03: higher sensitivity than SU(1,1) at the same n for all tasks

**Claim (verbatim).** "For all the tasks considered, our protocol achieves a higher sensitivity than SU(1,1) interferometry at the same n." (p. 3)

**Internal evidence.** Estimation, large nth, idler only: 16n against 4n (B-05), and eta of 0.48 against 0.1 (Fig. 3c). Classification: Fig. 4c shows ideal SU(1,1) with n = 1 at 90.4% and the ideal N = 5 protocol at 80% (recomputed SU(1,1) value: 86%). Fig. 10 puts SU(1,1) at n = 0.5 near 77%, so the protocol would lead only if its n is about 0.5 or less; its n is not given, and the Fig. 10 lines share the fault found in D-03. For intensity at small nth, using both SU(1,1) output modes reaches eta = 2n+1 = 1.2, above the 0.96 simulated here (Fig. 12).

**Literature.** None opened for this; the comparison is computed in the paper's App. F.

**Alternatives.** The classifier might use n much below 1; the paper does not say.

**Standard practice.** A same-resource comparison must state the resource (P-26, P-18).

**Strongest reading.** For the two estimation tasks at large nth, with idler-only readout, the ideal qubit protocol beats ideal SU(1,1) at equal n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c, 10, 12, App. F. Severity: the abstract and Sec. VI draw no SU(1,1) comparison, so the paper's conclusions stand
- **Would settle it:** the classifier's probe photon number and SU(1,1) accuracy at that n.
- **Summary:** not shown for classification, where the plotted SU(1,1) line is higher

### E-04: a path for sensing where the sensor cannot be isolated

**Claim (verbatim).** "Our work provides a path for quantum displacement sensing to be performed in settings where isolating the sensor from thermal baths is impractical or even infeasible." (abstract)

**Internal evidence.** The mode was driven by noise throughout, and the protocols outperform ideal passive baselines. The paper states that the transmon is cold and initialized (App. G3 notes sensitivity to a warm ancilla). The bath is engineered and acts on the mode only.

**Literature.** Noise-heated cavity modes with cold ancillas were also used in [25] [C-007].

**Alternatives.** Cooling the mode could compete where possible; the claim concerns cases where it is not.

**Standard practice.** Worded as a path, which the demonstration supports.

**Strongest reading.** As written, given a cold ancilla.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** demonstrated with an engineered bath and cold ancilla

### E-05: would substantially increase dark-matter scan rate

**Check.** No scan-rate calculation is given. Scan rate depends on the time per round (here including a 1 ms reset), linewidth and duty cycle, not only Fisher information per round.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, App. A
- **Would settle it:** a scan-rate estimate including cycle time and bandwidth.
- **Summary:** asserted without analysis

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
