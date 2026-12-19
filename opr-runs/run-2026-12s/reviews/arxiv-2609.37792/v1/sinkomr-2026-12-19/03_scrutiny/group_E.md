# Group E: Interpretation and mechanism

### E-01: An effective-medium averaging mechanism explains the linear scaling

**Claim (verbatim).** "This averaging mechanism naturally explains the observed linear scaling of both TC and J, even in the maximally disordered composition" (p.6)

**Internal evidence.** The argument (p.5–6): mean field gives TC ∝ Jex J(J+1); disorder makes Jex "an effective medium parameter arising from the ensemble average of competing local exchange interactions"; hence TC and J average. No derivation, calculation or simulation shows that the weighted mean of end-member TCs follows from this. J(J+1) is quadratic in J, so an averaged J does not give an averaged TC unless Jex compensates, and Jex is unmeasured, so any TC can be absorbed into it: the explanation cannot be tested as stated. Fig. 5b shows no relation between TC and J (B-06). For a ferrimagnet with two sublattices, the Néel mean-field TC is a root of a quadratic in the sublattice couplings (textbook result, not opened), not an arithmetic mean. The "mean-field" support from [16] is a critical-exponent result on one sample (C-001; E-04).

**Literature.** [14] reports a near-linear fall of TC with magnetic dilution in a spinel HEO with no appeal to an effective medium (C-003).

**Alternatives.** Simple dilution of an Fe-dominated A–B network, which gives a roughly linear TC trend; Fe contributes 84% of each Fe-containing predicted TC (650/773 in the equal-weight formula). Nothing in the paper excludes it, and none of its analysis tests it (a crude Fe-fraction line with two fitted parameters fits worse, 32 K RMS against 22 K, so this is an untested alternative, not a demonstrated one).

**Strongest reading.** A phenomenological average of end-member TCs fits five compositions within about 22 K; the "effective medium" explanation is a description, not a derived mechanism, and is not distinguished from dilution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-02, B-06, E-04
- **Basis:** paper: pp.5–6, Fig. 5b,c; C-003
- **Would settle it:** a mean-field or Monte Carlo calculation with the refined occupancies that predicts TC, compared with data and with a dilution baseline.
- **Summary:** The averaging mechanism is asserted; no calculation gives the arithmetic mean and the simple-dilution alternative is untested.

### E-02: Order arises from, not despite, extreme disorder

**Claim (verbatim).** "robust ferrimagnetic order can arise from, rather than be hindered by, extreme configurational disorder." (Abstract)

**Internal evidence.** The data show that ferrimagnetic order persists in disordered compositions (NPD for the Ti sample, D-05; susceptibility for the others, B-01). They do not show that disorder produces or stabilizes the order. No comparison of otherwise-similar compositions with and without high configurational entropy is made; the low-entropy MnCr member orders at 82 K, deviates most from the averaging rule (+33%) and is not used as a control. The ordering temperatures of the multi-cation samples (135–296 K) are all well below the Fe end member's 650 K, the opposite of an enhancement; they are what dilution by weaker or non-magnetic ions gives. Johnstone et al. [14] already report robust order in a heavily disordered spinel (C-003).

**Alternatives.** The order survives because enough Fe3+ A–B pairs remain; entropy only enters through solubility of the cations.

**Strongest reading.** Long-range ferrimagnetic order persists in a spinel with five cations on each site, with TCs lowered by dilution; that disorder causes or favours the order is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-01, D-05, E-01
- **Basis:** paper: Fig. 5c, Fig. 7; C-003
- **Would settle it:** matched series at fixed magnetic fraction with low and high configurational entropy, comparing TC and ordered moments.
- **Summary:** Persistence of order is shown; causation by disorder has no control, and TCs fall with dilution.

### E-03: The A–B network remains magnetically percolative

**Check.** Stated without analysis. The A site is 36% Co, Mn and Fe by the Table II occupancies (0.12 + 0.17 + 0.07 = 0.36, plus 0.20 Cu), and the existence of long-range order in the Ti sample (D-05) already shows that enough links connect. "Percolative" adds no independent test; no site-percolation threshold or connectivity estimate is offered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a percolation estimate from the refined occupancies compared with the threshold for the diamond/pyrochlore network.
- **Summary:** Order exists; percolation is asserted and untested.

### E-04: Mean-field behaviour was already observed in HE spinels [16]

**Check.** [16] (C-001, full text) reports mean-field critical exponents (β ≈ 0.48–0.53, γ ≈ 1.1) for one composition, (Ni0.2Mg0.2Co0.2Cu0.2Zn0.2)(Mn0.66Fe0.66Cr0.66)O4, which is the MnCrFe sample here. The paper generalizes to "the high-entropy spinel oxides"; the multi-B-site series and the Ti sample were not examined that way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** critical-exponent analysis for a second composition.
- **Summary:** [16] supports mean-field exponents for one composition only.

### E-05: High-entropy alloys follow mean-field behaviour [16, 41]

**Check.** [16] is a spinel oxide (C-001). [41] (C-004, full text of the arXiv version) is a high-entropy antiferromagnet, (Mn,Fe,Co,Ni)PS3, a layered thiophosphate, and uses mean-field theory only in a supplementary model of spin orientation; it does not report that high-entropy alloys, or high-entropy magnets generally, are well described by mean-field theory. Neither source is about alloys.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-001
- **Would settle it:** a reference on mean-field magnetism in a high-entropy alloy.
- **Summary:** Neither [16] nor [41] reports mean-field behaviour of a high-entropy alloy.

### E-06: No dominant magnetic ion or superexchange pathway

**Claim (verbatim).** "Despite the material's extremely high degree of disorder, absence of a dominant magnetic ion or a straightforward superexchange pathway" (Abstract)

**Internal evidence.** By composition no cation exceeds 0.40 per B site (Table II). By effect on TC the paper's own table (Fig. 5c) assigns Fe 650 K against Mn 88 K and Cr 35 K, so in every Fe-containing sample Fe supplies 650/773 = 84% of the equal-weight average, and the Fe-free MnCr sample orders at 82 K. The paper itself describes the ordering as driven by the A–B exchange (p.5), the standard spinel superexchange path.

**Strongest reading.** No single cation dominates the composition, but Fe dominates the ordering temperature and the standard A–B path remains the stated mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c table, Table II, p.5
- **Would settle it:** TC of an Fe-free multi-cation composition on the same footing.
- **Summary:** True by composition, not by what sets TC (Fe: 84% of the average).

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
