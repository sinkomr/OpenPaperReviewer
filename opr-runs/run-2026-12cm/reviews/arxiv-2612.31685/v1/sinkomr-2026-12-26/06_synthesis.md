# Review of "Wall thickness and dipolar interactions control coercivity and remanence in arrays of amorphous Ni80B20 nanotubes"

| | |
|---|---|
| Paper | arXiv:2612.31685v1 |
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

The paper measures four arrays of electroless Ni-B nanotubes with different wall thickness and argues that reversal is pinning-controlled and increasingly assisted by dipolar interactions. The measured trends largely stand: axial coercivity and axial remanence fall from the thinnest to the thicker walls, and the measured coercivity is far above the ideal curling field of an isolated tube. The mechanism does not: ruling out one ideal model does not show pinning, and no measurement tests it. The geometry that feeds the derived quantities also needs checking, since the tubes in Fig. 1 are about 520-575 nm across against a nominal 400 nm.

**In plain language.** The authors grew tiny magnetic tubes with thinner and thicker walls and measured how hard it is to reverse their magnetization. Thicker-walled arrays reverse more easily along the tube axis and keep less magnetization. The paper's explanation, that small crystals hold the reversal back while neighbouring tubes help it along, is possible but not demonstrated.

## 2. What the paper establishes

- Axial coercivity falls from 129 to about 78 Oe and stays flat from 110 to 162.5 nm (B-01); the 90/0 degree ratios follow from Table 2 (B-02).
- Axial relative remanence falls from 0.47 to 0.13 (B-03). Coercivity rises monotonically with field angle in all four arrays (B-05). The background bound and the absence of a resolvable FORC shift are stated cautiously (B-08, C-07).
- For the exchange stiffness the paper assumes, the ideal curling field of an isolated tube is far below the measured coercivity; a corrected formula makes the gap larger (D-02).
- The computed mean field passes the axial coercivity somewhere in the series (E-03), and uniform mean-field magnetostatics alone would not move the easy axis at these filling fractions (E-07).
- The paper states that it cannot separate the two causes of the low magnetization of the thinnest wall (E-09), and its description of the reference study on tube and wire interactions holds (F-01).

The measurement set is broad: 5-degree angular loops, remanence curves and FORCs on all four arrays, with a second set of pieces.

## 3. Main problems

### 3.1 Critical

#### I-1: Pinning at Ni-rich crystallites is not demonstrated (D-07, A-05, D-05, D-06, D-08)

The case for pinning is that ideal curling predicts much less than the measured coercivity, plus an XRD reflection reported from a thesis. Exceeding one isolated, defect-free model says that something else sets the coercivity, not what. Stress or grain anisotropy, switching of weakly coupled magnetic regions and roughness are not excluded. The XRD is not shown (A-05). The angular shape does not identify a mode: no model curve is compared, and ideal angular curling would rise far more steeply (D-05). The opposite-trend argument is confounded, because Sec. 4.3 attributes the same trend to interactions and M0 also changes (D-06). The thin-wall geometric argument lacks grain statistics (D-08). Resolution: initial magnetization curves, coercivity against maximum field and temperature, and matched as-deposited and annealed samples with measured crystalline fraction.

### 3.2 Major

#### I-2: Geometry is nominal and Fig. 1 disagrees with it (A-01, A-02, A-04, A-07, E-01)

Intensity profiles across four tube shafts in Fig. 1 give 522-574 nm (about +/-30 nm each), not 400 nm. The sample imaged is not named, and no wall-thickness measurement is described. If 520 nm were representative at unchanged pore density, porosity would be about 0.35, not 0.21, and filling fractions and M0 in Table 3 would change substantially. Resolution: measured diameters and wall thickness for every sample.

![Fig. 1 of the paper with measured and nominal diameters](figures/fig1_diameter.png)

*What to look at: yellow bars are the measured shaft widths, red bars 400 nm on the image's own scale bar. From Fig. 1 of Rey et al., arXiv:2612.31685v1 (reproduced there from [24]); enlarged twice and overlaid for comment.*

#### I-3: The computed interaction field rests on a convention and nominal geometry (E-02)

Hint = 2 pi M0 f follows a solid-wire study, which reports that this form agrees with fields measured from remanence curves in wires, with 4 pi Ms P reached at saturation [C-002]. For these tubes no field is measured and no uncertainty is given. With the Fig. 1 diameter at unchanged pore density and inner diameters, the same formulas give about 75-285 Oe instead of 47-206 Oe. Resolution: measured geometry and an interaction field determined from the data.

#### I-4: The remanence reversal is marginal at 70 nm (B-04)

Each direction is normalized to its own 5 kOe moment, which differs by 5-10% between them. At 70 nm, mr(90)/mr(0) is about 1.12, so the lower end of the reversal is within reach of the normalization. The reversal at 110 and 162.5 nm is clear.

#### I-5: Interaction evidence is weaker than stated (C-03, E-05, F-07)

Perpendicular Delta m weakens in the thicker walls and the axial depth is not monotonic. Delta m does not return to zero at its last field. Coercivity stays at 77-78 Oe from 110 to 162.5 nm while the computed field rises from 159 to 206 Oe. All three techniques probe interacting arrays, so intrinsic reversal is not separated from interactions. Demagnetizing interactions are expected and the FORC broadening agrees with them. Resolution: a pore-density series or released tubes.

#### I-6: Title-level conclusion (F-05)

What is shown is that coercivity, remanence and computed field change across one four-sample thickness series. That wall thickness sets a pinning-controlled coercivity, in template-grown magnetic nanotubes generally, is not shown.

## 4. Minor and cosmetic points

- A-03, D-03, D-04, D-09: composition, magnetization reference points, earlier fits and mica-tube coercivities could not be checked.
- A-06: fcc Ni in unannealed samples is not agreement with a study where it appears on annealing.
- B-06: from 50 to 70 nm the perpendicular coercivity rises (154 to 159 Oe).
- B-07: second-piece data are not shown.
- C-02: the axial Delta m minimum moves to larger H/Hc because Hc falls; in oersted it stays near 160-195 Oe.
- C-01: Delta m is read against a single-domain, non-interacting reference.
- C-04, C-05: FORC widths at the peak read about 145-160 Oe (NT-2.5) and 250-390 Oe (thicker walls, one value 127 Oe), larger than most quoted ranges; the cut used is not stated.
- C-06: the lobes are not shown to be spatial regions.
- D-01: Eq. (2) has a factor 1/2 absent from its source, uses alpha = 1.08 pi for all beta, and does not reproduce Table 3. Recomputed values are about 12, 2, 0 and 1 Oe.
- E-04: Table 3 gives Hint/Hc = 0.9 at 70 nm, so the field is comparable with Hc there and exceeds it from 110 nm, not "from t = 70 nm on".
- E-06: FORC widths grow about 1.8 times while Hint grows 4.4 times; the axial Delta m lobe barely widens in oersted.
- E-08: a closed azimuthal state has zero net moment, so flux closure cannot by itself add perpendicular remanence; no configuration is measured or simulated.
- F-02, F-03, F-04, F-06: novelty and comparison statements need caveats; +5 to +10 Oe shifts are below the stated resolution.

## 6. References

[6] supports the tube demagnetizing factor but not Eq. (2) as printed. [31] supports the field convention and FORC width relation for solid wires. [10] supports the direction of a trend for much smaller magnetite tubes. [12], [13], [11] support their use in the passages checked. [15], [20], [21] were read as abstracts only and the specific values could not be checked. [24], which carries the XRD, sigma and SEM, could not be opened.

## 7. Methods

Sound: angle-resolved loops, a second set of pieces, explicit processing parameters for FORC, and a stated limit on the FORC shift. Gaps: sample metrology (dimensions, structure, composition), a common normalization for remanence, saturating remanence curves, a stated FORC width procedure, corrected model equations with sensitivity to A, controls that isolate interactions and pinning, and propagated uncertainties.

## 8. What would settle the open questions

1. Coercivity mechanism: initial curves, Hc against maximum field and temperature, annealing series with XRD or TEM. **Needed to resolve the Critical finding.**
2. Measured dimensions and pore density per sample, then recomputed Table 3 with uncertainties.
3. Released tubes or a pore-density series at fixed wall thickness.
4. Absolute remanent moments for NT-5 at 0 and 90 degrees.
5. Corrected Eq. (2), a cited A and its sensitivity.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: axial coercivity falls with thickness | established |
| B-02: 90/0 ratio rises | established |
| B-03: axial remanence falls | established |
| B-04: remanence anisotropy reverses from 70 nm | established in part |
| C-03: interactions strengthen with t | established in part |
| D-02: vortex nucleation field below 20 Oe | established |
| D-07: reversal controlled by pinning | not established |
| E-01: f and M0 grow with t | established in part |
| E-02: mean field rises 50 to 210 Oe | established in part |
| E-03: field overtakes coercivity | established |
| E-05: dipolar field increasingly assists reversal | established in part |
| F-05: thickness sets coercivity and interaction field | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample geometry | 1 | Partially Supported | Major | Medium |
| A-02 | porosity | 1 | Partially Supported | Major | Medium |
| A-03 | composition | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | wall thickness from deposition time | 1 | Cannot Evaluate | Major | Medium |
| A-05 | Ni-rich crystallites | 2 | Cannot Evaluate | Major | Medium |
| A-06 | agreement with [15] on crystallization | 1 | Partially Supported | Minor | Medium |
| A-07 | SEM confirms geometry | 1 | Contradicted | Major | Medium |
| B-01 | axial coercivity trend | 1 | Supported | none | High |
| B-02 | angular ratio | 1 | Supported | none | High |
| B-03 | axial remanence trend | 1 | Supported | none | High |
| B-04 | remanence anisotropy reversal | 2 | Partially Supported | Major | Medium |
| B-05 | monotonic Hc(theta) | 1 | Supported | none | High |
| B-06 | why the ratio grows | 1 | Contradicted | Minor | High |
| B-07 | second-piece reproducibility | 1 | Cannot Evaluate | Minor | Medium |
| B-08 | background effect | 1 | Supported | none | Medium |
| C-01 | Delta m sign | 2 | Partially Supported | Minor | Medium |
| C-02 | axial minimum in reduced field | 2 | Partially Supported | Minor | Medium |
| C-03 | interactions strengthen with t | 2 | Partially Supported | Major | Medium |
| C-04 | NT-2.5 FORC widths | 1 | Partially Supported | Minor | Medium |
| C-05 | FORC widening | 1 | Partially Supported | Minor | Medium |
| C-06 | NT-20 lobes | 2 | Unsupported | Minor | Medium |
| C-07 | no Hu shift | 1 | Supported | none | Medium |
| D-01 | nucleation formula and values | 2 | Contradicted | Minor | High |
| D-02 | vortex field below 20 Oe | 2 | Supported | none | Medium |
| D-03 | M0 against composition | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | earlier fits are artifacts | 2 | Cannot Evaluate | Minor | Low |
| D-05 | angular shape of vortex reversal | 2 | Partially Supported | Major | Medium |
| D-06 | opposite thickness trend | 2 | Partially Supported | Major | Medium |
| D-07 | pinning-controlled reversal | 2 | Unsupported | Critical | Medium |
| D-08 | crystallites in thin wall | 2 | Unsupported | Major | Medium |
| D-09 | microstructure dependence | 2 | Cannot Evaluate | Minor | Low |
| E-01 | f and M0 growth | 2 | Partially Supported | Major | Medium |
| E-02 | mean dipolar field | 2 | Partially Supported | Major | Medium |
| E-03 | field overtakes coercivity | 2 | Supported | none | Medium |
| E-04 | crossing thickness | 2 | Contradicted | Minor | High |
| E-05 | interactions assist reversal | 2 | Partially Supported | Major | Medium |
| E-06 | linear scaling of widths | 2 | Partially Supported | Minor | Medium |
| E-07 | not a uniformly rotated remanence | 2 | Supported | none | Medium |
| E-08 | antiparallel and flux-closure remanence | 2 | Unsupported | Minor | Medium |
| E-09 | origin of low M0 in NT-2.5 | 1 | Supported | none | Medium |
| F-01 | oxide tubes against metal wires | 1 | Supported | none | Medium |
| F-02 | few experiments | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Hu displacement agrees with Kumar | 2 | Unsupported | Minor | Medium |
| F-04 | weak interaction not general | 2 | Partially Supported | Minor | Medium |
| F-05 | thickness sets both | 2 | Partially Supported | Major | Medium |
| F-06 | limits of single-tube models | 2 | Partially Supported | Minor | Medium |
| F-07 | separating intrinsic and collective effects | 2 | Partially Supported | Major | Medium |

