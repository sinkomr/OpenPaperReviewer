# Phase 2: Claims registry

## Group A: Context and cited background

### A-01
- **Text (verbatim):** "Self-driving laboratories can now synthesize materials faster than they can be characterized."
- **Location:** Abstract; §1
- **Type:** citation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** cited [7-10]
- **References cited for it:** [7], [8], [9], [10]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "each implementation is built around the microscope interface of one manufacturer, so a workflow developed in one laboratory can rarely be reused on an instrument from another."
- **Location:** §1, p.2
- **Type:** comparison
- **Tier:** 2, new result within established practice
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [11]-[17]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "open-source language models now trail the best commercial models by only a few months"
- **Location:** §1, p.2
- **Type:** citation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [28], [29]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "Converting vendor files afterwards, as pynxtools-em does, requires information to be added by hand from an electronic laboratory notebook, because parts of the instrument state are missing from the vendor output"
- **Location:** §1, p.3
- **Type:** citation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** cited; Fig. 1
- **References cited for it:** [34], [35]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "ADAM (Autonomous Decision-Making Agent for Material Experimentation) 25 limits hallucinations through a multi-agent framework with a model context protocol (MCP) server that offers a restricted set of safe microscope controls"
- **Location:** §1, p.2
- **Type:** citation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [25]
- **Supplementary material:** not needed

## Group B: Architecture and cross-vendor control

### B-01
- **Text (verbatim):** "an open platform that controls JEOL and Thermo Fisher Scientific microscopes through a single generalized API, using only a small server on the microscope computer"
- **Location:** Abstract; §2.1
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2, Fig. 3
- **References cited for it:** [40]
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "Before an experiment starts, NIMBUS checks that the instrument provides the capabilities it needs"
- **Location:** Abstract; §2.1
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** yes
- **Evidence offered in the paper:** description; Fig. 2
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "Since the experimental workflows never call vendor-specific code, NIMBUS can be extended to new instruments without changing the workflows."
- **Location:** §2.1, p.3
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** no
- **Evidence offered in the paper:** description
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "The client then compares this declaration with the gun type read from the instrument and refuses the connection if they do not match, since a mislabeled session would write subtly wrong metadata"
- **Location:** §2.1, p.4
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** description
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "On the Talos microscope at Stanford, X-EDS acquired through TIA returns spectra with no counts, while the same detector records correctly through AutoScript."
- **Location:** §2.1, p.4
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "NIMBUS is currently deployed on four microscopes at three institutions"
- **Location:** §4.1; conclusion
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted; data from two shown
- **Supplementary material:** not needed

## Group C: Guardrails

### C-01
- **Text (verbatim):** "instrument-specific guardrails protect the microscope during unattended operation"
- **Location:** Abstract; §2.2; conclusion
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** yes
- **Evidence offered in the paper:** rules described in §2.2
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "NIMBUS does not change the state of the column as a hidden side effect of an acquisition."
- **Location:** §2.2, p.5
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** description; §5
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "The server therefore hands control to one client and refuses commands from others with a message that the instrument is busy. Control is renewed at the start and end of every command"
- **Location:** §2.2, p.5
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** description
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "Every experiment runs inside a context that carries out the cleanup steps registered during the run, such as stopping a live scan or closing the data store, whether the run finishes, stops on an error or is interrupted by the user."
- **Location:** §2.2, p.5
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** description
- **Supplementary material:** not needed

## Group D: Correlative acquisition

### D-01
- **Text (verbatim):** "The same code runs a correlated imaging, X-ray spectroscopy and diffraction workflow on microscopes from two different vendors"
- **Location:** Abstract; §3; §3.1
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; §3.1
- **Depends on:** B-01
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "we performed this workflow on a MAG*I*CAL standard, producing four NXem archives (survey, point spectrum, elemental map and diffraction) over 59 minutes"
- **Location:** §3.1, p.5
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a-d
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "On the ThemIS, the data were acquired through the NIMBUS API from a jupyter-notebook, and the NXem archives were assembled after the session using the NIMBUS record format."
- **Location:** §3.1, p.6
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** stated
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "showing Si Kα with Ge Lα and Ge Kα."
- **Location:** Fig. 3 caption; Fig. 5
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3b,f, 5b
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "Elemental maps (128 × 128 and 64 × 64) integrated over the Ge Lα and Kα windows, resolving the individual Ge-bearing layers."
- **Location:** Fig. 3 caption
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c,g
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "the box marks the mapped region and the crosshair the point-spectrum position, both placed from coordinates recorded in the corresponding archives."
- **Location:** Fig. 3 caption
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,e; Fig. 5a,c
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "A 128 × 128 pixel elemental map over a 625 nm field."
- **Location:** §3.1, p.5; Fig. 3
- **Type:** quantity
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 scale bars
- **Supplementary material:** not needed

### D-08
- **Text (verbatim):** "It then acquires a point spectrum at each position, an elemental map of the region, and diffraction patterns at the spectrum positions without further input."
- **Location:** §3.1, p.5
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d,h
- **Supplementary material:** not needed

## Group E: Tomography

### E-01
- **Text (verbatim):** "and drives an unattended electron tomography acquisition."
- **Location:** Abstract; §3.2
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; §3.2
- **References cited for it:** [41]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "the 29 projections from −70◦ to +70◦ in 5◦ steps were acquired without operator intervention"
- **Location:** §3.2, p.7
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "the effective tilt range used for the reconstruction is −65◦ to 65◦ with 27 projections."
- **Location:** §3.2, p.7
- **Type:** quantity
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** stated
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "reconstructed using an automatic-differentiation reconstruction algorithm to compensate for the missing wedge artifact"
- **Location:** §3.2, p.7; Fig. 4d
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **References cited for it:** [44]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "We have also implemented a Bayesian optimization routine 18 for dose-efficient auto-focusing."
- **Location:** §3.2, p.7; Fig. 4b
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [18]
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "Existing automated tomography packages 12 and vendor-supplied routines automate this workflow, but their steps are implemented within each package and cannot easily be modified or reused in other experiments."
- **Location:** §3.2, p.6
- **Type:** comparison
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [12]
- **Supplementary material:** not needed

## Group F: Record and data layer

### F-01
- **Text (verbatim):** "In the experiments undertaken using the NIMBUS platform, each acquisition is written directly to a community-standard NXem record."
- **Location:** Abstract; §1; §5; conclusion
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** yes
- **Evidence offered in the paper:** §3.1, §3.2, Fig. 5
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "These records include an explicit list of what the instrument could not report."
- **Location:** Abstract; §4.2
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5e
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "Before each signal is acquired (Fig. 5a,b), a single query returns the current state"
- **Location:** §4.2, p.9
- **Type:** method
- **Tier:** 2, new result within established practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "Therefore, the measuring institute and the instrument location are recorded separately in every archive."
- **Location:** §4.1, p.8
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c,e
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "NXem has no field for it, yet without it a recorded camera length cannot be interpreted."
- **Location:** §4.2, p.9
- **Type:** citation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [32]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "The shape of the experiment workflow definition in the automated electron microscopy therefore rules HDF5 out as a live container."
- **Location:** §4.3, p.10
- **Type:** interpretation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** argument from SWMR
- **Supplementary material:** not needed

### F-07
- **Text (verbatim):** "The Zarr chunks are independent objects, so an interrupted write affects at most the chunk being written"
- **Location:** §4.3, p.10
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### F-08
- **Text (verbatim):** "Packaging is also repeatable and produces the same file each time."
- **Location:** §4.3, p.10
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### F-09
- **Text (verbatim):** "The archives are nevertheless identical in structure at all three sites"
- **Location:** §4.1, p.8
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### F-10
- **Text (verbatim):** "An interrupted run can also be resumed from its own store, continuing in the same run and under the same identifier"
- **Location:** §4.3, p.11; conclusion
- **Type:** method
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### F-11
- **Text (verbatim):** "The element germanium appears only in the measured spectrum, so declared composition and measured evidence are kept apart."
- **Location:** Fig. 5 caption
- **Type:** observation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b,c
- **Supplementary material:** not needed

## Group G: Significance

### G-01
- **Text (verbatim):** "NIMBUS provides a common foundation for automated electron microscopy in which every measurement leaves an interpretable record and a unified basis on which agentic control can be built."
- **Location:** Abstract; §5; conclusion
- **Type:** significance
- **Tier:** 2, new result within established practice
- **Headline:** yes
- **Evidence offered in the paper:** the demonstrations of §3-4
- **Depends on:** F-01
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "our testing showed that this can create the failures it is meant to prevent."
- **Location:** §5, p.11
- **Type:** interpretation
- **Tier:** 1, routine description or observation
- **Headline:** no
- **Evidence offered in the paper:** two anecdotes
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Self-driving laboratories…" | A-01 |
| Abstract 2: "Transmission electron microscopy is…" | background, no separate claim |
| Abstract 3: "Each vendor exposes…" | A-02, A-04 |
| Abstract 4: "Here we present NIMBUS…" | B-01 |
| Abstract 5: "Before an experiment starts…" | B-02, C-01 |
| Abstract 6: "In the experiments undertaken…" | F-01 |
| Abstract 7: "These records include…" | F-02 |
| Abstract 8: "The same code runs…" | D-01, E-01 |
| Abstract 9: "NIMBUS provides a common foundation…" | G-01 |
| Conclusion: "We have presented NIMBUS…" | B-01 |
| Conclusion: "A small server…" | B-01, D-01 |
| Conclusion: "Instrument-specific guardrails reject…" | C-01 |
| Conclusion: "Each acquisition is recorded…" | F-01, F-02, F-10 |
| Conclusion: "NIMBUS is currently deployed…" | B-06 |
| Conclusion: "By separating how…" | G-01 |

## Reading list

References 32 (NXem), 41/47 and the v2.0.0 archive (code and data), 7, 25, 29, 34, 44.
