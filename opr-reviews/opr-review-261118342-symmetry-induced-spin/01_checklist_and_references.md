# Phase 1: Checklist and reference triage

Phase 1 was run by the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/topological-insulators.md` (CL-TOPOLOGICAL-INSULATORS): the paper's claims concern topological surface states of a 3D TI.
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): quantized Hall plateaus.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): Rxx, Rxy, Hall-derived densities and mobility.
- `references/checklists/physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): dual solid gates tune carrier density.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE heterostructure.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Eq. (6) and Eq. (9) fits, density calibration fit.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): dilution refrigerator at 150 mK.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): gate-voltage sweeps.

Techniques without a card: 8-band k·p Landau-level calculations (kdotpy); the first-principles card (`physics/methods/first-principles-evidence.md`) covers DFT-type calculations and was not opened. Ad hoc items P-29 to P-32 cover k·p and the double-layer electrostatics question.

### Items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2 and 4(c) available with an identifier? | C-AVAILABILITY 1 | Data availability, ref. [27] |
| P-2 | Is the analysis (symmetrisation, transition extraction, Eq. 9 fits) described well enough to be rewritten? | C-AVAILABILITY 2 | SI C |
| P-3 | Does each quantity have the same value everywhere (Atg/Abg, filling-factor sequences)? | C-CONSISTENCY 1 | p. 2, p. 3, Fig. 2 caption, SI C |
| P-4 | Can derived numbers (nP, nQ, ΔVtg, ΔVbg, u×, α in meV) be recomputed from given values? | C-CONSISTENCY 2 | p. 8, SI C |
| P-5 | Do Figs. 2, 4(c), S4, S6 show what the text says? | C-CONSISTENCY 3 | Figs. 2, 4, S4, S6 |
| P-6 | Is there a comparison where the effect should be absent (asymmetric gating, lines parallel to P–Q) and is it absent? | C-CONTROLS 1 | Fig. 2(c), region II away from P–Q |
| P-7 | Was any analysis fixed before seeing the data, or are choices (P–Q location) data-driven? | C-CONTROLS 2 | SI C, Fig. S5 |
| P-8 | Is each ordinary alternative to the isoparity interpretation of the even plateaus tested by measurement? | C-CONTROLS 3 | Sec. II.B–C |
| P-9 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Headline claims 2, 3, 8 |
| P-10 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Headline claims |
| P-11 | Are abstract and discussion conclusions stated no more strongly than the results? | C-EVIDENCE 3 | Abstract, Sec. III |
| P-12 | Is every processing step from raw Rxx, Rxy to Fig. 2(a) and 4(c) described? | C-PROCESSING 1 | Eq. 1, SI C |
| P-13 | Are unprocessed data shown alongside processed maps? | C-PROCESSING 2 | Figs. S2, S3 |
| P-14 | Do the eye features survive reasonable changes in processing (gradient weighting, axis scaling, P–Q choice)? | C-PROCESSING 3 | Fig. 2(a), 4(c) |
| P-15 | How many independent devices or cooldowns support each result? | C-STATISTICS 1; T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2 | Whole paper |
| P-16 | Are fitted parameters reported with uncertainties and is the fit quality assessed? | C-STATISTICS 2; T-MODEL-FITTING 4, 7 | s, α̃j, nj, u× |
| P-17 | Are choices affecting results (which transitions fitted, which field shown) disclosed? | C-STATISTICS 3 | Fig. 4(c), Fig. S4 |
| P-18 | Does each reported quantity carry an uncertainty, and is it propagated? | C-UNCERTAINTY 1, 2 | s, Atg/Abg, u×, α |
| P-19 | Is the density calibration described and how does it enter the result? | C-UNCERTAINTY 3; T-FIELD-EFFECT-DEVICES 5 | SI C, Fig. S6 |
| P-20 | Is the Fermi level shown to be in the bulk gap in region II (only surface states conduct)? | CL-TOPOLOGICAL-INSULATORS 4 | Region II, Fig. 2 |
| P-21 | Is Rxy quantized with Rxx minima on the plateaus that carry the claim? | T-QUANTUM-TRANSPORT 2 | Figs. 1, 2(b), S2 |
| P-22 | Is the conversion from Rxx, Rxy to σxy (geometry factor) justified? | T-TRANSPORT 2 | SI C |
| P-23 | Are excitation level and frequency stated and shown not to matter? | T-TRANSPORT 6 | SI B |
| P-24 | Is gate hysteresis (sweep direction) shown and its effect on P–Q location bounded? | T-FIELD-EFFECT-DEVICES 3; T-SAMPLE-ENVIRONMENT 3 | SI B |
| P-25 | Is gate leakage shown to be negligible? | T-FIELD-EFFECT-DEVICES 4 | Device |
| P-26 | Is the layer structure (thickness, strain) of the HgTe measured, given that the model uses 70 nm? | T-THIN-FILM-GROWTH 2, 5 | SI A, SI D |
| P-27 | Is the electron temperature known, given that a ~0.4–1 meV splitting is claimed to be resolved? | T-CRYOGENICS-THERMOMETRY 3 | SI B |
| P-28 | Is the model form (two-level hyperbola) justified and compared with alternatives (straight crossing lines)? | T-MODEL-FITTING 1, 5 | Eq. (9), Fig. 4(c) |
| P-29 | Are the k·p material parameters and their influence on the LL splitting α stated, and is the result robust to them? | ad hoc; benchmark: Novik et al. 2005 [22], kdotpy [23] | SI D, Fig. 3, 4(a) |
| P-30 | Is the electrostatic potential in the k·p model representative of the device (self-consistent vs linear), and how is ΔV mapped to u? | ad hoc; benchmark: Hofer et al. 2026 Nano Lett [11] | SI D, Fig. 4 |
| P-31 | Is an electrostatic (capacitive or quantum-capacitance) coupling between two independent surfaces, which can distort LL crossing patterns in dual-gated devices, considered as an alternative for the eye features? | ad hoc; benchmark: Fatemi et al., PRL 113, 206801 (2014) | Sec. II.B, II.C |
| P-32 | Is the magnetic-field dependence of the splitting (α̃, s, u× vs B) tested against the model? | ad hoc; benchmark: Beugeling 2021 [19] (B lifts isoparity degeneracy) | Fig. S4 |

Card items dropped as not applicable: CL-TOPOLOGICAL-INSULATORS 1, 2, 3, 5, 6, 7, 8 (band inversion of HgTe is not claimed anew; no ARPES, spin texture, QSH or QAH; item 5 on ageing not material to the claims); T-QUANTUM-TRANSPORT 1, 3–7; T-TRANSPORT 1 (terminal configuration given in Fig. 1a), 3, 4 (single Drude mobility used only as characterisation), 5; T-FIELD-EFFECT-DEVICES 1, 2, 6, 7, 8; T-THIN-FILM-GROWTH 1, 3, 4, 6, 7, 8; T-MODEL-FITTING 2, 3, 6, 8 (covered by P-16 and P-28); T-CRYOGENICS-THERMOMETRY 1, 2, 4–7; T-REPRODUCIBILITY-ACROSS-SAMPLES 3–7; T-SAMPLE-ENVIRONMENT 1, 2, 4, 5; C-CONSISTENCY 4 (no separate-sample panels); C-STATISTICS 4.

No user concerns (standard review).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` (22 references with identifiers; all 22 match, no correction, expression of concern or retraction found).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] Beugeling, PRB 104, 115428 (2021) | Theoretical basis: isoparity operator, R(mz) matrix, B lifts the isoparity degeneracy, electric field anticommutes | pp. 1, 2, 4, 5, 6 | matches | none | high |
| [20] Beugeling, Hankiewicz, Molenkamp, PRB 113, 139606 (2026) | Theoretical basis: electric field anticommutes with isoparity | pp. 1, 2, 6 | matches | none | high |
| [4] Xu et al., Nat. Phys. 10, 956 (2014) | Comparison: the "naive picture" of two independent Dirac surfaces | pp. 1, 2 | matches | none | medium |
| [26] Hofer et al., PRB 113, 045303 (2026) | Basis of the regime classification I–IV, VP-state LL pairing, k·p parameters | pp. 2, 3, 8, SI D | matches | none | medium |
| [9] Mahler et al., Nano Lett. 21, 9869 (2021) | Massive VP states, screening, mobility of surface states | pp. 1, 2, 3, 8 | matches | none | medium |
| [10] Wang et al., Adv. Sci. 11, 2307447 (2024) | Comparison for coexistence of VP and topological surface states | pp. 1, 8 | matches | none | medium |
| [11] Hofer et al., Nano Lett. 26, 3042 (2026) | Electrostatics of gated devices; asymmetric gate response | pp. 1, 2, 9 | matches | none | medium |
| [8] Brüne et al., PRX 4, 041045 (2014) | Screening, missing plateaus; k·p parameter changes | pp. 1, 2, SI D | matches | none | medium |
| [25] Ziegler et al., PRR 2, 033003 (2020) | Dual-gated HgTe transport regimes; parameter changes | p. 2, SI D | matches | none | medium |
| [17] Weiler (1981), book chapter; [18] Winkler (2003), book | Source of the number "BIA ~1 meV" justifying neglect of BIA | pp. 1, 4 | not checked (no identifier) | not checked | medium |
| [22] Novik et al., PRB 72, 035321 (2005); [23] kdotpy, SciPost Phys. Codebases 47 (2025) | Basis of the k·p method and parameters | pp. 2, 3, SI D | matches | none | medium |
| [24] Leubner et al., PRL 117, 086403 (2016) | Virtual substrate growth method | p. 2 | matches | none | medium |
| [27] Data set (2026) | Data availability | p. 9 | not checked: no identifier, repository or URL | n/a | low |

Background, low priority: [1], [2], [3], [7], [12], [13], [14], [15], [16], [21] (all records match); [5], [6] (JETP Lett. 1985, no identifier, not checked).

### Incomplete or placeholder citations

- [27] "[data set] (2026)" gives no repository, DOI or URL.
- No "[ref]" placeholders; every bracketed number has an entry.

### Relevant work not cited

- S. Fatemi et al., "Electrostatic coupling between two surfaces of a topological insulator nanodevice", Phys. Rev. Lett. 113, 206801 (2014), doi:10.1103/PhysRevLett.113.206801: a reader would expect the paper to address how capacitive coupling between the two surfaces of a dual-gated TI shapes the gate-voltage map, because such coupling is the main ordinary alternative for distortions of LL crossings (P-31). Record found by Crossref search in this run; to be checked in Phase 7.
