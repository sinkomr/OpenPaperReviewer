# Phase 2: Claims registry

## Group A: Motivation and measurement concept

### A-01
- **Text (verbatim):** "reliable AI-assisted research depends on experimental data that retains their context, provenance, and machine-readable structure"
- **Location:** Abstract, sentence 1
- **Type:** interpretation
- **Tier:** 1, widely accepted design principle
- **Headline:** no
- **Evidence offered in the paper:** Argument in Secs. I and III
- **References cited for it:** [5], [7], [8]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-02
- **Text (verbatim):** "High-throughput synchrotron measurements therefore require more than automated data acquisition: data generation, accumulation, and utilization must be connected within a continuous workflow."
- **Location:** Abstract, sentence 2
- **Type:** interpretation
- **Tier:** 1, design principle
- **Headline:** no
- **Evidence offered in the paper:** Argument in Sec. I
- **References cited for it:** [5]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-03
- **Text (verbatim):** "the use of micro-spots (Figure 1, top right) collects localized information reflecting the sample's actual characteristics, thereby enabling more accurate material evaluation"
- **Location:** Sec. II, p. 3
- **Type:** interpretation
- **Tier:** 1, standard microspectroscopy
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 top (schematic) and bottom (maps)
- **References cited for it:** [17]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-04
- **Text (verbatim):** "This XAS not only reveals the distribution of constituent elements and electronic states in principle but also enables the acquisition of information regarding local crystal structures through fingerprint analysis."
- **Location:** Sec. II, p. 3
- **Type:** citation
- **Tier:** 1, textbook
- **Headline:** no
- **Evidence offered in the paper:** Citations to textbooks
- **References cited for it:** [14], [15]
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group B: Data generation (PIONEER)

### B-01
- **Text (verbatim):** "The PIONEER system automates sample handling, vacuum transfer, and scanning X-ray absorption spectroscopy at the BL08U soft X-ray beamline of NanoTerasu"
- **Location:** Abstract; Sec. II, Fig. 2
- **Type:** method
- **Tier:** 2, a new end station
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 photograph; description on p. 3
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-25

### B-02
- **Text (verbatim):** "the main chamber is maintained at a level of vacuum comparable to that of outer space (10-7 Pa)"
- **Location:** Sec. II, p. 3
- **Type:** quantity
- **Tier:** 1, routine UHV value
- **Headline:** no
- **Evidence offered in the paper:** Stated
- **References cited for it:** [14], [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-03
- **Text (verbatim):** "We currently generate micro-beams on the order of micrometers tailored to specific objectives"
- **Location:** Sec. II, pp. 2-3
- **Type:** method
- **Tier:** 2, instrument performance figure
- **Headline:** no
- **Evidence offered in the paper:** No beam profile; Fig. 1 maps with 10 um pixels
- **References cited for it:** [17], [18], [19]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### B-04
- **Text (verbatim):** "Currently, we are able to acquire tens of thousands of data points (approximately 100 spectra) daily using fully automatic operations"
- **Location:** Sec. II, pp. 3-4
- **Type:** quantity
- **Tier:** 2, throughput figure for a new system
- **Headline:** no
- **Evidence offered in the paper:** Stated only
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-18, P-25

### B-05
- **Text (verbatim):** "systematically generating large volumes of spatially resolved spectral data"
- **Location:** Abstract, sentence 4
- **Type:** observation
- **Tier:** 2, performance claim for a new system
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1 maps; the rate on pp. 3-4
- **Depends on:** B-01, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-25

### B-06
- **Text (verbatim):** "We developed a system to automate these X-ray absorption spectroscopy (XAS) experiments, enabling the unstaffed acquisition of large volumes of high-quality data."
- **Location:** Sec. I, p. 2
- **Type:** method
- **Tier:** 2, performance claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 spectra
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19, P-25

### B-07
- **Text (verbatim):** "precise robotic movements ensure high task reproducibility"
- **Location:** Sec. IV, p. 6
- **Type:** interpretation
- **Tier:** 2, performance claim
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **References cited for it:** [35], [36]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-25

### B-08
- **Text (verbatim):** "Figure 1 bottom panel also shows spatially resolved B K edge and N K edge XAS spectra of cubic boron nitride (c-BN) acquired at different measurement positions."
- **Location:** Sec. II, p. 3; Fig. 1
- **Type:** observation
- **Tier:** 1, routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 bottom
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-20

## Group C: Data accumulation (ARIM-mdx and OMNES)

### C-01
- **Text (verbatim):** "Measurement and analysis files are stored in the cloud-based ARIM-mdx data system, while OMNES manages metadata describing samples, preparation procedures, measurement conditions, instrument settings, data locations, and analysis histories."
- **Location:** Abstract, sentence 5; Sec. III
- **Type:** method
- **Tier:** 1, description of data infrastructure
- **Headline:** yes
- **Evidence offered in the paper:** Description; Fig. 3 schematic
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2

### C-02
- **Text (verbatim):** "Tabular and JavaScript Object Notation formats are used according to the metadata structure, with numerical values stored separately from units to facilitate machine processing."
- **Location:** Abstract, sentence 6; Sec. III
- **Type:** method
- **Tier:** 1, standard data practice
- **Headline:** no
- **Evidence offered in the paper:** JSON example, pp. 4-5
- **References cited for it:** [23], [24], [25]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-16

### C-03
- **Text (verbatim):** "OMNES organizes these records based on causal relationships among experimental and analytical processes, linking samples, measurements, raw data, processed data, and analysis results through a relational data model and visualizing their relationships as a graph."
- **Location:** Abstract, sentence 7; Sec. III
- **Type:** method
- **Tier:** 2, the central data-model claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 schematic; description p. 5
- **References cited for it:** [27]-[30]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-16

### C-04
- **Text (verbatim):** "a graph structure expressed as node A → node B can be understood to mean that the data stored in node A is “transformed” into the data stored in node B by the operation contained in the edge"
- **Location:** Sec. III, p. 5
- **Type:** model
- **Tier:** 1, a stated modelling rule
- **Headline:** no
- **Evidence offered in the paper:** Rule stated; Fig. 3
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-05
- **Text (verbatim):** "This causality-based organization preserves experimental and analytical provenance and clarifies how each result was derived from the preceding processes and data."
- **Location:** Abstract, sentence 8; Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 2, the claimed benefit of the data model
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; statement on p. 6
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### C-06
- **Text (verbatim):** "a key advantage is the ability to provide a unified structure even if the underlying raw data formats are not standardized"
- **Location:** Sec. III, p. 5
- **Type:** method
- **Tier:** 1, standard property of metadata layers
- **Headline:** no
- **Evidence offered in the paper:** Argument
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-07
- **Text (verbatim):** "OMNES, which transforms experimental records into a database, can serve as a foundation for data storage that satisfies the FAIR principles."
- **Location:** Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 1, hedged statement of potential
- **Headline:** no
- **Evidence offered in the paper:** Argument
- **References cited for it:** [31], [32]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-24

## Group D: Data utilization (machine learning)

### D-01
- **Text (verbatim):** "The accumulated spectra can subsequently be processed using machine-learning methods, including dimensionality reduction and materials classification, and the resulting data can be registered back into OMNES."
- **Location:** Abstract, sentence 9; Sec. IV, p. 7
- **Type:** method
- **Tier:** 1, capability statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5; statement p. 7
- **References cited for it:** [37]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-22

### D-02
- **Text (verbatim):** "Previously reported machine-learning analysis of boron nitride XAS spectra is presented as an example of the analytical workflow that can be applied to data acquired at the beamline."
- **Location:** Abstract, sentence 10
- **Type:** citation
- **Tier:** 1, statement about what is shown
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, reproduced from [37]
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17

### D-03
- **Text (verbatim):** "the uniform manifold approximation and projection machine-learning analysis (Figure 4(d)) clearly distinguishes between BN crystal structures (h-BN, c-BN, and w-BN)"
- **Location:** Sec. IV, p. 6
- **Type:** citation
- **Tier:** 2, result taken from a prior study
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### D-04
- **Text (verbatim):** "the analysis further classifies samples into monolayers and bulk crystals, demonstrating that information regarding film thickness has also been obtained"
- **Location:** Sec. IV, p. 6
- **Type:** interpretation
- **Tier:** 2, structural inference from spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d (calculated)
- **References cited for it:** [37]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-21

### D-05
- **Text (verbatim):** "When the PIONEER system was used to perform actual XAS on the h-BN, c-BN, and w-BN samples, the clusters for the experimental data agreed well with those of the calculated data for the corresponding crystal structures (Figure 5)."
- **Location:** Sec. IV, p. 6; Fig. 5 caption
- **Type:** observation
- **Tier:** 2, the only link from the instrument to the analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 stars
- **References cited for it:** [37]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-7, P-8, P-14, P-17, P-18, P-22

### D-06
- **Text (verbatim):** "In other words, this automated machine-learning analysis can be used for material identification."
- **Location:** Sec. IV, p. 6
- **Type:** interpretation
- **Tier:** 2, applied capability
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [37]
- **Depends on:** D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-9, P-18, P-22

### D-07
- **Text (verbatim):** "Hence, synthesized or unknown samples can be evaluated with high throughput, thereby accelerating the pace of research."
- **Location:** Sec. IV, p. 6
- **Type:** significance
- **Tier:** 2, extrapolation
- **Headline:** no
- **Evidence offered in the paper:** Follows from D-06
- **Depends on:** D-06, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-23, P-25

### D-08
- **Text (verbatim):** "By contrast, if experimental data points fall outside the classification of existing substances, it signifies the discovery of a new substance"
- **Location:** Sec. IV, p. 6
- **Type:** interpretation
- **Tier:** 3, would be a discovery criterion
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-23

## Group E: Framework and significance

### E-01
- **Text (verbatim):** "we present a data-centric research framework that integrates the Process Informatics OperaNdo Experiment for Electronic Research (PIONEER) system, the Open Materials-data Network Entry System (OMNES), and machine-learning analysis"
- **Location:** Abstract, sentence 3
- **Type:** method
- **Tier:** 2, the headline contribution
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-5
- **Depends on:** B-01, C-01, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### E-02
- **Text (verbatim):** "this framework provides a practical foundation for efficient spectral-data utilization and future AI-assisted experimental planning in materials research"
- **Location:** Abstract, last sentence
- **Type:** significance
- **Tier:** 2, implication
- **Headline:** yes
- **Evidence offered in the paper:** The whole paper
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-03
- **Text (verbatim):** "By integrating this with automated analysis using machine learning, we have pioneered a new approach to material characterization."
- **Location:** Sec. I, p. 2
- **Type:** significance
- **Tier:** 2, priority claim
- **Headline:** no
- **Evidence offered in the paper:** None comparative
- **References cited for it:** [37]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-04
- **Text (verbatim):** "The seamless integration of AI and robots into research environments where data are generated, stored, and utilized not only significantly boosts research efficiency"
- **Location:** Sec. V, p. 7
- **Type:** significance
- **Tier:** 2, quantitative benefit without numbers
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### E-05
- **Text (verbatim):** "but also enables AI to provide researchers with new insights through methods such as the machine-learning analysis of large amounts of data"
- **Location:** Sec. V, p. 7
- **Type:** significance
- **Tier:** 2, claimed benefit
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Artificial intelligence (AI) is rapidly..." | A-01 |
| Abstract 2: "High-throughput synchrotron..." | A-02 |
| Abstract 3: "Here, we present..." | E-01 |
| Abstract 4: "The PIONEER system automates..." | B-01, B-05 |
| Abstract 5: "Measurement and analysis files..." | C-01 |
| Abstract 6: "Tabular and JavaScript..." | C-02 |
| Abstract 7: "OMNES organizes..." | C-03 |
| Abstract 8: "This causality-based..." | C-05 |
| Abstract 9: "The accumulated spectra..." | D-01 |
| Abstract 10: "Previously reported..." | D-02 |
| Abstract 11: "By combining..." | E-02 |
| Conclusion 1: "Reliable, high-quality data are essential..." | A-01 |
| Conclusion 2: "The seamless integration..." | E-04, E-05 |
| Conclusion 3: "In future, the collaboration..." | E-02 (forward-looking expectation, not judged separately) |

## Reading list for Phase 4

[37] (high; sole support for the ML results and Fig. 5 comparison); [16], [26], [32] (medium).
