# Review of "Coherent Electronic Lensing in Proximitized Graphene"

| | |
|---|---|
| Paper | arXiv:2610.38476v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning gate microscopy of one graphene Josephson junction and finds circular fringes in switching current and conductance, which it attributes to a global tip-induced density shift plus "coherent lensing" by the local tip potential, also acting on Andreev bound states. The fringes, the global shift and a second pattern at fixed wave vector are shown. The mechanism is established only in part: the model's amplitude is uncalibrated and large, its agreement with data is partial, the simulations do not show the measured fringes, and nothing tests the Andreev-state picture. The most important reason is that the lensing model is not compared quantitatively with the data or with a simpler description of non-uniform gating.

**In plain language.** A charged needle moved over a tiny graphene device changes how much current it carries, in a ringed pattern. That observation is solid, and so is the finding that the needle's effect is not the same everywhere in the device. The explanation that it acts like a lens for electron waves is plausible but has not been demonstrated. The statement about the superconducting mechanism goes further than what was tested.

## 2. What the paper establishes

- A supercurrent and Fabry-Pérot oscillations in a contact-doped n-p-n cavity (A-01, A-02, A-03).
- Intersecting arc-shaped fringes in Isw and G that reproduce between two ways of measuring G (B-01, B-04, B-06), on a tip-induced background (B-02, E-01).
- A linear tip-induced shift of the effective neutrality point and Fabry-Pérot resonances that follow it (C-01, C-02).
- A second family of stripes in the (kF,eff, Vtip) plane, which a single global gate does not produce and which requires a non-uniform action of the tip (C-03, C-07).
- The earlier work it contrasts itself with used tip-made cavities (A-04).

Done well: the raw conductance and subtracted background are shown (Fig. S3), maps from separate runs are aligned by a stated procedure (Fig. S2), and simulation parameters are tabulated (Table S1).

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands, as written or in a narrower form.

### 3.2 Major

#### I-1: The model's amplitude is uncalibrated and its fit partial (D-02, D-03)

The paper calls ηVtip the fraction of the Fermi energy induced by the local tip potential and uses η = 0.1 V⁻¹, so the fraction is 0.7 at 7 V (largest bias plotted) and 1 at 10 V (bias of the maps). The linearized phase is acceptable for near-normal modes, but straight paths are not: at 0.7 the potential gradient would give a transverse momentum of about 0.5 kF across the cavity, and the measured lever arm suggests a local part of only about 0.2-0.3 (reviewer's estimates). Fig. 2g shows clear mismatches: in the middle trace model and data are nearly opposite between about -2 and 0 V, and in the top trace the maxima near zero are displaced by about 1.5 V. No fit measure or parameter procedure is given. "Excellent agreement" should read as partial resemblance. Resolution: fix η from electrostatics and compare quantitatively.

#### I-2: "Lensing" is not identified as the origin (D-05, F-04)

The paper defines lensing as a position-dependent phase along straight paths; no deflection or focusing is computed or observed, and no simpler description is compared. What stands: a scanned gate tunes interference locally, and a position-dependent phase is a plausible contributor. Resolution: a two-dimensional prediction of Fig. 2d with an independently fixed tip profile, compared against non-uniform gating described without the model.

#### I-3: The simulations do not show the measured fringes (E-04)

Fig. 3i,j show a blocky, nearly symmetric spot pattern with a dark rim; Fig. 3g,h show curved streaks. The central reduction is reproduced, the fringes are not. Resolution: full-area simulations on a matched scale with a correlation value.

#### I-4: The superconducting mechanism is asserted, not tested (F-01, F-02)

Isw shares the pattern of G, which shows that the switching current is modulated, consistent with resonance shifts. That the cause is lensing inherits I-1 and I-2. No bound-state spectrum or supercurrent calculation supports the statement that lensing drives Andreev states off resonance. The cited closed-loop argument (ref. [41]) concerns magnetic deflection of electron and hole paths, not an electrostatic tip [C-002]. Resolution: Bogoliubov-de Gennes Ic maps with the tip.

## 4. Minor and cosmetic points

- The quoted Lc = 460 ± 25 nm does not match the three spectra of Fig. 2f (about 450, 500, 540 nm) (C-04).
- The Fourier test cannot resolve the 14-27 nm change that would move the fringes (resolution about 56 nm); the stripes of Fig. 2d, not the spectra, argue against a uniform length change (C-05).
- The only-remaining-interpretation argument eliminates one hypothesis (C-06).
- Contours of the junction-averaged tip potential are ovals elongated by a factor of 1.5-2 (reviewer's calculation), not circles (E-03).
- The DC-fit and lock-in conductances differ by about 45 % (about 110 against 76 e²/h); only the pattern is equivalent (B-07).
- Isw·Rn is not shown to be constant; Fig. 1d gives 52.7 and 46.8 µV, and ref. [41] reports the product oscillating with the resonances (B-05).
- ∆Isw = 32 nA includes background slope and switching noise (B-03).
- Fig. S1 does not show circular fringes clearly (B-08).
- The interface law r = 1 - exp(-2kx²/kF²) is not derived in ref. [20]; S7 limits give twice the phase of Eq. 2; which L enters Eq. 3 is not said (D-01).
- The radius dependence is a property of the model, not evidence (D-04).
- Exclusivity claims from line cuts and simulations go further than the evidence (E-02, E-05).
- Control of quantum phase "in a wide range of mesoscopic phenomena" is an outlook; one junction is shown (F-03).
- Labels: Fig. S2d gives Pearson r units of e²/h; Fig. S2f labels G_DC in µV; "d" denotes both 100 nm and 70 nm (p.2).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. [50], [36], [38] and [21] support their use (the last three checked from abstract or opening text). Ref. [20] supports the interference form but not the interface law. Ref. [40] supports a correlation between Ic and G, not a constant product. Ref. [41] supports near-constancy on average and reports oscillation of the product; its loop argument is for magnetic field. Refs. [22], [56], [57] and [58] were not opened; no verdict rests on them.

## 7. Methods

- Acquisition: two routes give the same fringes; threshold, repeats and a tip-off map missing.
- Conductance: absolute values disagree between routes.
- Processing: background shown; settings and Fourier resolution are gaps.
- Model: interference form standard; calibration and validity range missing.
- Simulation: parameters listed; fringe match poor.
- Superconducting analysis: absent.
- Data and code: no statement.

## 8. What would settle the open questions

1. Independently fix the tip potential (electrostatics plus measured lever arm against position) and predict Fig. 2d and Figs. 3c-f quantitatively, against a null model of non-uniform gating. This addresses I-1 and I-2.
2. Row-by-row fits of Lc and phase against Vtip.
3. Full-area simulations; BdG supercurrent maps.
4. Control maps at electron doping and with the tip grounded.
5. Release raw data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: circular intersecting fringes | established |
| C-02: global kF shift modulates FP resonances | established |
| C-07: local perturbation oscillations at fixed kF | established |
| D-05: model identifies coherent lensing | established in part |
| F-01: mechanism affects superconducting transport | established in part |
| F-04: SGM as tunable local lens | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ballistic graphene Josephson junction | 1 | Supported | none | High |
| A-02 | n-p-n cavity acting as Fabry-Pérot interferometer | 1 | Supported | none | High |
| A-03 | hole density at VBG = -20 V | 1 | Supported | none | Medium |
| A-04 | earlier tips created cavities; here the tip acts on an existing one | 1 | Supported | none | Medium |
| B-01 | intersecting circular fringes | 2 | Supported | none | High |
| B-02 | Isw reduction maximal at junction centre | 1 | Supported | none | High |
| B-03 | 32 nA difference between two curves | 1 | Partially Supported | Minor | Medium |
| B-04 | conductance map has the same pattern as Isw | 1 | Supported | none | High |
| B-05 | Isw·Rn constant, also observed here | 1 | Partially Supported | Minor | High |
| B-06 | lock-in and DC-fit extrema line up | 1 | Supported | none | Medium |
| B-07 | the two conductance measurements give consistent results | 1 | Contradicted | Minor | High |
| B-08 | circular fringes at negative tip bias | 1 | Partially Supported | Minor | Medium |
| C-01 | linear shift of the effective CNP | 1 | Supported | none | High |
| C-02 | global kF shift modulates the FP resonances | 1 | Supported | none | High |
| C-03 | crossings along lines of constant effective chemical potential | 2 | Supported | none | Medium |
| C-04 | cavity length 460 ± 25 nm, essentially unchanged with Vtip | 2 | Partially Supported | Minor | Medium |
| C-05 | cavity-length change ruled out | 2 | Partially Supported | Minor | Medium |
| C-06 | only remaining interpretation is tip action on ballistic interference | 2 | Partially Supported | Minor | Medium |
| C-07 | local perturbation gives oscillations at fixed kF | 2 | Supported | none | Medium |
| D-01 | conductance model with a tip-induced phase | 2 | Partially Supported | Minor | Medium |
| D-02 | tip perturbation is small | 2 | Unsupported | Major | Medium |
| D-03 | excellent agreement of model and data | 2 | Partially Supported | Major | High |
| D-04 | radius dependence supports lensing | 2 | Unsupported | Minor | High |
| D-05 | model identifies coherent electron lensing | 3 | Partially Supported | Major | Medium |
| E-01 | background follows the sign of Vtip | 1 | Supported | none | High |
| E-02 | line cuts show the pattern is tip-tuned FP interference | 2 | Partially Supported | Minor | High |
| E-03 | circular shape from circular equipotentials of the average tip potential | 2 | Partially Supported | Minor | Medium |
| E-04 | simulations reproduce the fringes | 2 | Unsupported | Major | High |
| E-05 | simulations exclude non-tip-induced origins | 2 | Unsupported | Minor | High |
| F-01 | Isw fringes indicate the mechanism affects superconducting transport | 2 | Partially Supported | Major | Medium |
| F-02 | lensing reproduces the Andreev-state effect precisely | 2 | Unsupported | Major | High |
| F-03 | control of quantum phase across mesoscopic phenomena | 3 | Partially Supported | Minor | Medium |
| F-04 | SGM as a tunable local lens | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shytov et al., PRL 101, 156804 | full_text | confirmed |
| C-002 | Ben Shalom et al., Nat. Phys. 12, 318 | full_text | confirmed |
| C-003 | Calado et al., Nat. Nanotech. 10, 761 | full_text | confirmed |
| C-004 | Villani et al., APL 129, 162601 | full_text | confirmed |
| C-005 | Brun et al., PRB 100, 041401 | abstract | confirmed |
| C-006 | Brun et al., Nano Lett. 22, 128 | abstract | confirmed |
| C-007 | Young and Kim, Nat. Phys. 5, 222 | abstract | confirmed |
| C-008 | Nam et al., Nanotechnology 22, 415203 | metadata | unverified |
| C-009 | Born and Wolf, Principles of Optics | none | unverified |
| C-010 | Liu et al., PRL 114, 036601 | metadata | unverified |
| C-011 | Szafran, PRB 84, 075336 | metadata | unverified |

## Appendix C: Limits of this review

One device, no raw data or code. Plot values were read from rendered figures. Refs. [22], [56], [57], [58] and most background references were not opened (their entries are unverified, and no verdict rests on them); the record of most background references was not checked. Sources were read as arXiv versions. The contour and density estimates are the reviewer's own calculations with stated assumptions. Topic items marked unverified judgement have no checked benchmark.
