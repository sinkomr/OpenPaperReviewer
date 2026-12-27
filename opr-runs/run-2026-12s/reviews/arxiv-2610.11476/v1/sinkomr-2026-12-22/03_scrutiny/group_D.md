# Phase 3: Group D, Data utilization (machine learning)

### D-01: Spectra can be processed and registered

**Claim (verbatim).** "The accumulated spectra can subsequently be processed using machine-learning methods, including dimensionality reduction and materials classification, and the resulting data can be registered back into OMNES." (Abstract, sentence 9; Sec. IV, p. 7)

**Internal evidence.** p. 7 states that analysis outputs are stored in OMNES; no example record is shown.

**Literature.** Ref. [37] applies dimensionality reduction to BN B K-edge spectra, including three measured ones [C-001].

**Alternatives.** Not applicable to a capability statement.

**Standard practice.** An example of a registered analysis record would make it checkable.

**Strongest reading.** The claim as written, as a capability.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 7; C-001
- **Summary:** A modest capability statement; processing is shown in ref. [37], registration only described.

### D-02: Published analysis as example workflow

**Claim (verbatim).** "Previously reported machine-learning analysis of boron nitride XAS spectra is presented as an example of the analytical workflow that can be applied to data acquired at the beamline." (Abstract, sentence 10)

**Internal evidence.** Fig. 4 is labelled as reproduced from [37] under CC BY 4.0. The body and Fig. 5 go further than this sentence (D-06).

**Literature.** Ref. [37] Fig. 3 is the four-panel embedding reproduced here and states PC1 plus PC2 = 66.6 %, matching 42.8 + 23.8 [C-001].

**Alternatives.** None.

**Standard practice.** Credit and licence are given.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001
- **Summary:** Ref. [37] contains the analysis and is credited.

### D-03: UMAP separates BN structures

**Claim (verbatim).** "the uniform manifold approximation and projection machine-learning analysis (Figure 4(d)) clearly distinguishes between BN crystal structures (h-BN, c-BN, and w-BN)" (Sec. IV, p. 6)

**Internal evidence.** Fig. 4d shows the four classes well separated. The spectra are calculated (stated on p. 6). Robustness to UMAP hyperparameters is not shown.

**Literature.** Ref. [37]: 68 calculated spectra, UMAP with n_neighbors = 15 and min_dist = 0.1 [C-001].

**Alternatives.** Separation in a UMAP plot can depend on hyperparameters; for calculated spectra with distinct shapes this is a minor concern.

**Standard practice.** A hyperparameter scan (optional here).

**Strongest reading.** The claim as written, for calculated spectra.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-001
- **Summary:** Shown for 68 calculated spectra in ref. [37].

### D-04: Film thickness information obtained

**Claim (verbatim).** "the analysis further classifies samples into monolayers and bulk crystals, demonstrating that information regarding film thickness has also been obtained" (Sec. IV, p. 6)

**Internal evidence.** The distinction is between two calculated models, monolayer and bulk. No intermediate thickness and no measured monolayer spectrum appears in Fig. 5.

**Literature.** Ref. [37] built the monolayer by removing a layer from bulk and separates the two classes [C-001].

**Alternatives.** Differences could also arise from incidence angle or substrate in real films, which the calculation does not address.

**Standard practice.** Measured spectra of films of known thickness.

**Strongest reading.** Calculated monolayer and bulk h-BN spectra are separable; thickness in general is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 5; C-001
- **Would settle it:** Measured B K spectra of monolayer and few-layer h-BN projected into the same space.
- **Summary:** Only a calculated monolayer-versus-bulk distinction; no thickness series or measured monolayer.

### D-05: PIONEER spectra of three BN phases

**Claim (verbatim).** "When the PIONEER system was used to perform actual XAS on the h-BN, c-BN, and w-BN samples, the clusters for the experimental data agreed well with those of the calculated data for the corresponding crystal structures (Figure 5)." (Sec. IV, p. 6; Fig. 5 caption)

**Internal evidence.** Fig. 5 has one star per phase and no spectrum, sample, condition or processing step. Fig. 1 shows measured c-BN spectra (instrument not named); no h-BN or w-BN spectrum appears.

**Literature.** Ref. [37] Fig. 7d-f already places measured spectra in this embedding [C-001]. Stars in Fig. 5 / Fig. 7: c-BN (10.1, 16.45) / (10.25, 16.35), w-BN (15.6, 6.85) / (15.7, 6.8), h-BN (15.25, 0.65) / (15.15, 0.4). Offsets are 0.1 to 0.2 units, about a tenth of the star's width; calculated clusters in the two figures match to 0.04. Ref. [37] gives NewSUBARU BL-09A for the h-BN spectrum of its Fig. 2b, whose peaks reappear in Fig. 7a; it states no source for the Fig. 7 c-BN and w-BN spectra, and neither does its supplement. A second measurement on 2026-12-24 gave separations of 0.16 (c-BN), 0.17 (w-BN) and 0.20 units (h-BN). The supplement (Fig. S4e) shows how far one h-BN spectrum moves when only its background correction changes: 0.3 to 1.1 units between the four versions. All three Fig. 5 stars are closer to the earlier points than that; see `07_verification.md`, section 8.

**Alternatives.** (1) The stars restate the ref. [37] points; the offsets would then come from drawing the symbols. (2) They are new PIONEER spectra: the same materials, processed alike, should project close to the earlier ones. The match is closer than the processing scatter in ref. [37] would lead one to expect, which favours (1) but does not establish it: how far a repeat measurement moves has not been reported. The paper gives no spectrum or procedure to separate the two. Reuse is not confirmed.

**Standard practice.** Show the measured spectra and projection procedure (P-8, P-17, P-22).

**Strongest reading.** Experimental BN spectra fall on or beside the matching calculated clusters; that PIONEER measured the three plotted ones is stated but not shown.

**Severity test.** The abstract (sentences 9-10) offers the analysis as previously reported and applicable to beamline data, so no title or abstract claim depends on this sentence: Major, not Critical.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 5; C-001
- **Would settle it:** The three PIONEER raw spectra with sample, date and conditions from OMNES, their projected coordinates, and a comparison with ref. [37] Fig. 7.
- **Summary:** No PIONEER spectrum or processing is shown; Fig. 5 stars lie close to ref. [37]'s earlier measured-data points.

### D-06: Method usable for identification

**Claim (verbatim).** "In other words, this automated machine-learning analysis can be used for material identification." (Sec. IV, p. 6)

**Internal evidence.** Three known materials, one point each, all polymorphs with strongly different B K edges. The h-BN point lies between the calculated B-vacancy and N-vacancy groups. No mixed, contaminated or unknown sample is tested.

**Literature.** Ref. [37] applies step-function background correction and resolution alignment to 0.1507 eV before projection, and says defect types remain hard to distinguish [C-001]. The present paper does not mention these steps; with them, 'automated' is not shown.

**Alternatives.** Placement may follow edge position after alignment rather than detailed shape; not tested.

**Standard practice.** A confusion matrix on independent measured spectra, with the preprocessing fixed beforehand.

**Strongest reading.** For three BN polymorph spectra, after background correction and resolution matching (ref. [37]), projection placed each near its phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Would settle it:** Blind classification of many independently measured spectra, including ones outside the four classes.
- **Summary:** Three known-phase points; no held-out, monolayer, mixed or unknown test.

### D-07: High-throughput evaluation of unknowns

**Claim (verbatim).** "Hence, synthesized or unknown samples can be evaluated with high throughput, thereby accelerating the pace of research." (Sec. IV, p. 6)

**Internal evidence.** No unknown or newly synthesised sample is analysed and no time from sample to classification is given. The classifier's known classes are four BN models only.

**Literature.** Ref. [37] leaves refinements meant to make the method robust for unknown samples to future work [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate on at least one sample of unknown phase, checked independently.

**Strongest reading.** Faster screening is a reasonable aim; it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** A timed run on unseen samples with independent phase identification.
- **Summary:** No unknown sample and no measured throughput of identification.

### D-08: Outliers signify new substances

**Claim (verbatim).** "By contrast, if experimental data points fall outside the classification of existing substances, it signifies the discovery of a new substance" (Sec. IV, p. 6)

**Internal evidence.** No distance threshold or rejection test is defined. In Fig. 5 the calculated set covers only pristine and vacancy-containing BN, so any other compound, oxide impurity or mixture is outside it. Fig. 3 words the same step more cautiously ("Suggests" a "New Material Candidate"), but the text states discovery without qualification.

**Literature.** Ref. [37] notes that distinguishing defect types remains challenging [C-001].

**Alternatives.** Noise, energy-calibration offset, polarisation or orientation, mixtures, contamination, beam damage, or a known material absent from the training set can each place a point outside all clusters. Nothing excludes them.

**Standard practice.** A new phase is established by independent structural and compositional characterisation.

**Strongest reading.** An outlier flags a spectrum for follow-up.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 5
- **Would settle it:** A tested rejection criterion, followed by independent characterisation of any flagged sample.
- **Summary:** An outlier has many ordinary causes; no rejection criterion is defined or tested.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
