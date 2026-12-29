# Group E: Conclusions

### E-01: Reduced scale due to charge fluctuations

**Claim (verbatim).** "We explain it by strong quantum fluctuations of charge associated with a large value of Josephson energy, EJ ≫ EC, where EC is the charging energy associated with the inter-island capacitance." (Abstract)

**Internal evidence.** The paper's geometric baseline is e/(2(C Cg)^1/2) = 177 µV. Its quantum charge-2e value is 158 µV, only 11 % lower; the further factor 1/√2 comes from the charge-e assumption. For Cooper pairs the same electrostatic estimate has charge 2e, about 354 µV (this review's scaling), against which fluctuations give a factor of 2.2 (1.4 if instead C replaces C⋆ in Eq. (9), 225 µV). EJ/EC ≈ 3, not very large.

**Literature.** [C-001] already states that the threshold is exponentially suppressed for EC ≪ EJ. [C-002] finds disorder-pinned thresholds that follow the Bloch bandwidth.

**Alternatives.** Offset-charge disorder, noise-assisted switching, or errors in EC and Cg also lower or change the measured scale.

**Standard practice.** Vary EJ/EC (P-11); measure C and Cg (P-9).

**Strongest reading.** Quantum charge fluctuations lower the Cooper-pair soliton scale at these parameters and plausibly account for part of the reduction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, 4–5; C-001; C-002
- **Would settle it:** A series of arrays with different EJ/EC and measured capacitances.
- **Summary:** Accounts for part of the reduction; the baseline and the rest rest on further assumptions.

### E-02: Exponential suppression

**Claim (verbatim).** "Comparison between the data and theory points to an exponential (in parameter EJ/EC) suppression of the threshold." (Abstract)

**Internal evidence.** Only one array, at one EJ/EC, is measured, so no dependence on EJ/EC is observed. The comparison is between one number and a model that contains the exponential, with inputs uncertain enough to move it by tens of percent.

**Literature.** A dependence of critical voltage on the Bloch bandwidth across many chains, with disorder, is reported in [C-002].

**Alternatives.** Any mechanism giving a threshold near 0.1 mV fits a single point.

**Standard practice.** Several EJ/EC values (P-11).

**Strongest reading.** The measured threshold is compatible in size with a theory in which the threshold is exponentially suppressed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 2–5; abstract; C-002
- **Would settle it:** Tune EJ/EC, for example with SQUID junctions or a chip with several barriers.
- **Summary:** One device cannot show an exponential dependence.

### E-03: Quantitative agreement with charge-e solitons

**Claim (verbatim).** "We achieve a quantitative agreement with theory by accounting for charge-e solitons associated with the quasiparticles entering the array from its leads." (Abstract; p. 6)

**Internal evidence.** Parameter-free values are Ṽth = 113 µV and E(0) = 60 µeV, against 87 µV and about 43 µeV: 30 % and 38 % high. At 10–70 µV the curve lies 2–37 % above Fig. 3(c). Fig. 4 does not use 113 µV: it floats the threshold at 90–110 µV, and no single value fits all points. Refits change the comparison by as much as the discrepancy: with noise-weighted fits the curve lies from 29 % below to 22 % above the points. EC (±20 %) and Cg (factor 2) move Ṽth between about 60 and 200 µV. The paper's disorder estimate, 382 µV, is set aside in this clean-array theory.

**Literature.** Disorder pinning describes thresholds of comparable chains [C-002].

**Alternatives.** Disorder with a smaller λ, noise-suppressed switching, or parameter error can give the same numbers.

**Standard practice.** Uncertainty propagation on both sides and a test that discriminates charge e from 2e (P-5, P-8).

**Strongest reading.** The authors can reply that a parameter-free 30–40 % match is good for an exponentially sensitive quantity, and that the disorder in this device is unknown (p. 4). A charge-e estimate comes within about 30–40 % of the paper's measured scales, closer than the charge-2e one. It does not reproduce the current, as the paper states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4–6; Fig. 4; C-002
- **Would settle it:** Uncertainty budget, plus lead quasiparticle traps or a parity-sensitive measurement to switch the charge-e channel.
- **Summary:** Closer than charge 2e, but 30–40 % high with unquantified inputs and neglected disorder.

### E-04: Sub-threshold current underestimated

**Claim (verbatim).** "This scenario however underestimates the current below threshold in comparison with the experiment." (Abstract; p. 5–6)

**Internal evidence.** δ/eR = 1.9 nV/10.9 kΩ = 0.17 pA. A 10 µV fit prefactor is about 180 pA, a factor of 1000, as stated.

**Literature.** Cole et al. give a quasiparticle rate of order 1/(e²R ν V) [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Stated as a limitation by the paper.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; C-004
- **Summary:** Reproduced; the gap is three orders of magnitude.

### E-05: Blockade carried by solitons

**Claim (verbatim).** "Therefore, we attribute the blockaded transport to the propagation of charge solitons along the array." (p. 6)

**Internal evidence.** Energies (≈40–50 µeV) and threshold (≈0.1 mV) are below 2Δ ≈ 400 µeV, so the low-bias current is not pair breaking.

**Literature.** Soliton transport in such arrays is the established description [C-001].

**Alternatives.** A disorder-pinned charge density wave is also a soliton-type description [C-002].

**Standard practice.** Nothing further needed at this level of generality.

**Strongest reading.** The claim as written, without fixing the soliton charge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-001
- **Summary:** Standard and consistent with the energy scales.

### E-06: Culprit of earlier failures

**Claim (verbatim).** "In this work, we uncover the culprit behind this problem: a large value of the Josephson energy EJ compared to the charging energy EC" (p. 1)

**Internal evidence.** Two paragraphs later the paper itself cites [9] for the point that large EJ/EC may make the threshold unobservably small.

**Literature.** Haviland et al. state that for EC ≪ EJ the threshold is exponentially suppressed and becomes immeasurable, and list 255-junction arrays with EJ/EC = 3.0 and 1.5 showing Coulomb blockade [C-001]. Cedergren et al. measured critical voltages of many chains against the bandwidth [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Credit the earlier statement at the claim.

**Strongest reading.** The work applies this known suppression quantitatively to one long array.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1; C-001; C-002
- **Would settle it:** Rephrase against [9] and [7].
- **Summary:** The mechanism was already stated in the cited literature.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03, E-04, E-05, E-06
- Registry changes made in this phase: none
