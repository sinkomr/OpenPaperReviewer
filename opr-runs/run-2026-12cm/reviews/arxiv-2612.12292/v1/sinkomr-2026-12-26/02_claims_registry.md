# 02 Claims registry

## Group A: Platform and data pipeline

### A-01
- **Text (verbatim):** "we develop an agentic chemical vapor deposition (CVD) platform combining a two-zone reactor, automated temperature and gas-flow control, in situ optical microscopy, and Raman spectroscopy"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, instrument description
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1, Methods
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-02
- **Text (verbatim):** "Shared graphical and programmatic interfaces provide human operators and AI agents with access to instrumentation functions and experimental data"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, agent access to instrument control is the new element
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1c schematic; Supplemental Video 2; code repository
- **References cited for it:** [23]
- **Supplementary material:** partly needed, videos not available
- **Checklist items:** P-2, P-9

### A-03
- **Text (verbatim):** "automated recipes and timestamped records link growth conditions with multimodal observations"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, data-logging function
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c,d; Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-04
- **Text (verbatim):** "The system records measured zone temperatures and mass-flow rates alongside their corresponding setpoints, system state, and video-frame timestamps"
- **Location:** p. 9, Fig. 2c
- **Type:** method
- **Tier:** 1, routine logging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "the recipe, process log, frame timestamps, encoded video, and user-defined metadata are automatically consolidated into a hierarchical HDF5 archive"
- **Location:** p. 9
- **Type:** method
- **Tier:** 1, routine software function
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "There is an additional autofocus worker which constantly adjusts the microscope objective position to keep the sample in focus to account for thermal drift"
- **Location:** p. 9
- **Type:** method
- **Tier:** 1, routine function
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "Supplemental Video 2 shows an example of agentic CVD operation, demonstrating how the agent interprets user requests, reads prior data, runs the system, monitors progress, catches errors"
- **Location:** p. 9
- **Type:** method
- **Tier:** 2, agent-run synthesis
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Video 2
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-9

### A-08
- **Text (verbatim):** "A robotic arm is included to support repeatable placement of the precursor and substrate"
- **Location:** p. 7
- **Type:** method
- **Tier:** 1, routine automation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; Supplemental Video 1
- **Supplementary material:** fully needed, not available

### A-09
- **Text (verbatim):** "This architecture supports reproducible execution of predefined workflows and flexible, expert-directed investigations"
- **Location:** Conclusion
- **Type:** significance
- **Tier:** 2, reproducibility is a performance claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2; no repeat run
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-10
- **Text (verbatim):** "The data that support the findings of this study are provided as supplemental videos."
- **Location:** Data Availability
- **Type:** method
- **Tier:** 1, availability statement
- **Headline:** no
- **Evidence offered in the paper:** none in the arXiv record
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1

### A-11
- **Text (verbatim):** "The target temperatures were held for 2 min"
- **Location:** Methods, p. 21
- **Type:** method
- **Tier:** 1, recipe parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group B: Segmentation and growth kinetics

### B-01
- **Text (verbatim):** "an AI agent develops and executes an image segmentation workflow in response to an expert-defined request, enabling quantitative measurement of coverage and growth kinetics"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, useful but established classical image processing, written by an agent
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Figs. S3-S5, Note S1, Methods
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7, P-14

### B-02
- **Text (verbatim):** "The related prompt given to the agent to develop the segmentation code, as well as an abbreviated transcript of the interaction, is given in Supplemental Note S1."
- **Location:** p. 9
- **Type:** method
- **Tier:** 1, documentation statement
- **Headline:** no
- **Evidence offered in the paper:** Note S1
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

### B-03
- **Text (verbatim):** "Segmented masks corresponding to raw optical micrographs in Figure S3."
- **Location:** Fig. S4 caption
- **Type:** observation
- **Tier:** 1, figure content
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-04
- **Text (verbatim):** "The segmented coverage fluctuates between 8.1% and 9.5% through approximately 994 s"
- **Location:** p. 11
- **Type:** quantity
- **Tier:** 1, routine measured range
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-05
- **Text (verbatim):** "reported coverage values and mechanistic interpretation were based only on the segmented data points."
- **Location:** Methods, p. 22; Fig. 3d legend "Real data points"
- **Type:** method
- **Tier:** 2, statement about what the plotted data are
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d, Fig. S5
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-7

### B-06
- **Text (verbatim):** "Because the coverage rate is obtained by differentiation with respect to time, this background does not contribute to the inferred rate of increase in WS2 coverage."
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 2, assumption behind the kinetics
- **Headline:** no
- **Evidence offered in the paper:** argument only
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-07
- **Text (verbatim):** "rises sigmoidally to 22.4% at 1010.7 s before stabilizing around 28.5% at 1030 s"
- **Location:** p. 12
- **Type:** quantity
- **Tier:** 2, measured growth curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d, Fig. S5
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-08
- **Text (verbatim):** "Ex situ Raman of representative WS2 monolayer from the growth experiment in Figure 3."
- **Location:** Fig. S6 caption; also p. 11-12
- **Type:** interpretation
- **Tier:** 2, layer number
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **References cited for it:** [28]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-09
- **Text (verbatim):** "The coverage rate reaches a maximum of approximately 1.14 % s−1 at 1008.3 s before decreasing"
- **Location:** p. 12
- **Type:** quantity
- **Tier:** 2, headline kinetic number of the demonstration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-10
- **Text (verbatim):** "The coverage rate is approximately the lateral growth rate of WS2 monolayers."
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 1, definition of terms
- **Headline:** no
- **Evidence offered in the paper:** none
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-11
- **Text (verbatim):** "triangle and circle approximations were 0.092 µm s-1 and 0.118 µm s-1, respectively"
- **Location:** p. 12
- **Type:** quantity
- **Tier:** 2, derived edge velocity compared with literature
- **Headline:** no
- **Evidence offered in the paper:** component count and mean area
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### B-12
- **Text (verbatim):** "comparable to the typical maximum lateral rate of ~0.075 µm s-1 estimated by operando electron microscopy for salt-assisted WS2 growth at 700 °C"
- **Location:** p. 12
- **Type:** comparison
- **Tier:** 1, order-of-magnitude comparison
- **Headline:** no
- **Evidence offered in the paper:** [11]
- **References cited for it:** [11]
- **Depends on:** B-11
- **Supplementary material:** not needed

### B-13
- **Text (verbatim):** "similar to the reported early WS2 ribbon-width growth rate of 0.092 µm s-1 on quartz"
- **Location:** p. 12
- **Type:** citation
- **Tier:** 1, literature value
- **Headline:** no
- **Evidence offered in the paper:** [24]
- **References cited for it:** [24]
- **Supplementary material:** not needed

### B-14
- **Text (verbatim):** "lower than the reported velocities of 0.24 µm s-1 for alternate-growth–etching CVD25 and 0.50 µm s-1 for K2WS4-mediated CVD26, and substantially below the 45 µm s-1"
- **Location:** p. 12
- **Type:** comparison
- **Tier:** 1, literature values
- **Headline:** no
- **Evidence offered in the paper:** [25]-[27]
- **References cited for it:** [25], [26], [27]
- **Supplementary material:** not needed

### B-15
- **Text (verbatim):** "The segmentation therefore distinguishes three phenomenological intervals within this experiment"
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 1, description of a sigmoid
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d,e
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-16
- **Text (verbatim):** "A concurrent decrease in the number of connected components and increase in their mean area is consistent with domain growth and merging"
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 1, routine reading of the trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-17
- **Text (verbatim):** "To validate the formation of WS2, ex situ Raman spectroscopy was performed using 532 nm excitation. A strong Raman feature was observed near 353 cm-1"
- **Location:** p. 13
- **Type:** observation
- **Tier:** 1, routine identification
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **References cited for it:** [28]
- **Supplementary material:** not needed

### B-18
- **Text (verbatim):** "it relegates the code development of the relatively complex analysis pipeline to the agent, reducing the initial development time significantly"
- **Location:** p. 13
- **Type:** significance
- **Tier:** 2, performance claim
- **Headline:** no
- **Evidence offered in the paper:** none
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group C: Embedding-based screening

### C-01
- **Text (verbatim):** "pretrained DINOv3 embeddings, principal component analysis, and clustering screen a complete growth recording to identify candidate visual-state transitions without manually annotated growth states"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, application of established tools to a CVD video
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [22], [38]
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-18

### C-02
- **Text (verbatim):** "PC1 captured 66.1% of the embedding variance, with the two groups separated primarily along this axis"
- **Location:** p. 14
- **Type:** quantity
- **Tier:** 1, PCA output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "the clusters occupied predominantly contiguous intervals with a dominant transition at 1006 s"
- **Location:** p. 15
- **Type:** observation
- **Tier:** 1, read from the output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "dominant transition at 1006 s, which coincides with the Zone 2 temperature peak (850 °C)"
- **Location:** Fig. 4 caption
- **Type:** interpretation
- **Tier:** 1, timing statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-05
- **Text (verbatim):** "It falls within the period of rapid lateral growth identified independently by segmentation in Figure 3"
- **Location:** p. 15
- **Type:** comparison
- **Tier:** 1, agreement of two analyses of one video
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** C-03
- **Supplementary material:** not needed

### C-06
- **Text (verbatim):** "embeddings derived from the class token, the mean of the patch tokens, and their concatenation yielded equivalent cluster assignments for more than 99.7% of frames"
- **Location:** p. 15
- **Type:** method
- **Tier:** 1, robustness statement
- **Headline:** no
- **Evidence offered in the paper:** not shown
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-07
- **Text (verbatim):** "reducing the need for manual review or growth-state annotation"
- **Location:** p. 15
- **Type:** significance
- **Tier:** 2, utility claim
- **Headline:** no
- **Evidence offered in the paper:** one video
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-18

## Group D: Hot-stage Raman and precursor chemistry

### D-01
- **Text (verbatim):** "an expert-directed temperature-resolved Raman and microscopy study tracks precursor transformations preceding detectable WS2 formation, including a feature assigned to Na2W2O7"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, in situ observation on one spot
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Fig. S8
- **References cited for it:** [41]-[44]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-02
- **Text (verbatim):** "At room temperature, the Raman spectra are mainly dominated by WO3-related vibrational modes."
- **Location:** p. 16
- **Type:** observation
- **Tier:** 1, routine identification
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a,c
- **References cited for it:** [41], [42], [43]
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "no significant optical or spectroscopic changes were observed below 300 °C"
- **Location:** p. 16
- **Type:** observation
- **Tier:** 1, routine heating observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-04
- **Text (verbatim):** "At 700 °C, a sudden change occurs, a new peak appears at approximately 941.7 cm-1"
- **Location:** p. 16
- **Type:** observation
- **Tier:** 1, peak seen in the spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-05
- **Text (verbatim):** "attributed to Na2W2O7, with a concomitant disappearance of WO3.44 This suggests the formation of a sodium ditungstate intermediate phase"
- **Location:** p. 16
- **Type:** interpretation
- **Tier:** 2, phase assignment in an open question
- **Headline:** no
- **Evidence offered in the paper:** one band
- **References cited for it:** [44]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-17

### D-06
- **Text (verbatim):** "reveal an intermediate phase formation before detectable WS2 formation"
- **Location:** Conclusion
- **Type:** interpretation
- **Tier:** 2, the mechanistic finding of the paper
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Fig. S8
- **Depends on:** D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-12

### D-07
- **Text (verbatim):** "As the sulfur source was heated and sulfur vapor reached the growth region, the intermediate precursor underwent further transformation."
- **Location:** p. 16
- **Type:** interpretation
- **Tier:** 2, reaction pathway
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, S8
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6

### D-08
- **Text (verbatim):** "At the highest growth temperature, characteristic WS2 Raman features appeared near ~353 and ~421 cm-1"
- **Location:** p. 16-17
- **Type:** quantity
- **Tier:** 1, peak positions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **References cited for it:** [45]
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-15

### D-09
- **Text (verbatim):** "At 700 °C, the precursor begins to shrink and change in contrast, coinciding with the appearance of the Na2W2O7-related"
- **Location:** p. 17-18
- **Type:** observation
- **Tier:** 1, seen in micrographs
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed

### D-10
- **Text (verbatim):** "After sulfur exposure at 800 °C, residual precursor material and newly formed WS2 flakes coexist"
- **Location:** p. 18, Fig. S7
- **Type:** observation
- **Tier:** 1, micrograph with Raman identification of WS2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7, Fig. 5a
- **Supplementary material:** not needed

### D-11
- **Text (verbatim):** "the observed transition temperatures provide useful mechanistic markers"
- **Location:** p. 18
- **Type:** significance
- **Tier:** 2, use as transferable markers
- **Headline:** no
- **Evidence offered in the paper:** one run
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

## Group E: Context, scope and significance

### E-01
- **Text (verbatim):** "both Na2WO4 and Na2W2O7 have been implicated in salt-assisted WS2 growth, and it is not established which phase forms or at what temperature relative to sulfurization"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 1, statement of the open question
- **Headline:** no
- **Evidence offered in the paper:** [9]
- **References cited for it:** [9]; p. 16: [9], [40]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "in situ studies of 2D Czochralski growth identified liquid Na2Mo2O7 during MoS2 formation"
- **Location:** p. 16
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** [10]
- **References cited for it:** [10], [39]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "The present work therefore demonstrates automated experimental execution and AI-assisted analysis rather than fully autonomous mechanism discovery."
- **Location:** Conclusion
- **Type:** significance
- **Tier:** 1, scope statement
- **Headline:** no
- **Evidence offered in the paper:** whole paper
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-04
- **Text (verbatim):** "Together, these demonstrations establish an integrated platform for human-AI collaborative studies of 2D material growth."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, summary claim of the paper
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-5
- **Depends on:** A-01, A-02, B-01, C-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Human–AI collaboration in materials synthesis requires…" (motivation) | none (background) |
| Abstract 2: "Here, we develop an agentic…" | A-01 |
| Abstract 3: "Shared graphical and programmatic…" | A-02, A-03 |
| Abstract 4: "Three complementary workflows…" | B-01, C-01, D-01 |
| Abstract 5: "First, an AI agent…" | B-01 |
| Abstract 6: "Second, pretrained DINOv3…" | C-01 |
| Abstract 7: "Third, an expert-directed…" | D-01 |
| Abstract 8: "Together, these demonstrations…" | E-04 |
| Abstract 9: "The platform currently combines…" | E-03 |
| Conclusion: "We have developed…" | A-01, A-02 |
| Conclusion: "Automated recipes coordinate…" | A-03 |
| Conclusion: "This architecture supports…" | A-09 |
| Conclusion: "The WS2 demonstrations illustrate…" | E-04 |
| Conclusion: "An AI agent develops…" | B-01 |
| Conclusion: "Pretrained video embeddings…" | C-01 |
| Conclusion: "In a separate human-directed study…" | D-01, D-06 |
| Conclusion: "This study illustrates…" | D-01, E-03 |
| Conclusion: "The present work therefore…" | E-03 |
| Conclusion: "Experts currently formulate…" and "These capabilities…", "Further validation…", "The platform thus establishes…" (roles and outlook) | E-03, E-04 |

## Reading list for Phase 4

Refs. 44, 9, 40, 11 (high); 24-28, 10, 41-43 (main outside support). Added for the review: Huang et al. 2016 and Lee et al. 2026 (hot WS2 Raman), Taha and Hanbury 2015 (segmentation benchmark).
