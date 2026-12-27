# Review of "Local electronic structure of the Co2+ ions in the disordered perovskite phase of Ba3CoNb2O9: a temperature-dependent X-ray absorption and magnetic circular dichroism study"

| | |
|---|---|
| Paper | arXiv:2611.14072v2 (published as doi:10.1088/1361-648X/aec212; the published text was not reviewed) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Co L2,3 XAS and XMCD on disordered Ba3CoNb2O9 and compares them with multiplet cluster calculations, concluding that Co2+ keeps an effectively cubic environment with a Jeff = 1/2-like doublet. The divalent high-spin state and an isolated Kramers doublet are well supported. The "effectively cubic" and "not larger than 100 meV" statements are supported only in narrower form, because the temperature dependence shown disfavours the negative-sign (mainly trigonal) distortion but does not separate +100 meV distortions from the cubic case. The XMCD comparison is compatible with the model but does not test it strongly, and the explanation offered for the lower bulk moment is not established.

**In plain language.** The measurements show that the cobalt ions are in the expected charge state and behave at low energies like tiny two-state magnets. The data cannot yet say how perfectly symmetric the surroundings of each cobalt ion are. A few numbers and citations also need correction.

## 2. What the paper establishes

- Average disordered cubic perovskite structure with random B-site occupation (A-04, A-06).
- Co is predominantly 3d7, high-spin Co2+ (C-01, E-04), measured with a bulk-sensitive method suited to Ba compounds, with a CoO energy reference (B-01, B-02).
- Small spectral change to 150 K and a clear one at 300 K, consistent with thermal population of excited states (C-02, C-05).
- Model level scheme: 42 meV gap in cubic symmetry, smaller under distortion (C-04, C-06, C-10); reproduced by an independent ionic calculation made for this review.
- A uniform trigonal field of −100 meV is disfavoured, mainly by the 778.5 eV feature (C-07).
- The cluster ground doublet carries about 2.26 µB (D-02), and 6 T does not fully polarize the moments (D-01).
- A Kramers doublet well separated on the exchange scale, motivating pseudospin-1/2 descriptions and disorder studies (E-06, E-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The data shown do not establish an effectively cubic field or a general 100 meV bound (C-08, C-09, E-05)

The paper words the bound cautiously ("Perhaps one can conclude"), but the abstract states the cubic environment without that caution. Curves extracted from Figs. 2 and 4 give, for the change at 778.5 eV from 20 to 150 K (percent of peak height): measured −0.8; cubic −2.5; D3d −100 meV −5.8; D4h −100 meV −3.9; D3d +100 meV −3.0; D4h +100 meV −2.5, with an estimated uncertainty of 1 to 2 (not a formal error bar; area normalization moves the measured value between −0.9 and +0.3). The measured differences are those of the plotted curves, rescaled once by the 20 K fit. So the data are clearly weaker than D3d −100 meV, but not resolvably weaker than the cubic or +100 meV cases. The smallness is specific to that feature: over the whole L3 line the measured 20→150 K difference (rms 2.1 % of peak, noise included) is not smaller than the cubic calculation (1.2 %), although D3d −100 meV (2.9 %) still fits it worst. Line-shape fits, which are crude (7–9 % residual), do not prefer the cubic model. A distribution of distortions is not modelled. What would resolve it: difference spectra with error bars and a fit of the distortion (sign, symmetry, magnitude, spread), including the recorded LV spectra.

#### I-2: XMCD does not validate the model as strongly as stated, and the moment deficit is unexplained (D-04, D-05)

The XMCD amplitude is set by an adjusted exchange field, the 150 K signal is barely above noise and no other model is compared. In the cited magnetization data, 1.65 µB is the Van Vleck-corrected saturated moment (ref. [7], Fig. 12), 27 % below the 2.26 µB of the cluster; exchange effects are not shown to explain a deficit that persists at saturation. What would resolve it: sum-rule analysis, a comparison with distorted models, and single-ion magnetization along [111] against data normalized to measured composition.

## 4. Minor and cosmetic points

- A-03: ref. [7] Fig. 13 shows a positive nearest-neighbour correlation (about +0.10 at 4.1 Å); the negative one (about −0.09) is at the second neighbour.
- D-03: 1.65 µB is an extrapolated saturated moment; the 25 T reading is about 1.85 µB.
- B-03: ref. [25] covers Ti and V oxides, not Co2+ compounds (abstract read; full text not reached).
- A-05: Co occupancy 0.360(5) differs from 1/3 by 5.3 quoted uncertainties.
- E-02, E-03: Jeff = 0.833 is undefined. An ionic check gives about 0.53 for Jeff = S + L_eff, close to ideal; 0.833 equals the ideal spin expectation value. The published version adds a definition of L_eff, which was not used to re-judge v2; read literally it gives 1.12 in the same check, not 0.833.
- E-07: 10Dq = 0.603 eV has no uncertainty or sensitivity.
- C-03: agreement of spectra does not show the parameters are unique.
- E-01: printed weights give 2.84–2.85 holes, not 2.86.
- A-01: ref. [8] could not be reached.
- The abstract of the PDF lacks "on average", which the arXiv listing has.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. [9], [15], [17] support their use. Ref. [7] supports the freezing and polarization statements but not the nearest-neighbour correlation or the description of 1.65 µB. Ref. [25] does not support its use (abstract read). Ref. [31] supports its use in part. Ref. [8] could not be accessed.

## 7. Methods

iPFY is a sound choice, with the line fit not shown. Model parameters are listed openly; their sensitivity is not. The distortion and XMCD comparisons are visual where numerical ones are needed. Structure is well characterized; composition of the measured crystal is not checked chemically. The data deposit could not be opened from this run.

## 8. What would settle the open questions

1. Quantitative fit of the low-symmetry field to temperature differences and LH/LV spectra, with uncertainties.
2. XMCD sum rules and distorted-model XMCD comparison.
3. Composition measurement and a single-ion magnetization calculation against the 25 T data.
4. Definition and recomputation of Jeff; correction of the 1.65 µB, correlation and ref. [25] statements.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-09: distortions not larger than 100 meV | established in part |
| E-05: effectively cubic environment | established in part |
| E-06: Jeff = 1/2-like pseudospin doublet | established |
| D-05: XMCD shows the cubic model captures the structure | established in part |
| E-08: platform for disorder studies | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | three polymorphs | 1 | Cannot Evaluate | Minor | Low |
| A-02 | no freezing to 50 mK | 1 | Supported | none | Medium |
| A-03 | AF nearest-neighbour correlations | 1 | Contradicted | Minor | Medium |
| A-04 | disordered cubic structure | 1 | Supported | none | High |
| A-05 | Nb:Co agrees with 2:1 | 1 | Contradicted | Minor | High |
| A-06 | no extra reflections | 1 | Supported | none | Medium |
| B-01 | line-fitting iPFY | 1 | Supported | none | Medium |
| B-02 | emission overlap | 1 | Supported | none | Medium |
| B-03 | U, Δ from Co2+ photoemission | 1 | Contradicted | Minor | Medium |
| C-01 | Co2+ fingerprint | 1 | Supported | none | High |
| C-02 | thermal population | 1 | Supported | none | Medium |
| C-03 | agreement validates parameters | 2 | Partially Supported | Minor | Medium |
| C-04 | 42 meV gap | 1 | Supported | none | High |
| C-05 | 778.5 eV behaviour | 1 | Supported | none | High |
| C-06 | distortion reduces gap | 1 | Supported | none | High |
| C-07 | trigonal −100 meV rejected | 2 | Supported | none | Medium |
| C-08 | experiment weaker than models | 2 | Partially Supported | Major | Medium |
| C-09 | distortion bound 100 meV | 2 | Partially Supported | Major | Medium |
| C-10 | other cases more modest | 1 | Supported | none | High |
| D-01 | not polarized at 6 T | 1 | Supported | none | High |
| D-02 | cluster moment 2.26 µB | 1 | Supported | none | High |
| D-03 | 1.65 µB at 25 T | 1 | Contradicted | Minor | High |
| D-04 | deficit from collective effects | 2 | Unsupported | Major | Medium |
| D-05 | XMCD validates cubic model | 2 | Partially Supported | Major | Medium |
| E-01 | 2.86 holes | 1 | Partially Supported | Cosmetic | High |
| E-02 | Jeff = 0.833 | 2 | Unsupported | Minor | Medium |
| E-03 | admixture explains Jeff | 2 | Unsupported | Minor | Medium |
| E-04 | predominantly d7 | 1 | Supported | none | High |
| E-05 | effectively cubic | 2 | Partially Supported | Major | Medium |
| E-06 | pseudospin-1/2 doublet | 2 | Supported | none | Medium |
| E-07 | 10Dq = 0.603 eV | 1 | Partially Supported | Minor | Medium |
| E-08 | platform for disorder | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., arXiv:2604.18794 (ref. 7) | full_text | confirmed |
| C-002 | Bocquet et al. 1996 (ref. 25) | abstract | confirmed |
| C-004 | Haupricht et al. 2010 (ref. 31) | full_text | confirmed |
| C-005 | Burnus et al. 2008 (ref. 9) | full_text | confirmed |
| C-006 | Ferreira-Carvalho et al. 2025 (ref. 15) | full_text | confirmed |
| C-007 | Achkar et al. 2011 (ref. 17) | full_text | confirmed |
| C-013 | Published version, J. Phys.: Condens. Matter 38, 485501 | full_text | confirmed |
| C-014 | arXiv listing of 2611.14072v2 | abstract | confirmed |
| C-015 | Erratum to ref. 18, doi:10.1038/srep01428 | metadata | unverified |
| C-012 | Treiber and Kemmler-Sack 1982 (ref. 8) | none | unverified |

The checklist cards' own benchmark sources are listed in the cards and were not used as a basis for any finding.

## Appendix C: Limits of this review

- Ref. [8] not reached; data deposit (doi:10.17617/3.RGQZTA) not reachable; no raw spectra.
- The spectral comparison uses curves extracted from the PDF figures, with the reviewer's own scaling and background fit. Its uncertainty is an estimate, its values depend on normalization, and it is weaker evidence than a comparison of the original spectra would be.
- The ionic multiplet check omits explicit ligands; the cluster code was not rerun.
- Only the parts of long sources relevant to the cited statements were read.
- The published journal version was not reviewed.
