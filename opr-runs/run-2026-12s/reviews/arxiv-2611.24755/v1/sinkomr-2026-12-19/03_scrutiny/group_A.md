# Group A: Motivation and prior art

Sources for this group were not opened beyond their records (the paper's own Fig. 5d and Fig. 2 show the discrete-spot and overlapped regimes it describes). Statements here that rest on recollection of the field are marked Low or Medium confidence.

### A-01: Spot counting works when the spots are discrete

**Check.** This is the established premise of the spot-counting literature the paper cites ([10], [13], [15], [16]; records match, not opened). The paper's own Fig. 5d (5 at.% Ti: discrete spots on the ring) and Fig. 2 (modes ≥ 8 µm: well-separated spots) illustrate it. No claim here goes beyond what the cited approaches say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established premise, consistent with the paper's own patterns; the cited sources were not opened.

### A-02: Spot counting is infeasible for many practical cases

**Check.** The statement rests on spot overlap from many grains or texture (p. 2), which the paper's own simulations show (Fig. 2a-e, Fig. 4). What is established is that overlap defeats counting of individual spots for fine-grained or strongly textured samples. "Many situations of practical interest" is not quantified (no survey of materials or grain sizes). The paper's method also fails at the finest size and strongest texture it tests (Figs. 2e, i; 4h; 5e), so the practical regime where counting is replaced by this method is narrower than "many".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Figs. 2, 4
- **Would settle it:** a stated range of grain sizes and textures in practical materials, with the fraction where spot counting fails and where the new method works.
- **Summary:** Overlap limiting counting is shown; "many situations" is not quantified.

### A-03: Scherrer equation only works for small grains (< 200 nm)

**Check.** The upper size limit of line-broadening analysis (order 100-200 nm) is textbook knowledge, so the statement is acceptable as background. The cited source [3] is a one-paragraph correspondence on the naming of the Scherrer equation; only its opening paragraph was readable (subscription content). Nothing in that preview states a 200 nm limit, but the preview is not the whole note, so the citation is recorded as not confirmed (a citation-form issue, not a claim error).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-007
- **Summary:** Standard limit of the Scherrer method; the cited note could only be read in preview.

### A-04: EBSD needs careful preparation and long acquisition for large areas

**Check.** Standard knowledge, and consistent with this paper's own EBSD preparation (SiC P4000, colloidal silica, ion milling; p. 8). The cited chapter [2] is recorded in Crossref as "EBSD of Ceramic Materials"; it was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard, and visible in the paper's own sample preparation.

### A-05: DCT struggles with grains below about 40 µm

**Check.** The records of [4]-[7] exist (the [6] record matched; [4], [5], [7] have no derivable DOI and were not checked); none was opened. The 40 µm figure is plausible for laboratory DCT from my recollection of the field but I did not check it against the sources.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Plausible background; sources not opened, so treat as a flag for an expert to check.

### A-06: The approach "extends previous approaches" [11, 13, 25]

**Check.** The paper's own introduction describes [11] as "signal thresholding", [13] as "variance statistics" and [25] as a spottiness measure, which are statistics of ring non-uniformity, not Bayesian decomposition of overlapping spots. Whether these methods recover an intensity distribution (so that the new method "extends" them) was not checked against the sources: [11] is a patent and [13], [25] were not opened. No comparison of the new method with any of them on common data is made.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 2 and p. 6
- **Would settle it:** reading [11], [13], [25] for what they recover, or running one of them on the paper's synthetic patterns.
- **Summary:** Sources not opened; no common-data comparison in the paper.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (framing for F-01)
- Registry changes made in this phase: none
