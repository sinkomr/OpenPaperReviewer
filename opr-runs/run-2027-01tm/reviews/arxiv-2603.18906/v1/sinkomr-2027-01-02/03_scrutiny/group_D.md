# Group D: domain size and grain structure

Reviewer's null test used in D-01 and D-03: synthetic random ±2.3 µB/nm² maps with Voronoi grains of chosen spacing (and uncorrelated 10 nm cells), forward-propagated to d = 157 nm with a 40 nm loop Gaussian and 40 T/m noise, reverse-propagated with a Hann filter, sampled at 25–30 nm, thresholded at zero, and watershed-segmented (3 µm field, edge-touching domains dropped, sizes ≤ 500 nm, 3 seeds). The segmentation is the reviewer's, not the authors'.

### D-01: domains and grains of similar size

**Claim (verbatim).** "We reconstruct the magnetization configuration underlying the measured stray field and find that magnetic domains and crystallographic grains are of similar size." (Abstract)

**Internal evidence.** Figs. 2c, 3, S6. The stand-off (157 nm), loop (80 nm) and filter (λM = 109 nm) are all at or above the quoted grain size of 50–100 nm. The AFM-grain map (Fig. 3b) enters the comparison without passing through this instrument response.

**Literature.** Twin grains and a domain-size upper bound of about 115 nm are reported for similar films (ref. 19) [C-019].

**Alternatives.** Feature size set by the instrument and filter. Reviewer's null (λM = 109 nm, 25 nm sampling): median domain size 139 nm for uncorrelated 10 nm input, 161 nm for 60 nm grains, 167 nm for 90 nm, 192 nm for 150 nm. Inputs differing fifteen-fold give medians within about 40% of each other. At λM = 80 nm the spread is larger (68–178 nm), so the result depends on the filter. One thing does discriminate: the signal amplitude at 2.3 µB/nm² is 14 T/m for uncorrelated input, 90 for 60 nm, 128 for 90 nm and 166 for 150 nm grains, against 159 measured, so structure much finer than the grains is disfavoured. The AFM-random map itself gives 132 T/m. The same segmentation of the digitized Fig. 3c gives a median of 137 nm, below most null values, so the reviewer's pipeline does not reproduce the authors' processing exactly.

**Standard practice.** P-23, P-21: compare like with like, against a synthetic null.

**Strongest reading.** The data are compatible with magnetic structure on the scale of, or somewhat larger than, the grains (roughly 100–200 nm). They do not measure the domain size well enough to tie it to the grains.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3–4, Figs. 2, 3; reviewer's null test (05_methods.md, Topic 3)
- **Would settle it:** Passing AFM-grain maps and several other grain sizes through the identical acquisition and reconstruction, and showing only the measured grain size reproduces amplitude, spectrum and histogram; or imaging at smaller stand-off.
- **Summary:** Reconstructed sizes are largely set by resolution and filter; only a looser same-order statement follows.

### D-02: qualitative resemblance

**Check.** Figs. 3b and 3c are both irregular two-colour patterns; the paper itself says 3c has larger domains. Their colour bars agree with each other but are reversed relative to Fig. 2c (cosmetic; 3c matches the marked region of 2c with colours unchanged).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 3b,c
- **Would settle it:** A spectrum or autocorrelation comparison after equal processing.
- **Summary:** Only visual likeness between an unfiltered model and a filtered reconstruction.

### D-03: histogram shapes

**Claim (verbatim).** "Both distributions peak at ∼85 - 100 nm and fall off rapidly below this value (where our finite sensor size is also limiting resolution), whereas there is a longer tail on the high side, extending approximately to 300 nm." (p. 4)

**Internal evidence.** Fig. 3d: both peak at about 70–100 nm, but both tails run to 500 nm, not 300 nm, and the plot omits larger domains. Counts are normalized; the number of domains is not given.

**Alternatives.** The low-side fall-off of the SSM histogram follows from resolution (as the parenthesis says in part); the same shape arises in the null test for different inputs.

**Strongest reading.** The two plotted histograms look similar below 500 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. S6e
- **Would settle it:** Counts, uncertainties, the untruncated distribution and a distance measure between distributions.
- **Summary:** Similar below 500 nm; tail description and diagnostic value are weak.

### D-04: twin sizes as further evidence

**Check.** Ref. 19 (arXiv form) gives an upper bound of about 115 nm for a domain from device geometry and shows a reference AFM image; ref. 21 mentions rotational twinning without a size in the text read; ref. 20 was read only as an abstract, which gives no size. Agreement of a resolution-affected distribution with a literature size range is not independent evidence of correlation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 4; C-019, C-021
- **Would settle it:** Spatially registered topography and magnetization on one uncapped or decapped area.
- **Summary:** No position-resolved correlation is measured.

### D-05: larger domains imply intergrain coupling

**Claim (verbatim).** "A visual inspection of Figs. 3b and c reveals, however, that the latter contains a markedly higher proportion of larger domains. This feature points to non-negligible intergrain magnetic interactions" (p. 4)

**Internal evidence.** Visual only; Fig. 3d, offered just before as agreement, does not show a clear excess.

**Alternatives.** Low-pass filtering enlarges features. With the reviewer's segmentation, Fig. 3b passed once through the instrument and reconstruction model has a median of 173 nm, with 42% of domains above 200 nm and 9% above 300 nm. The published reconstruction (Fig. 3c), which has been through the instrument once, gives 137 nm, 22% and 6%. The processed random map is therefore at least as coarse as the data. Dipolar fields or a spatially varying coercivity would also cluster reversal.

**Strongest reading.** The reconstructed map looks coarser than an unfiltered random grain map.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; reviewer's null test (05_methods.md, Topic 3)
- **Would settle it:** Cluster statistics of independent-grain maps processed identically to the data.
- **Summary:** Compared after equal processing, the random grain map shows no fewer large domains than the reconstruction.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
