# Group D: gate benchmarking

### D-01: RB Clifford fidelities

**Claim (verbatim).** "The average Clifford fidelity increases from 95.80 % with one electron to 98.51 % with three and 98.50 % with five" (p. 6; Fig. 4a)

**Internal evidence.** The curves and 22 points of Fig. 4a are vector data. Fitting Apᵐ + c to the points (m = 1 to 1200) gives p = 0.961 ± 0.004, 0.972 ± 0.001, 0.969 ± 0.002, that is F = (1+p)/2 = 98.05 ± 0.20, 98.60 ± 0.05, 98.45 ± 0.10 %. The three and five electron values agree with the text to 0.1 %. The one-electron value does not: 95.80 % needs p = 0.916, which would fall to half amplitude near m = 8, whereas the drawn curve does so near m = 18. The drawn curve alone, fitted the same way, gives p = 0.961. The affine rescaling cannot change p, as Methods says.

**Alternatives.** The text value, the plotted data set, or the plotted curve may come from a different analysis run. Another possibility is that the quoted 95.80 % is the decay parameter p (fitted 0.961 ± 0.004) entered as a fidelity; the material does not show which.

**Standard practice.** RB values with uncertainties and number of sequences (P-22); neither is given. Raw contrasts, recovered from (s, c), are only about 0.10, 0.28 and 0.16.

**Strongest reading.** On the plotted data, primitive fidelity rises from about 98.96 ± 0.11 % (1e) to 99.26 (3e) and 99.17 % (5e): an infidelity ratio of about 1.25, not 2.8.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** The fit output and raw return probabilities for the 1e RB run.
- **Summary:** The one-electron decay drawn in Fig. 4a gives about 98.0 %, not 95.80 %.

### D-02: RB ordering follows quality factor

**Claim (verbatim).** "The ordering follows the quality factor in Table I." (p. 6)

**Internal evidence.** Quality factor orders 1e < 3e < 5e (1.9, 5.8, 21). RB gives 98.51 (3e) and 98.50 % (5e) in the text, 98.60 and 98.45 % from Fig. 4a.

**Strongest reading.** One electron is lowest; three and five are indistinguishable or reversed. The paper's inference that the multielectron regime is better at P1 survives, by a smaller margin (D-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Table I, Fig. 4a
- **Would settle it:** RB with uncertainties.
- **Summary:** Three and five electrons are equal or reversed although quality factor differs 3.6-fold.

### D-03: decoherence per gate estimate

**Claim (verbatim).** "The estimated decoherence incurred per gate which is approximately Tπ/2 /T2Hahn , decreases from ∼ 5.5 × 10−3 to ∼ 2.3 × 10−3 between one and five electrons" (p. 6)

**Internal evidence.** 1.771/323 = 5.5×10⁻³; 0.2423/104 = 2.3×10⁻³. Measured primitive infidelities are 1–2×10⁻², 2 to 4 times larger. The echo decay is fitted with a free exponent α (not reported), so short-time error is not t/T2.

**Strongest reading.** The echo-time ratio roughly halves; it is not an estimate of gate error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Report α.
- **Summary:** Arithmetic is right; the estimate is far below the measured infidelity and uses a stretched-echo time linearly.

### D-04: GST fidelities at five electrons

**Claim (verbatim).** "With five electrons, GST returns average gate fidelities of 99.50 % for Xπ/2 and 99.22 % for Yπ/2 , in agreement with RB" (p. 6; Fig. 4c,d)

**Internal evidence.** Fig. 4b: X 99.50 ± 0.18 %, Y 99.22 ± 0.22 % (95 %). RB primitive 99.20 % (text), 99.17 % (Fig. 4a): X lies about 1.6 interval half-widths above. Recomputed from the Fig. 4c matrix (entries lie close to multiples of 0.01) the X average fidelity is (3.95+2)/6 = 99.2 %, at most 99.4 % within rounding; Fig. 4d gives 99.3 %.

**Literature.** GST confidence regions assume the model fits [C-005].

**Alternatives.** Drift (D-09) violates the Markov assumption and would make the intervals too narrow.

**Standard practice.** Goodness of fit, gauge settings (P-23, P-24).

**Strongest reading.** GST point estimates of 99.2–99.5 %, consistent with RB within a few tenths of a percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-005
- **Would settle it:** pyGSTi model-violation report and the full estimate.
- **Summary:** Values are as plotted with intervals; model violation is not reported and Y and RB agree better than X.

### D-05: fidelity rise from 96.09 to 99.50 %

**Claim (verbatim).** "filling the dot from one to five electrons increases the electrically driven Rabi frequency from 0.14 to 1.03 MHz and the gate fidelity from 96.09% to 99.50%" (Abstract; p. 6)

**Internal evidence.** 96.09 and 99.50 % are the Xπ/2 GST values; Y gives 95.74 → 99.22 %. No interval, matrix or goodness of fit is given for one electron. Text RB (97.76 → 99.20 %) shows a smaller rise; the RB data in Fig. 4a give about 98.96 → 99.17 % (D-01), an infidelity ratio of 1.25 against 7.8 for GST. 'In agreement with RB' is said of the five-electron values only.

**Literature.** RB and GST average infidelities can differ through gauge dependence [C-004], so a fourfold difference at one electron needs explaining.

**Alternatives.** The one-electron GST and RB runs saw different drift or calibration; GST model failure at low readout contrast (raw RB contrast about 0.1).

**Standard practice.** Intervals on both values and agreement between methods (P-3, P-10).

**Strongest reading.** Fidelity is higher at five than at one electron (GST, and weakly RB, about 1.7σ on the plotted data), with the size of the gain between about 0.2 and 3.4 percentage points depending on which data are used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 6
- **Would settle it:** Repeated, interleaved RB and GST at one and five electrons with intervals.
- **Summary:** The GST pair is not corroborated: the RB data plotted for one electron give about 99.0 % primitive fidelity.

### D-06: fidelities from gauge-invariant metrics

**Claim (verbatim).** "Gate fidelities are computed from gauge-invariant error metrics calculated by GST using the full trace-preserving model." (Methods, p. 8)

**Internal evidence.** Methods names no metric or gauge-optimization setting. The text calls the numbers 'average gate fidelities'.

**Literature.** Average gate infidelity is not gauge-invariant [C-004]; GST's common metrics are gauge-dependent and reported after gauge optimization [C-005]. An eigenvalue-based infidelity is invariant but is a different quantity, insensitive to some axis errors.

**Strongest reading.** Fidelities from a TP-GST estimate, in an unstated gauge or with an unstated invariant metric.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** Name the metric and gauge settings.
- **Summary:** Average gate fidelity is not gauge-invariant; the metric used is not named.

### D-07: plotted process matrices

**Claim (verbatim).** "Process matrices of the Xπ/2 and Yπ/2 gates, respectively, from GST in the 5-electron regime" (Fig. 4c,d caption)

**Internal evidence.** Square sides from the vector data, area ∝ magnitude, give identity-column (non-unital) entries (Y, Z) = (+0.10, +0.13) for Xπ/2 and (X, Z) = (−0.11, +0.12) for Yπ/2. For a completely positive channel with process infidelity e, each such entry is at most 2e (Appendix below). With F = 99.50 %, e = 1.5 × 0.005 = 0.0075, so at most 0.015: the plot exceeds this about ninefold. A TP gauge transformation that translates the Bloch vector by s changes this column by s − Rs and leaves the other block, hence these fidelities, unchanged. One s ≈ (0, 0, 0.11) reproduces all four entries for both gates to within about 0.02.

**Literature.** Affine ('active') generators describe such shifts and are not physical alone [C-006].

**Alternatives.** The caption's area encoding could be wrong; side ∝ magnitude would make the entries larger, not smaller, and the diagonal squares then would not fit fidelity either.

**Standard practice.** CPTP-constrained fit or a gauge in which the gates are nearly physical (P-24).

**Strongest reading.** The unital parts show the intended rotations; the non-unital parts are a representation artefact and should not be read as gate errors.

Appendix. Write the error channel as Σ χmn σm ρ σn. Trace preservation gives Re χ0k = −Im χij, so the shift is tk = −4 Im χij, and |χij| ≤ √(χii χjj) ≤ (χii+χjj)/2 gives |tk| ≤ 2(χii+χjj) ≤ 2e. Amplitude damping saturates it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d; C-006
- **Would settle it:** Re-gauged or CPTP estimate.
- **Summary:** The plotted matrices are far from any physical channel at the quoted fidelity; a gauge offset explains it.

### D-08: coherent errors below 0.0049 % of infidelity

**Claim (verbatim).** "the infidelity is dominated by stochastic errors, with coherent over-rotation and axis errors accounting for less than 0.0049% of the total infidelity" (p. 6)

**Internal evidence.** The rotation angle is gauge-invariant. From the unital blocks, trace = 1.03 and the real eigenvalue 0.99, so the complex pair has real part 0.02 ± 0.01: angle error ε ≈ 0.02 rad for both gates. Average coherent infidelity ε²/6 ≈ 7×10⁻⁵ (1.7×10⁻⁵ at the lower limit), against total 5×10⁻³ (X) and 8×10⁻³ (Y): 0.2–1.3 %. '0.0049 % of the total' would be 2.5–4×10⁻⁷. If 0.0049 is an absolute error in percentage points (4.9×10⁻⁵) the statement is compatible with the matrices.

**Alternatives.** Matrix entries are rounded to 0.01, included above.

**Standard practice.** Tabulate H and S rates with uncertainties (P-23); affine terms are not mentioned.

**Strongest reading.** Errors are mostly incoherent (about 99 % of the infidelity by this estimate), if the GST model fits.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** The error-generator table.
- **Summary:** The plotted rotation angles imply coherent error near 1 % of the infidelity, hundreds of times the stated bound.

### D-09: drive-induced drift

**Check.** No main-text data. Drift matters for D-04 and D-08 because it breaks the GST model.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Section S10.
- **Summary:** Evidence is in Supplementary Section S10, not supplied.

### D-10: fidelity up to 99.53 %

**Claim (verbatim).** "reaching single-qubit gate fidelities of up to 99.53%" (Abstract; p. 6–7)

**Internal evidence.** Fig. 4b: P2 Yπ/2 EDSR 99.53 ± 0.14 % (95 %). It is the largest of eight electrical values, so as a 'best' value it is biased upward by about its own uncertainty.

**Literature.** Not needed.

**Alternatives.** Model violation (D-04).

**Standard practice.** Interval should accompany the headline number (P-3).

**Strongest reading.** As written, as a GST point estimate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Matches the plotted P2 value and its interval.

### D-11: comparable to antenna-driven gates

**Claim (verbatim).** "reaching single-qubit gate fidelities of up to 99.53%, comparable to antenna-driven gates on the same device" (Abstract; p. 7)

**Internal evidence.** Fig. 4b vector values (antenna → gate, %): P1 99.74/99.72 → 99.50/99.22; P2 99.44/99.56 → 99.42/99.53; P3 99.78/99.59 → 99.11/98.59; P4 98.50/98.68 → 98.87/99.25. Infidelity ratios gate/antenna: 1.9–2.8 (P1), 1.0 (P2), 3.5–4.0 (P3), 0.6–0.8 (P4). At P3 the differences exceed the combined 95 % half-widths. The single best electrical gate (99.53 %) does not show comparability across sites.

**Literature.** Not needed.

**Alternatives.** At P1 the antenna is partly EDSR (B-06), so it is not a pure ESR reference.

**Standard practice.** Compare infidelities site by site with intervals (P-18).

**Strongest reading.** As written. The abstract sets no numerical bound: the best electrical gate (99.53 %, P2) matches the antenna gate at that site (99.56 %), P4 is equal or better, and the mean of the eight plotted values is 99.19 % electrical against 99.38 % antenna. P3 is the exception; the numerical bound that fails there is judged under D-12.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Comparable across the array (means 99.19 and 99.38 %); P3 is the exception, with 3.5 to 4 times the antenna infidelity.

### D-12: within 0.5 % at every site

**Claim (verbatim).** "At every site, electrically driven Xπ/2 and Yπ/2 gates reach fidelities within ∼ 0.5% of those obtained with the dedicated antenna" (p. 6)

**Internal evidence.** From the Fig. 4b vector data, antenna minus gate at P3 is 0.67 (X) and 1.00 (Y) percentage points; P4 Y is 0.57 in the other direction. Reading error below 0.01.

**Literature.** Not needed.

**Alternatives.** None: the claim is about the plotted values. Within uncertainty the P3 X gap (0.67 ± 0.51) could be 0.5 or less; the statement is about the reported fidelities.

**Standard practice.** Quote the per-site range (P-13).

**Strongest reading.** Within about 1 percentage point at every site, and within 0.5 at P1 and P2. The conclusion drawn (p. 7; Conclusions) is that the fidelities are comparable with antenna-driven ones, without a numerical bound, and it stands (D-11).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Corrected sentence or data.
- **Summary:** At P3 the gaps are 0.67 and 1.00 percentage points.

### D-13: best occupancy per site

**Check.** Fig. 3h: P1 5e (21), P3 3e (8.3), P4 1e (6.6); P2 values 9.0, 9.2, 10.1 are equal within errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3h
- **Summary:** Matches Fig. 3h; the P2 choice is stated as a tie.

### D-14: single electron optimal at other sites

**Claim (verbatim).** "At other sites, the single-electron configuration remains optimal." (p. 2; p. 7)

**Internal evidence.** The sentence (pp. 2 and 7) follows the P1 result. P3's best occupancy is three electrons (quality factor 8.3 against 3.5 and 3.8), as p. 6 and Fig. 4b state.

**Literature.** Not needed.

**Alternatives.** 'Other sites' meaning P2 and P4 only; the text does not say so.

**Standard practice.** Consistency (P-13).

**Strongest reading.** At P2 and P4 the single-electron setting is preferred (at P2 by tie). Correcting it strengthens E-03.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 3h
- **Would settle it:** Reword.
- **Summary:** P3 is best at three electrons.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
