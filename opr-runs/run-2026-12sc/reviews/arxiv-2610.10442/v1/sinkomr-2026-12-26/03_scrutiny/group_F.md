# Group F: Context and significance

### F-01: Novelty of the correlation

**Claim (verbatim).** "Previous studies have utilized scanning SQUID microscopy (SSM) to image the effectiveness of various moat geometries and the maximum magnetic fields where they no longer prevent vortices in the ground plane but have not directly correlated the location of flux with circuit performance measurements." (Abstract)

**Check.** The abstracts of ref. 35 (imaging of circuits) and ref. 40 (electrical measurement with simulation, no imaging mentioned) are consistent with the statement [C-005, C-003]. One web search found no earlier counterexample; this is not an exhaustive search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-005; C-003
- **Summary:** No earlier image-plus-electrical correlation was found in a limited search.

### F-02: Slit moats

**Claim (verbatim).** "Recent studies have shown that perhaps an even more effective approach is to place high aspect ratio (>30) rectangular moats near sensitive parts of a layout or in between repeated structures." (Sec. I, p. 1)

**Literature.** Ref. 30 (arXiv version) finds slit moats with aspect ratio of 30 or more most effective in single-layer films [C-004]. Ref. 31 (arXiv version) discusses long slit moats in shift registers [C-007].

**Strongest reading.** High-aspect-ratio slits are effective; "near sensitive parts" is a design extrapolation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-007
- **Would settle it:** Cite the specific result for each placement.
- **Summary:** Slit effectiveness is supported; placement near sensitive parts is only partly covered.

### F-03: Predicted behaviour

**Claim (verbatim).** "effectively divides a single rectangular moat into two independently occupied trapping regions, consistent with the behavior predicted in Ref. 25." (Sec. III, p. 5)

**Check.** The abstract of ref. 25 describes the solver and moat couplings but not a split moat [C-001]. Full text: IEEE page returned no content; OpenAlex and arXiv list no open copy.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** The relevant figure of ref. 25.
- **Summary:** Ref. 25 could not be read beyond its abstract.

### F-04: Utility of SSM

**Claim (verbatim).** "SSM provides a powerful tool for validating flux-trapping models, identifying unintended pinning sites, and providing feedback for the design and failure analysis of superconducting circuits." (Sec. IV, pp. 6-7)

**Check.** Fig. 3 compares a model with data, and Figs. 2 and 6 locate off-moat vortices. Which sites are intrinsic is a separate matter (E-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2-6
- **Summary:** The paper demonstrates each use at least once.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
