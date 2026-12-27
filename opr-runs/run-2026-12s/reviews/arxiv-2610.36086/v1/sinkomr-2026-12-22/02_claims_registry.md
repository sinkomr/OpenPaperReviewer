# Claims registry

## Group A: Dataset content and release

### A-01
- **Text (verbatim):** "We introduce STEM-Bank-26, a 929 GB open dataset of 37,921 STEM images"
- **Location:** Abstract; Table 1
- **Type:** quantity
- **Tier:** 2, new result of a dataset paper
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3, Table 1, Fig. 2
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "spans 1,095 material samples across 1,499 sessions"
- **Location:** Abstract; Sec. 3
- **Type:** quantity
- **Tier:** 2, new result of a dataset paper
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3, A.3, A.4
- **Depends on:** B-01
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "includes energy-dispersive spectroscopy (EDS) or electron-energy loss spectroscopy (EELS) data for 65.5% of sessions"
- **Location:** Abstract; Table 3
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** yes
- **Evidence offered in the paper:** Table 3
- **Depends on:** B-01
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "The dataset is comprised of 37,921 STEM images, 4,996 EDS spectrum images and 7,707 EELS spectrum images"
- **Location:** Sec. 3; Table 1
- **Type:** quantity
- **Tier:** 2, new result of a dataset paper
- **Headline:** yes
- **Evidence offered in the paper:** Table 1, Table 2, Fig. 2
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "The full dataset and codebase is available at https://huggingface.co/buckets/ghollyer/STEM-Bank-26 and at the Materials Data Facility"
- **Location:** Sec. 5
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** yes
- **Evidence offered in the paper:** URLs
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "provide tools for building similar datasets from archival data"
- **Location:** Abstract; Sec. 1; Sec. 3
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3, Sec. 5
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "Files retain the metadata available at time of acquisition including stage position, timestamp, magnification, dwell time, camera length, calibrated intensity and spectroscopy parameters."
- **Location:** Sec. 2
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** A.4
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "40 randomly sampled ADF-STEM images"
- **Location:** Fig. A.1 caption, p.8
- **Type:** observation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. A.1
- **Supplementary material:** not needed

### A-09
- **Text (verbatim):** "STEM images are predominantly of dimension 1024x1024 (90.8%) with 512x512 (6.1%) and 2048x2048 (0.97%)"
- **Location:** Sec. 3, p.4
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-10
- **Text (verbatim):** "63.9% of spectrum images contain between 10^3 and 10^4 pixels."
- **Location:** Sec. 3, p.4
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Depends on:** A-04
- **Supplementary material:** not needed

### A-11
- **Text (verbatim):** "For all SI, a survey STEM image used to specify the collection area is saved."
- **Location:** Sec. 3, p.4
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-12
- **Text (verbatim):** "Building databases for the full 929 GB dataset took approximately 45 minutes on a consumer laptop."
- **Location:** Sec. 3, p.5
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-13
- **Text (verbatim):** "a large dataset of STEM images and spectra collected on an aberration-corrected analytical STEM over a period of five years"
- **Location:** Sec. 4
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2, Fig. A.1
- **Supplementary material:** not needed

## Group B: Metadata processing and statistics

### B-01
- **Text (verbatim):** "Sessions are determined based on unique sample-day pairs."
- **Location:** Sec. 2, p.3
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. A.3
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "We extract microscope control trajectories by comparing metadata between sequential images"
- **Location:** Abstract; Sec. 2; Sec. 4
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 2, Table 2, Fig. 2e
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "A set of 100 randomly chosen samples with 214 inferred element labels was audited and the element label F1 score was calculated at 93.3%"
- **Location:** Sec. 3; Table A.1
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Table A.1
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "Recall, precision and F1 scores were computed at both the element label and sample level."
- **Location:** Appendix A.2, p.9
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Table A.1
- **Depends on:** B-03
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "Images per session 1499 0 27.85 13 516"
- **Location:** Table 2
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "39.43% of sessions having <10 images, 57.57% between 10 and 100 images and 3.00% having >100 images"
- **Location:** Sec. 3, p.4
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed

### B-07
- **Text (verbatim):** "their contribution to the dataset is minor with just 80 such sessions (5.34%)"
- **Location:** Sec. 3, p.4
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** text
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "Transitions per trajectory 3191 0 13.12 6 515"
- **Location:** Table 2
- **Type:** quantity
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e
- **Supplementary material:** not needed

### B-09
- **Text (verbatim):** "The dataset is predominantly comprised of heterogeneous catalyst and lithium ion battery samples"
- **Location:** Sec. 3, p.4
- **Type:** observation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. A.2, Fig. A.1
- **Supplementary material:** not needed

## Group C: Scope and interpretation

### C-01
- **Text (verbatim):** "trajectories are "snapshots" of microscope state and do not capture the live search scans or full operator inputs between them"
- **Location:** Sec. 3, p.4
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "lens parameters for the microscope and aberration corrector are not present in metadata from this period"
- **Location:** Sec. 3, p.4
- **Type:** method
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** A.4
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "These trajectories contain the context for choosing to acquire an SI in a particular area and the settings used for acquisition."
- **Location:** Sec. 4
- **Type:** interpretation
- **Tier:** 2, new result of a dataset paper
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Depends on:** B-02
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "reconstructing partial trajectories from these datasets is the only feasible way of building a large trajectory corpus in the near term"
- **Location:** Sec. 1
- **Type:** interpretation
- **Tier:** 2, new result of a dataset paper
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "Metadata analysis shows wide coverage of samples, elements, magnification, session length and target energy-loss."
- **Location:** Sec. 4
- **Type:** interpretation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Fig. A.2
- **Supplementary material:** not needed

### C-06
- **Text (verbatim):** "EDS and EELS data are used to map copper and platinum morphology, analyze the oxidation state of copper and estimate the elemental composition."
- **Location:** Fig. 1 caption
- **Type:** observation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed

## Group D: Prior work and significance

### D-01
- **Text (verbatim):** "To our knowledge, this is the largest openly available dataset that integrates experimental STEM, EDS and EELS data across a broad distribution of samples and sessions."
- **Location:** Abstract; Sec. 1.1; Sec. 4
- **Type:** significance
- **Tier:** 2, new result of a dataset paper
- **Headline:** yes
- **Evidence offered in the paper:** Table 1
- **References cited for it:** Ede 2020; Channing 2026; Sytwu 2023; Ewels 2016
- **Depends on:** A-01, A-04, A-05
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "Despite its utility, few datasets spanning multiple years of data have been published."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Sec. 1
- **References cited for it:** Ivanova 2025; Kalinin 2026
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "These collections demonstrate the utility of large-scale experimental microscopy data for machine learning but do not contain spectroscopic data."
- **Location:** Sec. 1.1
- **Type:** citation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **References cited for it:** Ede 2020; Sytwu 2023; Channing 2026
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "Comparable session/sample/trajectory counts for these datasets cannot be calculated due to their partial metadata."
- **Location:** Sec. 1.1
- **Type:** citation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** Channing 2026
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "For EDS and EELS the number of spectrum images and unique samples exceeds that of current public databases but has a narrower elemental coverage"
- **Location:** Sec. 3, p.4
- **Type:** comparison
- **Tier:** 2, new result of a dataset paper
- **Headline:** no
- **Evidence offered in the paper:** Table 1, Fig. A.2
- **References cited for it:** Ewels 2016; Ahn and Krivanek 1983
- **Depends on:** A-04
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "Existing automation efforts have focused on purpose-trained models for a specific task or are confined to text-only assistants rather than creating generalist models with vision capabilities"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** Wall 2026
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "Several recent commentaries have identified a tendency to only publish small subsets of collected microscopy data"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, routine descriptive or method statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** Ivanova 2025; Kalinin 2026
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Scanning transmission electron microscopy (STEM) is..." | background, no claim of this paper |
| Abstract 2: "It integrates multiple signal sources..." | background, no claim of this paper |
| Abstract 3: "Despite its utility..." | D-02 |
| Abstract 4: "We introduce STEM-Bank-26..." | A-01, A-02, A-03 |
| Abstract 5: "We extract microscope control trajectories..." | B-02, A-06 |
| Abstract 6: "To our knowledge..." | D-01 |
| Sec. 4, 1: "We introduce a large dataset..." | A-13 |
| Sec. 4, 2: "Metadata analysis shows wide coverage..." | C-05 |
| Sec. 4, 3: "Microscope control trajectories are produced..." | B-02 |
| Sec. 4, 4: "These trajectories contain the context..." | C-03 |
| Sec. 4, 5: "Statistical analysis shows..." | B-06, A-03 |
| Sec. 4, 6: "To our knowledge..." | D-01 |

## Reading list

Ede 2020, Channing 2026, Sytwu 2023, Ewels 2016 (comparisons behind D-01); Wall 2026, Ivanova 2025 (Sec. 1 statements).
