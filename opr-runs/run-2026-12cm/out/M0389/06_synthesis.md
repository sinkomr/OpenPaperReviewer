# Review of "Magnetic-Field-Induced Contraction in Sintered CrSb0.5Te0.5"

| | |
|---|---|
| Paper | arXiv:2611.37011v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that sintered CrSb0.5Te0.5 shrinks in a magnetic field (about 920 ppm at 9 T and 180 K, still present at 300 K), that it shows negative thermal expansion while its unit cell expands, and that CrSb does neither. These measurements hold, within the limits of one isotropy assumption and unstated uncertainties. The explanation of the field effect is plausible and of the right size but not yet demonstrated: the lattice changes under field are quoted for two axes while only one diffraction peak is shown. Separately, the paper's magnetization data do not show the stated Curie temperature of 270 K.

**In plain language.** A pressed pellet of this compound gets slightly smaller in a strong magnet, unlike related chromium compounds, which swell. The measurement of the shrinking is convincing. Why it happens is a reasonable idea that still needs a better X-ray test. The material becomes strongly magnetic well below the temperature the paper gives as its Curie temperature.

## 2. What the paper establishes

- A field-induced volume contraction in this sintered compact at 150–300 K, largest near 150–180 K (B-02, B-03, B-04), with strains in both geometries and a Cu reference. The contraction follows from the sign of both strains even if the compact is somewhat textured.
- Negative thermal expansion of about −2900 ppm between 160 and 350 K while the unit cell grows by about 1% (C-02, C-03), so it comes from the sintered body; it coincides with the build-up of magnetism (C-04).
- Normal expansion of CrSb (C-01) and no resolvable transverse field strain in it.
- The sign is opposite to that of the cited Cr-based magnets (E-03), and the size is comparable to theirs (E-02).
- Phase purity apart from one weak peak (A-01); the analogy to Cr2Te3 and Ti2O3 lattices is correctly cited (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The stated Curie temperature is not established by the magnetization (A-02, B-05)

In Fig. 2b, M/H at 270 K is under 1% of its low-temperature value and equals what the paper's own Curie–Weiss fit predicts for a paramagnet (about 0.03 cm³/mol). It departs from the fit below about 270 K, as a weak onset there would, but rises steeply only near 160–200 K, and θW = 209 K lies below the stated TC. An independent study gives TC = 153 K for CrTe0.5Sb0.5 (C-002, an arXiv preprint). The abstract's statement that the contraction peaks "well below the Curie temperature" therefore is not supported. The measured strains are unaffected. A weak canted onset near 270 K, as the paper's reported ZFC/FC separation would indicate, is not excluded (the separation is not visible at the plotted scale), and the Suzuki et al. phase diagram cited for TC could not be opened. Arrott plots or ac susceptibility on this specimen would decide it.

#### I-2: The field-induced lattice changes are not established (D-02, D-03)

Fig. 5b shows only the 102 reflection. Its shift (about −0.021°) matches the quoted Δa = −0.001 Å and Δc = +0.006 Å, but one reflection cannot fix both: c alone, or an isotropic expansion, would fit as well. No uncertainty or second peak is given. A specimen movement of about 36 µm under the force on a ferromagnetic sample would also produce the shift (estimate assumes a 185 mm goniometer radius; the Si correction does not test this). The summary's "indicating that microstructural effects are responsible for both" is therefore stronger than the data; the body text's "consistent with" is closer. With the quoted values, 110 should move up 0.012° and 002 down 0.032°; displacement would move all peaks down.

#### I-3: The mechanism is consistent with the data but not demonstrated (D-01)

The idea that anisotropic grain deformation changes void space is supported for thermal expansion. For the field effect, a rough scaling from the thermal data gives a body term of the right order (ratio to anisotropy −0.82 in field against −0.68 on warming, using the quoted Δa, Δc). But the quoted values also imply that the unit cell expands by about 500 ppm at 5 T, comparable to the bulk contraction and of opposite sign (about 200–900 ppm given the rounding), which the paper does not mention. No density, porosity or micrograph is given, and reversibility is not reported.

## 4. Minor and cosmetic points

- CrSb is shown only for strain perpendicular to the field (B-01).
- The canted structure as the reason for contraction is a hedged suggestion with no direct test (D-04).
- The statement that such contractions are "rarely observed in crystalline solids" has no comparison behind it (E-04).
- Fig. 2 carries a copy of the Fig. 1 caption, so ZFC/FC markers and panels are not described.
- The lattice-parameter range is "100 and 400 K" on p. 4 and "110 and 400 K" on p. 2.
- No uncertainties on strains, no specimen count, no sweep direction, no data availability statement.

## 6. References

Opened sources support their use for Cr3Te4/Cr2Te3 ([5], preprint), Ti2O3 ([32]; [33] abstract), the expanding comparison magnets ([3] abstract; [4], [6], preprints) and large field strains in ZnCr2Se4 ([7], preprint; it shows a small low-field contraction below 21 K before expanding). [23] supports canting (abstract only). [24] could not be opened. [2] was read only as an abstract that does not give the 70 ppm value, so the Invar figure in E-02 is unverified. [25] was read as an abstract only and [26] checked as a record only. One uncited study bears on TC (C-002).

## 7. Methods

Synthesis is described in detail, the strain measurements use a reference and a null sample, and the recomputed ΔV/V, lattice changes and effective moment agree with the text. The gaps are isotropy, porosity, replicates and uncertainties, and above all the field-XRD analysis.

## 8. What would settle the open questions

1. Field XRD at 180 K with at least 002, 110 and 102, an internal standard mixed into the specimen, and return to 0 T (resolves I-2 and much of I-3).
2. M(H) isotherms with Arrott analysis, or ac susceptibility, and composition analysis (I-1).
3. Relative density, micrographs, and field strain for compacts of two porosities (I-3).
4. Strains along and across the SPS axis, a second specimen, CrSb parallel strain.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: −920 ppm contraction at 9 T | established |
| B-03: contraction up to room temperature | established |
| B-04: particularly pronounced near 180 K | established |
| C-02: −2900 ppm negative thermal expansion, microstructural | established |
| D-01: field contraction from lattice plus microstructure | established in part |
| D-03: field XRD shows the same mechanism as warming | established in part |
| E-03: contraction unlike other Cr magnets | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single phase apart from one impurity peak | 1 | Supported |  | High |
| A-02 | TC = 270 K | 2 | Unsupported | Major | Medium |
| B-01 | CrSb: negligible field-induced strain | 1 | Partially Supported | Minor | High |
| B-02 | Contraction of −920 ppm at 9 T | 2 | Supported |  | Medium |
| B-03 | Contraction extends to room temperature | 2 | Supported |  | High |
| B-04 | Particularly pronounced near 180 K | 1 | Supported |  | Medium |
| B-05 | 180 K is well below TC | 2 | Unsupported | Major | Medium |
| C-01 | CrSb expands normally | 1 | Supported |  | High |
| C-02 | NTE of −2900 ppm | 2 | Supported |  | Medium |
| C-03 | Anisotropic lattice, monotonic cell volume | 2 | Supported |  | High |
| C-04 | NTE tied to magnetic order | 2 | Supported |  | Medium |
| D-01 | Field contraction from microstructural effects | 2 | Partially Supported | Major | Medium |
| D-02 | Field-induced Δa and Δc | 2 | Unsupported | Major | Medium |
| D-03 | Same direction as warming, so one mechanism | 2 | Partially Supported | Major | Medium |
| D-04 | Canted structure may cause contraction | 2 | Unsupported | Minor | Medium |
| E-01 | Cr2Te3 and Ti2O3 are similar in their lattices | 1 | Supported |  | High |
| E-02 | Value among the largest, comparable to Invar | 2 | Supported |  | Medium |
| E-03 | Contraction, unlike other Cr magnets | 2 | Supported |  | Medium |
| E-04 | Such contractions are rare | 2 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kubota et al. [5], preprint | full_text | confirmed |
| C-002 | Hamad and Ziq, arXiv:1809.05827 | full_text | confirmed |
| C-003 | Takei et al. 1966 [23] | abstract | confirmed |
| C-004 | Doi et al. 2021 [32] | full_text | confirmed |
| C-005 | Kadowaki et al. 2021 [33] | abstract | confirmed |
| C-006 | Kanematsu et al. 2021 [4], preprint | full_text | confirmed |
| C-007 | Okamoto et al. 2022 [6], preprint | full_text | confirmed |
| C-008 | Matsumoto et al. 1969 [2] | abstract | unverified |
| C-009 | Suzuki et al. 1999 [24] | metadata | unverified |
| C-010 | Kanematsu et al. 2020 [3] | abstract | confirmed |
| C-011 | Watanabe et al. 1998 [26] | metadata | unverified |
| C-012 | Hemberger et al. 2007 [7], preprint | full_text | confirmed |
| C-013 | Takenaka et al. 2014 [25] | abstract | unverified |

## Appendix C: Limits of this review

- [24] not opened (OpenAlex, arXiv title search, web search); [23] abstract only; so the literature value behind TC = 270 K is unchecked.
- [2], [3], [25] read as abstracts only and [26] as a record only; the 70 ppm Invar value of [2] is unverified.
- [4], [5], [6], [7] and the CrTe1-xSbx study were read as preprints.
- Values from figures were read from 400 dpi renders; no raw data are available.
- The specimen-displacement estimate assumes a goniometer radius the paper does not give.
