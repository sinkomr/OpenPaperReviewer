# Scrutiny: Group F, Comparisons and significance

### F-01: two orders over Bi2Se3

**Claim (verbatim).** "The nonreciprocal coefficient γ in BSTS is approximately two orders of magnitude larger than that in Bi2Se3" (p.3; p.6; Table I)

**Literature.** In the Ref. 12 preprint, R2ω = 45 mΩ at 9 T (Figs. 3, 5; 60 K, 0.55 mA), with R ≈ 1818 Ω (Fig. 2, read at 125 K; no 60 K value in the main text) [C-001]: γ = 0.045/(1818 × 0.55×10⁻³ × 9) = 0.0050 A⁻¹T⁻¹. Ref. 11's table gives η = 0.001×10⁻⁴ m/(T·A) for the same data; divided by the 20 µm width this is 0.005 [C-002]. Ref. 20 also quotes ~0.01 [C-005]. Table I's 5 A⁻¹T⁻¹ is about 1000 times larger.

**Comparability.** γ scales as 1/width: Ref. 11 compares η = γ × width [C-002]. This paper gives no width; for an assumed 5 µm, η ratio would be about 2.5×10⁴. Temperatures also differ (20 K vs 60 K).

**Strongest reading.** γ here is far larger than in that Bi2Se3 film, by more than stated; the figure 'two orders' is inconsistent with the cited source.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002; C-005; paper: Table I
- **Would settle it:** Correct the Table I entry; compare η with widths.
- **Summary:** Ref. 12's data give γ ≈ 0.005 A⁻¹T⁻¹, not 5; the ratio is about 10⁵, and γ is geometry dependent.

### F-02: Table I literature values

**Claim (verbatim).** "HgTe 400 @13 K Ref. 11 Bi2Se3/Cu(1) 2 @4.5 K Ref. 20 Vy(Bi1−xSbx)2−yTe3 7.4 @2.5 K Ref. 34" (Table I)

HgTe: η = 12×10⁻⁴ over W = 3 µm gives 400 [C-002]. Bi2Se3/Cu(1): 2.0 [C-005]. Ref. 34: the preprint gives no γ = 7.4 and concludes that the observed nonreciprocity is likely gate-induced [C-004]; the published version may differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-004; C-005
- **Would settle it:** Give the source location of 7.4 and note its stated origin.
- **Summary:** HgTe and Bi2Se3/Cu check out; 7.4 is not in the Ref. 34 preprint, which attributes its signal to the gate.

### F-03: dominant role in TIs

**Claim (verbatim).** "These results suggest that scattering associated with spin-momentum locking plays a dominant role in generating nonreciprocal charge transport in TIs." (p.6)

The evidence is one flake whose mechanism is itself not discriminated (D-01, D-06, D-08). The Bi2Se3 study cited reports signatures of warping [C-001].

**Strongest reading.** In this device the data are consistent with such scattering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6; C-001
- **Would settle it:** Several devices and materials with quantitative model tests.
- **Summary:** One device with an untested mechanism cannot establish what dominates in topological insulators.

### F-04: temperature dependence uninvestigated

**Claim (verbatim).** "the temperature evolution of the nonreciprocal charge response, particularly whether it can persist over a broad temperature range and remain robust up to room temperature, has yet to be investigated" (p.2)

Read in context (topological insulators). A search returned a summary of a Bi2Te3 study reporting room-temperature nonreciprocal transport, but only its bibliographic record could be confirmed [C-006], so it is not used as evidence.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.2
- **Would settle it:** A literature comparison including Bi2Te3 films.
- **Summary:** A priority claim; a possibly relevant Bi2Te3 study could not be opened.

### F-05: room-temperature platform

**Claim (verbatim).** "highlighting BiSbTeSe2 as a promising platform for room-temperature nonlinear electronics" (Abstract; conclusion)

At 300 K the response is about a hundredth of its 20 K size, with no noise estimate (E-02), and no rectification efficiency, voltage output or noise figure is given.

**Strongest reading.** BSTS is a gate-tunable platform for nonreciprocal transport at low and intermediate temperatures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,c
- **Would settle it:** Measured 300 K output with noise, and a figure of merit.
- **Summary:** The data show a gate-tunable low-temperature response; usefulness at room temperature is not shown.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
