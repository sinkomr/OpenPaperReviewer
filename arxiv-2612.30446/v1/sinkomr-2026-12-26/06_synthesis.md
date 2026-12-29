# Review of "Curvotaxis of floating sheets and shells"

| | |
|---|---|
| Paper | arXiv:2612.30446v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures how thin polystyrene discs move away from a curved meniscus, turns their speed into an energy landscape, compares that with two theories, models the motion on water with a history force, and shows that a spherical shell moves toward the meniscus. The observations are solid: the motion, its dependence on meniscus height, the singly curved control, the collapse of speed times viscosity, the change of slope in the energy where wrinkles appear, and the shell's migration. The theoretical agreement is weaker than stated. The most important reason: the sheet is much wider than the length over which the curvature varies. With the actual curvature under the sheet, allowing it to wrinkle and the water surface to yield, the reviewer's calculation gives about two and a half to three times the measured energy, whereas the formulas evaluated at the sheet's centre, as in the paper, match it.

**In plain language.** Very thin discs floating on water slide away from the curved edge of an overfilled dish, and curved ones slide toward it. These motions are clearly shown. The formulas said to predict the forces assume the water surface bends the same way everywhere under the disc, which it does not. The idea that curved discs stop where the water's curvature equals their own is not yet tested well.

## 2. What the paper establishes

- Flat ultrathin discs move from the meniscus toward the flat centre, faster for a higher meniscus and not at all on a flat surface (A-01, A-02); a singly curved meniscus produces only a small drift (A-03, A-04).
- The speed on water shows no trend with thickness from 69 to 300 nm (A-05).
- Speed times viscosity collapses from 7.1 to 215 cP (A-06), giving a reproducible energy landscape from about 2 nJ to 3 pJ (A-08, B-01). This inference of U from drag is a well-designed use of viscous liquids.
- The landscape changes slope near x = 7.5 mm (B-05), where imaging shows wrinkles appearing (B-06, B-10).
- The geometric-limit energy and its anisotropy factor are correct as calculations; the limits and plotted curve were reproduced (B-07, B-09, B-11).
- On water the motion persists far longer than overdamped dynamics allows (C-03), and a model with no fitted parameter (C-01) including the Basset history force describes it in shape and scale (C-02, C-04).
- A spherical shell migrates toward the meniscus and rests farther out when the meniscus is higher (D-01, D-03). Background: E-01.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Uniform-curvature theory applied to a strongly non-uniform meniscus (B-02, B-03, B-08)

The capillary length is about 2.3 mm and the sheet diameter 9.2 mm. The paper evaluates both energies at the curvature under the sheet centre and states that the condition for this is not strictly met (App. B 1), but then describes the agreement as excellent. The average of K under the sheet is about 3.4 to 3.9 times the centre value. This review solved the small-slope problem on the actual meniscus, letting the sheet wrinkle and the water surface deform. It gives 1.4 nJ, 580, 228 and 80 pJ at x = 6, 7, 8 and 9 mm, about 2.5 to 3 times the measured values; the centre-value plate formula gives 88 and 22 pJ at 8 and 9 mm. This is the reviewer's calculation for one nominal parameter set (methods, Topic 3); confidence is Medium. A drag coefficient 2.5 to 3 times larger than the uncalibrated one used would reconcile it with the data, so the discrepancy may lie in the measured scale rather than the theory; either way the parameter-free agreement is not established. Only one thickness and radius enter Fig. 3c. The stated condition YW²|K| ≪ γ is also not met in the plate-theory range (ratio 1.8 to 7), although the cited source [C-001] reports the same scaling up to 10 with a different prefactor.

What the data support: centre-curvature formulas reproduce the measured energy without fitting. What would resolve it: sheets much smaller than the capillary length, a t or W series, numerics on the measured meniscus, and a drag calibration.

![Fig. 3c with the reviewer's calculation on the actual meniscus (red)](figures/fig3c_plate_overlay.png)

*What to look at. The red line is the reviewer's small-slope calculation with the actual curvature under the disc, wrinkling and a deformable water surface; it lies above the data and above both of the paper's curves where they match the data. From Fig. 3c of Ripp et al., arXiv:2612.30446; cropped, with the reviewer's red curve and label added.*

#### I-2: Shells matching their own curvature (D-02)

One shell curvature was studied. The three rest positions lie about 1 mm farther out than where the Gaussian curvature at the centre matches, by the figure's own values. At h = 1.1 mm the shell stops at its own radius, where the caption says it would touch the edge. With the stated R, h and Rfilm, this review's Young–Laplace solution puts the matching point at 2.3 mm, not the roughly 3.6 mm plotted (the h = 2.8 mm point reproduces). Matching mean curvature would put targets at 3.2 and 5.5 mm. In the authors' favour, matching the Gaussian curvature averaged over the sheet's footprint would give about 6.4 mm at h = 2.8 mm and a rim-limited stop at 1.1 mm. The data show a shell settling in a strongly curved region that moves with h; they do not yet single out a matching rule. Shells of several Rfilm, with targets away from the rim, would test it.

## 4. Minor and cosmetic points

- A-07: the drag coefficient includes finite depth only and is uncalibrated near the rim; absolute energies need an uncertainty.
- A-09: R is 17.7 mm in the text and Figs. 1 and 5, but 18.5 mm in Figs. 2 and 3.
- C-02, C-04 (supported, with caveats): on water the Reynolds number ρvW/μ is about 30, outside the linear regime of the history force; curves for most films peak 10 to 40% high and lie up to twice the data far from the edge (Fig. 10).
- B-04: a published mean-curvature term is dropped as "unphysical" without showing it or why it does not apply (could not be evaluated).
- D-04: the third meniscus height is not given; the bound "less than W" is loose.
- D-05: precision of delivery is not demonstrated.
- App. A 7: "instead we see the unwrinkled core grow" is garbled.
- The data deposit [34] has no DOI or URL.
- Data in Figs. 2 and 3 extend to x smaller than the sheet radius; say what the sheet is doing there.

## 6. References

[22] supports the stated conditions and the K² force; its mean-curvature statement could not be checked without the Supporting Information. [23] and [30] support their uses. [38] supports the depth correction, not a correction for the nearby rim. [25] and [2] were read as abstracts only; the formula of Eq. 2 was checked by calculation. No cited work was found to contradict the paper.

## 7. Methods

Sound: meniscus fitting (reproduced independently), the viscosity series, the flat and singly curved nulls, wrinkle imaging with an indentation test. Gaps: no uncertainties or trial counts; uncalibrated drag near boundaries; uniform-curvature theory on a non-uniform surface; history force used at Reynolds numbers up to about 30 without comment; data deposit without identifier.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Compute both energies on the measured meniscus, or repeat with W much smaller than the capillary length, vary t or W, and calibrate the drag.
2. Use shells of two or three different radii of curvature, with matching positions far from the rim; publish the fit behind each x(Kfilm).
3. Measure or compute drag against position and at Reynolds numbers of 7 to 30.
4. Give uncertainties, trial counts, the R used per figure and the data DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: Energy landscape from velocity | established |
| B-02: Agreement with plate theory | established in part |
| B-05: New regime at large curvature | established |
| B-06: Coincides with wrinkles | established |
| B-08: Geometric model captures the data | established in part |
| C-02: Low-viscosity motion described | established |
| C-04: Dominant role of Basset force | established |
| D-01: Shells migrate to curved regions | established |
| D-02: Shells seek matching curvature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sheet leaves the meniscus | 1 | Supported | none | High |
| A-02 | Meniscus height controls the speed | 1 | Supported | none | High |
| A-03 | Singly curved control | 1 | Supported | none | Medium |
| A-04 | Gaussian curvature matters | 2 | Supported | none | Medium |
| A-05 | No thickness dependence in velocity | 2 | Supported | none | High |
| A-06 | Viscosity collapse | 2 | Supported | none | High |
| A-07 | Drag coefficient | 2 | Partially Supported | Minor | Medium |
| A-08 | Energy landscape from velocity | 2 | Supported | none | Medium |
| A-09 | Dish radius | 1 | Partially Supported | Minor | High |
| B-01 | Master curve | 2 | Supported | none | High |
| B-02 | Agreement with plate theory | 2 | Partially Supported | Major | Medium |
| B-03 | Gradients assumed harmless | 2 | Unsupported | Major | Medium |
| B-04 | Mean-curvature term omitted | 2 | Cannot Evaluate | Minor | Low |
| B-05 | New regime at large curvature | 2 | Supported | none | Medium |
| B-06 | Coincides with wrinkles | 1 | Supported | none | Medium |
| B-07 | Geometric-limit energy | 1 | Supported | none | High |
| B-08 | Geometric model captures the data | 2 | Partially Supported | Major | Medium |
| B-09 | Anisotropy factor | 2 | Supported | none | High |
| B-10 | Unwrinkled region | 2 | Supported | none | Low |
| B-11 | Cited validity of Eq. 2 | 1 | Supported | none | High |
| C-01 | No free parameter | 2 | Supported | none | Medium |
| C-02 | Low-viscosity motion described | 2 | Supported | none | Medium |
| C-03 | Delayed response captured | 2 | Supported | none | High |
| C-04 | Dominant role of Basset force | 2 | Supported | none | Medium |
| D-01 | Shells migrate to curved regions | 2 | Supported | none | Medium |
| D-02 | Shells seek matching curvature | 2 | Partially Supported | Major | Medium |
| D-03 | Rest position shifts with height | 1 | Supported | none | High |
| D-04 | Positions track each other | 2 | Partially Supported | Minor | Medium |
| D-05 | Usefulness for sensing and delivery | 2 | Partially Supported | Minor | Medium |
| E-01 | Climbing menisci | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Barakat & Squires 2022 | full_text | confirmed |
| C-002 | Aharoni et al. 2016 | abstract | confirmed |
| C-003 | Schrecengost et al. 2025 | full_text (arXiv) | confirmed |
| C-004 | Timounay et al. 2021 | full_text (arXiv) | confirmed |
| C-005 | Brenner 1962 | abstract | confirmed |
| C-006 | King et al. 2012 | abstract | confirmed |
| C-007 | Trahan 2005 | metadata | unverified |
| C-008 | Vella & Mahadevan 2005 | abstract | confirmed |
| C-009 | Landau & Lifshitz 1987 | none | unverified |

## Appendix C: Limits of this review

Supplementary Movies 1 and 2 and the Zenodo data were not available. The Supporting Information of [22] was not opened. [25], [2], [38] and Vella & Mahadevan were read as abstracts; Trahan and Landau & Lifshitz were not read. [23] and [30] were read as arXiv versions. Plot values were read by eye from 300 to 600 dpi crops. The reviewer's plate-theory and Young–Laplace calculations are not peer-checked beyond the tests given in methods Topic 3. The inextensible limit on the actual meniscus was bounded, not solved; the size of rim drag was not computed.
