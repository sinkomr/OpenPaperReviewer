# Phase 5: Methods deep-dive

## Topic 1: Anomalous Hall and Nernst measurement

**What the paper does.** One steady-state setup for resistivity, Hall, Seebeck and Nernst signals with a chip-resistor heater and Au(Fe)-chromel thermocouples (p.11; supplement Note 2, Fig. S7).

**What standard practice requires.** The magnetic field and field history, separation of the ordinary from the anomalous part by field reversal or remanence, and alpha_xy built from sigma_xx, sigma_xy, S_xx and S_xy in a stated sign convention [C-001].

**Assessment.** Gap. The hardware is described and heating linearity was monitored. No field value appears anywhere in the paper or supplement; the extraction of the anomalous part, the crystal orientation, the sample dimensions, rho_xx, S_xx and the sign convention are not given. The earlier study used 0.1 T after field cooling with B along c [C-001]; whether this work did the same is not said.

**Claims affected.** B-01 to B-09, C-01 to C-05.

**What would close it.** A measurement protocol and the four underlying coefficients for each composition.

## Topic 2: Samples and characterization

**What the paper does.** Methods: arc-melted annealed polycrystals (p.11). Supplement: Czochralski single crystals, with 60 % in place of 62 % (p.4).

**What standard practice requires.** One sample list with growth, form, orientation and measured composition (P-12).

**Assessment.** Gap: the two descriptions contradict each other and no characterization data are shown. In an Ising ferromagnet the form and orientation change sigma_xy and alpha_xy.

**Claims affected.** A-01, A-02, B-09.

**What would close it.** A sample table.

## Topic 3: Uncertainty, replication and comparison with earlier data

**What the paper does.** Single traces per composition, no error bars.

**What standard practice requires.** Uncertainties including geometry and thermometry, and reconciliation with published values for the same compound.

**Assessment.** Gap. Geometry and thermocouple calibration enter alpha_xy directly. The 20 % values are about 8 A/(K m) and 1165 Ω⁻¹cm⁻¹ here against about 15 and 980 in the 2021 crystal [C-001]. Traces are smooth with visible noise, as expected of the method. The large changes with composition (factors of several) are much bigger than any plausible uncertainty, so the qualitative dome is not in doubt.

**Claims affected.** B-06, B-09, E-12.

**What would close it.** Error budget and a side-by-side of the two 20 % measurements.

## Topic 4: The rigid-band Mott estimate

**What the paper does.** Finite differences of sigma_xy between neighbouring compositions times the DOS of UCoAl (supplement Eq. (1), Fig. S6).

**What standard practice requires.** Electron count per DOS cell, carrier sign and one sign convention for the relation [C-002, C-012].

**Assessment.** Gap. The seven dashed points follow L0·T·(Δsigma/Δx)·g to reading accuracy, which omits the three formula units per cell and uses Δn = +Δx although Ru removes electrons. The relative sign of alpha and dsigma/dε differs from that in Fig. 4. Stating the DOS values and the formula made this checkable.

**Claims affected.** C-01 to C-05.

**What would close it.** A corrected curve with DOS for the doped or spin-polarized cells.

## Topic 5: Tight-binding model

**What the paper does.** Three-band mean-field model on a cubic lattice with a = 1 Å; 31³ grid for self-consistency, 600³ for transport (pp.12-13; supplement Note 3), plus a second parameter set (Figs. S8, S9).

**What standard practice requires.** Fitted quantities shown to be reproduced, formulas consistent with the numerics, convergence and an identity check.

**Assessment.** Mixed. Sound: the Hamiltonian and all parameters are printed, a second parameter set is shown, and the qualitative offset between the filling derivative of sigma_xy and alpha_xy is visible in Fig. 4b. Gaps: bandwidths of 2.4-4.8 eV against a stated match to 0.2-0.3 eV bands; closed forms for the Weyl points that give no real solution; Weyl separation far above the quoted 0.06 1/Å where the signals are large; no convergence test; alpha_xy and the derivative differ in width by about five times or more; for n above about 3.033 Fig. 4b shows alpha_xy of about 0.25 with sigma_xy zero, which is not discussed; the x-to-n mapping is absent. The alternative set (Fig. S9) also shows near-coincident maxima, but no filling-derivative curve and no DOS.

**Claims affected.** D-03 to D-05, E-01 to E-16.

**What would close it.** Code or data, convergence tests, DOS at E_F against n and an overlay with experiment.

## Topic 6: Availability

**What the paper does.** Data and code on reasonable request (p.14). The supplement is an arXiv ancillary file although Ref. [18] still has a URL placeholder.

**What standard practice requires.** A repository for the data behind the figures.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit of traces, DOS and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 5 |
| P-3 | Uncertainties stated | departs | Topic 3 |
| P-4 | Calibration described, propagated | departs | Topic 3 |
| P-5 | Null comparison | not enough detail to tell | claim B-01 (near-zero 2.5 % trace) |
| P-6 | Alternatives tested | departs | claims C-01, C-05, D-08 |
| P-7 | Processing steps described | departs | Topic 1 |
| P-8 | Unprocessed data shown | departs | Topic 1 |
| P-9 | Independent lines of evidence | departs | claims D-03, E-15 |
| P-10 | Conclusions match results | departs | claims E-11, E-15, G-04 |
| P-11 | Values against others explained | departs | claim B-09; Topic 3 |
| P-12 | Samples and values consistent | departs | Topic 2 |
| P-13 | Derived numbers recomputable | departs | Topic 4; claim E-04 |
| P-14 | Figures show what text says | departs | claims D-03, E-06, E-07 |
| P-15 | Separate panels, separate data | complies | no duplicated traces seen in Figs. 2, S9 |
| P-16 | Samples per composition | departs | Topic 2 |
| P-17 | Effect sizes with uncertainty | departs | Topic 3 |
| P-18 | Scatter fits measurement | complies | Topic 3 |
| P-19 | Anomalous part isolated | not enough detail to tell | Topic 1 |
| P-20 | alpha_xy from four coefficients | not enough detail to tell | Topic 1 |
| P-21 | Mott mapping and sign | departs | Topic 4 |
| P-22 | Intrinsic and extrinsic separated | departs | claim C-05 |
| P-23 | Fitted quantities reproduced | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
