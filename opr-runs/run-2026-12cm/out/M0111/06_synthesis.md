# Review of "Leveraging kinetic limitations to enhance the thermal and mechanical stability of metastable V0.25Al0.25N0.50 via oxygen addition"

| | |
|---|---|
| Paper | arXiv:2612.30623v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares sputtered V-Al nitride and V-Al oxynitride films (about 11 at.% O) after 30 min vacuum anneals, and explains the difference with DFT vacancy and migration energies. The central experimental result holds: hexagonal (w-) AlN is detected in the nitride at 900 °C and is not detected in the oxynitride up to 1300 °C. Its own atom probe and TEM data also show that the oxynitride does decompose, forming Al- and O-rich amorphous grain-boundary walls, so "single-phase" and "absence of decomposition" need narrowing, and limited oxygen mobility "up to annealing temperatures of 1300 °C" is not shown. Two central DFT numbers do not mean what they are called: the "oxygen vacancy formation energy" of 5.02 eV is the mean of one nitrogen and two oxygen values, and the 6.95 eV "average minimum" activation energy is not a minimum of the plotted data. Oxygen-related kinetic hindrance remains a plausible explanation, but it is not demonstrated.

**In plain language.** Adding oxygen to this hard coating delays the appearance of an unwanted crystal phase by at least 400 °C. The film still changes internally at high temperature, more than some sentences say. The computer calculations used to explain the delay contain an averaging mistake, and the claim that they predict stability temperatures is not shown.

## 2. What the paper establishes

- Film compositions, V/Al near 1, and no annealing-induced composition change (A-01, A-04, A-05).
- h-AlN in the nitride at 900 °C by SAED (B-10) and none detected in the oxynitride to 1300 °C by XRD and SAED (B-09); under the paper's definition, a stability difference above 400 °C (B-12).
- A detailed decomposition sequence from APT and EDX in both films (C-01 to C-05, C-07, C-08), including amorphous O- and Al-rich walls at 1300 °C.
- Calculated barriers and formation energies for every site, plotted in full (D-01, D-03, D-04).
- Oxynitride hardness and modulus unchanged within error to 1300 °C (F-08).
- Correlating XRD, APT and TEM on the same films is a strength.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The oxynitride activation energy mixes species (D-06)

At ζAl = 0.67, Fig. 5d holds two O points (5.72, 5.90 eV; read ± 0.1) and one N point (3.43 eV). Their mean and sample standard deviation are 5.02 ± 1.38 eV, the value the text calls the oxygen vacancy formation energy (p. 37; D-07, Minor, because O-only values are higher). The barrier added to it (1.93 eV) is from N only. The 6.95 eV is also called the average minimum non-metal Ea, but the same rule applied to N at ζAl = 0.33 and 0.50 in Fig. 5c,d gives about 2.2 and 3.2 eV (± 0.2), below the nitride's 4.52 eV. The authors can reply that both non-metals must move, so O sets the minimum. That supports the ordering: O vacancies (3.9-6.2 eV) are the costliest non-metal vacancies, and O-only estimates exceed 4.52 eV (about 6.8 eV at 0.33, 7.5 eV at 0.67). It does not fix the size of the gap, since the O barrier at 0.50 is hidden in Fig. 5c. The graphical abstract's 154 % needs recomputing. Resolve with a per-species table and one stated rule.

![Panels c and d of Fig. 5](figures/fig5cd.png)

*What to look at: in panel d the shaded bar at ζAl = 0.67 spans one green (N) and two orange (O) points. From Fig. 5c,d of Fekete et al., arXiv:2612.30623v1; cropped.*

#### I-2: Limited oxygen mobility to 1300 °C is not shown, and the mechanism is not isolated (E-02, E-03)

The conclusion infers from "comparatively homogeneous" O that O mobility is limited up to 1300 °C (p. 37). Fig. 3j and 4l and p. 23 and 26 show O gathering at grain-boundary walls at 1300 °C (about 10 to 23 at.%). The data support homogeneity to 1100 °C only. Metals separate while h-AlN stays absent, so something besides metal mobility delays it, but an O-rich amorphous wall that resists crystallising, or altered boundary transport, would do so without bulk O-vacancy formation being rate limiting. The calculation has no boundaries and omits the metal vacancies the text expects. Resolve with calorimetry or isothermal kinetics on both films and EELS of the walls.

#### I-3: No quantitative link between Ea and stability temperature (E-01, E-05)

The only quantitative comparison is a ratio 1.54 beside a lower bound of 400 °C; no relation from Ea to temperature is given, and two films cannot test a predictor. A single-jump Arrhenius estimate (T = Ea/(k ln(ν t)), ν = 1e13 /s, t = 1800 s; a rough calculation of mine) gives about 1130 °C for 4.52 eV, above the observed nitride limit of at most 900 °C, so perfect-crystal energies are not the operative nitride barrier. Kümmerl et al. [C-003] report a (Cr,Al)(O,N) case where a high O vacancy energy does not raise the limit.

#### I-4: The mechanical contrast is mostly within the error bars (F-07, F-09)

Nitride hardness: 31.9 ± 1.6 (as deposited), 33.5 ± 2.7 (800 °C), 30.0 ± 1.7 (900 °C), 28.2 ± 1.6 GPa (950 °C). The 900 °C change is 0.8 to 1.1 combined error bars, so "decreases substantially after annealing at 900 °C" is not shown; a drop of about 10 % by 950 °C is marginal. The nitride modulus at 950 °C equals its as-deposited value within errors. The oxynitride's retention is shown (F-08). The clearer mechanical difference may be the nitride's cracking and delamination, whose image is in an unavailable supplement.

![Fig. 6 modulus and hardness](figures/fig6.png)

*What to look at: the nitride error bars at 900 °C overlap those at 800 and at 950 °C. From Fig. 6 of Fekete et al., arXiv:2612.30623v1; cropped.*

## 4. Minor and cosmetic points

- "Single-phase" (B-06) and "absence of decomposition" (B-07) after 1300 °C conflict with the paper's own APT and TEM, which show decomposition "comparable to 900 °C for the V0.25Al0.25N0.50 film" (p. 23) and 2 nm amorphous walls (p. 26). The statements should read "no crystalline hexagonal phase"; the conclusions already say this.
- The 5.02 eV "Ef for oxygen" averages one N and two O values (D-07); O-only values are higher.
- Oxygen at 800 °C is 10.2 at.% in Table 1, outside the text's 10.7-11.2 (A-02).
- Metal vacancies are expected by charge balance but the ratios do not resolve them (A-03).
- The XRD signal near 36° is weak at 900 °C and not discernible at 950 °C (B-02); "below 900 °C" is not shown (B-03); SAED does not locate the nitride limit (B-11).
- Peak broadening does not date the spinodal onset (B-04); stress was not measured (B-05).
- The DFT cell lacks metal vacancies and predicts the opposite lattice-parameter trend with O (B-08).
- Reference [44] is PBEsol although PBE is named (D-09). Single-image NEB accuracy could not be checked (D-08).
- Vacancy-before-migration argument does not follow (D-02); the 4.71 eV uses an N formation energy (D-05).
- No 800 °C oxynitride image is shown (C-06). Delamination "above 950 °C" refers to anneals the methods do not list, and Fig. S1-1 is missing (C-09).
- O solubility in w-AlN and the (Ti,Al)(O,N) temperatures could not be checked (E-04, G-04).
- Modulus and age-hardening statements are within error (F-02, F-03, F-05, F-06).
- Oxynitride (200) and (220) XRD reflections vanish after annealing without comment (Fig. 1b). The arXiv listing abstract lacks the PDF abstract's last sentence. No data availability statement.
- Cosmetic: p. 22 cites Fig. 1a,b for broadening shown in Fig. 1c.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[24], [30], [53], [22], [26] support their use (abstract or preprint). [19] supports in part. [44] does not support the PBE attribution. [28], [25], [55], [50], [21] could not be read well enough to judge.

## 7. Methods

ERDA composition work is sound. APT, EDX and TEM are rich but qualitative and one sample per state. The stability limit needs local probes near 800-900 °C. The DFT site-resolved data are fully shown, but the reduction to single numbers is flawed. Indentation lacks indent counts, error definition and depth.

## 8. What would settle the open questions

1. Per-species table of Eb and Ef with one selection rule (resolves I-1).
2. DSC or isothermal Arrhenius kinetics of both films (I-2, I-3).
3. EELS or proxigrams across the 1300 °C walls, and at 1100-1200 °C (I-2).
4. Indent statistics at 800-950 °C and adhesion tests (I-4).
5. SAED of the 800 °C nitride.

There are no Critical findings; items 1 to 4 cover the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-10: h-AlN in nitride at 900 °C | established |
| B-09: no h-AlN in oxynitride to 1300 °C | established |
| B-12: stability enhanced by more than 400 °C due to O | established |
| E-01: quantitatively consistent with DFT | established in part |
| E-02: originates from O-limited kinetics | established in part |
| F-07: nitride hardness drops substantially at 900 °C | established in part |
| F-08: oxynitride E and H unaffected | established |
| F-09: O amplifies mechanical stability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | V/Al ratio | 1 | Supported | none | High |
| A-02 | Oxygen range | 1 | Contradicted | Minor | High |
| A-03 | Metal vacancies from overstoichiometry | 1 | Partially Supported | Minor | Medium |
| A-04 | Composition retained | 1 | Supported | none | High |
| A-05 | Origin of nitride oxygen | 1 | Supported | none | Medium |
| B-01 | As-deposited nitride structure | 1 | Supported | none | High |
| B-02 | XRD h-AlN signal | 1 | Partially Supported | Minor | Medium |
| B-03 | Onset below 900 °C | 1 | Unsupported | Minor | Medium |
| B-04 | Spinodal onset from broadening | 1 | Partially Supported | Minor | Medium |
| B-05 | Lattice parameter drop | 1 | Partially Supported | Minor | Medium |
| B-06 | Single phase after 1300 °C | 2 | Contradicted | Minor | Medium |
| B-07 | Absence of decomposition | 2 | Contradicted | Minor | High |
| B-08 | Oxynitride lattice parameter versus DFT | 1 | Partially Supported | Minor | Medium |
| B-09 | No h-B4 in the oxynitride | 2 | Supported | none | Medium |
| B-10 | h-B4 in the nitride at 900 °C | 1 | Supported | none | High |
| B-11 | Nitride stability limit | 1 | Partially Supported | Minor | High |
| B-12 | Enhancement above 400 °C | 2 | Supported | none | Medium |
| C-01 | Nitride homogeneous to 600 °C | 1 | Supported | none | High |
| C-02 | Early Al segregation | 1 | Supported | none | Medium |
| C-03 | Decomposition at 900 °C | 1 | Supported | none | High |
| C-04 | As-deposited oxynitride modulation | 1 | Supported | none | Medium |
| C-05 | O enrichment at walls | 2 | Supported | none | Medium |
| C-06 | Morphology comparison at 800 °C | 1 | Cannot Evaluate | Minor | High |
| C-07 | Al to boundaries at 900 °C | 1 | Supported | none | High |
| C-08 | Amorphous walls | 2 | Supported | none | Medium |
| C-09 | Delamination above 950 °C | 1 | Cannot Evaluate | Minor | High |
| D-01 | Nitride V barrier | 2 | Supported | none | Medium |
| D-02 | Vacancies before migration | 1 | Unsupported | Minor | Medium |
| D-03 | Nitride Ea | 2 | Supported | none | Medium |
| D-04 | Oxynitride metal barrier | 2 | Supported | none | Medium |
| D-05 | Minimum concurrent non-metal Ea | 2 | Partially Supported | Minor | Medium |
| D-06 | Average minimum non-metal Ea of 6.95 eV | 2 | Contradicted | Major | High |
| D-07 | Oxygen formation energy 5.02 eV | 2 | Contradicted | Minor | High |
| D-08 | Single-image NEB accuracy | 1 | Cannot Evaluate | Minor | Low |
| D-09 | Functional cited | 1 | Partially Supported | Minor | High |
| E-01 | Quantitative consistency | 2 | Partially Supported | Major | Medium |
| E-02 | Kinetic origin through O | 2 | Partially Supported | Major | Medium |
| E-03 | O mobility limited to 1300 °C | 2 | Contradicted | Major | Medium |
| E-04 | O solubility in w-AlN | 1 | Cannot Evaluate | Minor | Low |
| E-05 | Quantitative predictor | 3 | Unsupported | Major | High |
| F-01 | Nitride modulus | 1 | Supported | none | Medium |
| F-02 | Modulus rise at 700 °C | 1 | Partially Supported | Minor | Medium |
| F-03 | Modulus at 950 °C | 1 | Partially Supported | Minor | Medium |
| F-04 | Oxynitride modulus versus DFT | 1 | Supported | none | Medium |
| F-05 | Beneficial effect on modulus | 1 | Unsupported | Minor | Medium |
| F-06 | Age hardening | 1 | Unsupported | Minor | Medium |
| F-07 | Nitride hardness loss | 1 | Partially Supported | Major | High |
| F-08 | Oxynitride properties retained | 2 | Supported | none | Medium |
| F-09 | Mechanical stability amplified | 2 | Partially Supported | Major | Medium |
| G-01 | Novelty | 2 | Supported | none | Low |
| G-02 | Hans 2022 | 1 | Supported | none | Medium |
| G-03 | Kümmerl (Cr,Al)(O,N) | 1 | Supported | none | High |
| G-04 | Holzapfel temperatures | 1 | Cannot Evaluate | Minor | Low |
| G-05 | Rueß 26 % | 1 | Supported | none | Medium |
| G-06 | Karimi Aghda | 1 | Supported | none | Medium |
| G-07 | Zhu hardness | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Hans et al., Probing the onset of wurtzite phase formation in (V,Al)N thin films by transmission electron microscopy and atom probe tomography, Surface and Coatings Technology 442, 128235 (2022) | abstract | confirmed |
| C-002 | D.M. Holzapfel et al., Enhanced thermal stability of (Ti,Al)N coatings by oxygen incorporation, Acta Materialia 218, 117204 (2021) | metadata | unverified |
| C-003 | P. Kümmerl et al., Impact of O concentration on the thermal stability and decomposition mechanism of (Cr,Al)N compared to (Ti,Al)N thin films, Acta Materialia 312, 122250 (2026) | full_text | confirmed |
| C-004 | J.P. Perdew et al., Restoring the density-gradient expansion for exchange in solids and surfaces, Physical Review Letters 100, 136406 (2008) | full_text | confirmed |
| C-005 | K.P. Shaha et al., Nonmetal sublattice population induced defect structure in transition metal aluminum oxynitrides, Applied Physics Letters 103, 221905 (2013) | abstract | confirmed |
| C-006 | M.R. Schoof et al., The influence of microstructural orientation on fracture toughness in (V, Al)N and (V, Al)(O, N) coatings as measured by microcantilever bending, Journal of Materials Research 38, 3950 (2023) | abstract | confirmed |
| C-007 | J. Paier et al., Screened hybrid density functionals applied to solids, The Journal of Chemical Physics 124, 154709 (2006) | abstract | unverified |
| C-008 | G.K. Nayak et al., Pressure- and temperature-dependent diffusion from first-principles: A case study of V and Ti in a TiN matrix, Surface and Coatings Technology 422, 127491 (2021) | metadata | unverified |
| C-009 | G. Greczynski et al., Extended metastable Al solubility in cubic VAlN by metal-ion bombardment during pulsed magnetron sputtering: film stress vs subplantation, Journal of Applied Physics 122, 025304 (2017) | abstract | unverified |
| C-010 | P. Zhu et al., Microstructure, chemical states, and mechanical properties of magnetron co-sputtered V1-xAlxN coatings, Surface and Coatings Technology 232, 311 (2013) | abstract | confirmed |
| C-011 | H. Rueß et al., Effect of chemical composition, defect structure, and stress state on the elastic properties of (V1−xAlx)1−yNy, Journal of Physics: Condensed Matter 32, 025901 (2020) | abstract | confirmed |
| C-012 | S. Karimi Aghda et al., Unravelling the ion-energy-dependent structure evolution and its implications for the elastic properties of (V,Al)N thin films, Acta Materialia 214, 117003 (2021) | abstract | confirmed |
| C-013 | G. Henkelman, B.P. Uberuaga, H. Jónsson, A climbing image nudged elastic band method for finding saddle points and minimum energy paths, The Journal of Chemical Physics 113, 9901 (2000) | abstract | confirmed |
| C-014 | C. Freysoldt et al., First-principles calculations for point defects in solids, Reviews of Modern Physics 86, 253 (2014) | abstract | confirmed |
| C-015 | W.C. Oliver, G.M. Pharr, Measurement of hardness and elastic modulus by instrumented indentation: Advances in understanding and refinements to methodology, Journal of Materials Research 19, 3 (2004) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1-1 and S2-1 were not supplied; no ancillary files or published version.
- [28], [50] not read; [25], [55], [21] read only as abstracts that do not settle the cited values. Several repository hosts were blocked by the session's network policy, and one publisher returned 503.
- Other cited sources were read as abstracts or preprints only, as listed in Appendix B.
- Values read from Fig. 1, 5 and 6 carry the reading uncertainties given.
- Raw data and DFT structures are not available. No human has checked this review.
