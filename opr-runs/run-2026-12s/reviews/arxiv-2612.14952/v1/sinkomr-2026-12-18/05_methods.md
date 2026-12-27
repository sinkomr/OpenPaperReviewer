# Phase 5: Methods deep-dive

## Topic 1: Multiprobe separation of edge and bulk (Hall bars)

**What the paper does.** Four or eight local and nonlocal four-probe resistances at each gate voltage are fitted for σb and Ge (SI S3, p. 17); λ = Ge·h/e² is taken at the CNP; the fit is weighted by the inverse resistance and uncertainties come from the covariance matrix. The bulk is reported below a sensitivity floor of ≈ 0.2 µS (Fig. S1).

**What standard practice requires.** The same group's earlier work fits 45 resistances with two parameters and reports bulk resistivities from ≈ 2 MΩ/sq to above 100 MΩ/sq [C-001]; the method is from Ref. [19] (not opened, [C-006]).

**Assessment.** Sound in principle and well documented in SI S3, with the floor disclosed; gap: the number of independent configurations is 4 (SiO₂/Si₃N₄) and 8 (HfO₂), against 45 earlier, no goodness-of-fit is shown, and the two devices were fitted differently, so "homogeneous" against "inhomogeneous" edges and the size of the fit uncertainties are not comparable between them. Table S1 values for wafer A lie at the floor.

**Claims affected.** A-02, A-04, A-05, B-02, B-04, E-05, E-07.

**What would close it.** Residual plots for both devices; both fitted with the same configuration set; the floor drawn on Table S1.

## Topic 2: Identification of the fitted edge conduction as helical

**What the paper does.** Takes λ = Ge·h/e² "for diffusive helical edges"; shows Gedges against gate voltage at Vg,min = −5 V only (Fig. S1); no length scaling, field or temperature dependence in these devices.

**What standard practice requires.** The same group's papers support helical transport through quantization independent of length in micrometre-sized devices up to 40–60 K [C-001] and caution that a sudden jump of the fitted edge conductance equivalent to λ from 6 to 8 µm, at one back-gate voltage of a dual-gated device, may be "more simply" a parasitic edge channel [C-002].

**Assessment.** Gap. The identification is inherited from earlier devices of other geometry; Gedges at the CNP is a minimum that rises 5–8× within 1–2 V, so gate-tunable non-helical contributions exist near the CNP window.

**Claims affected.** B-04, A-03, B-07.

**What would close it.** Quantization or length dependence in short bars of the same stacks, or the effect of a small perpendicular field on Ge.

## Topic 3: Dielectric comparison design

**What the paper does.** One Hall bar per stack, from the same wafer: ≈ 100 nm SiO₂/Si₃N₄ superlattice against ≈ 75 nm HfO₂; training windows Vg,min from −2 V (SiO₂/Si₃N₄) and from 0 V (HfO₂).

**What standard practice requires.** Matched geometry and replication; equal training states judged by induced charge or field, not nominal Vg,min (my estimate: the same Vg,min induces ≈ 2.7× more charge in the HfO₂ device, with charge taken as C·|Vg,min| and ε = 5.5, 17.5, 10.9 (barrier), 15.7 (cap); the λ maxima occur at comparable induced charge, within ≈ 1.4×, B-04).

**Assessment.** Gap: the comparison cannot separate permittivity from thickness, gate distance, deposition or device variation.

**Claims affected.** A-01, B-04, B-05, B-08, E-01, E-02.

**What would close it.** Several devices per stack; matched thickness; comparison at equal induced charge.

## Topic 4: Gate training and hysteresis

**What the paper does.** Sweeps from +5 V down to a lower Vg,min in 0.5 V steps, up-sweep data, hysteresis width ΔV defined as the separation of the resistance peaks (p. 5; SI S2).

**What standard practice requires.** The procedure follows earlier work on HgTe [21] and on this system [C-001, C-004].

**Assessment.** Sound and clearly described; the paper reports its own limit (hysteresis counteracts the gain). Gap: "optimum" is chosen after the fact as the best cycle (B-03, C-02), and cooldown-to-cooldown shifts of the optimum (−0.5 V against −1 V, Fig. 5 caption) show the sequence is not reproducible in Vg,min.

**Claims affected.** B-02, B-03, B-06, B-07, C-01, C-02.

**What would close it.** Repeat sequences and cooldowns with stated optimum rules.

## Topic 5: Corbino-disk bulk resistance

**What the paper does.** Direct bulk sheet resistivity ρb = 2πR/ln(D2/D1), D1 = 300 µm, D2 = 800 µm, lock-in 10 nA at 10 Hz (SI S2); training repeated at each temperature 4.2–110 K; ratio to the first untrained down-sweep.

**What standard practice requires.** The Corbino geometry removes edges by construction; contact resistance negligible when R ≫ contacts (here R ≈ 0.4–0.8 MΩ at 4.2 K, ≈ 3–4 kΩ at 80 K: a 20 kΩ/□ value gives R = 20 kΩ × ln(8/3)/2π ≈ 3.1 kΩ). 

**Assessment.** Sound for its purpose, with a gap in the temperature protocol: the thermal and gate history before each "untrained" reference is not stated; at 80–95 K the resistance is only a few kΩ, where an unstated contact resistance could become comparable to the Corbino resistance (my estimate; the paper does not address it). The training effect is shown on one disk.

**Claims affected.** C-01 to C-04, D-01.

**What would close it.** Thermal history stated; contact resistance from a transmission-line or four-terminal Corbino; a second disk.

## Topic 6: Activation-gap extraction

**What the paper does.** Arrhenius slope of ln ρb,max against 1/T, window 80–110 K, window-shift error bars (Fig. 4c).

**What standard practice requires.** Activation energy equals half the gap, and only in the highest-temperature regime does it reflect the gap [C-003].

**Assessment.** Gap: the factor two is not stated, the window is narrow (1/kT 105–145 eV⁻¹), error bars are not fit errors, and the untrained point is unlabelled. Window-shift spreads of 1–6 meV hide gap changes that would account for a third to all of the 80–95 K gain (D-01).

**Claims affected.** D-01, D-11, E-04.

**What would close it.** Fit errors with a labelled untrained point over a wider window, and a statement of the regime.

## Topic 7: Variable-range-hopping analysis

**What the paper does.** Mott (and ES) fits at ≈ 3–11 K to the up-sweep maximum; TM, ρ0 from Fig. 5; localization length from g(0) = ακ/(e²d), α ≈ 0.1 (SI S5).

**What standard practice requires.** VRH laws are textbook; discrimination between exponents needs a large range [C-003] and parameter uncertainties.

**Assessment.** Sound arithmetic (D-07 reproduces: 351, 405, 310 nm; hopping lengths 274 and 469 nm); gap: Mott and ES are not discriminated, ρ0 and TM are correlated and given without uncertainties, the prefactor carries two thirds to three quarters of the 4.2 K gain (D-06), and the ES inputs are missing (D-08). Units in SI S5 are Gaussian but unstated.

**Claims affected.** D-03 to D-10.

**What would close it.** Fit uncertainties, the local activation energy W(T), the ES numbers.

## Topic 8: Statistics, uncertainty and replication

**What the paper does.** Fit uncertainties on λ (covariance), window-shift bars on Egap; one device per Hall-bar stack, one Corbino disk; Fig. 5 from a second cooldown.

**What standard practice requires.** Device-to-device spread and repeats; derived percentages with propagated errors.

**Assessment.** Gap: no device-to-device variation, no replication, the HfO₂ gain is +77 ± 42 % by propagation, and the quoted ± 0.1 µm on the SiO₂/Si₃N₄ maximum is below the point-to-point scatter of Fig. 2a. In the paper's favour, the Corbino disk, Hall-bar multiprobe and the two cooldowns agree where they overlap (Fig. 5a at 4.2 K against Fig. 4a; Table S1: 3.3 against 2.9 MΩ/□).

**Claims affected.** B-02, B-03, B-04, C-01, E-01.

**What would close it.** Repeat devices and cooldowns, with spread reported.

## Topic 9: Availability

**What the paper does.** Supporting Information with training, analysis and hopping details; no data or code statement.

**Assessment.** Gap: no data or code availability; the multiprobe fit is described in enough detail to repeat only with Ref. [19].

**Claims affected.** none directly.

**What would close it.** Deposit the resistance sets for Figs. 1–5, S1.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 9 |
| P-2 | Code or repeatable analysis | not enough detail to tell | Topic 1, 9 |
| P-3 | Uncertainty on headline quantities | departs | B-03, D-05, Topic 8 |
| P-4 | Uncertainty carried into derived numbers | departs | B-03, D-07, Topic 8 |
| P-5 | Calibration | not enough detail to tell | Topic 5 |
| P-6 | Control comparison | departs | B-04, C-04, Topic 3 |
| P-7 | Protection against expectation | departs | Topic 4 |
| P-8 | Alternatives tested | departs | B-04, B-07, D-11, E-04 |
| P-9 | Processing steps described | complies | SI S3, Topic 1 |
| P-10 | Raw and processed shown | complies | B-01, Fig. 1, 3 |
| P-11 | Robustness to processing | departs | A-04, D-01, Topic 6 |
| P-12 | Strength proportional to claim | departs | E-03 |
| P-13 | Independent lines of evidence | departs | E-01, E-07 |
| P-14 | Conclusions matched to results | departs | E-01, E-02, E-03 |
| P-15 | Values beyond limits | complies | B-02, D-01 (no value beyond a known limit) |
| P-16 | Same samples and values everywhere | complies | extraction §4; B-02, B-03 |
| P-17 | Numbers recomputable | complies | A-03, B-03, C-03, D-03, D-06, D-07 |
| P-18 | Figures show what text says | complies | B-01, B-06 (Fig. 5 range: see Q-9) |
| P-19 | Separate data in separate panels | complies | Figs. 3–5 are different cooldowns and agree at 4.2 K |
| P-20 | Number of independent units | departs | Topic 3, 8 |
| P-21 | Effect sizes with uncertainty | departs | B-03, B-06 |
| P-22 | Analysis choices disclosed | departs | B-03, Topic 4 |
| P-23 | Scatter fits measurement | departs | B-02, D-01, Topic 8 |
| P-24 | Multiprobe configurations and floor | departs | A-02, A-04, Topic 1 |
| P-25 | Edge shown helical | departs | A-03, B-04, Topic 2 |
| P-26 | Activation-gap factor, regime, error | departs | D-01, Topic 6 |
| P-27 | Mott against ES | departs | D-04, D-09, Topic 7 |
| P-28 | Dielectric comparison at equal state | departs | A-01, B-04, Topic 3 |
| P-29 | Corbino contact, heating, lock-in | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed.
