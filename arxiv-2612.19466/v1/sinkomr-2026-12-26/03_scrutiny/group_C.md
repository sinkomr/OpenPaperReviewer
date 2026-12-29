# Group C: TEM and 4D-STEM

### C-01: TEM thickness and grains

**Check.** Fig. 2a and ED Fig. 3 show a layer of the expected order of thickness with grain contrast after both treatments; no thickness value is given from TEM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Imaging supports a crystalline, polycrystalline layer.

### C-02: larger orthorhombic fraction

**Claim (verbatim).** "The EFC film exhibits a slightly larger fraction of the ferroelectric orthorhombic (Pca21) phase compared with the RTA film" (p. 5)

**Internal evidence.** Read from Fig. 2d: Pca21 about 0.72 (RTA) and 0.82 (EFC). No uncertainty, grain count or number of RTA regions; thicknesses of 7-36 nm are given for EFC regions only, against a stated grain size of about 10 nm, so grains overlap in projection in the thicker ones.

**Literature.** Ref 31 (abstract) notes that separating these similar phases in nanoscale films is hard [C-009].

**Alternatives.** Sampling of few large grains, and misassignment between Pca21, Pbca and tetragonal by kinematical template matching, could produce a 0.1 difference; neither is bounded.

**Standard practice.** P-2, P-10, P-11.

**Strongest reading.** In the sections analysed, more of the indexed area was assigned to Pca21 in EFC.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; Methods p. 17; C-009
- **Would settle it:** Phase fractions per region with scatter, match-confidence maps and a simulated-data test of the classifier.
- **Summary:** A 0.1 difference with no uncertainty or sampling statement.

### C-03: field favours the polar phase

**Claim (verbatim).** "We hypothesize that the applied electric field preferentially favors formation of the polar orthorhombic phase during crystallization through its coupling to the spontaneous polarization" (p. 5)

**Internal evidence.** Offered as a hypothesis; no experiment varies the field or its sign.

**Literature.** Not cited.

**Alternatives.** Low process temperature, stress, electrode state and nanocrystallite seeds are other routes to a different phase mix.

**Standard practice.** P-4.

**Strongest reading.** A hypothesis consistent with the sign of the measured difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Phase fraction against field amplitude at fixed temperature and time.
- **Summary:** Stated as a hypothesis and not tested.

### C-04: phase fraction alone cannot explain the change

**Claim (verbatim).** "the small increase in orthorhombic phase fraction cannot by itself account for the large change in ferroelectric response." (p. 5)

**Internal evidence.** Pr ratio 32.2/19.7 = 1.63; Pca21 fraction ratio 0.82/0.72 = 1.14. With polarization proportional to fraction, the phase change is far short of the measured ratio.

**Literature.** Not cited.

**Alternatives.** Residual amorphous material, not counted by either fraction, could add to the difference; this does not undo the claim.

**Standard practice.** P-7.

**Strongest reading.** The phase-fraction change alone is too small.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; p. 4
- **Summary:** The paper's own numbers bear it out.

### C-05: preferred orientation from 4D-STEM

**Claim (verbatim).** "reveal a pronounced preference for grains oriented toward the film normal in the EFC samples compared with the more randomly oriented grains in the RTA samples" (p. 5; Abstract)

**Internal evidence.** Digitizing Fig. 2f (20 bins) gives a mean |G·P| of about 0.71 (RTA) and 0.83 (EFC), ±0.02, and a fraction above 0.9 of about 0.29 against 0.52. EFC is shifted toward the normal. For random 3D orientations |cos θ| is uniform, with mean 0.50 and 0.10 of counts above 0.9, so the RTA sample is far from random. Tall isolated bins suggest that a few large grains carry much of the weight (in Fig. 2e one aligned EFC region spans on the order of 100 nm). No N, no y-axis values.

**Literature.** Ref 31 presents the same mapping approach [C-009].

**Alternatives.** Sampling: a handful of grains in a few lamellae can give a shifted histogram. Indexing bias toward particular zone axes can do the same in both samples. Neither is excluded.

**Standard practice.** P-10, P-12.

**Strongest reading.** In the sections analysed, EFC c-axes lie closer to the normal than RTA ones (mean 0.83 against 0.71); both are preferentially oriented.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f
- **Would settle it:** Grain-weighted histograms with grain counts for each sample and lamella, and the same pipeline run on a random-orientation reference.
- **Summary:** The shift is real in the plotted data but moderate, the RTA film is not random, and the sample size is not given.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05
- Registry changes made in this phase: none
