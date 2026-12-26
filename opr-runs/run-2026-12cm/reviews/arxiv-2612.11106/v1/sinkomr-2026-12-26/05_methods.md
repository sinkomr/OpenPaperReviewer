# Methods deep-dive

## Topic 1: Samples and the chemical contrast

**What the paper does.** Commercial SiO2 (2.83 µm) and MF-COOH (2.84 µm) spheres in 1.2 wt% C12E5 (Sec. IV.A).

**What standard practice requires.** A contrast that changes only the property claimed, or measurements that characterise what else differs [C-003].

**Assessment.** Gap. Sizes are well matched. Core material changes together with surface group, and no charge or adsorption data are given.

**Claims affected.** A-01, G-02, G-05.

**What would close it.** Same-core particles with and without COOH; zeta potentials; adsorption data.

## Topic 2: Temperature control and protocols

**What the paper does.** Objective heater; stepwise holds or linear ramps (Sec. IV.B). Tc is taken as about 32 °C.

**What standard practice requires.** Tc measured in the same cell and protocols stated consistently; the literature value agrees [C-007].

**Assessment.** Gap. The methods describe heating from a 20 °C equilibration to 30 °C, while Fig. 3 is described as running from ΔT = 5 K and Fig. 5 from 7 K. Holds are "at least 1 h" in the methods and "at least 2 h" in Sec. II.D. The meaning of t = 0 is not given. The stated 0.001 °C accuracy is uncalibrated. No cooling cycle is shown.

**Claims affected.** A-04, A-05, E-02, G-01.

**What would close it.** A temperature-time trace for each run and Tc measured in the cell.

## Topic 3: Imaging, identification and structural measures

**What the paper does.** Thresholding and connected components; species by apparent size; g(r), cluster cut at 1.2 diameters, ψ6, Voronoi area fraction (Sec. IV.C).

**What standard practice requires.** Stated identification error; definitions of neighbours and normalisations.

**Assessment.** Mostly sound for the qualitative structure: the two species are visually distinct and single-species domains are unambiguous. Gaps: no error rate; ψ6 neighbour definition missing (a particle with one neighbour has |ψ6| = 1 by Eq. 6); I not normalised for composition; susceptibilities inconsistent in scale with Eqs. 5 and 7.

**Claims affected.** B-08, C-05, C-06.

**What would close it.** Neighbour definition, identification error from a single-species control, normalised I.

## Topic 4: Kinetics and transport numbers

**What the paper does.** Onsets from "survival fractions" (Fig. A2), times from the first peak of a derivative (Fig. A3f), D from MSD (Fig. A3b,c).

**What standard practice requires.** Defined observables; derived quantities that follow from the curves shown.

**Assessment.** Gap. The survival fraction and relaxation time τ are not defined. The "first peak" choice is sensitive to smoothing (in Fig. A3f the second density peak is higher than the first). D is at least three times what Fig. A3b gives with the stated MSD = 4Dt. Figs. 3c and A3a label rates in °C/s where the text has °C/min.

**Claims affected.** C-07, C-08, D-07, D-08.

**What would close it.** Definitions, raw onset data and the fit ranges for D.

## Topic 5: Statistics and replication

**What the paper does.** One curve or image per condition.

**What standard practice requires.** Independent samples with a stated number and uncertainties.

**Assessment.** Gap. No replicate, sample count or error bar appears anywhere. Large effects (species segregation) survive this; onset differences of one temperature step, exponent differences and history dependence do not.

**Claims affected.** B-06, C-06, C-07, E-01, E-02, E-03.

**What would close it.** At least three independent samples for the headline comparisons.

## Topic 6: Consistency between figures, captions and text

**What the paper does.** Several derived panels summarise the same data.

**What standard practice requires.** Text, legend and plot agree.

**Assessment.** Gap, and the main one. Disagreements: Fig. 2i against its text (C-02, C-03); Fig. A2a against A2b (C-08); Fig. A1k partly against its caption (B-07); Fig. A3a against its description (D-04); Fig. 6 against Sec. II.E (F-01); Fig. 5e against the skeleton description (E-08); Fig. 1e,f caption ΔT = 3 K against labels 2K.

**Claims affected.** As listed.

**What would close it.** A check of every derived panel against its source data.

## Topic 7: Availability

**What the paper does.** Data on reasonable request; three supplementary videos referred to.

**What standard practice requires.** Deposited trajectories and analysis code.

**Assessment.** Gap. Neither videos, data nor code were available to this review.

**Claims affected.** D-01, D-02.

**What would close it.** Deposit videos, coordinates and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Chemical or null control | departs | A-01, G-02; Topic 1 |
| P-2 | Identification error | not enough detail to tell | Topic 3 |
| P-3 | Reversibility on cooling | departs | G-01; Topic 2 |
| P-4 | Text and figures agree | departs | Topic 6 |
| P-5 | Tc and temperature calibration | departs | A-04, A-05 |
| P-6 | Pair interactions measured | departs | B-04, G-04 |
| P-7 | Composition normalisation | departs | B-08 |
| P-8 | Replicates and uncertainties | departs | Topic 5 |
| P-9 | Cluster-by-cluster two-step | departs | C-01, D-01 |
| P-10 | Adsorption or charge | departs | G-02, G-03 |
| P-11 | Spatial statements quantified | departs | D-02 |
| P-12 | Literature values | departs | A-02, G-03 |
| P-13 | Transport numbers follow | departs | D-07 |
| P-14 | Matched histories | departs | E-02 |
| P-15 | Dynamics probe what is claimed | departs | E-04, F-04 |
| P-16 | Percolation analysis | departs | E-08, F-03 |

## Effect on verdicts

No verdict changed.
