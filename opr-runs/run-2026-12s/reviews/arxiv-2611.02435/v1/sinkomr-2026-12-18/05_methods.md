# Phase 5: Methods deep-dive

## Topic 1: Node-to-ground impedance spectroscopy

**What the paper does.** Each of the 128 nodes is probed in turn with a TH2826A LCR meter after open/short calibration; spectra are summed into Z(ω) = Σ|Zi| and maps are drawn at selected frequencies (p. 3–4). The method follows Imhof et al. [C-001]. The circuit itself maps onto the model at ωc through Eq. (2).

**What standard practice requires.** A stated measurement uncertainty, drive level and fixture correction; for this paper's lossy nodes, a validated measurement of impedances down to milliohms; and boundary-node grounding that keeps the Laplacian's diagonal at zero at ωc (Imhof et al. [C-001]: "Imposing this symmetry also for edge and corner sites in an open geometry fixes the circuit elements … that connect each site to the ground").

**Assessment.** Gap. The measurement principle is standard and gives maps of the expected kind (Fig. 2(f), 4(a)). The paper does not say how the grounded nodes' |Zi| (≤ R ≈ 7 mΩ) was measured, or how well an open/short calibration performs at those values; those nodes enter P (Eq. 4) and the "all noncorner" ratios. The grounding of boundary nodes (L2) is described only in SM S4. Neither the drive level nor the frequency step is given.

**Claims affected.** B-01, C-02, C-04, D-01.

**What would close it.** The instrument settings, the measured floor and uncertainty of the impedance reading at the grounded nodes, and the boundary grounding values.

## Topic 2: Grounding resistors and the loss scale

**What the paper does.** R is "measured mean resistance R = 6.61 mΩ" (p. 3) in one place and the loss is "component-based estimates rather than direct loss measurements" (p. 4). γ̄ = 1/(ωc R C1) gives 2.3×10³ and 1.5×10².

**What standard practice requires.** Resistance at this scale needs a four-terminal measurement that includes the trace, via and solder contributions that are in series with the resistor in the circuit.

**Assessment.** Gap, but of limited consequence. My calculations: the critical resistance is R_c = 1/(ωc C1 γ̄c) = 0.78 Ω, so both settings (6.61 and 100 mΩ) lie 118 and 7.8 times below it, and 5 mΩ of unaccounted series resistance would change the ratio of the two loss values from 15 to 9 without changing the order. The series-resistance loss of the reactive parts is, by my estimate, γ̄ ~ 10⁻³ (A-05), which supports calling the unloaded board Hermitian to the precision needed here.

**Claims affected.** C-01, A-06, D-02.

**What would close it.** A four-terminal measurement of the total resistance of each grounded node to ground.

## Topic 3: Controls, nulls and the missing transition

**What the paper does.** The control is the same RLC board without resistors (Fig. 4(b)), showing no corner concentration; the other end is the Hermitian λ = 0.1 board (Fig. 4(a)). Two finite-loss configurations are compared (Fig. 4(c), (d)). No experimental point lies between γ̄ = 0 and 150 (Fig. 1(b) markers).

**What standard practice requires.** For a claimed loss-driven transition, data on both sides of the predicted threshold (P-26, benchmark [C-002]). For a corner-mode claim in a circuit, a corner without the mode as negative control [C-001].

**Assessment.** Gap. The no-loss control is clean and informative. The strongest direct test of the paper's central claim, the onset at γ̄c ≈ 19.8 (R_c ≈ 0.78 Ω), is not done, though changing the resistors is cheap. There is no negative-control termination.

**Claims affected.** F-01, F-04, B-05.

**What would close it.** A resistor sweep across R_c on the same board (for example 0.1, 0.4, 0.8, 1.5, 3, 6 Ω) and a termination predicted to have no corner mode.

## Topic 4: The corner-contrast metric and the P measure

**What the paper does.** Corner enhancement is the ratio of the mean |Zi| at four corners to the mean over noncorner nodes (all, or lossless only); P = Σ wi² (Eq. 4) over all 128 nodes; P̃ = P/Pmax; corner-mode windows are defined in the SM.

**What standard practice requires.** One metric defined identically wherever it is used and one that does not change with the number of grounded nodes.

**Assessment.** Gap, partly disclosed. With 64 of 128 nodes grounded and near zero, the all-noncorner ratio is inflated about 1.8–2 times (7.671/3.870 = 1.98; 2.677/1.452 = 1.84); the paper gives both versions. P is also affected by the grounded nodes and is not corner-specific (the paper says so); P̃ hides the fact that the measured contrast is about 2 against about 12 in the model (Fig. 3(e)). The Fig. 1(b) threshold's definition does not match the printed text under my reconstruction (D-04).

**Claims affected.** C-04, D-01, D-04, D-02.

**What would close it.** Use the lossless-noncorner ratio throughout, with uncertainties, and publish the threshold script.

## Topic 5: Replication and statistics

**What the paper does.** One board per configuration; one measurement of each map; no uncertainty on any |Zi|, R or ratio; ratios to four significant figures. The disorder tests use one realization per W and a five-digit ratio (12.007).

**What standard practice requires.** An estimate of repeatability (repeat measurements, re-seated resistors, or a second board) and uncertainties on ratios.

**Assessment.** Gap. The factor of 2.7 between 4(c) and 4(d) is probably larger than repeat scatter, but the data do not show it.

**Claims affected.** D-01, D-02, E-02, E-03, C-02.

**What would close it.** Repeat the two measurements (or a second board) and quote the spread.

## Topic 6: Theory against measurement, and sensitivity to residual loss

**What the paper does.** Theory uses η = 10⁻³ (stated as not fitted); LTspice uses Rser = 10 mΩ; measured curves are broader and, for the LC board, lower by about e³ ≈ 20 and shifted by 8 % (Fig. 2(c), 4(a)).

**What standard practice requires.** Simulation with measured parasitics, and a statement of how far a measured contrast is from the ideal one.

**Assessment.** Gap, and informative. Calculation (my reconstruction, ωc): the ideal contrast is not close to the measured value, and it depends strongly on the assumed uniform parasitic conductance η:

| η | corner \|Z\|, γ̄ = 2.3×10³ (Ω) | lossless-only ratio, γ̄ = 2.3×10³ | corner \|Z\|, γ̄ = 1.5×10² (Ω) | lossless-only ratio, γ̄ = 1.5×10² |
|---|---|---|---|---|
| 10⁻⁴ | 362 | 782 | 23.5 | 4.4 |
| 10⁻³ | 355 | 750 | 23.5 | 4.4 |
| 10⁻² | 294 | 516 | 23.2 | 4.3 |
| 10⁻¹ | 109 | 71 | 20.4 | 3.6 |
| 3×10⁻¹ | 45 | 13 | 16.2 | 2.6 |
| measured | ≈ 44 | 3.87 | ≈ 7.8 | 1.45 |

The governing relation for an isolated corner at ωc is |Zcorner| ≈ 1/(ω²C2²R) (363 Ω at 6.61 mΩ, 24 Ω at 100 mΩ). The measured corner height is best matched by η ≈ 0.3 and the ratios stay below the model at every η shown. This points (hypothesis, not established) to residual loss and detuning, rather than topology, setting the measured contrast: the series resistance of real inductors at 1 MHz is likely above the 10 mΩ used in LTspice (Imhof et al. [C-001] note the corner height is limited by inductor resistance). The result is most sensitive to η and to detuning from ωc (the noncorner response is a near-cancellation of ±√2 modes at ωc). The model stops being valid away from ωc, where the diagonal compensation fails, and for η ≳ 0.3, where the mode picture breaks down. This does not undermine the direction of the paper's trend, which holds at every η.

**Claims affected.** C-03, C-05, D-02, F-01.

**What would close it.** LTspice with measured per-part series resistance and tolerances, and the clean-circuit corner ratio in the SM.

## Topic 7: Disorder simulations

**What the paper does.** Uniform ±W variation of C and L, one selected realization per W; the loss-induced test uses R = 10 mΩ, not the measured value; no variation of R.

**What standard practice requires.** An ensemble of realizations at each W.

**Assessment.** Gap, stated by the paper ("they do not establish a statistical disorder threshold"). The evidence is in the SM, which was not supplied.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** SM Figs. S3, S4 with an ensemble at each W and R varied.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Raw data and analysis code "openly available in Code Ocean" with a DOI (p. 6). The SM is "[URL will be inserted by publisher]" and is not part of the arXiv files.

**What standard practice requires.** Data and code with a persistent identifier, and the supplementary material available with the paper.

**Assessment.** Sound in intent (a DOI for data and code is given); not verifiable here: the capsule's host is blocked in this environment and the SM, which carries the Wilson-loop numerics, the circuit mapping, the measurement procedure and the disorder results, was not available. Eight claims (A-01–A-03, D-04, E-01–E-03, partly C-01) lean on it.

**Claims affected.** A-02, A-03, D-04, E-01, E-02, E-03, C-01.

**What would close it.** The SM and access to the capsule.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data location stated | complies (stated; capsule not opened) | Topic 8 |
| P-2 | Code or analysis detail | complies (stated; SM not seen) | Topic 8 |
| P-3 | Uncertainty on quantities | departs | Topic 5; C-01, D-01 |
| P-4 | Uncertainty carried through | departs | Topic 2, 5; A-06 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Control where effect absent | complies | Topic 3; B-04 |
| P-7 | Protection against expectation | departs | C-02; Topic 4 |
| P-8 | Alternatives tested | departs | Topic 3; C-03, F-01 |
| P-9 | Processing steps described | not enough detail to tell | Topic 4 |
| P-10 | Unprocessed data available | not enough detail to tell | Topic 8 |
| P-11 | Robustness to processing choices | departs | Topic 4; D-04 |
| P-12 | Evidence vs tier-3 claims | not applicable | none is tier 3 |
| P-13 | Independent lines of evidence | departs | F-01 |
| P-14 | Conclusions matched to results | departs | F-01, F-04 |
| P-15 | Values beyond established limits | complies | Fig. 2(f), 4(a) values plausible |
| P-16 | Same values everywhere | complies | A-06, C-01 |
| P-17 | Numbers recomputable | complies | A-03, A-06, D-01 |
| P-18 | Figures show what text says | complies | C-02, B-02 |
| P-19 | Separate panels, separate data | complies | Fig. 3(c) vs 4(d): different frequency and scale |
| P-20 | Sample size / replication unit | departs | Topic 5 |
| P-21 | Effect sizes with uncertainty | departs | Topic 5; D-02 |
| P-22 | Analysis choices disclosed | departs | C-02, D-04 |
| P-23 | Scatter fits measurement | not enough detail to tell | Topic 5 |
| P-24 | Boundary grounding at ωc | not enough detail to tell | Topic 1; A-04 |
| P-25 | Corner resonance vs theory with parasitics | departs | Topic 6; C-05 |
| P-26 | Experiment crosses the transition | departs | Topic 3; F-01 |
| P-27 | mΩ-scale measurement validity | not enough detail to tell | Topic 1, 2 |
| P-28 | Metric defined consistently | not enough detail to tell | Topic 4; D-04 |

## Effect on verdicts

No verdict changed.
