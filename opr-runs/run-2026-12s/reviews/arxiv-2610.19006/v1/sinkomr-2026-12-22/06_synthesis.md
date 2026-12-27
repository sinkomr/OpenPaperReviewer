# Review of "Nanoscale Mapping of Strain-engineered Excitons in Monolayer WSe₂"

| | |
|---|---|
| Paper | arXiv:2610.19006v1 |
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

The paper uses cryogenic visible near-field microscopy (s-SNOM) to map the A-exciton energy in monolayer WSe₂ strained by AFM indentation into PMMA and by draping over SiO₂ pillars, and draws conclusions about strain size, tearing and single-photon emitters. The central observation holds: around indents the exciton energy rises towards the rim, by about 20 meV, in several places and on a second sample. The strain conclusions are weaker than stated. Strain is never extracted from the data, the order-of-magnitude reduction compares measured shifts with model strains mostly located where nothing was measured, and a missing resonance there cannot tell tearing from a shift outside the scanned window. Some numbers in the text disagree with the figures, and the strain-to-energy conversion mixes a coefficient and a strain measure that do not match.

**In plain language.** The authors can see how the colour of light absorbed by an atom-thin material changes across tiny bumps and dents. They show that it shifts slightly near the edge of each dent. Why it shifts, how much the material is stretched, and whether it is torn are reasonable ideas that these measurements do not settle.

## 2. What the paper establishes

- A repeatable blueshift of the fitted A-exciton energy towards indent rims (B-02), seen as a ring in a map of a second sample (B-06), with no resolvable resonance at the indents in the scanned window (B-01). The effect is visible in the unfitted amplitude and phase maps.
- An unstrained reference near 1.745 eV (B-05); an irregular energy landscape on the pillar device, different from the indent pattern, reproduced in character along a second row (D-01, D-07).
- A topography-based model that rules out full adhesion of an untorn layer on the indent (C-02), and a modelled strain of about 1 % on a pillar (D-02).
- Methods done well: co-recorded topography and optics, high-harmonic demodulation with approach curves, a bare-PMMA indent control that shows no dispersion, and cited below-1 meV capability of the technique (A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Strain magnitude and sign are not measured (C-04, C-05, C-08, E-05)

A blueshift is consistent with compression, but no independent strain measure is given and screening, doping, released built-in strain and topography are not excluded. The rise extends about 2 µm into flat terrain (Fig. 2D), and the paper's own model predicts a redshift there (Fig. S6C). Adhesion and tearing are never varied. "Over an order of magnitude smaller" sets measured shifts, equivalent to about 0.2–0.4 % if all strain, against 10–40 % modelled in the crater, where nothing was measured; at positions with data the magnitudes differ by a small factor and the sign is opposite. No strain value is derived from the data, so s-SNOM is not yet shown to measure strain. Resolution: a measured strain map with uncertainty, checked by co-located Raman.

#### I-2: Tearing is one of several explanations for the lost resonance (B-07, C-06, C-09)

The window is about 35 meV while the model predicts shifts of hundreds of meV, so an intact, strongly strained layer would also show no resonance; slopes also disturb the signal. The AFM evidence is hand-outlined shallow features around one indent (Fig. S7). Tearing is documented for indented WSe₂ by other groups, under conditions that also leave some indents intact [C-005]. Resolution: SEM of the measured indents, or spectra over a much wider range.

#### I-3: Pillar data do not carry the model agreement or the intactness claim (D-05, D-08, D-09)

"Consistent with several pillars" rests on one comparison, in which the model has its minimum at the apex and the data their maximum (about 1.748 eV); the paper's explanation, non-uniform relaxation, is not tested. Redshifts of order 10 meV flank some pillars, which supports modest tension there but not dominance, and intactness rests on the model. Resolution: fits with uncertainties averaged over all pillars, a flat reference on the same stack, and an account of the apex points.

#### I-4: The two platforms are not a controlled comparison (D-10)

WSe₂ source, hBN cap, substrate and geometry all differ, and strain is not extracted. The landscapes differ; that the transfer method causes it is not isolated. Resolution: matched stacks.

#### I-5: The single-photon conclusion lacks co-location (E-03)

One antibunched trace per platform is shown. No emitter is placed on a near-field map. The roughly 180 meV gap between the indent emitter (about 791 nm) and the free exciton does argue against trapping in the smooth resolved landscape, but not against confinement in unmeasured or unresolved regions. Resolution: emitter positions correlated with near-field spectra.

#### I-6: The abstract's strain-induced, sub-diffraction mapping (A-04)

Sub-micrometre variation of the resonance is shown; that it is strain-induced is inferred. Resolution: as I-1.

## 4. Minor and cosmetic points

- The indent shift reads about 23 meV in Fig. 2D (1.742 to 1.765 eV), against "1.746 to 1.76 eV, ~15 meV" (B-04, Contradicted).
- The −63 meV/% value was measured near room temperature, not 10 K; the 10 K compressive value for WSe₂ is −120 meV/% [C-002] (C-01).
- SI 7 applies −63 meV/%, defined per percent of biaxial strain [C-001], to ε_xx+ε_yy (ref. 15 does the same [C-003]). Against that source the modelled shifts are twice too large; against the 10 K value of −120 meV/% they are about right. State the coefficient per unit of trace (C-03).
- The pillar text quotes 1.76 to 1.725 eV "as shown by the markers" of Fig. 5G; no marker reaches 1.76 eV (they span about 1.69–1.75 eV), though Fig. 5E reaches about 1.755 eV elsewhere on the line (D-04, Contradicted).
- "High yields" of single-photon emitters are not counted: one antibunched trace per platform is shown. The argument needs only that both host emitters (E-02).
- The pillar model is compared with a MoS₂ nanocone study [C-004] (D-03).
- Fig. S4's colour scale (1.730–1.750 eV) shows no "larger energy window" and its 2 µm spot cannot resolve a crater (C-07); agreement with near field is in sign only (B-03).
- Resolution of about 40 nm is not measured on these data, and map pixels are about 0.1 µm (A-03).
- The bare-PMMA control shows strong contrast within 1 µm and is labelled with an "s2L" reference (A-05). The DBR's lack of effect is asserted (A-06).
- Rim displacement as the source is a hypothesis (C-10); flank dips at 11 and 30 µm are comparable to other variation (D-06).
- g(2)(0) is quoted without fit uncertainty (E-01); tear-edge defect states are stated as fact (E-04).
- Pillar height is given as 60, 60–80 and 80 nm. Fig. S6's caption mentions a shaded box that is not visible, and Fig. S6C plots points inside the crater where the text says no energy was extracted. Refs. 30 and 39 carry malformed DOI links.
- No data or code availability statement.

## 6. References

Refs. 16, 22, 34 and 37 report what they are cited for, ref. 16 with a different temperature and strain measure from those implied. Ref. 15 supports the strain range and modelling approach; its own conclusion favours dark excitons hybridised with point defects, not tear edges, and already argued against simple bright-exciton trapping. Ref. 36 does not support the WSe₂ comparison. A correction to ref. 36 exists (doi:10.1038/ncomms9080); its content was not read.

## 7. Methods

Near-field acquisition is careful in outline, but fits, parameters, uncertainties and exclusion rules are not shown. Controls cover the PMMA resonance, not the effect of topography on fitted energies, and there is none for the pillar device. The conversion from strain to energy needs its coefficient and strain measure stated consistently. Replication is reasonable for the indent blueshift and thin elsewhere.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Spectra and fits with uncertainties at rim, apex and reference positions, and a consistently defined strain conversion.
2. Co-located Raman to separate strain from other causes of the shift.
3. SEM or similar imaging of the measured indents and pillars.
4. A wider tuning range at the craters.
5. Matched stacks on both platforms, and emitter positions on the mapped devices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: strain-induced shifts resolved below the diffraction limit | established in part |
| B-02: repeatable blueshift towards indent rims | established |
| C-04: compressive strain dominates near the rim | established in part |
| C-05: adhesion and tearing drive the blueshift | established in part |
| C-06: lost resonance is due to tearing | established in part |
| C-08: indentation strain over ten times smaller | established in part |
| C-09: tear-limited strain (puncturing) | established in part |
| D-08: draping gives dominant tensile strain | established in part |
| D-09: pillar devices remain intact | established in part |
| D-10: the two methods transfer strain differently | established in part |
| E-03: emitters not from simple confinement | established in part |
| E-05: s-SNOM as a strain-measurement technique | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior work inferred strain from topography | 1 | Supported | none | Medium |
| A-02 | Sub-meV sensitivity shown before | 1 | Supported | none | High |
| A-03 | About 40 nm resolution | 1 | Partially Supported | Minor | Medium |
| A-04 | Strain-induced shifts resolved below the diffraction limit | 2 | Partially Supported | Major | Medium |
| A-05 | Bare-PMMA control | 2 | Partially Supported | Minor | Medium |
| A-06 | DBR has no effect | 1 | Unsupported | Minor | Medium |
| B-01 | No resolvable resonance at the indents | 1 | Supported | none | High |
| B-02 | Repeatable blueshift towards the rim | 2 | Supported | none | High |
| B-03 | Agreement with far-field reflectivity | 1 | Partially Supported | Minor | Medium |
| B-04 | 1.746 to 1.76 eV, about 15 meV | 2 | Contradicted | Minor | High |
| B-05 | Unstrained resonance at 1.745 eV | 1 | Supported | none | Medium |
| B-06 | Ring-like blueshift on a second sample | 2 | Supported | none | Medium |
| B-07 | Tears seen in AFM | 2 | Partially Supported | Major | Medium |
| C-01 | Coefficient range at 10 K | 1 | Partially Supported | Minor | High |
| C-02 | Full-adhesion model predicts −10 to 40 % | 2 | Supported | none | Medium |
| C-03 | Converting strain to energy with −63 meV/% | 2 | Partially Supported | Minor | Medium |
| C-04 | Compressive strain near the rim | 2 | Partially Supported | Major | Medium |
| C-05 | Adhesion and tearing drive the blueshift | 2 | Partially Supported | Major | Medium |
| C-06 | Missing resonance means tearing | 2 | Partially Supported | Major | High |
| C-07 | Far-field maps over a larger window | 1 | Unsupported | Minor | High |
| C-08 | Strain over ten times smaller than inferred | 2 | Partially Supported | Major | High |
| C-09 | Tear-limited strain captured | 2 | Partially Supported | Major | Medium |
| C-10 | Rim displacement is the likely source | 2 | Partially Supported | Minor | Medium |
| D-01 | Less symmetric, both blue and red shifts | 1 | Supported | none | Medium |
| D-02 | Modelled strain around one pillar | 1 | Supported | none | Medium |
| D-03 | Modelled energies agree with far-field literature | 2 | Unsupported | Minor | High |
| D-04 | Measured 1.76 to 1.725 eV | 2 | Contradicted | Minor | High |
| D-05 | Model consistent with several pillars | 2 | Unsupported | Major | High |
| D-06 | Red shift around pillars at 11 and 30 µm | 2 | Partially Supported | Minor | Medium |
| D-07 | Row 4 repeat | 1 | Supported | none | Medium |
| D-08 | Draping gives dominant tensile strain | 2 | Partially Supported | Major | Medium |
| D-09 | Pillar devices remain intact | 2 | Partially Supported | Major | Medium |
| D-10 | The two methods transfer strain differently | 2 | Partially Supported | Major | High |
| E-01 | g(2)(0) below 0.1 | 2 | Partially Supported | Minor | Medium |
| E-02 | High yields from both techniques | 2 | Unsupported | Minor | High |
| E-03 | SPE is not simple strain confinement | 3 | Partially Supported | Major | Medium |
| E-04 | Tears create sub-gap defect states | 2 | Partially Supported | Minor | Medium |
| E-05 | Robust, non-destructive strain measurement | 2 | Partially Supported | Major | High |
| E-06 | Previously unattainable measurements | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Frisenda et al. 2017 | full_text | confirmed |
| C-002 | Henríquez-Guerra et al. 2023 | full_text | confirmed |
| C-003 | Abramov et al. 2023 | full_text | confirmed |
| C-004 | Li et al. 2015 | full_text | confirmed |
| C-005 | Stage et al. 2026 | full_text | confirmed |
| C-006 | Dash et al. 2026 | full_text | confirmed |
| C-007 | Roche et al. 2025 | full_text | confirmed |
| C-008 | Ocelic et al. 2006 | metadata | unverified |
| C-009 | Wilkinson et al. 2016 | none | unverified |

## Appendix C: Limits of this review

- No raw data or code; all plotted values are read from the PDF figures (about ±0.001 eV on the 450 dpi panels).
- Refs. 18–21, 23, 33 and 35 were not read; the checklist benchmarks C-008 and C-009 were not opened.
- The novelty check rests on a short web search.
- The correction to ref. 36 was not read.
- The note on the strain conversion rests on the SI's written definition; the code could differ.
