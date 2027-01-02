# 05 Methods deep-dive

## Topic 1: Devices and their dimensions

**What the paper does.** Three exfoliated-flake junctions (Al on two, NbN on one), with SEM images and 2 µm scale bars (Fig. 3); dimensions are said to be in Table S1 (p. 9).

**What standard practice requires.** Length, width, thickness and electrode widths stated, since the field-to-flux and field-to-position conversions depend on them [C-007].

**Assessment.** Gap. No dimension is in the main text and the supplement was not supplied. Widths read from the SEM images and field periods read from Figs. 4 and 5 give period x width = 4.5, 1.7 and 3.9 mT µm for Dev 1, 2 and 3, so the three periods do not scale with flake width under one effective length. Dev 1 and Dev 3 match the flake edges with L_eff near 0.5 µm; Dev 2 needs about 1.2 µm, which is near gap plus electrode width (about 1.4 µm), but that rule would put the Dev 1 paths well inside its flake.

**Claims affected.** C-02, C-04, D-02.

**What would close it.** A table of L, W, t, electrode width, period and L_eff per device.

## Topic 2: Current-phase, temperature dependence and transport regime

**What the paper does.** Takes I_c from V(I) at several temperatures and fits an exponential over the high-temperature range (Fig. 3); compares lobe shapes with simulations by eye (Fig. 5).

**What standard practice requires.** A stated I_c criterion; a length series or an independent transparency measure to establish ballistic transport [C-008]; a test against the diffusive law, which looks nearly the same [C-005]; account of phase diffusion when E_J is near k_B T [C-010].

**Assessment.** Gap. None of these is done. I_c R_N is about 1.3 to 1.6 µV.

**Claims affected.** D-01 to D-04, D-07.

**What would close it.** Switching-current statistics, several lengths, excess current or CPR measurement.

## Topic 3: Interferometry and reconstruction

**What the paper does.** dV/dI maps in B_z (all devices) and B_y (Dev 3); Fourier reconstruction of J_s(x) for Dev 1 and 2; two-Gaussian fits.

**What standard practice requires.** Extracted I_c(B), stated inversion assumptions, and caution about widths and heights [C-007].

**Assessment.** Sound in part: the maps are shown directly, the periodic modulation is clear, and the paper itself says widths are upper bounds. Gap: the inversion method, L_eff and field offset are not in the main text, and no control for B_y alignment is described.

**Claims affected.** C-03, C-04, C-05, C-06, D-09.

**What would close it.** Method description, I_c(B) data, tilt compensation.

## Topic 4: Controls on the facet assignment

**What the paper does.** Argues against trivial edges from reproducibility, field orientation and ballisticity (p. 7).

**What standard practice requires.** A measurement whose outcome differs between trivial edges and topological side surfaces; trivial edges are known to give SQUID patterns [C-006].

**Assessment.** Gap. None of the three arguments discriminates.

**Claims affected.** C-07, E-01, E-02, E-04, E-09.

**What would close it.** Gate, strain or temperature tuning across the reported transition; edge-preparation control.

## Topic 5: Material characterization

**What the paper does.** Resistivity, SdH and STM/STS (Fig. 2).

**What standard practice requires.** Characterization of the phase in the measured devices, given that the literature disagrees [C-001 to C-004].

**Assessment.** Sound for what is shown (clear STM gap and edge enhancement; angle-resolved SdH). Gap: STM is on a cleaved crystal, and the SdH data, from a Hall bar device, show a bulk Fermi pocket.

**Claims affected.** A-07, E-04.

**What would close it.** Spectroscopy or gating on the device flakes.

## Topic 6: Data availability and uncertainty

**What the paper does.** No data or code statement; no uncertainties on I_c, periods, widths or gap.

**What standard practice requires.** Deposited data for the main figures and stated uncertainties.

**Assessment.** Gap.

**Claims affected.** C-05, D-01.

**What would close it.** Repository with I(V, B, T) data and reconstruction code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on quoted values | departs | C-05, D-01 |
| P-3 | Control junction without edges | departs | C-07; Topic 4 |
| P-4 | Alternatives tested by measurement | departs | C-07, E-02, D-09 |
| P-5 | I_c and reconstruction described | not enough detail to tell | D-07; Topic 3 |
| P-6 | Evidence in proportion | departs | D-03, D-07, E-04 |
| P-7 | Consistency of geometry and widths | departs | C-02, C-04, C-05 |
| P-8 | Number of devices | complies | B-01, E-05 |
| P-9 | Area and effective length given | not enough detail to tell | C-02; Topic 1 |
| P-10 | Reconstruction assumptions | not enough detail to tell | C-06; Topic 3 |
| P-11 | Trivial edges excluded | departs | E-01, E-02 |
| P-12 | Ballistic against diffusive | departs | D-03, D-04 |
| P-13 | Phase diffusion excluded | departs | D-03 |

## Effect on verdicts

No verdict changed.
