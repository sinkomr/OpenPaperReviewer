# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) DC and pulsed electrical characterization of a Ti/Pt/NiOx/Ag RRAM (B1500A, WGFMU); (2) synaptic LTP/LTD characterization with NeuroSim-style non-linearity fits; (3) XPS (Ni 2p, O 1s) as evidence for oxygen vacancies; (4) conduction-mechanism analysis from I–V slopes; (5) XRD/XRR film characterization; (6) neural-network inference simulation (Keras plus NeuroSim mapping). Ad hoc items were written for techniques 1 to 4 and 6 (the ones that carry headline claims) and for the comparison tables; XRD/XRR gets one item.

No core-card item was dropped: all seven cards apply (C-PROCESSING applies because the paper shows fitted XPS spectra, an XRR fit, NeuroSim fits and processed histograms; C-UNCERTAINTY applies because values are measured and derived).

### Core cards

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper (p. 28) |
| P-2 | Is the analysis code available, or is the analysis detailed enough to repeat (NeuroSim mapping, CNN/MLP, fits)? | C-AVAILABILITY 2 | Sec. 2.3, 3.4 |
| P-3 | Does each headline quantity carry an uncertainty, and is its origin stated (G, set/reset V, αp, accuracy)? | C-UNCERTAINTY 1 | Figs. 2, 4, 6; Table 3 |
| P-4 | Are uncertainties carried into derived quantities (ratios, bits, αp, energy)? | C-UNCERTAINTY 2 | Sec. 3.2, 3.3 |
| P-5 | Is calibration described (XPS energy scale, XRD, SMU/WGFMU, read scheme)? | C-UNCERTAINTY 3 | S1 |
| P-6 | Is there a control in which the claimed effect should be absent (virgin vs cycled device, inert-electrode control, no-pulse drift control)? | C-CONTROLS 1 | Fig. 2, 4 |
| P-7 | Were randomization, blinding or pre-set analysis used (device selection, example selection)? | C-CONTROLS 2 | Fig. 2g, 4 |
| P-8 | Is every ordinary alternative to the headline interpretations tested by measurement (ECM vs VCM, interface vs filament, series resistance)? | C-CONTROLS 3 | Sec. 3.1–3.3 |
| P-9 | Is every processing step from raw data to plot described (XPS fits, XRR fit, histograms and Gaussian fits, normalization)? | C-PROCESSING 1 | Fig. 1, 2, 4 |
| P-10 | Are raw data shown for headline results? | C-PROCESSING 2 | Fig. 4d, 6 |
| P-11 | Do the features claimed survive reasonable processing choices (XPS peak constraints, fitting range of Schottky plot)? | C-PROCESSING 3 | Fig. 1e,f; Fig. 3c |
| P-12 | Is the evidence proportionate for tier-3 claims? (No tier-3 claims identified; recorded as not applicable.) | C-EVIDENCE 1 | — |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | forming-free; non-volatility; vacancies |
| P-14 | Does each conclusion in the abstract and conclusion match a result stated no more strongly? | C-EVIDENCE 3 | abstract; p. 28 |
| P-15 | Is any value beyond an established limit or far beyond best reported values, and is it acknowledged? | C-EVIDENCE 4 | HRS/LRS conductance, Table 1 |
| P-16 | Are the same samples/values given everywhere (abstract, text, tables, captions, SI)? | C-CONSISTENCY 1 | Tables 1–2, Fig. 2, Sec. 3.3 |
| P-17 | Can quoted statistics and derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | Sec. 3.2, Table 3, Fig. 6 |
| P-18 | Does each figure show what the text says, with legible axes and units? | C-CONSISTENCY 3 | Fig. 1b, 2f, 4d |
| P-19 | Are panels presented as separate measurements actually different data? | C-CONSISTENCY 4 | Fig. 2d–f, 4a–c |
| P-20 | Is the number of independent units behind each result stated and adequate? | C-STATISTICS 1 | one device for LTP/LTD; 15 devices |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 6; variability claims |
| P-22 | Are analysis choices disclosed (which cycles, which states, which device shown)? | C-STATISTICS 3 | Fig. 2b, 3d, 4d |
| P-23 | Does the scatter fit the measurement (error bars, histograms, smoothness of fits)? | C-STATISTICS 4 | Fig. 2c–g, 4a |

### Ad hoc items

Benchmarks are citation ids from the citations table (Appendix B of the synthesis); sources reached only at abstract or metadata level are marked unverified judgement where the item leans on more than the abstract.

| Item | Question | Tag / benchmark | Where it applies |
|---|---|---|---|
| P-24 | RRAM "forming-free": is the first sweep or pulse train of a virgin, never-biased device shown with the same compliance, sweep range and read scheme as later cycles, and is the as-fabricated resistance given? | ad hoc; C-009 (electroforming as an initial step that sets up the switching state), C-006 (forming-free as initial low resistance) | Sec. 3.2, 3.3; Fig. 2b, 4 |
| P-25 | Mechanism: for an oxidizable Ag top electrode on an oxide, is the switching species (Ag cations, electrochemical metallization, or oxygen vacancies, valence change) distinguished, e.g. by electrode dependence, compliance dependence or direct imaging? | ad hoc; C-008, C-009 | Sec. 3.1–3.2; intro p. 4 |
| P-26 | Is retention tested long enough, and at what conditions, to justify "non-volatile"; is drift quantified per state; is the read-disturb effect separated from intrinsic drift? | ad hoc; C-012 (stability of states, conductance fluctuations), C-008 | Fig. 2f, 4d |
| P-27 | Conduction-mechanism assignment: is each regime fitted over an adequate range, with temperature dependence or physically sensible parameters (e.g. dielectric constant from the Schottky slope), and is the switching jump excluded from the fit? | ad hoc; C-008, C-009 (unverified judgement for the quantitative criteria) | Fig. 3 |
| P-28 | Synaptic levels: is the number of levels counted as distinguishable states given the cycle-to-cycle and device-to-device spread, and is LTD analog or abrupt? | ad hoc; C-010, C-012 | Fig. 4a–c |
| P-29 | Is the read scheme for pulse-mode conductance given (read voltage, delay after pulse), so that transient/volatile contributions can be excluded? | ad hoc; C-010 (unverified judgement) | Fig. 4 |
| P-30 | NN simulation: is the floating-point baseline given, are variation, read noise and drift included, how are negative weights and on/off ratio mapped, and are repeated runs shown? | ad hoc; C-010 | Sec. 3.4, Fig. 6 |
| P-31 | XPS Vo claim: charge referencing, peak-fit constraints, completeness of the area table, uniqueness of the 530–531 eV O 1s assignment against Ni3+, NiOOH, Ni(OH)2 and adsorbed species, probing depth, and whether the switched device was measured | ad hoc; C-011 (metadata only), C-007 | Fig. 1d–f; Table 3 |
| P-32 | XRD: do labelled peak positions agree with the reference pattern and the text, and does the intensity pattern fit the claimed morphology? | ad hoc; unverified judgement (no outside source opened; JCPDS 78-0643 cited by the paper was not available) | Fig. 1b |
| P-33 | Prior-art tables: are the rows (stack, thickness, forming, HRS/LRS, retention) as reported in the cited works, and are the claims "required forming" and "volatile before forming" what those works report? | ad hoc; C-001 to C-005 | Tables 1–2; intro p. 3 |

## Part B: Reference triage

The paper's 63 references (main text) and 9 (Supporting Information, which repeats Refs. [13], [18], [14], [16], [19], [20], [9], [10], [21] under other numbers) were checked. The 59 main-text references that have a DOI (found by title and author search in Crossref; the paper prints none) were checked with `verify_citations.py`: 57 match; 2 differ only in a spelling of an author name ([2] printed "Chakroborty", record "Chakraborty"; [29] printed "L. Deng", record "Li Deng") and are cosmetic. [30] (technical report), [38] (software web page), [62], [63] (books) have no DOI and are not checked. No correction, expression of concern or retraction was reported for any record.

### High and medium priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [13] Li et al. 2018 (Ti/Pt/NiO/Ag, 50 nm) | One of two supports for "volatile before forming"; source of Table 1 and 2 rows; the closest prior stack | p. 3, 4, 8, Tables 1–2, p. 15 | matches | none | high |
| [18] Chu et al. 2018 | Source of Table 1/2 rows; main example of "forming required" | p. 3, 6, 8, Tables | matches | none | high |
| [14] Hadiyal et al. 2023 | One of two supports for "volatile before forming"; Table 1 forming entry "not clearly mentioned"; basis of Schottky/regime analysis | p. 3, 20, Tables | matches | none | high |
| [22] Ricci et al. 2022 and [23] Chou et al. 2015 | Sole support for "complicated peripheral circuitry … large forming voltage … device-to-device variations" | p. 3 | matches (both) | none | high |
| [24]–[27] compact-model papers (Reuben; Guan; Jiang; Yu & Wong) | Cited as support for "filaments of oxygen vacancies do contribute to this memristive behaviour" | p. 4 | matches (all four) | none | high (headline claim 7) |
| [42] Haunsbhavi et al. 2022 | Sole support for assigning the ≈ 530.5 eV O 1s component to oxygen vacancies and for Table 3 | p. 15 | matches | none | high |
| [31], [32] NeuroSim | Basis of LTP/LTD fit equations and the Ap→αp mapping | p. 12, 22 | matches | none | high |
| [20] Park et al. 2022 and [16] Kannan et al. 2013 | Rows of Tables 1–2 ("volatile before forming"; multi-level) | Tables | matches | none | medium |
| [9] Sarkar, [10] Ma, [19] Ahn, [21] Hsin | Rows of Tables 1–2 | Tables | matches | none | medium (not read: paywalled; see Appendix C) |
| [39] Grosvenor et al. 2006 | Basis of XPS Ni 2p assignments | p. 14 | matches | none | medium |
| [51] Dittmann, Menzel, Waser 2021; [54] Waser et al. 2009 | Cited for conduction regimes and filament mechanisms; used here also as ad hoc benchmarks | p. 19–20 | matches | none | medium |
| [53] Lampert 1956 | Theory basis for T-SCLC assignment | p. 20 | matches | none | medium |
| [48]–[50], [52] (halide-perovskite memristor papers) | Cited for Ohmic/Schottky/SCLC regimes | p. 19–20 | matches | none | medium |
| [40], [41], [43]–[47] | XPS assignments | p. 14–15 | matches | none | low–medium |
| [12] Mondal; [15] Carlos; [17] Adiba; [11] Zhang; [33]–[37] | Background and XRD interpretation | p. 2, 13 | matches | none | low |

### Background, low priority

[1]–[8], [28]–[30], [55]–[63]: background and ANN references; records match for all that have a DOI; no notices. [2] and [29] differ only in the spelling of an author name.

### Incomplete or odd citations in the text

- The conclusion cites "[9, 10, 10, 15, 16, 16, 18, 18]": repeated entries.
- Table 2 cites Mondal et al. as [12], while Supporting Table ST3 lists the same work as [8] (the Supporting Information has its own numbering, so the difference is one of numbering only); ref. [15] is a review article cited among sources of intermediate-state data.
- The Supporting Information refers to "Fig. 3 of the main text" for LTP–LTD (it is Fig. 4) and the main text refers to a C 1s scan "in Section S3" that is not present.
- No placeholder citations ("[ref]") and no citation without an entry were found.

### Relevant work not cited

None added: no specific source was identified that a reader would expect and that could be opened in this run.
