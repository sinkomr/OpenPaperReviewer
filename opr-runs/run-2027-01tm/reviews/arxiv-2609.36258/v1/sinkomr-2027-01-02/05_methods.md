# Methods deep-dive

## Topic 1: Crystal growth and characterization

**What the paper does.** Flux growth, HCl cleaning (p. 4). No diffraction or composition analysis, crystal count or mass.

**What standard practice requires.** Identification of the phase measured; the opened comparison works report it (C-001, C-010).

**Assessment.** Gap. Binary V-Sn phases are mentioned as a hazard and residual Sn as present; which crystal gave which figure is not stated.

**Claims affected.** A-11, A-12.

**What would close it.** XRD/EDS and a crystal table.

## Topic 2: Magnetometry

**What the paper does.** MPMS chi(T) and M(H) (Figs. 1, 2).

**What standard practice requires.** Stated fit range and background term (C-001 uses 150-300 K with chi0); field error controlled at mT fields.

**Assessment.** Sound for the anisotropy and transition; gap for fit parameters and the 5 mT data, which sit 26 % below the 0.1 T data.

**Claims affected.** A-03, A-04, A-12.

**What would close it.** Fit-range study; 5 mT remeasurement.

## Topic 3: TDO background subtraction and Fourier analysis

**What the paper does.** Third-order polynomial background; FFT over two stated windows (p. 7).

**What standard practice requires.** Enough periods per quoted frequency and a stated window; peaks shown stable against background and window (C-010 flags a frequency with under two periods).

**Assessment.** Sound for the fast oscillations, visible in raw data. Gap below about 2 kT (the 15-41.5 T spectrum supports the 775 T and 1.62 kT features only weakly): the plotted point spacing (272 T) is wider than the stated window allows, the low-frequency branch sits on 2-3 points, and 5 K and 7 K spectra use different ranges from 0.6 K.

**Claims affected.** B-02, B-03, B-05, B-08, B-09.

**What would close it.** Windows, taper and padding per figure; robustness plots; raw traces deposited.

## Topic 4: Lifshitz-Kosevich analysis

**What the paper does.** One amplitude-versus-T fit at 30 T (Fig. 5).

**What standard practice requires.** Identical field window and background for all temperatures (C-010).

**Assessment.** Partly sound: the refit reproduces 0.63 me; residuals and the frequency shift show systematics larger than the quoted 0.06.

**Claims affected.** B-10, B-11, B-12.

**What would close it.** Common-window refit with Dingle analysis.

## Topic 5: DFT and Fermi-surface frequencies

**What the paper does.** QE relaxation, WIEN2k GGA+U, SKEAF (pp. 4-5); bands without SOC.

**What standard practice requires.** SOC for magnetic anisotropy (C-017); antiferromagnetic alternatives for a ground-state statement; stated spin channel.

**Assessment.** Sound for the qualitative band features and V-d weight. Gap for the ground-state and moment-direction statements and for tracing bands to orbits.

**Claims affected.** C-02, C-05, D-01 to D-04.

**What would close it.** SOC total energies, AFM cells, spin-resolved Fermi surfaces, a shifted-Fermi-level fit.

## Topic 6: Data and code

**What the paper does.** No availability statement.

**What standard practice requires.** Deposited data or a stated reason (card C-AVAILABILITY).

**Assessment.** Gap; the low-frequency questions could be settled from the raw TDO traces.

**Claims affected.** B-02, B-05, B-11.

**What would close it.** Repository with raw traces and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | realistic uncertainties | departs | A-03, B-11; Topic 4 |
| P-3 | low-field calibration | not enough detail to tell | A-12; Topic 2 |
| P-4 | FFT null or control | departs | B-02; Topic 3 |
| P-5 | alternatives tested | departs | D-03, D-04 |
| P-6 | processing described | departs | B-03; Topic 3 |
| P-7 | robustness to processing | departs | B-02, B-05 |
| P-8 | conclusions match results | departs | B-12, D-01 |
| P-9 | internal consistency | departs | B-06, B-08, B-09, B-13 |
| P-10 | number of crystals | not enough detail to tell | Topic 1 |
| P-11 | FFT window length | departs | B-02, B-05; Topic 3 |
| P-12 | LK mass window and fit | departs | B-10; Topic 4 |
| P-13 | SOC for easy axis | departs | C-02; Topic 5 |
| P-14 | AFM alternatives | departs | C-02; Topic 5 |
| P-15 | demagnetization, backgrounds | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
