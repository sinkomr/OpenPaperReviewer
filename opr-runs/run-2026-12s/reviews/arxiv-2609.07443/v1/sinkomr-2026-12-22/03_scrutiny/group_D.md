# Group D: Bond length alternation

### D-01: Model-derived gap and BLA

**Claim (verbatim).** "⟨ωC⟩BNNT corresponds to an optical gap of ≈2.35 eV and a BLA of ≈0.129 Å (see Section S.5 in the SI)." (p. 6)

**Internal evidence.** Eg = 6.17e-3 × 1875.23 − 9.22 = 2.350 eV; solving Eqs. S.1–S.3 gives Δr = 0.1288 Å. Δr ∝ √Eg: Eg = 3.3 eV would give 0.153 Å. SI S.5.3 discusses a ±0.15 eV sensitivity only.

**Literature.** DMC gives an infinite-chain optical gap of 3.30 eV and BLA 0.136 Å for isolated polyyne [C-004]. Extrapolations from solution spectra give 2.18–2.56 eV for the absorption onset [C-008], which brackets 2.35 eV (Δr 0.124–0.134 Å).

**Alternatives.** The true gap of a BNNT-hosted chain may differ; it was not measured here. The paper itself calls the value a lower bound (SI S.5.3) and a re-parametrization (p. 6), but then uses it as evidence of near-ideality.

**Standard practice.** Measure the resonance profile and give an uncertainty (P-13).

**Strongest reading.** Within the model and the assumed gap, BLA ≈ 0.129 Å.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S.5; C-004; C-008
- **Would settle it:** A resonance Raman profile giving the gap of these chains.
- **Summary:** The arithmetic reproduces, but gap and BLA rest on a CNT-calibrated relation extrapolated 18 cm−1, are lower bounds by the SI, and carry no full uncertainty.

### D-02: Match to free-chain BLA

**Claim (verbatim).** "a bond length alternation matching correlated calculations for the free chain." (Abstract)

**Internal evidence.** Table S.4: correlated free values 0.129, 0.1348, 0.136 Å; B3LYP 0.0844. Their frequencies are 2000–2227 cm−1, against 1875 measured. SI S.5.3 says 0.1288 is a lower bound, so agreement cannot limit it from above.

**Literature.** RPA free chain 0.13 Å [C-002]; DMC 0.136(2) Å with 3.30 eV optical gap [C-004]. Experimental extrapolations put the onset lower, at 2.18–2.56 eV [C-008].

**Alternatives.** The match may come from the choice of gap relation: Δr ∝ √Eg.

**Standard practice.** A comparison needs an independently measured structure or gap (P-13).

**Strongest reading.** The model-converted value is numerically close to the lower correlated values; this is not an independent test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S.4, SI S.5.3; C-004
- **Would settle it:** Independent measurement of the gap or the structure.
- **Summary:** The converted number is near the lowest correlated value, but depends on an unmeasured gap, differs in gap scale from the DMC calculation, and is called a lower bound by the paper.

### D-03: CNT range against theory

**Claim (verbatim).** "the same model returns 0.094–0.127 Å, whose lower end matches the same calculation repeated for a chain inside a nanotube (0.091–0.098 Å) [14, 15]." (p. 6)

**Internal evidence.** Table S.3 lower end 0.0941 Å at 1760 cm−1.

**Literature.** [C-002] gives 0.09 Å for a chain in a (10,0) CNT. Ref. [15] could not be opened [C-006]; its title and a later paper [C-007] point to infinite chains.

**Alternatives.** Agreement at one end of a range may be chance.

**Standard practice.** Compare like with like.

**Strongest reading.** The CNT lower end is near the RPA nanotube value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S.4; C-002
- **Would settle it:** Confirm the environment used in ref. [15].
- **Summary:** The RPA 0.091 Å nanotube value is confirmed; the 0.098 Å PBE0 value could not be verified as a nanotube calculation.

### D-04: BLA spread ratio

**Claim (verbatim).** "resulting in a distribution an order of magnitude narrower in carbyne@BNNT (0.003 Å) than in carbyne@CNT (0.033 Å)." (p. 6)

**Internal evidence.** SI S.5.2: 3.1 mÅ maps the 10.31 cm−1 FWHM; 33.1 mÅ maps 1760–1870 cm−1.

**Literature.** None.

**Alternatives.** As B-08.

**Standard practice.** Same statistic for both (P-10).

**Strongest reading.** The BNNT spread is several times smaller.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S.5.2
- **Would settle it:** Use the same width measure.
- **Summary:** 0.003 Å is the BNNT fitted FWHM; 0.033 Å is the CNT full range, so the ratio is not a like-for-like factor of ten.

### D-05: BLA as lower bound

**Claim (verbatim).** "The value reported for carbyne@BNNT is therefore a lower bound, and the free-chain calculations it is compared with in the main text lie at or above it." (SI S.5.3)

**Internal evidence.** Argument covers screening of the gap only.

**Literature.** None checked.

**Alternatives.** Other biases may have either sign.

**Standard practice.** Bound each term.

**Strongest reading.** Screening alone would make the value an underestimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI S.5.3
- **Would settle it:** Error budget for the model.
- **Summary:** The screening argument gives the sign of one bias; other model errors (transferred force constant, mean field, extrapolated gap relation) have no stated sign.

### D-06: PBE0 as screened calculation

**Claim (verbatim).** "chain in a screening environment … DFT-PBE0 + quantum anharmonicity @0 K 0.0980 1880.7 [15]" (SI Table S.4)

**Internal evidence.** Fig. S.7 line near 1910 cm−1 (±3) against 1880.7 in Table S.4; its reference labels are offset from the list.

**Literature.** [C-006] not accessed; [C-007] cites its PBE0 barrier for the infinite chain.

**Alternatives.** PBE0 may be labelled 'screened' as a stand-in for a dielectric.

**Standard practice.** State what environment was computed.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table S.4, Fig. S.7
- **Would settle it:** Quote the calculation setup from ref. [15] and fix Fig. S.7.
- **Summary:** Ref. 15 could not be opened; its title concerns infinite chains, and Fig. S.7 also plots this entry near 1910, not 1880.7 cm−1.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
