# Review of "Imaging and characterization of spontaneous vortices in a proximity-induced superconductor"

| | |
|---|---|
| Paper | arXiv:2607.14697v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images an MgO/MgB2 composite with a scanning SQUID microscope and reports that, cooled in nominally zero field at about 0.2 K/s, it nucleates vortices spontaneously, of random sign and shape, with penetration depths of several micrometres that record the phase state at formation. The images do show trapped-flux features in nominally zero field, absent at 40 K, some much broader than field-cooled vortices. They do not show that the features arose without a field. The residual field is not demonstrated, the deposited maps carry an unexplained graded background far larger than the stated 0.25 mOe, and across four cool-downs each recurring place kept the same sign. The quoted penetration depths are fit parameters that assume one flux quantum and a fixed sensor height.

**In plain language.** A superconductor can sometimes trap tiny whirlpools of magnetic flux as it cools, even with no magnet present. The authors report seeing this and finding unusually wide whirlpools. The pictures show wide spots of trapped flux, but the tests so far cannot rule out that a small leftover magnetic field put them there.

## 2. What the paper establishes

- The composite superconducts as a bulk material with a low MgB2 fraction (A-01).
- Field-cooled vortices are imaged cleanly; their number follows the applied field and isolated ones in the Fig. 3 scan fit one flux quantum at z about 6.6 um (B-02, B-03). My refit of the deposited data agrees.
- A near-zero map over 100 x 100 um2 is empty (C-01); other nominally near-zero maps show features of both signs (C-04).
- The Fig. 5 features vanish at 40 K, a clean null against ordinary magnetic contamination (C-05, in the narrower form given).
- The broad features are not an effect of a micrometre-scale change in sensor height (D-02), and a London-like profile describes them well (E-03).
- The London half-space expressions are correct (F-06).
- Data and fitting code are deposited, which let the central analysis be checked [C-009].

## 3. Main problems

### 3.1 Critical

#### I-1: A residual field is not excluded, so spontaneity is not shown (B-01, C-02, C-03, E-01, F-04)

The bound of +-0.25 mOe (25 nT) is stated, not shown, and the coil is described two ways (p.3, p.18). In the deposited maps [C-009] a fitted background changes by about 3000 nT across Fig. 4(b) and 3600 nT across Fig. 4(a), with a similar pattern (r = 0.93), and by 340-390 nT in Figs. 5(a) and 6(a) against 57 nT at 40 K. In Fig. 4(b) positive features sit on the positive side and negative ones on the negative side. After removing a fitted plane, the net flux is still about +4.5 quanta (3.3 to 7.4 for other background choices) against the paper's bound of 1.1; the same step on Fig. 4(a) returns 22.9 against 22.5 applied. The count argument (C-03) compares a total with a bound that applies to the net of a uniform field.

![Figure 4 maps redrawn with their background](figures/fig4_redrawn.png)

*What to look at: the same red-to-blue gradient under both conditions, and the signs of the features following it. Redrawn from the Fig. 4 CSV files of Nakaaki et al., Zenodo 22051703 (CC BY 4.0); map median subtracted, common colour scale.*

In the four cool-downs of Fig. 6(a), places, occupation and widths vary, but the sign at a recurring place never does (centre negative 4/4, bottom positive 3/3, upper left negative 2/2, a cut-off feature in the top-right corner positive 3/3 clear cases). Vortices frozen from random phases should not remember their sign. With independent random signs this would have a probability of about 2^-8 (2^-6 without the corner feature, which the paper does not number), with the caveat that I chose the places after seeing the data. Pinning explains recurring places, not recurring signs (E-02).

![Figure 6(a) maps on a common scale](figures/fig6a_redrawn.png)

*What to look at: the sign inside each circle across the four cool-downs. Redrawn from the Fig. 6(a) CSV files of Nakaaki et al., Zenodo 22051703 (CC BY 4.0); median subtracted, common scale, circles added.*

Most of the background cannot be a field that acted during cooling: a slope that large would put antivortices on one side of Fig. 4(a), and there are none. How much of it is real is unknown, and a smooth gradient does not obviously explain the signs in Fig. 6(a). Either way the near-zero condition is unverified. The general statement that fast quenching is not needed (F-04) has support elsewhere [C-001] [C-005] but gets none from these data until this is settled. **To resolve:** a field series through zero on one area with many cool-downs per field; true spontaneous vortices keep random signs at the true zero.

#### I-2: Nothing ties the vortex shape to conditions at formation (D-09, G-02)

No cooling rate, field or thermal history is varied to see whether shape responds, and no phase quantity is extracted. **To resolve:** fitted widths at fixed places against cooling rate over two decades or more.

### 3.2 Major

#### I-3: The large lengths are not shown to be penetration depths (D-05, D-08)

The profiles fix essentially z + lambda (the paper's Eq. (1)). The fits hold z = 6.6 um and one flux quantum. At one quantum, field-cooled vortices in the Fig. 4(a) scan need z = 5.3 +- 0.6 um, so z may not be common to all scans (B-04, D-04; minor, since lambda of the broad features moves by only about 1 um). With free flux the broad negative feature of Fig. 5(a) gives lambda = 14.8 um and 1.9 quanta at nearly the same residual as 8.8 um and one quantum. For the broad features, freeing the flux raises lambda rather than lowering it, so their breadth is robust; its reading as a penetration depth is not. A 9 um lambda would mean a superfluid density about 10^4 times below bulk [C-006], with no second measurement. The broad, smooth profiles are real in the data (a flat surface disk of flux fits much worse), but flux spreading in a weak subsurface region, motion during the scan or overlap are not excluded. **To resolve:** on-site z calibration, independent flux integration, local susceptibility.

#### I-4: "More extended" holds for some features only (D-01)

Features 4 and 9 of Fig. 6 and one Fig. 4(b) feature are as compact as field-cooled vortices at the method's floor (about 1 um). Others are clearly broader. No distribution is given.

#### I-5: Fine current structure and its link to the microstructure are not shown (D-07, F-05)

The meanders in Fig. 5(c,d) are finer than the instrument response and come from an inversion with no stated filter or deconvolution, at h = 3 um while z = 6.6 um. Fig. 7(c) is a schematic loop on a typical micrograph, not shown to be of the imaged area. **To resolve:** invert a synthetic vortex with matched noise; co-register SEM and SSM.

#### I-6: The argument for large loops does not work as written (F-03)

For N junctions in series holding one quantum, the Josephson cost is N EJ (1 - cos(2 pi/N)), about 2 pi^2 EJ / N (my derivation): the total coupling N EJ is not the relevant energy, and no inductance estimate is made.

## 4. Minor and cosmetic points

- The standoff is assumed common to all scans (B-04), and the Fig. 5 lambda errors omit z and the one-quantum assumption (D-04).
- Recurring places fit pinning; recurring signs do not follow from it (E-02).
- Colour-bar values, if meant to span the data, disagree with the deposited Bz by factors of about 1.4 to 15 (methods Topic 3); CSV headers say mm for um.
- Critical fields quoted from [37,38] mix different samples; Hc2 is 110 kOe in the preprint of [37] (A-02).
- 2.5 um resolution is implausible for a 10 um loop at 6.6 um (B-05).
- The monopole fit exceeds the London value by 17 %, not about 10 % (D-03).
- "~1 um" lambda values are within the floor set by field-cooled fits (D-06).
- [23,24] are cold-atom quenches, not K/s comparisons; spontaneous fluxoids are known far below 0.2 K/s in rings (C-06).
- The many-junction loop is in [20], not [22] (F-02).
- "Above 1e8 K/s is generally required" applies to fast-quench film imaging (G-01).
- The 40 K null does not by itself exclude every artefact tied to the superconducting state (C-05).
- The arrowed features in Fig. 4(a) may be overlapping vortices (E-04).
- Phi_a/Phi0 values are 3-4 % high; Eq. D1 misplaces mu0; inversion output is called sheet current but has units of current density.
- Coil described as Helmholtz (p.3) and stage coil (p.18); the Fig. 5 caption labels the current maps "(b, c)"; the URL in [39] is incomplete; the text says 97 % densification while 3.15 g/cm3 against about 3.32 g/cm3 from the stated phases is 95 %.

## 6. References

Supports its use: [10], [11]. In part: [35], [37], [38], [67]. Does not support the sentence it is attached to: [22] (the loop described is that of [20]). Could not be read well enough to judge: [20] (E_J formula), [47] (resolution).

## 7. Methods

Sound: preparation and bulk characterization, the field-cooled flux counting, the London forward model, the 40 K null, the same-area field-cooled comparison, and the data deposit. Gaps: no demonstration of the zero field or treatment of map background; one z and one quantum imposed on all fits; wrong colour-bar numbers; an untested current inversion; no statistics against field or cooling rate.

## 8. What would settle the open questions

1. (Resolves the Critical findings) A field series through zero, both signs, on one area with many cool-downs per field, reporting sign and position of every feature.
2. (Resolves the Critical findings) Background maps above and below Tc, and a description of how the field at the sample was measured.
3. (Resolves I-2) Width and density against cooling rate.
4. z calibrated on each analysed area; lambda with flux free and an error budget.
5. Local susceptibility over broad and compact features.
6. Synthetic test of the current inversion.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: vortices nucleate spontaneously | not established |
| E-01: polarity, size, shape stochastic | established in part |
| D-01: spontaneous vortices more extended | established in part |
| D-05: penetration depths of several um | established in part |
| D-09: morphology imprints frozen information | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bulk-like superconductivity | 1 | Supported | none | High |
| A-02 | critical fields of the composite | 1 | Partially Supported | Minor | High |
| A-03 | origin of the proximity effect | 1 | Supported | none | Medium |
| B-01 | residual field below 0.25 mOe | 2 | Unsupported | Critical | Medium |
| B-02 | one quantum per field-cooled vortex | 1 | Supported | none | High |
| B-03 | standoff from field-induced vortices | 2 | Supported | none | High |
| B-04 | standoff uncertainty is harmless | 2 | Partially Supported | Minor | Medium |
| B-05 | 2.5 um resolution | 1 | Unsupported | Minor | Medium |
| B-06 | tear-drop shape from the sensor | 1 | Supported | none | Medium |
| B-07 | current ring of a field vortex | 1 | Supported | none | Medium |
| C-01 | empty near-zero map | 1 | Supported | none | High |
| C-02 | spontaneous nucleation | 3 | Unsupported | Critical | Medium |
| C-03 | more vortices than applied flux | 2 | Unsupported | Major | Medium |
| C-04 | both signs in one image | 1 | Supported | none | High |
| C-05 | 40 K null | 2 | Partially Supported | Minor | High |
| C-06 | 0.2 K/s is slow | 1 | Partially Supported | Minor | High |
| D-01 | spontaneous vortices are wider | 2 | Partially Supported | Major | High |
| D-02 | size difference is not from z | 2 | Supported | none | Medium |
| D-03 | monopole overestimates by 10 % | 1 | Contradicted | Minor | High |
| D-04 | lambda of the Fig. 5 pair | 2 | Partially Supported | Minor | High |
| D-05 | anomalous penetration depth | 3 | Partially Supported | Major | Medium |
| D-06 | range 1 to 9 um | 2 | Partially Supported | Minor | High |
| D-07 | meandering currents | 2 | Unsupported | Major | Medium |
| D-08 | locally reduced superfluid density | 3 | Unsupported | Major | Medium |
| D-09 | morphology imprints frozen information | 3 | Unsupported | Critical | Medium |
| E-01 | stochastic formation | 2 | Partially Supported | Major | High |
| E-02 | preferred pinning sites | 2 | Partially Supported | Minor | High |
| E-03 | London fits of Fig. 6 | 1 | Supported | none | High |
| E-04 | extended vortices under field | 2 | Unsupported | Minor | Medium |
| F-01 | two-stage ordering | 2 | Supported | none | Medium |
| F-02 | citation for the junction loop | 1 | Contradicted | Minor | High |
| F-03 | large loops preferred | 2 | Unsupported | Major | Medium |
| F-04 | fast quench not required | 3 | Partially Supported | Major | Medium |
| F-05 | morphology consistent with images | 2 | Unsupported | Major | High |
| F-06 | field spreading below the surface | 1 | Supported | none | High |
| G-01 | rapid cooling is generally required | 1 | Partially Supported | Minor | Medium |
| G-02 | insight into early phase differences | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. R. Kirtley et al. (2003) | full_text | confirmed |
| C-002 | A. Maniv et al. (2003) | full_text | confirmed |
| C-003 | R. Monaco et al. (2009) | full_text | confirmed |
| C-004 | D. Golubchik et al. (2010) | full_text | confirmed |
| C-005 | R. Carmi et al. (2000) | abstract | confirmed |
| C-006 | N. Teramachi et al. (2023) | full_text | confirmed |
| C-007 | I. Nakaaki et al. (2025) | full_text | confirmed |
| C-008 | T. Morooka et al. (1999) | abstract | confirmed |
| C-009 | I. Nakaaki et al. (2026) | full_text | confirmed |
| C-010 | S. Eley et al. (2012) | full_text | confirmed |
| C-011 | J. R. Kirtley (2010) | full_text | corrected |

## Appendix C: Limits of this review

- References [20] and [47] were read only as abstracts; [22], [35], [37], [38], [10], [11], [13] as preprints. References outside the reading list were not checked.
- Movie S1 was not supplied. No inversion code was found, so Figs. 3(e) and 5(c,d) were not reproduced.
- The reanalysis uses the deposited CSV maps and my own fits (planar background, disk-averaged London model). The net flux in Fig. 4(b) depends on the background model, and integrals of the broad Fig. 5 and 6 features (0.4 to 1 quantum) miss their tails, so they do not test the flux per feature. It cannot say whether the map background is a field at the sample or an instrumental offset.
- No human has checked this review.
