# Review of "Systematic Evaluation of Metal-Seeded Al2O3 Encapsulation Strategies for Scalable Graphene Field-Effect Transistor Fabrication"

| | |
|---|---|
| Paper | arXiv:2612.24362v1 |
| Notices on the paper | none found (arXiv listing, this run) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares three 30 nm ALD Al2O3 encapsulations of CVD graphene FETs: direct (E1), with an oxidised 1 nm Al seed (E2), and seeded with a 200 °C vacuum anneal (E3). For the devices shown, encapsulation moves the Dirac voltage from 3.9 V to about 0.2 V, and the seeded recipes give much narrower Dirac-voltage and hysteresis distributions. The strength of the recipe comparison is limited mainly because far more seeded devices are missing from the statistics (19–36%, against 1–3% for E1) without explanation, and the number of chips per recipe is not given. The abstract's statement that annealing "restores" mobility holds for holes but only about half for electrons.

**In plain language.** The authors coat graphene transistors in three ways and compare them. Coatings that start with a thin metal layer give more uniform devices among those that passed the quality cuts. Many more of those devices are left out of the results, and the paper does not say why. The capacitance numbers needed to check the speed-of-charge (mobility) values are not shown.

## 2. What the paper establishes

- A common device platform with over 100 accepted devices per recipe for Dirac voltage (A-01); raw transfer curves for all of them are overlaid in Fig. 2.
- Encapsulation shifts the neutrality point from 3.90 V to near zero, and the unencapsulated devices are p-doped (B-01, B-02).
- Accepted seeded devices have mean Dirac voltage 0.18–0.20 V (B-03), and their plotted hysteresis is 0.17–0.20 V against 0.44 V (C-01, C-03).
- Mean extracted mobilities exceed 2000 cm2 V-1 s-1 for all recipes (D-07); gated TLM with a measured capacitance is a sound approach, and one representative set shows the expected length scaling (D-01).
- The E3 Dirac-voltage distribution matches E2's (E-01), the processes are standard and scalable in kind (E-04), and the nucleation and Drude-limit statements are supported by their sources (F-02, F-04).

## 3. Main problems

### 3.1 Critical

No finding is rated Critical.

### 3.2 Major

#### I-1: Unequal and unexplained device exclusion, and unknown replication (A-02, B-04, C-02)

Of 135 devices per recipe, accepted for Dirac voltage: E1 133, E2 110, E3 108; for hysteresis: E1 131, E2 93, E3 87 (Figs. 2e, 3b), though p. 3 says hysteresis used the same devices. The paper does not say which cut removed them. Encapsulation was done at chip level, and the number of chips is not given. A narrower spread among survivors may therefore partly reflect selection or a particular chip. The Dirac-voltage effect is large: even without E1's four outliers its SD is about 0.28 V against 0.08 V, and E2's excluded devices would need an rms offset near 0.9 V to erase the difference (a calculation; their values are unknown). The authors' earlier work reports 98% yield for a seeded wafer [C-001, preprint version], but with a different gate stack and a far looser resistance limit, so it does not show what yield to expect here. Resolution: yield by criterion, uncut distributions, sweep protocol, and several chips per recipe.

#### I-2: Annealing recovery is stated more broadly than shown, and the mobility comparison is not replicated (D-04, D-06, E-03)

E2 is 23% (electrons) and 17% (holes) below E1. The anneal (E3) recovers the hole loss fully (2713 against 2679, difference 34 ± 86) and the electron loss by (2406 − 2077)/(2683 − 2077) = 54%. "Restores" in the abstract should be "restores hole and partly restores electron mobility"; p. 7 itself says "partially recovers". The paper already scopes the mobility loss to the unannealed recipe; what it lacks is replicate chips. It states that each recipe's own capacitance data were used (p. 7) but shows none, so that step cannot be checked. The conclusion's "exceeding 2700" is the E3 hole mean (SD 245), equal to direct ALD, and its "reduced hysteresis" carries the limits of I-1. Resolution: Cg(V) per recipe, µ(n), replicate chips.

#### I-3: No long-term stability is shown (E-02)

No measurement is repeated after time, exposure or bias stress. The data support lower hysteresis and a narrower Dirac-voltage spread in one campaign; "improved device stability" should be limited to that, or ageing and bias-stress data added.

## 4. Minor and cosmetic points

- The interface-scattering explanation is a hedged suggestion with no direct test; e-beam damage, residual density and chip variation are not excluded. The abstract's "likely" should be "may" (D-05).
- "Preservation" of transport has no mobility baseline: none is reported for the unencapsulated devices (D-08).
- Eq. (3) omits e; it should read µ = 1/(e n Rsh) (A-06).
- No Cg value or curve is given (A-05).
- The density 1e12 cm-2 appears to sit near the resistance peak (rough estimate from Fig. 4); show µ(n) (A-07).
- Ref. 25 (preprint) does not show the 7 nm Al2O3 + 3 nm HfO2 gate stack (A-04).
- E3 and E1 hole mobilities are indistinguishable; the unit of N = 27/20/22 is not defined (D-02).
- Electron and hole orderings differ, and electron values are not quoted in the text (D-03).
- "Consistent with improved uniformity" has no interface measurement behind it (B-05).
- Higher Rsh in small devices is not shown by size, and contact resistance is an untested explanation (B-06).
- The representative E1 hysteresis curve (about 0.67 V) is above its mean (C-04); E1 hysteresis falls in two clusters that the text does not mention (C-01).
- Ref. 21's support for trap-induced degradation could not be checked (F-03).
- Whether refs. 17–19 support the hBN statement could not be checked; their titles and ref. 19's abstract do not suggest it (F-01, cosmetic).

## 6. References

All 26 records match. Refs. 26 and 20 support their use; 25 in part; 13, 14, 16 support on their abstracts; 23, 15, 19 in part. Ref. 21 could not be judged from its abstract. Refs. 25, 26, 20 and 15 were read as preprints; 23, 21, 19, 13, 14, 16 as abstracts. Refs. 1–12, 17, 18, 22, 24 were checked for their records only; the titles of 17 and 18 are used for F-01.

## 7. Methods

Device statistics are large and raw curves are shown, but exclusions, yield and replication are not reported. Hysteresis sweep conditions are missing. Gated TLM with measured capacitance is appropriate, but capacitance, contact resistance and fit uncertainties are not reported. No film or interface characterisation, mobility baseline or ageing test is given, and there is no data statement.

## 8. What would settle the open questions

1. Yield by recipe and criterion, with uncut Dirac-voltage and hysteresis distributions (I-1).
2. Several chips per recipe, identified in the plots (I-1, I-2).
3. Cg(V) per recipe and µ(n) curves (I-2).
4. Mobility of unencapsulated devices, ideally the same devices before and after (D-08).
5. Stated sweep protocol (I-1); ageing and bias stress (I-3).
6. Raman, AFM or TEM of the three interfaces (D-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: systematic comparison on one platform | established |
| B-03: seeded VDirac about 0.2 V | established |
| B-04: reduced variability | established in part |
| C-02: decreased hysteresis | established in part |
| D-04: seeding reduces mobility | established in part |
| D-06: annealing restores mobility | established in part |
| D-07: above 2000 cm2 V-1 s-1 | established |
| E-01: annealing preserves CNP distribution | established |
| E-03: low VDirac, low hysteresis, above 2700 | established in part |
| E-04: scalable processes | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Comparison on one platform | 1 | Supported | — | Medium |
| A-02 | Representative device population | 2 | Partially Supported | Major | High |
| A-03 | Seed promotes nucleation | 1 | Supported | — | Medium |
| A-04 | Platform from earlier work | 1 | Partially Supported | Minor | Medium |
| A-05 | Capacitance from CV | 1 | Cannot Evaluate | Minor | High |
| A-06 | Mobility formula | 1 | Contradicted | Minor | High |
| A-07 | Extraction away from the Dirac point | 2 | Partially Supported | Minor | Medium |
| B-01 | Encapsulation moves VDirac toward zero | 1 | Supported | — | High |
| B-02 | Unencapsulated devices are p-doped | 1 | Supported | — | High |
| B-03 | Seeded recipes give VDirac near 0.2 V | 2 | Supported | — | Medium |
| B-04 | Seeding reduces device-to-device variability | 2 | Partially Supported | Major | Medium |
| B-05 | Uniform interface as explanation | 2 | Partially Supported | Minor | Medium |
| B-06 | Small devices and defects | 2 | Unsupported | Minor | Medium |
| C-01 | Hysteresis values | 1 | Supported | — | Medium |
| C-02 | Seeding reduces hysteresis | 2 | Partially Supported | Major | Medium |
| C-03 | E3 versus E2 spread | 1 | Supported | — | High |
| C-04 | Representative curves | 1 | Partially Supported | Minor | High |
| D-01 | Length scaling in gated TLM | 1 | Supported | — | Medium |
| D-02 | Hole mobility values | 2 | Partially Supported | Minor | High |
| D-03 | Electron and hole trends | 1 | Partially Supported | Minor | High |
| D-04 | Seeding costs mobility | 2 | Partially Supported | Major | Medium |
| D-05 | Scattering as cause | 2 | Unsupported | Minor | Medium |
| D-06 | Annealing restores mobility | 2 | Partially Supported | Major | High |
| D-07 | Above 2000 for all recipes | 1 | Supported | — | Medium |
| D-08 | Transport preserved | 2 | Unsupported | Minor | Medium |
| D-09 | Narrower distributions | 1 | Supported | — | Medium |
| E-01 | CNP distribution preserved after anneal | 2 | Supported | — | Medium |
| E-02 | Improved stability | 2 | Partially Supported | Major | Medium |
| E-03 | E3 headline numbers | 2 | Partially Supported | Major | Medium |
| E-04 | Scalable processes | 1 | Supported | — | Medium |
| F-01 | hBN record mobility citation | 1 | Cannot Evaluate | Cosmetic | Low |
| F-02 | Nucleation on pristine graphene | 1 | Supported | — | High |
| F-03 | Seed layers may add traps | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Drude breaks down near neutrality | 1 | Supported | — | High |
| F-05 | Comparative studies lacking | 2 | Supported | — | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Murros et al., Graphene Field-Effect Transistor Process and Analysis Optimization in 200 mm Pilot-Line Environment, ACS Nano (2026) | full_text | confirmed |
| C-002 | J. H. Gosling et al., Universal mobility characteristics of graphene originating from charge scattering by ionised impurities, Commun. Phys. 4, 30 (2021) | full_text | confirmed |
| C-003 | X. Wang, S. M. Tabakman, H. Dai, Atomic Layer Deposition of Metal Oxides on Pristine and Functionalized Graphene, J. Am. Chem. Soc. 130, 8152 (2008) | full_text | confirmed |
| C-004 | H. Yang et al., Ultrathin Al Oxide Seed Layer for Atomic Layer Deposition of High-κ Al2O3 Dielectrics on Graphene, Chin. Phys. Lett. 37, 076801 (2020) | abstract | confirmed |
| C-005 | B. Fallahazad et al., Scaling of Al2O3 dielectric for graphene field-effect transistors, Appl. Phys. Lett. 100, 093112 (2012) | abstract | confirmed |
| C-006 | H. Wang et al., Hysteresis of Electronic Transport in Graphene Transistors, ACS Nano 4, 7221 (2010) | full_text | confirmed |
| C-007 | N. Y. Garces, V. D. Wheeler, D. K. Gaskill, Graphene functionalization and seeding for dielectric deposition and device integration, J. Vac. Sci. Technol. B 30, 030801 (2012) | abstract | confirmed |
| C-008 | Z. A. Van Veldhoven et al., Electronic Properties of CVD Graphene, Phys. Status Solidi B 253, 2321 (2016) | abstract | confirmed |
| C-009 | K. Dockx et al., Strong doping reduction on wafer-scale CVD graphene devices via Al2O3 ALD encapsulation, Nanotechnology 35, 395202 (2024) | abstract | confirmed |
| C-010 | A. A. Sagade et al., Highly air stable passivation of graphene based field effect devices, Nanoscale 7, 3558 (2015) | abstract | confirmed |
| C-011 | S. M. George, Atomic Layer Deposition: An Overview, Chem. Rev. 110, 111 (2010) | metadata | unverified |
| C-012 | D. Akinwande et al., Graphene and two-dimensional materials for silicon technology, Nature 573, 507 (2019) | metadata | unverified |

## Appendix C: Limits of this review

No supplementary material exists or was supplied. No raw data are available. Six sources were read only as abstracts, four only as preprints and two only as records; repository copies of refs. 13 and 14 were blocked by the session's network settings. Values read from figures carry the stated reading uncertainty. The literature was not searched exhaustively.
