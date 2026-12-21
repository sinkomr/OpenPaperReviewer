# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: ion-beam sputter deposition of a thin-film stack; neutron depth profiling (NDP); heavy-ion time-of-flight elastic recoil detection analysis (ToF-ERDA); electrical biasing of the stack. Ad hoc items were written for ToF-ERDA depth profiling of Li (P-21, P-22), for depth profiling of a battery under bias (P-23, P-25) and for the NDP/ERDA combination (P-24). No ad hoc items were written for the sputter deposition, which no headline claim rests on beyond the stack order.

Core-card items dropped: C-CONTROLS 2 (protection against expectation: randomization and blinding) is kept only as a question about measurement order, since the design has one sample and four sequential measurements; nothing else was dropped.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2 and 3 and the NDP spectrum available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (spectrum-to-profile conversion, integration, the 9.3 %) described well enough to repeat? | C-AVAILABILITY 2 | pp. 4–5 |
| P-3 | Does each reported quantity carry an uncertainty with its origin (9.3 %, the integrated Li, the redistributed charge)? | C-UNCERTAINTY 1 | p. 5 |
| P-4 | Are uncertainties carried into the derived numbers (2.06 × 10^15 cm−2, 1 × 10^14 atoms, 1.7 × 10−5 C)? | C-UNCERTAINTY 2 | p. 5 |
| P-5 | Is the calibration of NDP and of ToF-ERDA described: reference, conversion to Li, stopping powers, detection efficiency for Li? | C-UNCERTAINTY 3 | p. 4 |
| P-6 | Is there a comparison in which the effect should be absent (an unbiased repeat on the same spot, a second sample, a stack without one of the layers)? | C-CONTROLS 1 | Fig. 3 |
| P-7 | Was the order of the bias states varied or repeated, so that drift with time or beam dose can be told from the effect of bias? | C-CONTROLS 2 | Fig. 3 |
| P-8 | Is each ordinary alternative to interfacial polarization (cell charging and self-discharge, beam-induced Li motion, lateral inhomogeneity, a change of depth resolution) tested by a measurement? | C-CONTROLS 3 | pp. 5–7 |
| P-9 | Is each processing step from ToF–energy spectra to the plotted profiles described (element selection, stopping powers, smoothing, depth binning)? | C-PROCESSING 1 | Figs. 2–3 |
| P-10 | Are unprocessed data (ToF–energy histograms, Li yield per state) shown or available? | C-PROCESSING 2 | Figs. 2–3 |
| P-11 | Do the +1 V feature and the conservation result survive reasonable changes of integration limits and analysis parameters? | C-PROCESSING 3 | p. 5 |
| P-12 | For the tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract; pp. 6–8 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | abstract; p. 8 |
| P-14 | Does each conclusion in the abstract and the last paragraph match a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; p. 8 |
| P-15 | Does any quoted value lie beyond an established limit (the amount of charge moved at 1 V against what an interface can store electrostatically)? | C-EVIDENCE 4 | p. 5 |
| P-16 | Are the same samples, values and units used throughout (9.3 % of what; "±1 V"; "completely" against "close to"; the pristine Li profile in Fig. 2 and Fig. 3)? | C-CONSISTENCY 1 | abstract; pp. 4–8 |
| P-17 | Can the derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | p. 5 |
| P-18 | Does each figure show what the text says, with axes that allow a check? | C-CONSISTENCY 3 | Figs. 2–3 |
| P-19 | Do Fig. 2 and Fig. 3, and the four curves of Fig. 3, show independent measurements with independent noise? | C-CONSISTENCY 4 | Figs. 2–3 |
| P-20 | Is the number of independent samples and cycles stated, and is the point scatter what counting statistics allow? | C-STATISTICS 1, 3, 4 | Fig. 3 |
| P-21 | Is the Li depth resolution at the depth of the buried interface stated or measured, and is it small compared with the features the claims rest on? Benchmark: [C-003], which reports achievable Li depth resolutions of 120 to 1030 ×10^15 atoms/cm² for ion-beam methods in thin-film batteries. | ad hoc (ToF-ERDA) | abstract; pp. 3, 6 |
| P-22 | Are the ion fluence and beam-induced changes reported, and was Li loss or motion under the beam checked? Benchmark: [C-003], which finds that "TOF-ERDA experiments are found to produce significantly higher beam damage in batteries than other techniques". | ad hoc (ToF-ERDA) | p. 6 |
| P-23 | Is the change in the Li profile under bias accompanied by the electrochemical record (voltage, current, charge), and are the two compared? Benchmark: [C-007], where in situ NDP results are shown to be consistent with electrochemical measurements; [C-004], where profiles are taken while charging and discharging. | ad hoc (profiling under bias) | pp. 4–6 |
| P-24 | Do the two absolute Li measurements agree where they overlap: is the Li areal density integrated from ERDA equal to the NDP inventory? Benchmark: [C-003], which compares techniques by the Li concentration they give for the same layer. | ad hoc (NDP with ERDA) | pp. 4, 8 |
| P-25 | For a space-charge or polarization interpretation, is a quantity specific to it measured (the potential profile, the width of the charged region, a capacitance)? Benchmark: [C-005], which maps contact potential difference together with Li distributions and compares with impedance spectroscopy; [C-001] for what theory predicts. | ad hoc (interpretation) | pp. 6–8 |

The benchmarks [C-003], [C-004], [C-005] and [C-007] were read as abstracts only; [C-001] as full text. Items resting on abstracts are marked as such in the citations table.

## Part B: Reference triage

The 23 references were looked up by DOI with `verify_citations.py` (DOIs found through a Crossref title search, since the paper prints none). All 23 records match the reference text. No correction, retraction or expression of concern was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] Swift and Qi, PRL 122, 167701 (2019) | theoretical basis: space-charge layers and potentials at solid-state battery interfaces | p. 2 | matches | none | high |
| [7] Zhukovskii et al., PRL 96, 058302 (2006) | sole support for "transition between capacitive and battery-like storage" | pp. 2–3 | matches | none | medium |
| [8] Liu et al., Angew. Chem. Int. Ed. 53, 9498 (2014) | one of several supports: NDP for Li quantification | p. 3 | matches | none | medium |
| [9] Fuller et al., ACS Energy Lett. 6, 3944 (2021) | one of several supports: NDP for Li quantification; also prior operando work on Li at solid-state interfaces | p. 3 | matches | none | high |
| [10] Nagpure et al., Electrochim. Acta 56, 4735 (2011) | one of several supports: NDP | p. 3 | matches | none | low |
| [11] Tomandl et al., Radiat. Eff. Defects Solids 175, 394 (2020) | one of several supports: NDP on a thin-film all-solid-state battery; bears on the novelty claim | p. 3 | matches | none | high |
| [12] Pivarníková et al., J. Power Sources 594, 233972 (2024) | one of several supports: NDP | p. 3 | matches | none | low |
| [13] Mathayan et al., J. Appl. Phys. 130, 125306 (2021) | main support for "high sensitivity to lithium and nanometer-scale resolution" of ToF-ERDA in thin-film batteries | p. 3 | matches (the paper omits the article number) | none | high |
| [14] Hong et al., NIM B 124, 95 (1997) | one of several supports: ToF-ERDA | p. 3 | matches | none | low |
| [15] Dobrovodský et al., NIM B 575, 166118 (2026) | basis of the method: performance of the ToF-ERDA set-up used | p. 3 | matches | none | high |
| [16] Noga et al., NIM B 409, 264 (2017) | basis of the method: the accelerator laboratory | pp. 3, 4 | matches | none | medium |
| [17] Ceccio et al., Appl. Radiat. Isot. 225, 111980 (2025) | basis of the method: ion-beam sputtering of LCO films at LEIF | p. 3 | matches | none | medium |
| [18] Ceccio et al., J. Phys. Mater. 9, 025005 (2026) | basis of the method: the LEIF facility | p. 3 | matches (the title contains a formula the lookup could not compare; checked by hand) | none | medium |
| [23] Schäfer and Weitzel, Mater. Today Phys. 5, 12 (2018) | sole support for the heterogeneous site-energy picture of amorphous solids | p. 7 | matches | none | medium |

Background, low priority: [1]–[5] (thin-film and all-solid-state batteries), [19]–[22] (LAGP stability and processing). All records match. [1] is a Nature Energy research briefing (doi:10.1038/s41560-025-01866-x); the paper's entry gives no venue, volume or page.

### Incomplete or placeholder citations

- [1] "J. P. Son and Y. S. Jung, Overcoming high-voltage limits in all-solid-state batteries with a fluoride-based shielding layer (2025)": no venue, volume or page.
- [13]: no article number ("Journal of Applied Physics 130 (2021)").
- No citation in the text lacks an entry in the list.

### Relevant work the paper does not cite

- V. Mathayan et al., "In-operando observation of Li depth distribution and Li transport in thin film Li ion batteries", Appl. Phys. Lett. 117, 023902 (2020) [C-004]. Ion-beam (coincidence ERDA) depth profiling of Li in a thin-film solid-state battery while charging and discharging. A reader would expect it beside the statement that no direct evidence of field-driven Li redistribution at buried interfaces exists; it is by the authors of the paper's ref. [13].
- J. F. M. Oudenhoven et al., "In Situ Neutron Depth Profiling: A Powerful Method to Probe Lithium Transport in Micro-Batteries", Adv. Mater. 23, 4103 (2011) [C-007]. In situ NDP of Li transport in all-solid-state thin-film batteries with a LiCoO2 cathode, compared with the electrochemical record.
- Y. Nomura et al., "Quantitative Operando Visualization of Electrochemical Reactions and Li Ions in All-Solid-State Batteries by STEM-EELS with Hyperspectral Image Analyses", Nano Lett. 18, 5892 (2018) [C-008]. Quantitative operando Li mapping near a LiCoO2/solid-electrolyte interface by an electron-beam method, which bears on the statement that electron methods "do not allow for quantitative determination of lithium and its distribution".
