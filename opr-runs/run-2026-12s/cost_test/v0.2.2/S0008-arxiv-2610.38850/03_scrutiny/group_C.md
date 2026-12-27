# Group C: Adaptive transport characterization of TaP (Fig. 3)

Values read off Fig. 3 come from panels rendered at 400 dpi. Zero-field R: ±0.003 mΩ at 0.1 mΩ, ±0.0005 mΩ near zero. Transverse and longitudinal curves: ±0.3 mΩ and ±0.01 mΩ.

### C-01: three features in the survey data

**Check.** Fig. 3 right panels: zero-field resistance rises from about 0.0015 mΩ at 2 to 20 K to about 0.100 mΩ at 300 K (metallic). Longitudinal resistance at 2 K rises from the zero-field value to about 0.42 mΩ (−9 T) and 0.29 mΩ (+9 T), a factor of about 145 to 420 over a zero-field value of 1 to 2 µΩ (1.5 to 4×10^4 %); Ref. 13 (C-001) reports 1.8×10^4 % at 9 T for B ⟂ I below 25 K, so the size is in line with the published value (P-25; geometry of this paper's curves not stated). At 300 K the ratio is about 2.5 (about 150 %), against about 100 % in C-001. The transverse response is nonlinear in B. Note that the longitudinal curve is not symmetric: 0.42 against 0.29 mΩ at 2 K, a field-odd part of about −0.065 mΩ, which the text does not mention (the paper states that no symmetrization was applied).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the three features are visible in the raw curves and the magnetoresistance is of the published size.

### C-02: field-even component of the transverse response

**Check.** Fig. 3 (2 K): about −12.2 mΩ at −9 T and about −0.3 mΩ at +9 T (±0.3), giving a field-odd part of about +6.0 mΩ and a field-even part of about −6.2 mΩ. The field-even part is therefore a large fraction of the signal, as the caption says. First-principles check: admixture of the longitudinal resistance into the transverse channel can add at most its field-even value times the ratio of the contact offset to the voltage-lead spacing; the longitudinal field-even part at 2 K is about 0.355 mΩ, about 17 times smaller than 6.2 mΩ, so simple contact misalignment of a fraction of the lead spacing does not account for it. The paper does not give the cause (current jetting [C-001], non-stationary sweeps and a geometry change with field are other possibilities); this is Q-6. The claim itself is a conservative statement and the data support it. Ref. 13 (C-001) shows that contact geometry changes the measured magnetoresistance of TaP, which is a reason the paper's caution is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the large field-even part is visible, and the caution drawn from it is right; its origin is unstated.

### C-03: the agent selects the symmetry analysis from human-defined options

**Check.** Fig. 3 shows four available analyses (zero-field extraction, field symmetry/offsets, joint carrier-model fitting, oscillation analysis) with one checked and an agent quotation ("I'll inspect field symmetry, temperature trends and offsets, then select an analysis."). The claim says the choice is from human-defined options and that is what the figure shows. The analysis result is not shown (C-04). Choosing symmetrization when the raw transverse curve has a visible even part is the obvious step, so the figure shows the agent making a sensible selection from a short list; the decision record is not supplied (Q-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the selection is shown as stated, from a short human-defined menu.

### C-04: a refined field sequence is selected

**Claim (verbatim).** "QUANTA selects a refined field sequence (step 4) to better resolve the field-dependent response, while retaining current checks, repeat measurements and additional temperatures as alternative follow-ups if needed." (p. 4)

**Internal evidence.** Fig. 3 shows "Refined field sequence" checked in a menu of three. The refined sequence itself (field points, rate, temperatures), its data and any evidence that it "better resolved" the response are not shown in the main text, the figure or the SI (SI Sec. 3 holds Co2MnGa examples only). Step 5 ("Using the refined data") rests on them.

**Literature.** None needed.

**Alternatives.** Not applicable; the evidence is absent.

**Standard practice.** An adaptive step is shown by the changed sequence and its data (P-10).

**Strongest reading.** Not evaluable from the material supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 step 4, SI Sec. 3 (Co2MnGa only)
- **Would settle it:** the refined sequence and its raw data, next to the survey data.
- **Summary:** the refined sequence and its data are not shown.

### C-05: a semimetallic, potentially multicarrier picture as a candidate

**Check.** The statement is hedged ("candidate") and is what the data and the literature allow: TaP is a semimetal with electron and hole pockets (C-001), and the strong, nonlinear magnetoresistance and Hall-like curvature are expected for it. The paper itself says the carrier contributions "remain unresolved". The step is not a new inference, and it does not claim one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a hedged candidate picture, in line with the cited literature and the data.

### C-06: the low-temperature upturn depends on the zero-field extraction

**Claim (verbatim).** "the apparent low-temperature upturn depends on the zero-field extraction" (p. 4; Fig. 3 step 6)

**Internal evidence.** The zero-field R(T) panel shows no clear upturn between 2 and 20 K at the plotted resolution (values near 0.0015 ± 0.0005 mΩ). No extraction procedure or comparison is shown; the claim appears only as the agent's quoted response. The refined data are not supplied (C-04).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A statement that a feature depends on the extraction is shown by the feature under two extractions (P-9, P-11).

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3 zero-field panel, Fig. 3 step 6
- **Would settle it:** the zero-field resistance below 20 K under the extraction methods the agent compared.
- **Summary:** the upturn and the extraction dependence are not shown anywhere.

### C-07: progressive narrowing into constrained hypotheses

**Claim (verbatim).** "In this way, QUANTA progressively narrows an open-ended scientific question into increasingly constrained hypotheses through iterative measurement, analysis and follow-up, while operating autonomously." (p. 4)

**Internal evidence.** The question was "What is the transport behavior of TaP? What are the charge-carrier properties?" The end state is "a semimetallic, potentially multicarrier picture as a candidate" with "carrier contributions … unresolved" (step 6): this is where the literature (C-001) starts. One iteration of refinement is described (C-04). No hypothesis was excluded by a measurement in the TaP example.

**Literature.** None needed.

**Alternatives.** None specific.

**Standard practice.** Narrowing is shown by a hypothesis excluded by data (P-8, P-12).

**Strongest reading.** The agent described the open questions after one survey and one planned follow-up, and kept the carrier question open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 step 6, p. 4
- **Would settle it:** the TaP follow-up data and a hypothesis they exclude.
- **Summary:** the open-ended question is restated as open; no narrowing by data is shown.

### C-08: Fig. 3 as an adaptive measurement-and-analysis workflow

**Claim (verbatim).** "Fig. 3 illustrates how QUANTA converts a scientific question into an adaptive measurement-and-analysis workflow, using our in-house transport measurements of TaP, a Weyl semimetal13, as an example." (p. 4)

**Internal evidence.** Steps 1 and 2 are backed by data: the survey (temperatures from 2 to 300 K, bipolar field sweeps at seven temperatures, zero-field R(T)) is shown in the right panels, and the survey structure matches the agent quotation. Steps 3 to 6 are shown as agent quotations and checked boxes: no symmetrized or antisymmetrized curve, no refined sequence, no refined data and no summary data appear (C-04, C-06). The paper is explicit that the plotted curves are raw and that field-symmetry and offset analysis are "identified as follow-up analyses rather than completed processing of these curves" (Methods p. 9). Selections come from human-defined menus (C-03). The survey data have no uncertainties, and sample geometry, current direction and the number of TaP samples (one) are not stated.

**Literature.** [13] supports "TaP, a Weyl semimetal" (C-001, C-09).

**Alternatives.** Reply considered: the caption and Methods p. 9 say plainly that the curves are raw and the analyses "identified as follow-up analyses rather than completed processing", and the figure is an illustration. That limit is stated, but the text on p. 4 goes on as if the analysis and refined data existed ("The resulting analysis then guides the next experiment", "Using the refined data, the agent summarizes"), so the rating stands. The workflow could have been planned by a person and described by the agent afterwards. The decision records that would answer this are archived and not supplied (Q-17, Q-8).

**Standard practice.** An adaptive workflow is shown by the sequence of plans and data it produced, with each decision linked to the data that prompted it (P-10, P-28, P-29).

**Strongest reading.** Fig. 3 shows the survey data and the agent's stated reasoning at six steps, with a human-defined menu for the analysis and follow-up choices; the analysis outputs and refined data are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3 steps 3–6, Methods p. 9, SI Sec. 3 (Co2MnGa only)
- **Would settle it:** the plans, raw data and analysis outputs for steps 3 to 5 of the TaP run.
- **Summary:** the survey data are shown; the adaptive half of the workflow is shown only as quotations.

### C-09: TaP is a Weyl semimetal [13]

**Check.** Ref. 13 (full text, C-001) describes "the recently identified WSM TaP" and establishes its Fermi-surface topology. The citation supports the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the cited work identifies TaP as a Weyl semimetal.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-08 (E-01)
- Registry changes made in this phase: none
