# Review of "Pronounced Site Preference in Cr-Doped Mn-Based M-Type Hexaferrites and Its Chemical Origins"

| | |
|---|---|
| Paper | arXiv:2609.37720v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification: partial | one radius source unopened; paper references checked for records only |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Cr substituted into KSb3Mn9O19 goes preferentially to the Kagome (Mn3) site, that Mn2 vacancies and Sb/Mn mixing accompany it, that crystal-field, bonding and strain effects explain this, and that the 25% sample becomes a spin glass. The diffraction data support a Mn deficiency on Mn2 and Sb/Mn mixing on Sb2, and the EDS and bond-length trends make a Kagome preference plausible but not quantified. The spin-glass claim is not established: any movement of the AC peaks with frequency is at or below the plot resolution and is not quantified. The most consequential analytical problem is that the all-trivalent charge assignment conflicts with the paper's own crystal data, which indicate Sb near 5+ and substantial Mn2+; several mechanistic arguments use the wrong ions.

**In plain language.** The authors added chromium to a manganese oxide and asked where it goes. It probably favours one set of sites, but the measurements do not show how strongly. The atomic distances they report point to different electric charges on the metals than the paper assumes. The data shown do not demonstrate the claimed new magnetic "glass" state.

## 2. What the paper establishes

- A doped series of the same structure type forms, with lattice parameters and one Mn3-O bond changing with loading (A-01, A-02, A-04).
- Six single-crystal refinements whose distances and cell volumes are reproducible from the tabulated values; Mn2 is under-occupied by 7-14% in doped crystals, far more than Cr substitution could mimic (B-05, D-04).
- The Mn fraction on Sb2 varies with x, with a minimum near 6.67% (B-07).
- The crystal-field numbers are correct for a d3 ion with one common splitting (D-02), and ionic size alone is a poor explanation (D-07).
- Paramagnetic behaviour with strong antiferromagnetic coupling, a persisting anomaly near 45 K, no long-range ferromagnetism and no sharp heat-capacity anomaly (C-03, E-02, E-05, E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-glass state is not shown (E-07)

The only evidence is a frequency shift of the low-temperature AC peak at x = 25%. In Fig. S4c the peak apices align across frequencies to within about two figure pixels (0.3 K), like the 10% and 16.7% samples that the text calls frequency independent. In Fig. 4e the drawn arrow bends by about 0.3-0.4 K, no more than one temperature step. No peak temperatures, shift parameter, out-of-phase signal or irreversibility/memory test is given. A shift may exist below the plot resolution; numerical data would decide it. The verdict rests on embedded-figure resolution, hence Medium confidence.

### 3.2 Major

#### I-2: Oxidation states conflict with the paper's own structures (C-01, B-06)

With Sb3+ and Mn3+ the formula carries +37 against -38 for 19 oxide ions, and less with the refined vacancies. Bond-valence sums from Table S2 are 5.1-5.7 for Sb2 and 4.9-5.5 for Sb1, about 1.8-2.0 for Mn1 and Mn2 with the Mn2+ parameter, and about 2.7 for Mn3 [C-002, C-003]. The cited parent paper itself says the charge does not balance with both ions 3+ [C-001]. One XPS component per peak does not fix valence. The Mn/Sb mixing stands; the labels Mn3+/Sb3+ do not. The Sb3+ superexchange sketch (Fig. S3) and arguments about Mn3+ on Mn2 need revisiting. XANES or Mossbauer with standards, plus oxygen content, would resolve it.

#### I-3: Site preference is not quantified (B-01)

The Cr trace on Kagome lines is 2.0-2.2 at.% against 1.5-1.6 at.% on Mn2 lines and 1.5-1.7 at.% on the Sb1 columns, which hold no Cr. This favours a Kagome preference, and the shrinking long Mn3-O1 bond supports Cr on Mn3. With no background model, counting errors or site fractions, and only x = 10% mapped, how pronounced the preference is cannot be said. Neutron diffraction would give site fractions directly.

#### I-4: Cr content is assumed from loading (A-03)

SEM-EDS is described and listed in the conclusion but no result is given. Every composition dependence uses nominal x.

#### I-5: The mechanism is only partly supported (D-01, D-03, D-06)

A d3 preference for octahedral coordination is reasonable. The bond-length argument against Sb2 fails because the paper places the larger Mn3+ there. The strain argument rests on a correlation whose R2 falls from 0.98 to 0.34 when the x = 0 and 3.33% points are left out, and gives no causal direction. A charge-matching explanation (Cr3+ replacing Mn3+ where Mn3+ sits) is not considered. DFT substitution energies with correct charges would test the factors.

#### I-6: "Similar to the parent" overlooks a large low-temperature change (E-01)

In Fig. 4a the undoped curve is scaled by 0.333; near 40 K it is roughly 2-4 times the doped curves. Its direct and inverse panels also disagree there (about 0.8 against about 4-5 emu/mol/Oe), which needs correcting before the size can be fixed.

#### I-7: Heat-capacity entropy is not robust (E-08)

A single Debye term fitted at 70-100 K sets the background; the resulting entropies scatter by a factor of two without uncertainties, yet are read as fluctuation strength and, via the abstract, as support for the spin glass.

#### I-8: The broad conclusions rest on the items above (F-01, F-02)

One dopant in one host gives observations and hypotheses; no design rule is stated and tested.

## 4. Minor and cosmetic points

- B-02: Mn2 lines show no Cr excess over Cr-free Sb columns, but no detection limit is given.
- A-05: the Sb2 "vacancies" of up to 26.7% are Mn mixing fractions.
- B-03: all Cr on Mn3 would give 0.2-1.5% apparent deficiency; 0.5-3.2% is observed, so this does not validate Cr placement.
- B-04: line-profile peak asymmetry has no noise estimate.
- B-08: introduction puts Mn3+/Sb3+ mixing on Mn1; it is on Sb2.
- C-02: moment scatter is comparable to the drop; x = 0 gives 5.35 against 4.95 in ref. 40.
- C-04: fit range 100-300 K in text, 200-300 K in caption.
- D-05, E-03, E-04, E-09: correlation, bond-distance step, theta jumps and entropy-deficit inferences are over-read.
- F-03: BaSn6Co6O19 is reported as a long-range antiferromagnet [C-005]; refs 50-51 concern Ba, not Sr, cobalt titanate [C-006].
- Editorial: p. 8 heading says Mn2 where Mn3 is meant; p. 5 swaps the coordination numbers of Mn2 and Mn3; refs 31-33 duplicate 7, 25, 15; ref. 54 is an absorption-correction paper cited for structure solution (from its title); the supplement link is "xxxxxxx"; wR2 0.512 in Table S1.

## 6. References

Ref. 40 supports the occupancy and anomaly statements in part and itself flags the charge imbalance. Ref. 52 contradicts its use; ref. 51 concerns the Ba compound. Refs 66-71 were not opened; the verdicts that touch them rest on the paper's data.

## 7. Methods

Sound: series synthesis with consistent lattice trends, six single-crystal refinements with full coordinate tables, complete DC magnetic and heat-capacity series, atomic-resolution imaging of the framework. Gaps: no measured composition, EDS without background or errors, valence from XPS alone, AC without numerical analysis, single-model heat-capacity background, few uncertainties, no data or CIF availability statement.

## 8. What would settle the open questions

1. AC data with dense temperature steps, fitted peak temperatures, out-of-phase signal and memory test (resolves the Critical finding; the smallest set).
2. XANES or Mossbauer with standards, and oxygen content.
3. Neutron diffraction for Cr/Mn site fractions at two or more x.
4. Measured composition for every batch.
5. DFT substitution energies with the corrected charges.
6. Corrected Fig. 4a and lattice-background sensitivity analysis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Cr prefers the Kagome site | established in part |
| B-05: Mn2 loss is mainly vacancy | established |
| B-06: Mn vacancies and Mn3+/Sb3+ disorder | established in part |
| D-01: three factors govern selectivity | established in part |
| E-01: magnetism like the parent | established in part |
| E-07: spin glass at 25% | not established |
| F-01: chemical picture of site selection | established in part |
| F-02: design principles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity | 1 | Supported | none | Medium |
| A-02 | Cr enters the structure | 1 | Supported | none | Medium |
| A-03 | Actual Cr content equals loading | 1 | Unsupported | Major | High |
| A-04 | Lattice-parameter trends | 1 | Supported | none | High |
| A-05 | Refined site deficiencies | 2 | Partially Supported | Minor | High |
| B-01 | Cr prefers the Kagome site | 2 | Partially Supported | Major | Medium |
| B-02 | No Cr on Mn2 | 2 | Partially Supported | Minor | Medium |
| B-03 | XRD vacancies confirm Cr on Mn3 | 1 | Unsupported | Minor | High |
| B-04 | Peak asymmetry shows Mn2 vacancies | 2 | Unsupported | Minor | Medium |
| B-05 | Vacancies, not Cr, on Mn2 | 2 | Supported | none | Medium |
| B-06 | Mn vacancies and Mn3+/Sb3+ disorder | 2 | Partially Supported | Major | High |
| B-07 | Non-monotonic Mn on Sb2 | 2 | Supported | none | Medium |
| B-08 | Mixing on Mn1 (introduction) | 1 | Contradicted | Minor | High |
| C-01 | Single-valent Mn3+ and Sb3+ | 2 | Contradicted | Major | High |
| C-02 | Effective moment follows Cr spin | 1 | Partially Supported | Minor | Medium |
| C-03 | Antiferromagnetic Curie-Weiss temperatures | 1 | Supported | none | Medium |
| C-04 | Curie-Weiss fit range | 1 | Contradicted | Minor | High |
| D-01 | Three mechanisms govern selectivity | 2 | Partially Supported | Major | Medium |
| D-02 | Crystal-field stabilisation values | 1 | Supported | none | High |
| D-03 | Bond length excludes Cr from Sb2 | 2 | Unsupported | Major | High |
| D-04 | Mn2 vacancies correlate with Cr | 2 | Supported | none | Medium |
| D-05 | Linear distortion-vacancy relation | 1 | Partially Supported | Minor | High |
| D-06 | Strain creates the vacancies | 2 | Unsupported | Major | High |
| D-07 | Ionic size is not enough | 1 | Supported | none | Medium |
| E-01 | Magnetism like the parent | 2 | Partially Supported | Major | Medium |
| E-02 | 45 K anomaly persists | 1 | Supported | none | High |
| E-03 | Sudden Mn3-Mn3 contraction | 1 | Unsupported | Minor | High |
| E-04 | Structural causes of theta jumps | 2 | Unsupported | Minor | Medium |
| E-05 | No ferromagnetic ordering in M(H) | 1 | Supported | none | Medium |
| E-06 | No heat-capacity lambda anomaly | 1 | Supported | none | Medium |
| E-07 | Spin glass at 25% Cr | 2 | Unsupported | Critical | Medium |
| E-08 | Entropy tracks fluctuation strength | 2 | Unsupported | Major | Medium |
| E-09 | Entropy deficit confirms no order | 1 | Unsupported | Minor | High |
| F-01 | Chemical picture of site selection | 2 | Partially Supported | Major | Medium |
| F-02 | Design principles | 2 | Partially Supported | Major | Medium |
| F-03 | Earlier frustrated hexaferrites all spin glasses | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen, Calder, Paddison et al., ASb3Mn9O19 (A = K or Rb): New Mn-Based 2D Magneto | full_text | confirmed |
| C-002 | Brown, I. D., Recent Developments in the Methods and Applications of the Bond Va | full_text | confirmed |
| C-003 | Ashwin Kishore et al., Theoretical and Experimental Investigation on Structural, | full_text | confirmed |
| C-005 | Shlyk and Niewa, BaSn6Co6O19, a novel frustrated antiferromagnet with the magnet | abstract | confirmed |
| C-006 | Batlle, Labarta, Martinez et al., Spin glass transition in BaCo6Ti6O19, Journal  | abstract | confirmed |
| C-008 | Shannon, Revised effective ionic radii, Acta Crystallographica A 32, 751 (1976) | none | unverified |

## Appendix C: Limits of this review

No raw data or CIFs. Values from plots were read from the embedded figures (EDS about +/-0.2 at.%; AC peaks about +/-0.3 K). Refs 1-39 and 41-71 were checked for bibliographic records where the lookup succeeded, not for content, except 51 and 52. Ref. 40 was read as its preprint. The Mn bond-valence parameters come from a secondary source. The furnace atmosphere and refinement model are unstated.
