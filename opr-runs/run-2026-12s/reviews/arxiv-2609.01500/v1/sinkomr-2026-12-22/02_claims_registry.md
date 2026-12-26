# 02 Claims registry

## Group A: Dataset, fabrication and curation

### A-01
- **Text (verbatim):** "The database links 6,190 memristor devices across TiN/HfOx Ny /TiN, Pt/TiOx /AlOy /Pt, and Pt/TiOx /Pt stacks to 161,006 validated experiments and over 169 million electrical point records."
- **Location:** Abstract, p. 1
- **Type:** quantity
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Abstract; Technical Validation, p. 7
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Released as a normalized and indexed SQLite database with schema documentation, graphical user interfaces, and examples of empirical modeling"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** yes
- **Evidence offered in the paper:** Data Availability, p. 10; C-005
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2

### A-03
- **Text (verbatim):** "It integrates fabrication, wafer mapping, electrical characterization, and modeling to describe electroforming, current-voltage non-linearity, memory windows (Roff /Ron ), switching dynamics, and short-term volatility."
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 3, 5, 6; Table S3
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "HfOx Ny is deposited using a super-cycled atomic layer deposition (ALD) process with alternating H2 O, N2 , Ar, and tetrakis(dimethylamino)hafnium (TDMAHf) precursor pulses."
- **Location:** Methods, p. 2
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Table S1; Fig. S2
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-05
- **Text (verbatim):** "The memristor devices in this study were fabricated as vertical metal-insulator-metal (MIM) stacks using identical mask designs."
- **Location:** Methods, p. 2
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** p. 2
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "For each memristor device, at least one complete standard characterization set was implemented, with interrupted experiments remeasured to complete the set."
- **Location:** Methods, p. 3
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** p. 3
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "Pulses are 100 µs in duration with 10 ms intervals."
- **Location:** Fig. S5 caption, p. 20
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** S3.1; Fig. S5
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### A-08
- **Text (verbatim):** "the validation pipeline reduced the dataset from 192,176 candidate experiments to 161,006 retained experiments, but the associated Experimental Detail table decreased by only 1.09%"
- **Location:** Technical Validation, p. 6
- **Type:** quantity
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** p. 6
- **Supplementary material:** not needed

### A-09
- **Text (verbatim):** "physically invalid resistance or voltage-amplitude values were present"
- **Location:** Technical Validation, p. 6
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** p. 6
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

## Group B: Storage structure and benchmark

### B-01
- **Text (verbatim):** "Indexed SQLite was consistently the fastest format for queries, updates, and deletions"
- **Location:** Methods, p. 4; S6.3
- **Type:** observation
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2; S6.3
- **Supplementary material:** partly needed, available

### B-02
- **Text (verbatim):** "the normalized multi-table hierarchy reduced footprint from 2,065 MiB to 762 MiB for CSV/TSV"
- **Location:** Methods, p. 4
- **Type:** quantity
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** S6.3
- **Supplementary material:** partly needed, available

### B-03
- **Text (verbatim):** "The same structural change also reduced query time by 3.09× for CSV, 3.51× for TSV, 21.8× for JSON Lines, and 3.13× for SQLite"
- **Location:** p. 4-5
- **Type:** quantity
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** S6.3
- **Supplementary material:** partly needed, available

### B-04
- **Text (verbatim):** "The normalized SQLite database occupies 13.85 GiB, including 11.39 GiB for tables and 2.46 GiB for indices."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** p. 5
- **Supplementary material:** partly needed, available

### B-05
- **Text (verbatim):** "A fully denormalized structure that repeated broader metadata alongside each electrical point record would therefore expand the database to several hundred GiB."
- **Location:** p. 5
- **Type:** model
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** S6.3; p. 5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4

### B-06
- **Text (verbatim):** "This confirms that the normalized hierarchy is not only a design preference, but a practical requirement for storing and reusing large memristor characterization datasets."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** S6
- **Depends on:** B-05
- **Supplementary material:** partly needed, available

## Group C: Electroforming features

### C-01
- **Text (verbatim):** "The trend in Figure S10(b) supports using R2 as a practical branch-level indicator for the no-compliance-current-hit cases."
- **Location:** S5.1, p. 28-29
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. S10(b), S12; S5.1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-14

### C-02
- **Text (verbatim):** "Across all three recipe groups, NoEF and EF account for most experiments, whereas NeEF, PoEF, and OTHER are comparatively rare."
- **Location:** S5.1, p. 29
- **Type:** observation
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Table S2
- **Supplementary material:** partly needed, available

### C-03
- **Text (verbatim):** "electroforming voltage shows broad, recipe-dependent distributions rather than a single universal threshold"
- **Location:** p. 7, Fig. 4(c)
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4(c), S11, S13
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-10

### C-04
- **Text (verbatim):** "These results indicate that the resistance before electroforming is strongly recipe-dependent in the present dataset."
- **Location:** S5.1, p. 30
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S12
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7

### C-05
- **Text (verbatim):** "TiOx exhibits the highest success rate at smaller areas, with 97.7% at 10 × 10 and 98.7% at 20 µm × 20 µm, but drops sharply to 3.8% at 40 µm × 40 µm."
- **Location:** S5.1, p. 31
- **Type:** quantity
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S13; S5.1
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11, P-15

### C-06
- **Text (verbatim):** "HfOx Ny contains 2,557 experiments, of which 2,107 (82.4%) are positive electroforming events and 450 (17.6%) are negative electroforming events."
- **Location:** S5.1, p. 29
- **Type:** quantity
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Table S2; S5.1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3

## Group D: Non-linearity and memory window

### D-01
- **Text (verbatim):** "Within this window, and for a fixed non-zero voltage magnitude, the relative non-linear contribution increases with b."
- **Location:** S4.2, p. 23
- **Type:** model
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Eq. S2
- **Supplementary material:** partly needed, available

### D-02
- **Text (verbatim):** "log10 (b) differs systematically across recipes, with medians of 0.405 for HfOx Ny , −0.068 for TiOx /AlOy , and −0.742 for TiOx"
- **Location:** S5.2, p. 32; Fig. 4(d)
- **Type:** quantity
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4(d), S14; Eq. S2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "Distributions of fitted log10 (b) for electroformed memristors without compliance current hit."
- **Location:** Fig. 4 caption, p. 7
- **Type:** method
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. S14(b), S16(b); S5.3
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-15

### D-04
- **Text (verbatim):** "the higher-b subset shows clearer recipe and |Vmax | dependence in Roff /Ron , whereas the lower-b subset in Figure S16(b) remains near unity."
- **Location:** p. 7, Fig. 4(e)
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4(e), S16; C-001
- **References cited for it:** [14]
- **Supplementary material:** partly needed, available

### D-05
- **Text (verbatim):** "These trends reinforce the interpretation of Roff /Ron as a memory window governed by both applied voltage and resistance state"
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** p. 7; S5.3
- **Depends on:** D-04
- **Supplementary material:** partly needed, available

## Group E: Switching and volatility

### E-01
- **Text (verbatim):** "For each switching segment of 200 pulses, the switching magnitude was calculated as the difference between the mean resistance of the first and the last 10 pulses."
- **Location:** Methods, p. 4
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Eq. S4
- **Supplementary material:** partly needed, available

### E-02
- **Text (verbatim):** "The switching rate is then calculated by normalizing this resistance change by the corresponding pulse width, providing an operational measure of resistance change per unit programming time."
- **Location:** S4.4, p. 25
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** S4.4; Figs. 6(h), S8(c)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "with corresponding median |∆Rsw | values of 497.2 Ω, 134.8 Ω, and 2.22 kΩ."
- **Location:** S5.4, p. 35
- **Type:** quantity
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Figs. S17, S18
- **Supplementary material:** partly needed, available

### E-04
- **Text (verbatim):** "In all three recipe groups, the median |∆Rsw | is smallest at low |V | and tends to increase as the voltage magnitude becomes larger"
- **Location:** S5.4, p. 35; Fig. 4(f)
- **Type:** observation
- **Tier:** 1, routine method or descriptive value
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4(f), S18
- **Supplementary material:** partly needed, available

### E-05
- **Text (verbatim):** "volatility magnitude in the present dataset is both recipe-dependent and dependent on the preceding switching voltage"
- **Location:** S5.5, p. 37; Fig. 4(g)
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. S19, S20; Eq. S5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-18

### E-06
- **Text (verbatim):** "the typical volatility magnitude remains smaller than the corresponding switching magnitude"
- **Location:** S5.5, p. 39
- **Type:** observation
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Fig. S21
- **Depends on:** E-05
- **Supplementary material:** partly needed, available

### E-07
- **Text (verbatim):** "The dataset was further restricted to cases for which the device was assigned to one of the electroformed classes NeEF, PoEF, or EF"
- **Location:** S5.5, p. 37
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** S5.4, S5.5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3

### E-08
- **Text (verbatim):** "The volatility and relaxation fitting results are included in the database to support the Verilog-A compact-model"
- **Location:** Methods, p. 4
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** p. 4; Fig. S9(c)
- **Supplementary material:** partly needed, available

## Group F: Modeling, validation and significance

### F-01
- **Text (verbatim):** "openly available large-scale memristor datasets remain scarce"
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** partly needed, available

### F-02
- **Text (verbatim):** "this resource supports provenance-aware querying, statistical analysis"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Supplementary material:** partly needed, available

### F-03
- **Text (verbatim):** "providing a provenance-aware, AI-ready resource for statistical and data-driven analysis and supporting upstream device-technology optimization and downstream circuit and system design applications."
- **Location:** Background, p. 1
- **Type:** significance
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** p. 1
- **Supplementary material:** partly needed, available

### F-04
- **Text (verbatim):** "these views demonstrate how deposited records can be integrated into downstream model fitting and validation workflows, all while preserving strict traceability to their original measurement context."
- **Location:** Usage Notes, p. 9
- **Type:** method
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6(h); p. 9
- **References cited for it:** [22], [27]
- **Depends on:** E-02
- **Supplementary material:** partly needed, available

### F-05
- **Text (verbatim):** "The aim was not to identify a single mechanism or a single best-performing stack, but to confirm that the feature space provides a reliable basis for multidimensional comparison"
- **Location:** p. 6-7
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Technical Validation; S4, S5
- **Depends on:** C-01, D-02, E-05, F-06
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12, P-13

### F-06
- **Text (verbatim):** "The mapping of numbered feature labels is provided in Supplementary Table S3."
- **Location:** p. 7
- **Type:** method
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a); Table S3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5

### F-07
- **Text (verbatim):** "Figures 4(a) and (b) demonstrate that the extracted features are not isolated metrics, but rather interconnected descriptors that form a cohesive multidimensional space."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b); Table S3
- **Depends on:** F-06
- **Supplementary material:** partly needed, available

### F-08
- **Text (verbatim):** "Absolute volatility magnitude, |∆Rvol |, versus preceding switching voltage for the same filtered PF-IR dataset."
- **Location:** Fig. 4(g) caption, p. 7
- **Type:** observation
- **Tier:** 1, routine method or descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4(g), S20
- **Supplementary material:** partly needed, available

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Resistive random access memory..." | background, general knowledge; no claim of this work |
| Abstract 2: "However, openly available..." | F-01 |
| Abstract 3: "Here, we present..." | A-01, A-03 |
| Abstract 4: "The database links..." | A-01 |
| Abstract 5: "It integrates..." | A-03, C-03, D-02, D-04, E-04, E-05 |
| Abstract 6: "Released as..." | A-02, F-02, F-04, F-03 |
| Technical Validation: filtering | A-08, A-09 |
| Technical Validation: features (no Conclusion section) | F-05, F-07, C-03, D-04, D-05, E-04, E-05 |

## Reading list

[14] (high priority). [20], [22], [27], [28] justify method choices (medium) and are not the sole support of a headline verdict.
