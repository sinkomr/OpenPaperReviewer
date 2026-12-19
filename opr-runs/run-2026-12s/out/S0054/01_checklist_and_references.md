# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used by the paper: ion-beam sputter deposition of a thin-film stack; neutron depth profiling (NDP) of Li; ToF-ERDA depth profiling of Li and other elements; application of a ±1 V bias to the stack during or around ERDA. Ad hoc items were written for ToF-ERDA, for the bias experiment and for NDP. Sputter deposition is only the sample source here and got none.

No user concerns (standard review, automated run).

### Core cards

| Item | Card | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the ERDA spectra, profiles and the NDP spectrum available, and where? | whole paper; data statement absent |
| P-2 | C-AVAILABILITY 2 | Is the ERDA analysis (stopping powers, code, depth conversion, integration windows) described well enough to repeat? | Fig. 2, 3; p. 4 to 5 |
| P-3 | C-UNCERTAINTY 1 | Does each headline quantity (9.3%, 2.06 x 10^15 cm^−2, 1.7 x 10^-5 C, "constant within uncertainty") carry an uncertainty and a stated origin? | p. 5, 6 |
| P-4 | C-UNCERTAINTY 2 | Are NDP and ERDA uncertainties carried into the derived fraction and charge? | p. 5 |
| P-5 | C-UNCERTAINTY 3 | Is calibration described for NDP and for ToF-ERDA (energy, time, depth, concentration)? | p. 4 |
| P-6 | C-CONTROLS 1 | Is there a comparison in which the effect should be absent (no bias with equal beam dose; a stack without the LAGP/LCO interface; a bias-free time series)? | Fig. 3 |
| P-7 | C-CONTROLS 2 | Was the order of conditions, or blinding of the analysis, handled so as not to bias the result? | Fig. 3 legend order |
| P-8 | C-CONTROLS 3 | Is each alternative to "interfacial ionic polarization" (beam effect, faradaic (de)lithiation, resolution broadening, intermixing, surface/contact changes) tested by a measurement? | p. 6 to 7 |
| P-9 | C-PROCESSING 1 | Is every step from ERDA events to the plotted Li profile described (event selection, smoothing, depth conversion)? | Fig. 2, 3 |
| P-10 | C-PROCESSING 2 | Are unprocessed spectra shown or available? | Fig. 3 |
| P-11 | C-PROCESSING 3 | Does the +1 V difference survive reasonable changes in smoothing and integration window? | Fig. 3 |
| P-12 | C-EVIDENCE 1 | Is the evidence for the tier-3 claims (direct observation of interfacial ionic polarization; revised view of the interface) strong enough to exclude ordinary explanations? | title, abstract, p. 8 |
| P-13 | C-EVIDENCE 2 | Does more than one independent measurement support the redistribution? (NDP is done once, before bias.) | p. 5 to 8 |
| P-14 | C-EVIDENCE 3 | Does each conclusion in the abstract and p. 8 match a result in the body, no more strongly? | abstract, p. 8 |
| P-15 | C-EVIDENCE 4 | Does any value lie beyond established limits (Li inventory against the stack; charge against the capacitance of a space-charge layer)? | p. 4, 5 |
| P-16 | C-CONSISTENCY 1 | Are the same samples and values given everywhere (9.3% "in the interface region" or "of the total content"; "completely reversed" or "close to its original state")? | abstract, p. 5, 6, 8 |
| P-17 | C-CONSISTENCY 2 | Can the percentages, atoms and charge be recomputed from the inputs? | p. 5 |
| P-18 | C-CONSISTENCY 3 | Does each figure show what the text says (Li "at the LCO/LAGP interface", "−1 V restores")? | Fig. 2, 3 |
| P-19 | C-CONSISTENCY 4 | Do the four profiles in Fig. 3 show different data where they are presented as different measurements? | Fig. 3 |
| P-20 | C-STATISTICS 1 | How many samples, spots and repeats stand behind each result? | Fig. 3 |
| P-21 | C-STATISTICS 2 | Is the effect size given with an interval, and is it compared with the scatter between repeats? | p. 5, 6 |
| P-22 | C-STATISTICS 3 | Were the integration windows, depth range, and the choice of the shown profiles disclosed? | Fig. 3 |
| P-23 | C-STATISTICS 4 | Is the scatter in the profiles what counting statistics of the Li signal should give? | Fig. 3 |

### Ad hoc items

**ToF-ERDA of Li in a thin-film battery**

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-24 | Does the paper show a depth resolution at the LCO/LAGP depth (~2700 x 10^15 at/cm^2, a few hundred nm under a ~120 nm Cu layer) that supports "nanometer-scale resolution", and a conversion of the at/cm^2 depth axis to nm? | Mathayan et al. 2021, [C-001]: best Li depth resolution found 120 x 10^15 atoms/cm^2 under optimized conditions | abstract; p. 2, 4; Fig. 2 |
| P-25 | Is beam damage or beam-induced Li migration or loss quantified (fluence, dose per profile, a repeat-measurement series), given that ToF-ERDA is reported to damage Li thin-film batteries more than other ion-beam methods? | [C-001] | p. 6 to 7 |
| P-26 | Is the ERDA Li inventory (integral of the Li profile) shown to agree with an independent absolute inventory? | [C-002] (coincidence ERDA quantifies the Li inventory of the whole stack) | p. 5 to 8 |

**Bias experiment and the "ionic polarization" interpretation**

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-27 | How was the bias applied and when was the profile taken (in situ under bias, or after removing it)? Are current, charge and duration reported and reconciled with the Li moved? | [C-002] (in-operando Li depth profiling while charging and discharging; the abstract does not say which electrical quantities were recorded) | p. 4 to 6 |
| P-28 | Is a space-charge layer (nanometre-scale, set by Debye length) distinguished from bulk faradaic Li transfer between electrodes? | [C-003] (operando electron holography of a Li-ionic space-charge layer about 10 nm wide) | p. 6 to 8 |

**NDP**

| Item | Question | Benchmark | Applies to |
|---|---|---|---|
| P-29 | Is the NDP areal density for the same sample region as the ERDA profile and consistent with the stack (layer thickness times density)? | no outside benchmark needed: matter of logic and unit arithmetic | p. 4, 5 |

Items dropped: none. P-13 and P-21 apply only in part; this is noted in Phase 5. P-26 to P-28 benchmarks are abstracts only, so the practices they quote are marked as read at abstract level.

## Part B: Reference triage

Record check: all 23 references were looked up by DOI (found by a Crossref bibliographic query, then compared by `verify_citations.py`); all 23 `matches` on first author, year and title. Ref 18's Crossref title carries MathML for C60, compared by hand and agrees. Ref 21 is an ECS meeting abstract, as cited. No notice (correction, concern, retraction) was seen on any record returned. This was a check of the record, not a reading of the sources.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [6] Swift and Qi, PRL 122, 167701 (2019) | theoretical basis of the space-charge expectation | p. 2: "Theory predicts the formation of electrostatic potentials and space-charge layer" | matches | none | high |
| [7] Zhukovskii et al., PRL 96, 058302 (2006) | sole support for "nanoscale interfaces can exhibit properties representing a transition between capacitive and battery-like storage modes" | p. 2 | matches | none | medium |
| [8] Liu et al., Angew. Chem. 53, 9498 (2014) | basis of NDP | p. 3 | matches | none | low |
| [9] Fuller et al., ACS Energy Lett. 6, 3944 (2021) | basis of NDP; also the nearest cited work on Li and potential distributions in solid-state batteries | p. 3 | matches | none | medium |
| [13] Mathayan et al., J. Appl. Phys. 130, 125306 (2021) | one of several supports for the ToF-ERDA depth-profiling claim ("nanometer-scale resolution"); the paper's only cited ERDA work on Li in thin-film batteries | p. 3 | matches | none | high (it carries a method headline) |
| [14] to [16] Hong 1997; Dobrovodský 2026; Noga 2017 | basis of the ToF-ERDA method and instrument | p. 3, 4 | match | none | medium (instrument papers; not read) |
| [17], [18] | authors' deposition work | p. 3 | match | none | low |
| [19] to [22] | LAGP properties and stability | p. 3 | match | none | low |
| [23] Schäfer and Weitzel, Mater. Today Phys. 5, 12 (2018) | theoretical basis of the amorphous site-energy-distribution interpretation | p. 7 | matches | none | medium |
| [1] to [5], [10] to [12] | background (thin-film and high-voltage solid-state batteries; NDP applications) | p. 2, 3 | match | none | low |

Background, low priority, all records matching, no notices: [1], [2], [3], [4], [5], [8], [10], [11], [12], [17], [18], [19], [20], [21], [22].

**Incomplete citations:** none. Every [n] in the text has an entry. [1] gives no venue in the paper's list.

**Relevant work not cited** (each was opened at abstract level in this run, see Phase 4):
- Mathayan et al., Appl. Phys. Lett. 117, 023902 (2020), doi:10.1063/5.0014761 [C-002]. In-operando coincidence-ERDA Li depth profiling of thin-film batteries under bias, with Li moved between the LMO/LIPON and LIPON/NbO interfaces. A reader would expect it because it is the same first author as ref [13], the same kind of stack and the same question as the paper's "no direct experimental evidence" statement.
- Nomura et al., Angew. Chem. Int. Ed. 58, 5292 (2019), doi:10.1002/anie.201814669 [C-003]. Direct electron-holography observation of a Li-ionic space-charge layer at an electrode/solid-electrolyte interface. A reader would expect it against the paper's claim to be the first direct observation of space-charge formation.

**Reading list for Phase 4.** [13] (high); [6] (high); [7] and [9] (medium, attempted as the literature check of the introduction's claims); [C-002] and [C-003] (outside sources the review brings in, on which the novelty finding rests).
