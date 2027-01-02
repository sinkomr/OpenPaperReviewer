# Group C: magnetization reconstruction

The reviewer's checks in this group use the published panels, digitized at 600 dpi, and a thin-sheet forward model: −dBz/dz(k) = (µ0/2) k² e^(−kd) m(k), with a 40 nm Gaussian for the loop.

### C-01: best-fit parameters

**Claim (verbatim).** "Iterating over the parameters d, λM , and Msat to minimize MSE yields optimal values d = 157 nm, λM = 109 nm, and Msat = 2.3 µB /nm2" (p. 4)

**Internal evidence.** Reviewer's check: forward-calculating the digitized Fig. 2c map at d = 157 nm and 2.3 µB/nm² reproduces Fig. 2d (r = 1.00, amplitude within 6%) and correlates with Fig. 2a (r = 0.93). The dc Bz map of Fig. S4a, which needs no lock-in conversion, regresses on the prediction with slope 1.12–1.14 (r up to 0.92), i.e. about 2.6 µB/nm². The saturated edge signal in Fig. S3 (lobe peaks ≈ 1.8–3.4 µT against ≈ 2.0 µT predicted) is also of this size.

**Literature.** Method of ref. 24 [C-024].

**Alternatives.** d and Msat are strongly correlated (Fig. S5); λM was chosen between two minima by inspection (S IV).

**Standard practice.** P-19, P-20, P-22: the degeneracy is disclosed.

**Strongest reading.** As written, as the optimum of this procedure with λM so chosen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reviewer's independent forward calculations reproduce the fit to within about 15%.

### C-02: the interval's confidence level

**Claim (verbatim).** "with 95% confidence intervals d = 146-171 nm and Msat = 2.0-2.8 µB /nm2" (p. 4)

**Internal evidence.** S IV and the Fig. S5 caption define the interval as "A 5% confidence interval of the MSE around its minimum": the range of d where the minimum MSE stays within 5% of its lowest value (≈1450 to ≈1520 on the plot). No noise model or likelihood is given that would make this a 95% confidence interval.

**Strongest reading.** d = 146–171 nm and Msat = 2.0–2.8 µB/nm² are the ranges over which the MSE rises by no more than 5%, at fixed λM.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 against S IV and Fig. S5
- **Would settle it:** A statistical interval from a noise model or bootstrap, including λM and amplitude calibration.
- **Summary:** The supplement shows a 5% MSE tolerance, not a 95% confidence interval.

### C-03: binary profile validated

**Claim (verbatim).** "The agreement between measured and calculated maps for the optimum parameter set validates the binary magnetization profile of Fig. 2c." (p. 4)

**Internal evidence.** The binary map is the sign of the inverse of the same data, then refit with Msat and d; agreement after low-pass forward propagation is largely built in. Reviewer's digitization: residual rms ≈ 60 T/m against signal ≈ 160 T/m between Figs. 2a and 2d.

**Alternatives.** Structure finer than about 100 nm is removed by e^(−kd) and the filter, so many maps (binary with different fine structure, or continuous magnetization) reproduce the data about equally. No alternative map is compared.

**Standard practice.** P-22: show that competing models fit worse.

**Strongest reading.** A binary up/down map is compatible with the measured gradient map.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3–4, Fig. 2; C-024
- **Would settle it:** MSE of competing maps (continuous; binary on AFM-like grains) under the same procedure.
- **Summary:** Consistency is shown, uniqueness is not.

### C-04: moment per vanadium

**Claim (verbatim).** "Given lattice constants reported in previous works[21, 25] and a V doping concentration of 0.1 ions per unit cell, the above values of Msat correspond to a magnetic moment of 1.4 - 1.8 µB per dopant ion" (p. 4)

**Internal evidence.** Recalculation. The stated composition V0.1(Bi0.2Sb0.8)1.9Te3 is 0.1 V per formula unit. Ref. 21 gives a = 4.258–4.383 Å across Bi/Sb content [C-021]; for x ≈ 0.8, a ≈ 4.28 Å, in-plane cell area A = (√3/2)a² = 0.159 nm². One formula unit per quintuple layer (≈1.02 nm), so 9 nm holds ≈8.8 layers. V areal density n = 8.8 × 0.1 / 0.159 nm² = 5.6 nm⁻². Moment per V = Msat/n = 2.3/5.6 = 0.41 µB (0.36–0.50 µB for 2.0–2.8). The stated 1.4–1.8 µB is 3–4 times larger. Counting 0.1 V per three-layer hexagonal cell instead would give about 1.2 µB (1.1–1.5 µB for 2.0–2.8), which reaches the lower part of the paper's range but is incompatible with the formula.

**Literature.** See C-05.

**Alternatives.** A wrong Msat would rescue the number only if Msat were about 8 µB/nm²; the reviewer's dc-field and edge-signal checks (C-01) give values of order 2–4, not 8. A V content several times lower than nominal would also rescue it, but contradicts the stated doping.

**Standard practice.** P-4: show the conversion.

**Strongest reading.** The fitted areal magnetization corresponds to about 0.4–0.5 µB per nominal V ion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2 (composition, thickness), p. 4 (Msat); C-021
- **Would settle it:** The authors' explicit conversion, and an independent magnetometry value of Ms for this wafer.
- **Summary:** The paper's own inputs give about 0.4 µB per V, not 1.4–1.8 µB.

### C-05: agreement with literature moments

**Claim (verbatim).** "which overlaps with what has previously been found both experimentally and theoretically for V-dopants in BST" (p. 4)

**Internal evidence.** Depends on C-04.

**Literature.** Ref. 3 (arXiv form, opened) reports a saturation moment of 1.5 µB per V for x = 0.13 V-doped Sb2Te3 [C-003]. Ref. 26 could only be read as an abstract [C-026]. The correctly converted value, about 0.4–0.5 µB, does not overlap 1.5 µB.

**Alternatives.** Incomplete ordering, compensation, reduced local moments near the cap, or non-nominal V content could explain a low moment; none is examined.

**Strongest reading.** The literature value is about 1.5 µB per V; this film's fitted magnetization is about a third of it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** C-003; paper: p. 2, p. 4
- **Would settle it:** As for C-04.
- **Summary:** With correct arithmetic the moment is far below the cited V value, which is itself a result needing explanation.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
