# Review of "Anomalous electrokinetic bubble mobility in narrow tubes"

| | |
|---|---|
| Paper | arXiv:2612.21186v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a DC field moves a gas bubble in a glass capillary filled with surfactant solution, that the direction reverses with surfactant concentration, and that a lubrication model accounts for the speed, the stall force and an optimal bubble length. The observations of motion, reversal and a non-monotonic dependence on length are supported, as is the order-of-magnitude enhancement by confinement. The quantitative account is supported only near the bubble length at which one potential difference was fitted: the model misses long and small bubbles by large factors and neglects surface conduction that its own parameters indicate is large. One sentence explaining the reversal is at odds with the paper's own potentials, and electrokinetic motion of confined bubbles with surfactant has a 2002 precedent. No claim was rated Critical.

**In plain language.** An electric voltage can push a bubble along a thin tube, and adding soap can turn the direction around. The experiments show this clearly. The explanation of how fast the bubble goes, and why it turns around, is less secure than the paper says. The suggested uses in fuel cells have not been tested.

## 2. What the paper establishes

- A field moves the bubble, with a speed odd in voltage, linear at low and sublinear at high voltage (A-01, A-04).
- With SDS the mobility rises with concentration and changes sign between 0.05 and 0.067 cmc (A-02, A-05). Opposite directions at low and high concentration are also seen for silicone drops and for TTAB in a coated tube (A-06).
- Confinement enhances the speed by an order of magnitude over the computed unconfined value (D-02).
- The sign change follows from two competing electrokinetic terms (C-01), and the rigid-interface Bretherton prefactor is correct (C-04).
- Speed against length passes through a broad maximum (D-04), at a somewhat longer length than the model predicts (D-05).
- Methods done well: a wide range of voltage and concentration, a separate estimate of the wall potential by two experiments, a stall-force measurement without a fitted parameter, a COMSOL check of the spherical calculation, and drop and cationic-surfactant controls.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism is presented as newly uncovered (E-01)

Takhistov, Indeikina and Chang (2002) report electrokinetic displacement of bubbles in circular capillaries with a surfactant double layer, a reduced film field from film conductivity, short bubbles faster than electro-osmosis, and a matched Bretherton analysis [C-001, abstract read]. The paper cites that work only as showing the subject is under-investigated. Their surfactant was of charge opposite to the wall; the concentration-driven reversal with like charges appears to be the new element. A point-by-point comparison would settle what is new.

#### I-2: The model does not reproduce the size dependence (C-02, D-06)

![Fig. 4: data, full model and long-bubble limit](figures/fig4_length.png)

*What to look at: at 0.01 cmc, points at long lengths lie above both curves, and small-bubble points (grey band) lie far from zero. From Fig. 4 of Bae et al., arXiv:2612.21186v2; cropped from the page and resized.*

At 0.01 cmc the measured speed is 0.6 times the model near 1.1 mm, 1.6 times at 4 mm and 3.5 times at 11.9 mm. It falls 2.1 times between 2.0 and 11.9 mm while the film length grows 9.5 times, slower than the stated 1/L_f. At 0.1 cmc the excess is 2 to 4.4 times between 2 and 6 mm and 1.6 times at 9.5 mm, and the end-to-end fall does follow 1/L_f (D-03, Minor). Bubbles of 0.65 mm move at 0.11 to 0.14 mm/s, against about 2 µm/s from the spherical theory, and at 0.1 cmc with the opposite sign. Likely omissions are surface conduction (I-3), disjoining pressure (C-05) and buoyancy, which drains films asymmetrically in horizontal tubes [C-008, abstract]. These are candidates, not demonstrated causes. A vertical capillary or density-matched drops would isolate buoyancy.

#### I-3: Surface conduction is not negligible on the paper's own numbers (C-03)

With the paper's definition of the Dukhin length, a wall potential near -130 mV and 0.082 mM SDS give about 850 nm per face, against films of 49 to 225 nm. Surface-charge-governed conduction at low salt is established [C-003; C-004, abstract]. Eq. (S12) writes the surface effect as an added resistance, although it is a parallel path. In a recalculation with a diffuse-layer estimate (1.26 µm for two faces), the speed at 1.35 mm drops by a factor 1.8 at fixed potential difference, and refitting Fig. 4 changes the difference from -4.5 to -8.2 mV (0.01 cmc) and 3.6 to 4.9 mV (0.1 cmc). The residuals improve, the long-bubble excess shrinks but remains, and the voltage curve becomes slightly less sublinear than the data. So the neglect changes fitted values materially; it does not by itself explain the discrepancies.

#### I-4: The force test does not yet validate the model (D-01)

The stall-force model evaluates the stalled film with the thickness of the moving bubble, although the film law gives zero thickness at zero speed. No adjustment is made and most points agree within a factor of 2, but measured over predicted force runs from about 0.28 to 1.7, with offsets that depend on concentration (Fig. 3b). No film was measured; a double-layer estimate gives 134 nm (0.01 cmc) and 70 nm (0.1 cmc) for a film at rest (C-05, Minor). Interferometry, at rest and moving, would settle this.

#### I-5: The application claim goes beyond the data (E-02)

All measurements are without added electrolyte. The 2002 study states that the effects disappear at high ionic concentration [C-001]. Tests with supporting electrolyte would settle this point.

## 4. Minor and cosmetic points

- B-01: the text says the bubble's electrophoretic effect grows with concentration, but |ζ_B| (inset of Fig. 2b) falls from about 141 mV (0.05 cmc) to 99 mV (1 cmc). |ζ_C| (Fig. S4) falls more, from 141 to 83 mV, so the direction changes because wall electro-osmosis weakens faster. Errors of ±9 to ±21 mV leave the split uncertain.
- C-05: films were not measured; the thin end of the quoted 30 to 1700 nm may be held thicker by double-layer repulsion.
- D-02 (a note, not a finding against the claim): the enhancement is against the computed unconfined speed (about 2.6 µm/s at 0.01 cmc, a factor near 90), stated on p. 4. No unconfined bubble was measured; colloids in the same tube are 11 to 25 times slower than the bubble.
- D-03: the 1/L_f fall is not seen at 0.01 cmc.
- E-03: a higher bubble potential need not raise the efficiency, which depends on the potential difference; there is no surfactant-free reference or coalescence test.
- A-03: the water case has no wall potential or flow speed to support "simply follows".
- A-07: independence of surfactant charge rests on two systems and two TTAB concentrations.
- B-02: the bubble potential inherits all wall-potential errors; the AC electrode spacing is not given.
- B-03, B-04: the Gibbs relation lacks the factor 2 for salt-free SDS, so Γ is about twice too large and θ would be near 0.096 [C-002]. The surface-tension minimum suggests an impurity.
- B-05, B-06: the drop controls are looser than stated; an inclusion moving with the drop does not exclude internal flow.
- C-06, C-07: fitted potential differences are given for only two of nine concentrations (Sec. S3E); 5 cmc deviates by about 20%.
- D-07: the efficiency omits surface current.
- Wording: "The observations fall two limiting cases" lacks "between"; ref. [24] is a placeholder.
- No data or code statement; the movies are not attached to the preprint.

## 6. References

Ref. [11] supports its use. Ref. [34] supports the proportionality to the potential difference (abstract). Refs. [18] and [37] support their use only in part: [18] reports much more than the paper conveys, and the TTAB value cited to [37] could not be checked. Ref. [30] is used for a definition, while its result argues for keeping surface conduction. Ref. [22] supports ion binding in part. Refs. [10] and [35] had no open copy and were not read.

## 7. Methods

Bubble tracking with pressure balancing is sound for direction and speed, but repeats, error bars and current are absent. The two-experiment wall potential is a reasonable design with large errors. Tensiometry needs the salt-free Gibbs factor and a purity check. The force-balance algebra reproduces on rederivation; surface conduction, disjoining pressure and buoyancy are missing. The stall-force idea is good but needs a height uncertainty and a film thickness at stall.

## 8. What would settle the open questions

The first three are the most decisive.

1. Current-voltage measurement, and the model refitted with parallel surface conductance (C-03).
2. Speed against length in a vertical tube or with density-matched drops, including sizes below the tube diameter (C-02, D-06).
3. Film-thickness measurement, top and bottom, moving and stalled (D-01, C-05).
4. Wall potential at every concentration, with smaller errors (B-01).
5. Refit of Fig. 4 with independently fixed potential differences and tabulated residuals (C-02).
6. Added-electrolyte tests (E-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: a field drives bubbles with ionic surfactant | established |
| A-02: surfactants change magnitude and direction | established |
| C-02: a model rationalizes the findings | established in part |
| D-02: confinement enhances by an order of magnitude | established |
| D-04: an optimal bubble length exists | established |
| E-01: a new mechanism is uncovered | established in part |
| E-02: routes to bubble removal in devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field-driven bubble motion | 1 | Supported |  | High |
| A-02 | Surfactant sets magnitude and direction | 2 | Supported |  | High |
| A-03 | Bubble in water follows electro-osmosis | 1 | Unsupported | Minor | Medium |
| A-04 | Linear then sublinear response | 1 | Supported |  | High |
| A-05 | Zero crossing of mobility | 2 | Supported |  | High |
| A-06 | Reversal in other systems | 2 | Supported |  | Medium |
| A-07 | Reversal independent of surfactant charge | 2 | Partially Supported | Minor | Medium |
| B-01 | Why the direction reverses | 2 | Contradicted | Minor | Medium |
| B-02 | Extraction of the bubble zeta potential | 2 | Partially Supported | Minor | High |
| B-03 | Single-parameter fit of the bubble potential | 2 | Partially Supported | Minor | Medium |
| B-04 | Surface density from tensiometry | 1 | Contradicted | Minor | High |
| B-05 | Drop viscosity does not matter | 1 | Partially Supported | Minor | Medium |
| B-06 | Internal bubble shows no internal flow | 1 | Unsupported | Minor | High |
| C-01 | Competition of two electrokinetic effects | 2 | Supported |  | Medium |
| C-02 | The model rationalizes the findings | 2 | Partially Supported | Major | High |
| C-03 | Surface conductivity neglected | 2 | Contradicted | Major | Medium |
| C-04 | Bretherton law for an immobile interface | 1 | Supported |  | High |
| C-05 | Film thickness in the experiments | 2 | Unsupported | Minor | Medium |
| C-06 | Fit of the voltage dependence | 2 | Partially Supported | Minor | High |
| C-07 | Origin of the sublinearity | 2 | Partially Supported | Minor | Medium |
| D-01 | Stall force validates the model | 2 | Partially Supported | Major | High |
| D-02 | Order-of-magnitude enhancement by confinement | 2 | Supported |  | Medium |
| D-03 | Long bubbles slow as the inverse film length | 2 | Partially Supported | Minor | Medium |
| D-04 | Velocity has an optimal length | 2 | Supported |  | Medium |
| D-05 | Predicted position of the maximum | 2 | Supported |  | High |
| D-06 | Spherical-regime theory | 2 | Contradicted | Major | High |
| D-07 | Efficiency of bubble transport | 2 | Partially Supported | Minor | Medium |
| E-01 | A newly uncovered mechanism | 2 | Partially Supported | Major | Medium |
| E-02 | Routes to evacuate bubbles in devices | 2 | Partially Supported | Major | Medium |
| E-03 | Surfactants raise efficiency and stop coalescence | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Takhistov, A. Indeikina and H.-C. Chang, Electrokinetic displacement of air bubbles in microchannels, Physics of Fluids 14, 1 (2002) | abstract | confirmed |
| C-002 | E. M. Blokhuis, Quantitative description of the surface tension minimum in a two-component surfactant system, arXiv:2509.20110 (2025) | full_text | confirmed |
| C-003 | L. Bocquet and E. Charlaix, Nanofluidics, from bulk to interfaces, Chemical Society Reviews 39, 1073 (2010) | full_text | confirmed |
| C-004 | D. Stein, M. Kruithof and C. Dekker, Surface-charge-governed ion transport in nanofluidic channels, Physical Review Letters 93, 035901 (2004) | abstract | confirmed |
| C-005 | J. D. Sherwood and S. Ghosal, Nonlinear electrophoresis of a tightly fitting sphere in a cylindrical tube, Journal of Fluid Mechanics 843, 847 (2018) | abstract | confirmed |
| C-006 | B. Blanc et al., Electroosmosis near surfactant laden liquid-air interfaces, Soft Matter 14, 2604 (2018) | abstract | confirmed |
| C-007 | I. Cantat, Liquid meniscus friction on a wet plate: Bubbles, lamellae, and foams, Physics of Fluids 25, 031303 (2013) | full_text | confirmed |
| C-008 | O. Atasi, S. Khodaparast, B. Scheid and H. A. Stone, Effect of buoyancy on the motion of long bubbles in horizontal tubes, Physical Review Fluids 2, 094304 (2017) | abstract | confirmed |
| C-009 | L. Joly, F. Detcheverry and A.-L. Biance, Anomalous zeta potential in foam films, Physical Review Letters 113, 088301 (2014) | full_text | confirmed |

## Appendix C: Limits of this review

- Movies 1-7 were not available.
- Values from Figs. 2-4 and S4 were read from rendered pages; expect a few per cent, more for crowded points.
- C-001, C-004, C-005, C-006 and C-008 were read as abstracts only; hosts holding two repository copies were blocked. C-003 and C-007 were read as preprints, in the relevant sections.
- The surface-conduction, disjoining-pressure and model recalculations are the reviewer's, with simplified assumptions (diffuse-layer conduction only; symmetric weak-overlap double layers; my digitized points). The disjoining-pressure and Bikerman formulas were not checked against an opened source.
- No raw data were available.
