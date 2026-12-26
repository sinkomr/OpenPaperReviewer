# Methods deep-dive

## Topic 1: TIC preconditioning time and protocol

**What the paper does.** 100 ms at V_pre, chosen where J_initial peaks in a t_pre series on one reference device at 1 V (Fig. S2); the later fall is stated as unexplained (pp. 5, 12).

**What standard practice requires.** The BACE conductivity analysis assumes the applied field is screened at the end of preconditioning [C-005].

**Assessment.** Gap. J_initial changes by a factor 2.6 from 10 ms to 100 ms and falls by the same factor by 1 s, so no plateau is shown. V_IF is defined as an electrostatic property, but it is read from a quantity that depends strongly on t_pre. Sound: the 10 s rest between steps, the 100 s relaxation after autoranging, and measuring both sweep directions on a device.

**Claims affected.** C-02, D-01, E-01.

**What would close it.** V_IF at several t_pre for every stack.

## Topic 2: V_IF extraction and data processing

**What the paper does.** 40-60 Hz line noise and harmonics removed by FFT filter plus a 5-13 point rolling average; σ_app by differentiating; V50% from the "first observed peak" (pp. 12, 15).

**What standard practice requires.** Extraction rules fixed and shown to be robust to processing choices.

**Assessment.** Gap. The filtering acts on the time traces (5-13 samples of 50 µs, 0.25-0.65 ms), short against the millisecond decay. The curves through J_initial(V_pre) in Figs. 3 and S4 are smooth while the points scatter, but how they were smoothed or fitted before differentiation is not described. The peak rule decides the V_IF of two without-SAM devices (0.72-0.74 V against 1.14-1.29 V with the highest σ_app). σ_app curves without both layers oscillate and reach negative values (Fig. S4d). Fit windows of the intersection method and the definition of σ_baseline are not stated. Sound: raw points are plotted beside the curves, and the knee is visible in them; the printed markers were reproduced for the reference and no-BCP stacks by recomputing from the plotted curves (means 0.836 and 0.697 V).

**Claims affected.** C-06, C-08, E-01.

**What would close it.** Unfiltered J_initial tables, the smoothing of J_initial(V_pre) before differentiation, and V_IF under alternative rules.

## Topic 3: Stabilise-and-pulse J-V

**What the paper does.** 100 ms dwell, 5 ms pulses with 50 ms period, V_pre -0.05 to 1.2 V, 1 sun calibrated with a certified Si diode (p. 16).

**What standard practice requires.** Pulses short compared with the ionic response; the protocol cited through [8] uses a 0.8 ms ramp and 1 ms dwell [C-003].

**Assessment.** Gap: the pulse is comparable to the TIC relaxation (55 % of the drift charge in 5 ms, Fig. S2b) and the read instant is not stated. Sound: the light source is calibrated against a certified reference, and curves at all V_pre are shown, so the sensitivity to V_IF can be read off.

**Claims affected.** D-01, D-02, D-03, D-07.

**What would close it.** Pulse-width series; read delay stated.

## Topic 4: Drift-diffusion simulations

**What the paper does.** Setfos 6.0, Tables S1 and S2; 182 random samples.

**What standard practice requires.** Complete parameters, consistent reference values, validation under conditions like the experiment.

**Assessment.** Largely sound: parameters are tabulated, ranges are wide, and the linear-intersection error statistics reproduce from the plotted points (MAE 77, bias -40, RMSE 103 mV). Two gaps. (i) Table S1 gives anions and cations each 1e17 cm^-3 at 4e-8 cm^2/Vs, so q(μ_a N_a + μ_c N_c) = 1.602e-19 C × 2 × 4e-8 cm^2/Vs × 1e17 cm^-3 = 1.28e-9 S/cm, while Fig. 1e marks σ_ion = 6.4e-10 S/cm, the one-species value, and the transport-layer-free curve sits near it. Either one species was immobile or the reference line is per species. (ii) The sweep has no noise, secondary process or finite-t_pre loss. Table S2 lists 82 + 101 = 183 samples against 182.

**Claims affected.** B-02, B-06, B-07.

**What would close it.** State which species move in Figs. 1-2; give the error distribution against offsets; add noise and a parasitic process.

## Topic 5: Replication, uncertainty and statistics

**What the paper does.** Four stacks, one batch, two substrates each; V_IF and PCE change shown per device as box plots (Figs. 3e, 4e).

**What standard practice requires.** Stated numbers of independent units, uncertainties on differences, disclosure of exclusions [C-010; core card C-UNCERTAINTY].

**Assessment.** Partly sound: every device value is plotted, which let this review compute spreads. Gaps: no n, no uncertainty or test in the text; 22-23 devices from two substrates per stack are not independent fabrications; point counts differ between stacks (5 or 6) without a stated exclusion rule; no method uncertainty on V_IF; absolute PCE, J_sc, V_oc and FF are not tabulated.

**Claims affected.** C-08, C-09, D-03, D-07.

**What would close it.** A per-device table and more than one batch.

## Topic 6: Availability and consistency

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis code or an equivalent description.

**Assessment.** Gap. Also: scan order stated two ways (p. 12 against Fig. S3 caption); the arXiv abstract says "ion-induced" where the PDF says "ion-dependent"; V_IF is defined by electrostatic potential change in the abstract and by net ionic charge on p. 1.

**Claims affected.** C-03.

**What would close it.** Deposit transients and scripts; correct the text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code or analysis detail | not enough detail to tell | Topic 2 |
| P-3 | Uncertainty on headline quantities | departs | Topic 5 |
| P-4 | Method uncertainty propagated | departs | D-01; Topic 5 |
| P-5 | Calibration | complies for light source; SMU not described | Topic 3 |
| P-6 | Control without effect | not enough detail to tell (no contact-independent control) | C-05 |
| P-7 | Randomisation, blinding, preset analysis | departs (none stated) | Topic 5 |
| P-8 | Alternatives tested | departs | C-05, C-11 |
| P-9 | Processing steps described | not enough detail to tell | Topic 2 |
| P-10 | Unprocessed data | complies for J_initial points; no files | Topic 2 |
| P-11 | Robust to processing choices | departs | C-08; Topic 2 |
| P-12 | Independent lines of evidence | departs | C-05, E-01 |
| P-13 | Conclusions match results | departs in part | E-01, E-02, E-03 |
| P-14 | Values beyond limits | complies (V_oc about 1.04 V for a 1.56 eV absorber; J_sc about 25 mA/cm^2 within the radiative limit) | D-01 |
| P-15 | Same samples and values everywhere | complies for stacks; scan order departs | C-03; Topic 6 |
| P-16 | Numbers recomputable, figures match | departs in part | D-08; Topic 4 |
| P-17 | Separate panels, separate data | complies (no repeats noticed) | Figs. 3, 4, S4 |
| P-18 | Independent units stated | departs | Topic 5 |
| P-19 | Effect sizes with uncertainty | departs | C-08, C-09 |
| P-20 | Representative choice and exclusions | departs | Topic 5; C-06 |
| P-21 | Scatter fits measurement | complies | C-04 |
| P-22 | Initial current free of parasitics | not enough detail to tell (50 µs first sample; displacement correction ignored by design) | C-05 |
| P-23 | Equilibrated precondition | departs | C-02; Topic 1 |
| P-24 | Pulse short against ions | departs | D-02; Topic 3 |
| P-25 | Parameters consistent with plots | departs | Topic 4 |
| P-26 | Validation under realistic perturbations | departs | B-07; Topic 4 |

## Effect on verdicts

No verdict changed.
