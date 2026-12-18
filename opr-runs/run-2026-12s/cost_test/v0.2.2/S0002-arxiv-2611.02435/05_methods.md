# Phase 5: Methods deep-dive

## Topic 1: Impedance measurement and calibration

**What the paper does.** Node-to-ground impedance probed one node at a time with a TH2826A LCR meter after open- and short-circuit calibration (p. 3); component values within 4% of nominal (p. 3); aggregate Z = sum of |Z_i| and maps (pp. 2-4). Details are in SM S5, not supplied.

**What standard practice requires.** A stated measurement floor and fixture/lead correction when the quantities of interest range from mohm to 10^2 ohm, and uncertainties on the values plotted (P-3, P-5; JCGM 100:2008, C-005, not opened).

**Assessment.** Gap. Open and short calibration is stated, but the maps in Figs. 3-4 show impedances at the grounded nodes above the passive-network bound R (C-02), which indicates an uncorrected offset or a loss larger than nominal. No uncertainty is attached to any plotted |Z_i| or ratio.

**Claims affected.** C-02, D-01, D-03, E-01.

**What would close it.** The measured |Z| of a node tied directly to ground (the instrument offset), the measurement settings, and a repeat measurement with its spread.

## Topic 2: Estimation of the loss strength

**What the paper does.** gamma_bar = 1/(omega_c R C1) from nominal components and a "measured mean resistance" of 6.61 mohm (pp. 2-4); stated to be component-based, not measured loss (p. 4).

**What standard practice requires.** The effective loss, including trace, pad and contact resistance, measured or bounded, since the claimed regime is defined by gamma_bar against gamma_bar_c = 19.8 (P-25).

**Assessment.** Gap, as in C-02: the arithmetic reproduces (2.34e3, 1.55e2) but the ratios in the paper imply grounded-node impedances 6 to 60 times above the bound R; the real margin over the threshold is unknown.

**Claims affected.** C-02, D-01, E-01.

**What would close it.** An in-situ determination of the grounding resistance; a sweep of R through gamma_bar_c.

## Topic 3: Controls and nulls

**What the paper does.** A Hermitian lambda = 0.1 board (Fig. 2, 4a), the same lambda = 10 board without resistors (Fig. 4b) and with two resistor values (Fig. 4c, 4d).

**What standard practice requires.** A comparison in which the effect should be absent, and for a loss-driven transition a sub-threshold or trivially lossy configuration, as in the experiment the paper cites ([57], C-003, P-24); and a control for the strong-loss limit in which the lossy nodes are effectively grounded (P-26).

**Assessment.** Partly sound. The same-board before/after design (4b to 4d) is a strength: it isolates the effect of adding the resistors with the reactive network unchanged. Gap: no sample below gamma_bar_c, no sweep, no Hermitian circuit with the b, c, f, g nodes grounded, no second board.

**Claims affected.** D-01, D-03, G-03.

**What would close it.** R swept from open through gamma_bar_c on the same board, with a node-shorted control.

## Topic 4: Corner-contrast metric and processing

**What the paper does.** Ratio of mean corner |Z| to mean noncorner |Z| (all noncorner nodes) at omega_c; a threshold of 1.1 for the simulated line in Fig. 1b; a second ratio against ungrounded noncorner nodes (SM S5); P (Eq. 4) normalized by its own maximum (Fig. 3e); independent colour scale per map.

**What standard practice requires.** A metric whose null value is known and a threshold above it; processing choices tested for robustness (P-9, P-11, P-27).

**Assessment.** Gap. In grounded circuits the all-noncorner ratio has a null near 2 (E-04); the ungrounded ratio fixes this and is given. P-tilde normalization hides large baseline differences between experiment and theory (D-04). Independent colour scales make maps hard to compare by eye across panels, but each map is individually labelled.

**Claims affected.** D-04, E-01, E-04.

**What would close it.** Report the ungrounded-node ratio throughout and redraw the Fig. 1b threshold with it; show absolute P.

## Topic 5: Replication and statistics

**What the paper does.** One board per configuration, one measurement per condition; ratios to four significant figures; disorder results from a single realization per W (p. 5).

**What standard practice requires.** A stated number of independent samples, repeated measurements and an uncertainty on contrast values (P-20, P-21).

**Assessment.** Gap, mitigated by the size of the effect: the contrast factor of 2.7 between two resistor values is large against 4% component tolerance. The paper states the single-realization limitation itself.

**Claims affected.** E-01, E-03, F-01, F-02.

**What would close it.** Repeat the measurement and a second board; ensemble disorder statistics.

## Topic 6: Evidence for topology

**What the paper does.** The quadrupole index and the gap closing are calculated (SM, not supplied); the experiment measures corner impedance only.

**What standard practice requires.** At least one bulk or edge signature measured, as in [57] (P-28, P-13).

**Assessment.** Gap: the conclusion "realized loss-induced quadrupole topology" outruns the measured quantity (D-01, G-03).

**Claims affected.** D-01, G-03, G-04.

**What would close it.** A measured bulk gap or gapped edge-state spectrum across the loss sweep.

## Topic 7: Internal consistency and recomputation

**What the paper does.** Frequencies, ratios and losses quoted consistently across text, captions and figures.

**What standard practice requires.** The same value everywhere and derived numbers that recompute (P-16, P-17, P-19).

**Assessment.** Sound. Recomputed: f_c = 0.7766 MHz (lambda = 0.1) and 1.0273 MHz (lambda = 10); caption ratios 0.241/0.777 = 0.310 (printed 0.311), 0.552/0.777 = 0.710, 0.839/0.777 = 1.080, 0.272/0.777 = 0.350; gamma_bar = 2.34e3 and 1.55e2 (printed 2.3e3 and 1.5e2); 2 sqrt(98) = 19.80. Fig. 3c (f = 1.04 MHz) and Fig. 4d (omega_c) show different corner values on the same board, so they are separate measurements. The only inconsistency found is the one in Topic 1.

**Claims affected.** none.

**What would close it.** Not applicable.

## Topic 8: Availability

**What the paper does.** Raw data and analysis code stated to be on Code Ocean (doi:10.24433/CO.6211221.v1); the Supplemental Material URL is a placeholder.

**What standard practice requires.** Data and code in a repository with an identifier ([P-1], [P-2]; FAIR principles, not opened).

**Assessment.** The statement meets the form; I could not open the repository (network settings), so its contents are unchecked. The SM, on which seven claims depend, is not available.

**Claims affected.** A-01, F-01, F-02, E-02, D-04.

**What would close it.** The SM and the repository contents.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | not enough detail to tell | Topic 8 |
| P-2 | Code and analysis detail | not enough detail to tell | Topic 8 |
| P-3 | Uncertainty on reported values | departs | Topic 1; C-02 |
| P-4 | Uncertainty carried through | departs | Topic 2; C-02 |
| P-5 | Calibration of the LCR meter | departs | Topic 1 |
| P-6 | Control where effect is absent | departs | Topic 3; D-01, D-05 |
| P-7 | Randomization, blinding, pre-fixed analysis | not applicable | Topic 5; no statement made, not an animal or human study |
| P-8 | Alternatives tested by measurement | departs | D-01, E-02 |
| P-9 | Each processing step described | not enough detail to tell | Topic 4; SM S5 not supplied |
| P-10 | Unprocessed data available | not enough detail to tell | Topic 8 |
| P-11 | Robustness to processing choices | departs | Topic 4; E-04 |
| P-12 | Evidence for tier-3 claims | not applicable | no tier-3 claim |
| P-13 | More than one independent measurement | departs | Topic 6; D-01 |
| P-14 | Conclusions match results | departs | G-03, G-04 |
| P-15 | Values beyond an established limit | departs | Topic 1; C-02 |
| P-16 | Same samples and values everywhere | complies | Topic 7 |
| P-17 | Numbers can be recomputed | complies | Topic 7 |
| P-18 | Figures show what text says | complies | D-02, B-03 |
| P-19 | Separate measurements are separate data | complies | Topic 7 |
| P-20 | Sample size and replication | departs | Topic 5; E-01 |
| P-21 | Effect sizes with uncertainties | departs | Topic 5; E-01 |
| P-22 | Analysis choices disclosed | not enough detail to tell | Topic 4; SM S5 |
| P-23 | Scatter and agreement with theory | departs | D-04, D-07 |
| P-24 | Sub-threshold or trivially lossy sample | departs | Topic 3; D-01 |
| P-25 | Effective loss measured; bound on grounded |Z| | departs | Topic 2; C-02 |
| P-26 | Control for strongly grounded nodes | departs | Topic 3; D-01 |
| P-27 | Null baseline of the contrast metric | departs | Topic 4; E-04 |
| P-28 | Bulk or edge signature measured | departs | Topic 6; D-01 |

## Effect on verdicts

No verdict changed.
