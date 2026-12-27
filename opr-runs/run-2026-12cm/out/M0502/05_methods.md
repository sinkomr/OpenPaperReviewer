# Phase 5: Methods deep-dive

## Topic 1: Device design and fabrication

**What the paper does.** Electron-beam patterned graphite gate (50 nm triangular lattice), hBN encapsulation, top and Si back gates, with a plain-gate region on the same device (pp. 1-2, 6-7; Figs. 1a, S1).

**What standard practice requires.** Images of the pattern, a reference region, per-device geometry.

**Assessment.** Sound for the gate and the built-in plain region, which is a good control. Gap: top hBN thickness and top-gate capacitance are not given per device; hole diameter is 30 nm in Methods and 25 nm in the simulation.

**Claims affected.** A-01, A-03, C-01, F-07.

**What would close it.** A device table.

## Topic 2: Identifying miniband gaps from peak positions

**What the paper does.** Tracks secondary peaks (Fig. S5) and infers a period from their density.

**What standard practice requires.** Peaks at densities fixed in carriers per cell [C-001] [C-002] [C-003], ideally with Landau fans from them.

**Assessment.** Gap, and the central one. The inferred period varies from about 65 to 29 nm, which shows that the densities are not fixed. No Landau-fan analysis of the secondary features is given for D1; the D2 fans (Figs. S19-S20) are at 100 nm period and are not converted to fillings per cell.

**Claims affected.** C-04, C-05, C-06, G-03, F-03, E-03.

**What would close it.** A density axis in units of 4/A for every device, and fans from each feature.

## Topic 3: Band model, electrostatics and calculated transport

**What the paper does.** Four-band model with cosine potential, COMSOL densities, free-parabola µ (Eq. S4), constant relaxation time, α chosen as 0.55.

**What standard practice requires.** µ from state counting; degeneracy of four [C-004]; potentials fixed independently of the data compared.

**Assessment.** The COMSOL calculation is described with its geometry and checked against the parallel-plate value, which is sound. Gaps: density of states a factor of two low; µ not from the computed bands; α tuned to the gaps; the BLG treated as a grounded metal so that screening by the graphene itself is not modelled.

**Claims affected.** B-01, B-03, B-04, D-06.

**What would close it.** A self-consistent electrostatic and band calculation with band-counted filling.

## Topic 4: Activation analysis

**What the paper does.** Fits R = R0 exp(Δ/2k_BT) to peak resistance above about 60-75 K (Figs. S8-S10) and states that the result depends on the window.

**What standard practice requires.** A window-independent range or a model including hopping; finite-bias spectroscopy as a second method [C-006] [C-008].

**Assessment.** The paper's disclosure and Fig. S10 are good practice. Gap: the fitted value rises steadily as the window moves up, error bars omit this, and two sets of values disagree by about 30% at nearly the same gate point.

**Claims affected.** D-03, D-04, D-05, D-06.

**What would close it.** Global fit, or bias spectroscopy.

## Topic 5: Hall measurement

**What the paper does.** n_H = -B/(e R_xy) at 5 T (Fig. 3e); R_xy maps at 1 T (Fig. S11).

**What standard practice requires.** Stated antisymmetrization in field, units that match the gate capacitance.

**Assessment.** Sign changes are clear. Gaps: antisymmetrization is not stated; n_H axis unit is wrong; the dotted line of the caption is absent.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** R_xy(±B) procedure and corrected axis.

## Topic 6: Replication, consistency and availability

**What the paper does.** Four devices: D1 (50 nm, 14 nm hBN), D2 (100 nm, 33 nm), D3 (50 nm, 33 nm), D4 (50 nm, 7 nm).

**What standard practice requires.** The same analysis on each device; a data availability statement.

**Assessment.** Four devices is a strength for the existence of extra resistance features. Gaps: only D1 positions are analysed; mobility statement does not cover D2 and D3; no data or code statement; "Section III A" does not exist; Fig. 4a,d is cited for D2 (supplement p. 25) and Fig. S21 cites S14 for S20.

**Claims affected.** A-02, F-02, F-07.

**What would close it.** Data repository and per-device analysis.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties with systematics | departs | Topic 4; D-03 |
| P-3 | Control without superlattice | complies | Topic 1; C-01 |
| P-4 | Inhomogeneity alternative tested | departs | C-04; F-07 (partial test on D4) |
| P-5 | Processing and fitting described | not enough detail to tell | Topics 4, 5 |
| P-6 | Conclusions match results | departs | B-04, D-06, G-03 |
| P-7 | Independent evidence for minibands | departs | G-03 |
| P-8 | Consistency of samples, values, units | departs | A-02, D-04, D-05, E-02, Topic 6 |
| P-9 | Device count per result | complies | Topic 6 |
| P-10 | Peaks at fixed fillings | departs | C-04, C-05 |
| P-11 | Fans read filling of features | departs | Topic 2 |
| P-12 | Window-independent activation fit | departs | Topic 4 |
| P-13 | µ from band state counting | departs | B-03, B-04 |

## Effect on verdicts

No verdict changed.
