# Group E: Collisions and quality factors

### E-01: Dark collision rate

**Claim (verbatim).** "Across the 850 GHz array, we observed a mean dark (no loading) collision rate of 11.1 ± 2.6%." (Sec. 5.3, p. 11)

**Internal evidence.** Sec. 5.3: collided "if another resonance exists within five linewidths at a lower frequency". Table 1 caption: "within 5 line widths of another resonator". The one-sided count flags one member of each isolated pair; the two-sided count flags both, up to twice the fraction. The Table 1 values average 11.21% (standard deviation 2.39, or 2.51 with n−1; weighted by measured counts 11.21%), against 11.1 ± 2.6% in the text. The linewidth used (loaded Q per resonator or a typical value) is not stated.

**Literature.** The 280 GHz work defines collisions as resonators within five linewidths, with no side restriction [C-001].

**Alternatives.** Rounding does not produce 11.1.

**Standard practice.** One stated criterion (P-12).

**Strongest reading.** Sec. 5.3 gives the operative definition ("For this analysis"): about 11% of resonators have a neighbour within five linewidths at lower frequency. The caption is a looser wording, to be made consistent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5.3; paper: Table 1; C-001
- **Would settle it:** State the rule used in the code and give both one-sided and two-sided fractions.
- **Summary:** The text counts only lower-frequency neighbours while the Table 1 caption counts any neighbour, and the quoted mean and spread do not reproduce exactly.

### E-02: Loaded collision estimate

**Claim (verbatim).** "From characterization of a witness pixel we estimate the collided fraction on this array under expected loading conditions will be in the neighbourhood of 60%" (Sec. 5.3, p. 11)

**Internal evidence.** Read from Fig. 9, the five-linewidth curve falls from about 76% at Qi = 4,600 to 54% at 7,800, so "neighbourhood of 60%" is inside the range. How Qc enters and whether the count is one-sided are not stated.

**Literature.** The companion paper reports Qi falling below 15,000 under load on this array design and Qc 1.5 times higher than expected [C-005]; consistent in direction.

**Alternatives.** One witness pixel may not represent 12,000 resonators.

**Standard practice.** Propagate the Qi band into the quoted range.

**Strongest reading.** Under load the collided fraction is likely of order half or more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; paper: Sec. 5.3; C-005
- **Would settle it:** The Qc distribution, the recipe behind Fig. 9 and the witness-pixel Qi with uncertainty.
- **Summary:** Fig. 9 supports about 54-76% at five linewidths across the Qi band, but the method, Qc and witness pixel are not described.

### E-03: Future loaded collision rate

**Claim (verbatim).** "For the next arrays, we expect the corrective trimming process to reduce the loaded collision rate to less than 10%." (Sec. 5.3, p. 11)

**Internal evidence.** Fig. 9 gives no curve after trimming. At loaded Q of 6,000 five linewidths is 8×10^-4 fractional against a design spacing near 1.3×10^-3, so below 10% needs placement errors well under one channel or higher Q.

**Literature.** The 280 GHz work reports that trimming reduced collided resonators by more than 30% on one Al array [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Simulate it.

**Strongest reading.** Trimming should reduce collisions; the size of the reduction is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.3; paper: Fig. 9
- **Would settle it:** A Monte Carlo with measured trim placement accuracy and target Qc and Qi.
- **Summary:** No simulation of trimming accuracy and Q is shown.

### E-04: Alternating-row Qc pattern

**Claim (verbatim).** "Spatial variations in the coupling quality factor (Qc ) were also characterized, tracking an alternating-row pattern introduced by feedline routing asymmetries." (Abstract; Secs. 5.4, 6)

**Internal evidence.** Sec. 5.4 states the pattern in words. No figure, table or number gives Qc, and no fit from which Qc would come is described; Secs. 4.3-4.4 mention fitting windows for later model fitting only.

**Literature.** The companion paper says Qc is 1.5 times higher than expected and shows no row pattern [C-005].

**Alternatives.** Not applicable: no data to interpret.

**Standard practice.** Show the data (P-6).

**Strongest reading.** Nothing about a row pattern is shown; the claim may be true.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 5.4; paper: Table 1; paper: Figs. 1-9
- **Would settle it:** A Qc map like Fig. 8 and the two row-parity distributions with their medians.
- **Summary:** No Qc value, map, histogram or fit appears anywhere in the paper.

### E-05: Cause of the Qc pattern

**Claim (verbatim).** "Because the interdigital capacitor fingers are oriented along a top-and-bottom topology, and only one side was trimmed during the primary lithographic etching process, a systematic asymmetry in total finger length was introduced between the upper and lower halves of the structure." (Sec. 5.4, p. 12)

**Internal evidence.** Fig. 1 shows detectors on both sides of the feedline; it does not show a Qc difference.

**Literature.** None.

**Alternatives.** Ground-plane, bridge or coupling-capacitor differences between sides would also produce row parity.

**Standard practice.** A coupling simulation (P-4).

**Strongest reading.** A design asymmetry is described that could affect coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Sec. 5.4
- **Would settle it:** Simulated Qc for both orientations beside the measured values.
- **Summary:** Neither the pattern nor the simulation or measurement linking it to finger length is shown.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
