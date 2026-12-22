# Review of "Low Temperature Halide Assisted HVPE Growth of Single Crystal AlN Films"

| | |
|---|---|
| Paper | arXiv:2609.18647v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper reports HVPE growth of AlN on sapphire at 1000 °C in a quartz chamber, with extra HCl fed to the surface to suppress inverted-polarity grains. What holds: rocking-curve widths fall overall as the HCl:AlCl3 ratio rises (Fig. 3), micro-towers seen at low ratio disappear, and STEM shows that both polarities occur at such a tower. What does not: the abstract's widths (below 400 and 1000 arcsec) are not met by Fig. 3; no EBSD data show suppression with increasing HCl; single-crystal, single-polarity films are not demonstrated; and the sample table does not match the etched films. The most important reason is that the polarity and quality claims are not tied to one documented set of films, while growth rate and thickness change along with HCl.

**In plain language.** Adding more hydrogen chloride gas during growth seems to give better crystal films at a lower temperature than usual. The evidence that the trend exists is reasonable. The headline numbers and the explanation of why it works are not yet backed by what is shown. Several entries in the paper disagree with one another.

## 2. What the paper establishes
- Growth of AlN at 1000 °C in a graphite-free quartz hot-wall reactor with an external AlCl3 source (B-01, B-02, E-08).
- Rocking-curve widths decrease with rising free HCl:AlCl3 ratio, to about 475 ({002}) and 1050-1150 ({102}) arcsec at ratios 70-80, with eight points per reflection (C-03).
- Growth rate falls as free HCl rises (C-06).
- At a micro-tower in a low-HCl film, polarity changes partway through growth and both polarities are seen at atomic resolution (D-01, D-03).
- Background statements on HVPE rates and aluminium chloride chemistry match the sources' abstracts (A-02, A-04).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: Headline numbers are not those of the data (C-05, C-07)
Only weaker statements hold. The abstract gives {002} below 400 and {102} below 1000 arcsec for 5 µm layers grown at 20 µm/h. Fig. 3's lowest values are about 475 and 1045, and Sec. 3 says "under 500" and "around 1000". The one value below 400 (220, Table 1) belongs to a 0.36 µm film with {102} of 1303. No listed or plotted film is documented as 5 µm at 20 µm/h. Resolve by naming the film and showing its curves, thickness and growth time.

#### I-2: No EBSD evidence of suppression (D-08)
Only low-HCl maps are shown (Fig. 4 caption). Sec. 3 mentions samples where towers "were and were not present", but no map is tied to a higher ratio. The abstract attributes to EBSD a trend that only KOH etching and SEM address; in that weaker form it has partial support.

#### I-3: Which polarity dominates at low HCl is unresolved (D-02, D-06)
EBSD indexes the low-HCl matrix as N-polar; the Fig. 6 caption reads the barely etched matrix of a ratio-15 film as Al-polar. KOH attacks N-polar AlN fast and leaves Al-polar mostly inert [C-005][C-006]. Either the films differ in polarity or one assignment is wrong. Etching or STEM of the Fig. 4 film would decide.

#### I-4: Suppression of inverted grains and smoothness are only partly shown (D-07, E-02, C-08)
Large etch features and towers disappear at higher ratio. But Fig. 6c,d carry far more small pits than Fig. 6e has large features, and these could be dislocation pits or small inversion domains. The large features of Fig. 6e may also be raised (a visual reading), which would point to KOH-resistant domains, not N-polar grains [C-005]. Smoothness is not measured. Ratio, growth rate (58 to 22 µm/h) and thickness (9.7 to 0.36 µm in Table 1) change together.

#### I-5: Single crystal and single polarity not demonstrated (E-01)
There is no in-plane orientation scan and no polarity determination of a high-HCl film beyond KOH images. Low-temperature growth of c-oriented films is shown.

## 4. Minor and cosmetic points
- "Seed temperatures in excess of 1200°C" is stronger than [10] supports, which reports mirror-like films at 1100-1200 °C (A-03).
- Table 1 lists ratios 30, 51 and 70.6, but Fig. 6c-e show 70.6, 46.2 and 15; the middle wafer's flows give 46.5, and the ratio-15 film has no thickness, XRD or wafer id (D-05). Table 1's 220/1303 also differs from the Fig. 3 point at 70.6 (475/1045). The ordering of ratios behind the etch trend is unaffected.
- The mechanism, polar-selective etching by HCl gas, is offered as "likely" by analogy; no HCl etch rates are measured (E-04).
- The no-HCl control is described but not shown (C-01).
- Towers are present at low HCl but cover little of the area (C-02).
- "Under 500 arcsec ... about 5 µm" holds only at the top ratios and lacks thicknesses (C-04).
- Fig. 5b carries no polarity data, though cited for mixed polarity at the interface; origin of grains at the interface is not traced (D-04, E-03).
- Not verifiable here: the 400 °C value, the 10 mm deposition capacity, the 900x selectivity, and [14]-[16] (A-05, B-03, D-09, E-05, E-06, E-07).
- Fig. 2 arrow reads "AlC3"; "N-poalr"; "HCl + AL"; "from at the interface"; [17] author printed "Kumigai"; [16] title omits "hydride".
- The section headed "Conflict of Interest" contains funding text only.
- Growth conditions needed to repeat the work (NH3 flow, pressure, carrier gas, times) are absent.

## 6. References
[11] supports its use; [10] supports it only in part; [17] supports the rate statement in a much hotter regime. [12] and [14] could not be judged from their abstracts. [9], [13], [15] and [16] were not read, so the KOH selectivity factor and the mechanism analogies rest on unchecked sources.

## 7. Methods
The reactor description and the multi-technique polarity approach (EBSD, STEM, KOH) are strengths, and Fig. 3 samples the ratio well. The gaps are: incomplete growth conditions; no thickness, optics or raw curves for XRD; polarity methods applied to different or unidentified films; HCl ratio confounded with growth rate and thickness; no replication or image-selection statement.

## 8. What would settle the open questions
The first two resolve most Major findings; there are no Critical ones.
1. A per-wafer table (ratio, thickness, rate, time, {002}, {102}) covering every figure, with raw curves for the headline film.
2. KOH, EBSD and STEM on the same films at low and high ratio, including the Fig. 4 film.
3. A ratio series at matched growth rate and thickness, with AFM roughness and etch-feature counts.
4. Phi scans of a high-HCl film.
5. HCl-only etch rates of Al- and N-polar AlN at 1000 °C.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: XRD widths narrow with HCl ratio | established |
| C-05: widths below 400 and 1000 arcsec | established in part |
| C-07: 5 µm at 20 µm/h | established in part |
| C-08: smoother, higher-quality films | established in part |
| D-08: EBSD shows suppression with HCl | established in part |
| E-01: single-crystal AlN at 1000 °C in quartz | established in part |
| E-02: HCl suppresses inverted grains | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bulk AlN dislocation density | 1 | Supported | none | Low |
| A-02 | HVPE rates above 100 µm/h | 1 | Supported | none | Medium |
| A-03 | HVPE limited to above 1200 °C | 2 | Partially Supported | Minor | Medium |
| A-04 | AlCl above 800 °C attacks quartz | 1 | Supported | none | Medium |
| A-05 | 400 °C ideal for AlCl3 | 1 | Cannot Evaluate | Minor | Low |
| B-01 | source box at 400 °C gives AlCl3 | 1 | Supported | none | Medium |
| B-02 | no graphite in growth chamber | 1 | Supported | none | Medium |
| B-03 | over 10 mm before clogging | 1 | Cannot Evaluate | Minor | Low |
| C-01 | no HCl gives only particles | 1 | Unsupported | Minor | Medium |
| C-02 | micro-towers at low HCl | 1 | Partially Supported | Minor | High |
| C-03 | XRD narrowing with HCl ratio | 1 | Supported | none | Medium |
| C-04 | below 500 and about 1000 arcsec at 5 µm | 2 | Partially Supported | Minor | Medium |
| C-05 | abstract widths <400 and <1000 arcsec | 2 | Partially Supported | Major | High |
| C-06 | growth rate falls with free HCl | 1 | Supported | none | Medium |
| C-07 | 5 µm at 20 µm/h | 1 | Partially Supported | Major | Medium |
| C-08 | smoother and higher quality with more HCl | 1 | Partially Supported | Major | Medium |
| D-01 | inversion partway through growth at defect | 1 | Supported | none | Medium |
| D-02 | low-HCl film primarily N-polar | 2 | Partially Supported | Major | Medium |
| D-03 | STEM shows mixed polarity | 2 | Supported | none | Medium |
| D-04 | mixed polarity at the interface | 2 | Unsupported | Minor | High |
| D-05 | three Table 1 films etched | 1 | Contradicted | Minor | High |
| D-06 | matrix of ratio-15 film is Al-polar | 2 | Partially Supported | Major | Medium |
| D-07 | smaller, fewer N-polar grains | 2 | Partially Supported | Major | Medium |
| D-08 | EBSD showed suppression with HCl | 2 | Partially Supported | Major | High |
| D-09 | 900 times KOH selectivity | 1 | Cannot Evaluate | Minor | Low |
| E-01 | single-crystal AlN at 1000 °C in quartz | 2 | Partially Supported | Major | Medium |
| E-02 | HCl suppresses inverted grains | 2 | Partially Supported | Major | Medium |
| E-03 | N-polar grains start at interface | 2 | Unsupported | Minor | Medium |
| E-04 | polar-selective HCl etching mechanism | 2 | Unsupported | Minor | Medium |
| E-05 | H2 decomposition polarity dependence | 1 | Cannot Evaluate | Minor | Low |
| E-06 | Al-polar overgrowth above 1100 °C | 1 | Cannot Evaluate | Minor | Low |
| E-07 | sapphire termination sets polarity | 1 | Cannot Evaluate | Minor | Low |
| E-08 | simpler reactors, possibly lower impurities | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Kumagai et al., Hydride vapor phase epitaxy of AlN: thermodynamic analysis of aluminum source and its application to growth, phys. status solidi (c), 2498 (2003) | abstract | confirmed |
| C-002 | Y.-H. Liu et al., Growth of Thick AlN Layer by Hydride Vapor Phase Epitaxy, Jpn. J. Appl. Phys. 44, L505 (2005) | abstract | confirmed |
| C-003 | H. Yamaguchi et al., Vapor Phase Epitaxy of AlGaAs by Direct Reaction between AlCl3, GaCl3 and AsH3/H2, Jpn. J. Appl. Phys. 28, L4 (1989) | abstract | confirmed |
| C-004 | R. Miyagawa et al., Microstructure of AlN Grown on a Nucleation Layer on a Sapphire Substrate, Appl. Phys. Express 5, 025501 (2012) | abstract | confirmed |
| C-005 | J. Singhal et al., Molecular Beam Homoepitaxy of N-polar AlN on bulk AlN substrates, arXiv (2022) | full_text | confirmed |
| C-006 | Z. Zhang et al., Molecular beam homoepitaxy of N-polar AlN: enabling role of Al-assisted surface cleaning, arXiv (2022) | full_text | confirmed |
| C-007 | Y. Kumagai et al., Influence of growth rate on homoepitaxial growth of AlN at 1450 °C by hydride vapor phase epitaxy, Appl. Phys. Express 15, 115501 (2022) | abstract | confirmed |
| C-008 | L. J. Schowalter et al., Development of native, single crystal AlN substrates for device applications, phys. status solidi (a) 203, 1667 (2006) | abstract | confirmed |
| C-009 | W. Guo et al., Comparative study of etching high crystalline quality AlN and GaN, J. Cryst. Growth 366, 20 (2013) | metadata | unverified |
| C-010 | Y. Kumagai et al., Polarity dependence of AlN {0001} decomposition in flowing H2, J. Cryst. Growth 305, 366 (2007) | metadata | unverified |
| C-011 | X. Su et al., Defect structure of high temperature hydride vapor phase epitaxy-grown epitaxial (0001) AlN/sapphire using growth mode modification process, J. Cryst. Growth 467, 82 (2017) | metadata | unverified |
| C-012 | Y. Kumagai, T. Yamane, A. Koukitu, Growth of thick AlN layers by hydride vapor-phase epitaxy, J. Cryst. Growth 281, 62 (2005) | metadata | unverified |
| C-013 | M. Sun et al., The fabrication of AlN by hydride vapor phase epitaxy, J. Semicond. 40, 121803 (2019) | abstract | confirmed |

## Appendix C: Limits of this review
- [2], [3], [5]-[9] were not read in depth; [9], [13], [15], [16] were reached only as records (publisher hosts were unreachable).
- No raw data, supplementary material or corrected version exists to check against.
- Plot values were read from the embedded figure images (about ±20 arcsec); SEM feature counts are visual estimates.
- Judgements on EBSD and STEM practice are not backed by a verified benchmark source.
