# Group B: Mapping system and analysis

### B-01: mapping system designed to preserve the map

**Claim (verbatim).** "We present an improved resonant frequency to spatial position mapping system designed to preserve each array’s mapping after transferring it from the mapping apparatus to the flight housing." (Abstract)

**Internal evidence.** Fig. 1 and Sec. 2.1 describe the reimaging design; Sec. 2.2 says trimming uses the same flight-like housing. The results then give indirect support: trim lengths are assigned to physical pixels through the map, and the measured post-trim spacings lie close to the expected ones (Fig. 5 bottom). Widespread misidentification, or large frequency changes between mapping and later measurement, would have spoiled that agreement. The paper shows no direct comparison of frequencies with and without the mapper (P-4).

**Literature.** LED mapping itself is established [C-016] [C-018].

**Alternatives.** The agreement could tolerate a small fraction of misassigned pixels and a common frequency offset; neither affects the statement of design intent.

**Standard practice.** A direct before-and-after frequency comparison would be good to have. "Improved" relative to ref. 12 rests on the removal of nearby metal, a geometric fact of Fig. 1.

**Strongest reading.** A reimaging mapper designed to keep metal away from the array was built and used, and its map was good enough to guide trimming.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 1, Fig. 5
- **Summary:** The claim is one of design, shown in Fig. 1; trimming success indirectly supports that the map carried over.

### B-02: coupling issue solved

**Claim (verbatim).** "The new design solves this coupling issue by using a system of mirrors to reimage the collimated LEDs onto the KIDs, thus physically isolating the KIDs from any metal surfaces found exclusively in the mapping setup." (Sec. 1)

**Internal evidence.** Fig. 1 shows the collimator is remote from the array. No frequency or Q data compare the old collimator, the new mapper and the plain flight-like housing (P-4). The trimming result (see B-01) indicates that any residual effect did not prevent trimming.

**Literature.** The earlier coupling is attributed to ref. 12, which was not opened [C-009].

**Alternatives.** Residual differences could come from the open optical face, the baffle and shell, or stray light in the mapping cooldown. Nothing measured excludes them.

**Standard practice.** A sweep of the same array with and without the mapping optics (P-5).

**Strongest reading.** The nearby metal collimator is gone by construction; that resonances are unchanged is expected but not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Sec. 2.1
- **Would settle it:** resonant frequencies of one array measured with and without the mapper, plotted as differences against δx.
- **Summary:** The isolation is geometric; its effect on frequencies is not measured.

### B-03: gasket and spillover

**Claim (verbatim).** "It has a hole pattern that allows each LED to poke through, which strongly reduces LED spillover between neighboring collimator cells." (Sec. 2.1)

**Internal evidence.** No measurement with and without the gasket, and no spillover figure. Fig. 3 top shows one resonator for which the neighbouring LED cell has roughly half the colour level of the brightest cell; whether this is LED spillover, optics misalignment or a pixel at an aperture edge cannot be told from the figure (P-3).

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A measured ratio of neighbouring-LED to own-LED response (P-10).

**Strongest reading.** The gasket is intended to block leakage between cells.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 3
- **Would settle it:** the distribution of neighbour-to-own response ratios over all resonators, ideally also without the gasket.
- **Summary:** No spillover measurement is given.

### B-04: all-aluminium alignment

**Check.** An assembly of one material contracts isotropically, so relative alignment of its parts is kept to first order; the paper separately says the hole pattern is sized for the differential contraction to the chip. No cold alignment measurement is shown, and the paper says minor misalignment is corrected in analysis (Sec. 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from uniform thermal contraction, with residual misalignment acknowledged.

### B-05: "optimal global matching"

**Claim (verbatim).** "stable matching algorithm19 which deterministically finds an optimal global matching solution" (Sec. 2.1)

**Internal evidence.** The paper uses a total cost matrix and applies stable matching (ref. 19).

**Literature.** Gale–Shapley deferred acceptance returns the stable matching that is optimal for the proposing side; finding a stable matching of minimum total cost is a different problem [C-011]. The original paper [C-010] was not opened.

Counterexample (derivation). Costs: resonator a to pixel 1 = 1, a to 2 = 2, b to 1 = 2, b to 2 = 100, with preferences set by cost. a and 1 rank each other first, so every stable matching pairs them, leaving b with 2: total 101. The other assignment (a–2, b–1) totals 4.

**Alternatives.** With one cost matrix ranking both sides and no ties, stable matching is the same as repeatedly taking the cheapest remaining pair, a greedy rule. A minimum-total-cost assignment needs, for example, the Hungarian algorithm.

**Standard practice.** Name the objective the matcher optimizes (P-7).

**Strongest reading.** The algorithm deterministically finds a one-to-one stable matching.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; C-011
- **Would settle it:** running a minimum-cost assignment on the same matrix and counting the assignments that change.
- **Summary:** Stable matching does not in general minimize total cost.

### B-06: faster and more confident pipeline

**Claim (verbatim).** "The new, more sophisticated mapping pipeline has greatly increased analysis speed and improved mapping confidence." (Sec. 1)

**Internal evidence.** Sec. 4 gives the present analysis time ("a couple of hours"); no earlier time and no confidence metric for either pipeline is given (P-10).

**Literature.** Ref. 12 was not opened [C-009].

**Alternatives.** Not applicable.

**Standard practice.** Both pipelines run on the same data, with match fraction and time (P-14).

**Strongest reading.** The present pipeline takes a couple of hours and matches 914 of 921 resonances.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1, Sec. 4
- **Would settle it:** time and high-confidence fraction for the old and new pipelines on one data set.
- **Summary:** No comparison with the earlier pipeline is shown.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
