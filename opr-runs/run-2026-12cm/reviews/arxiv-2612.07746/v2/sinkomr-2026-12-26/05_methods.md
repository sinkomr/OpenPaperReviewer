# Phase 5: Methods deep-dive

## Topic 1: The prescribed drive and its amplitude

**What the paper does.** Eqs. (4)-(5): ten harmonics of eps_xz = 1e-3 (Sec. II B), B2 = -8.8 MJ/m3.

**What standard practice requires.** A stated effective field that reproduces the response, with strains tied to achievable values [C-005], [C-004].

**Assessment.** Gap. The stated values give 13.7 mT per harmonic on a 5-13 mT bias; the plotted m_z is about 20 times smaller (16-35 across harmonics and fields) than linear response to that field. The per-harmonic strain is 20 to 1000 times the reference values in cited work (5e-5 in simulations accompanying an experiment [C-004]; 1e-6 typical [C-005]), and the retained component is suppressed at a free surface [C-006], [C-005].

**Claims affected.** A-09, A-10, D-04, F-01.

**What would close it.** Release of the input files; one single-harmonic run compared with the analytic susceptibility; an elastic solution for the strain in the film.

## Topic 2: The single-harmonic control

**What the paper does.** Compares ten harmonics with n = 10 alone, stated to be normalised to equal energy.

**What standard practice requires.** The control run at the stated amplitude.

**Assessment.** Gap. Fig. 4(g)-(i) plot a strain amplitude of 0.99e-3, not 3.16e-3, and the control m_z equals the n = 10 component of the multiharmonic run at all three fields. The control is otherwise useful: it shows the field dependence and phase of the resonance cleanly.

**Claims affected.** B-05, B-06.

**What would close it.** Rerun at 3.16e-3.

## Topic 3: Separating a wake from interference and transients

**What the paper does.** Snapshot at 2.2 ns of a periodic pulse train in a windowed 16 µm cell with absorbing edges; damped-cosine fit of part of one period (suppl. SIII).

**What standard practice requires.** A wake and its decay are shown for an isolated source, or after steady state, with time evolution (judgement, P-25).

**Assessment.** Limited gap. The envelope falls with distance behind the pulse within each period, which supports a wake of the pulse train (periodic repetition is expected). The snapshot is earlier than one drive period, and no time series or window-independence is shown, so the decay length is less secure than its quoted error.

**Claims affected.** B-03, B-08, B-09, C-01.

**What would close it.** Isolated pulse, long cell, several times; source-speed variation.

## Topic 4: Dispersion, linewidth and group velocity

**What the paper does.** Reference dispersion from weak sinc excitation; analytic linewidth; group velocity from slope (suppl.).

**What standard practice requires.** Agreement of simulation with analytic theory [C-012, unverified].

**Assessment.** Sound for the simulations: recomputed 3.60 GHz, 1.66 ns and 0.28 km/s agree with the paper. Gap in Fig. 1, whose main panels do not follow the same dispersion, and in the Fig. S2(e) axis.

**Claims affected.** A-05, B-01, C-02, C-03, C-04, F-03.

**What would close it.** Replot Fig. 1 and Fig. S2(e).

## Topic 5: Nonlinear harmonic analysis

**What the paper does.** Integrates |m_z(k,f)|^2 in fixed boxes around n = 1-14 at three amplitudes, fits p.

**What standard practice requires.** Undriven orders as test, driven orders as control, leakage excluded.

**Assessment.** Sound: driven orders act as an internal linearity check and the exponents of undriven orders are well above 2. Three amplitudes and no stated noise floor limit precision.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** More amplitudes; noise floor.

## Topic 6: IDT measurement

**What the paper does.** Fabricates split-finger IDTs on Y-cut Z-propagating LiNbO3; VNA S21, raw and time-gated (Fig. 3).

**What standard practice requires.** Geometry, gate and power stated; spectrum compared with design [C-008].

**Assessment.** Sound as a demonstration of harmonic passbands, with raw and gated data shown. Gap: IDT period, aperture, gate window and power are not stated, one device is shown, and the spectrum (odd harmonics of 285 MHz) is not the simulated one.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Device parameters; time-domain synthesis.

## Topic 7: Supplementary material and availability

**What the paper does.** Ancillary supplement supplied; data cited to Zenodo without identifier.

**What standard practice requires.** DOI for data and input files (C-AVAILABILITY).

**Assessment.** Gap. No identifier; animation not supplied; Figs. S5 and S6 do not look like the m_z spectra they are described as (S5 shown in H-01; S6 not judged as a claim).

**Claims affected.** F-04, H-01.

**What would close it.** DOI; replotted figures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data with identifier | departs | F-04 |
| P-2 | Code and analysis detail | not enough detail to tell | Topic 3; F-04 |
| P-3 | Control comparison | departs | B-05; Topic 2 |
| P-5 | Alternatives tested | departs | B-09; Topic 3 |
| P-6 | Evidence proportionate | complies for the wake; departs for the mechanism wording | B-03, B-09 |
| P-7 | Independent evidence | departs | B-09 |
| P-8 | Conclusions match results | departs | B-05, C-01 |
| P-9 | Values beyond limits | departs | A-05, F-01, F-03 |
| P-10 | Processing described | not enough detail to tell | Topic 6 |
| P-11 | Raw data shown | complies | E-01 |
| P-12 | Robust to processing | not enough detail to tell | C-01 |
| P-13 | Same values everywhere | departs | B-05, E-03, C-04 |
| P-14 | Numbers recomputable | departs | A-10, B-05 |
| P-15 | Figures show what text says | departs | C-04, H-01 |
| P-16 | Separate panels, separate data | not enough detail to tell | H-01; S6 panels look alike after scaling, not judged |
| P-17 | Uncertainty stated | complies | Tables S2, S3 |
| P-18 | Uncertainty carried through | departs | C-01 |
| P-19 | Inputs and calibration | not enough detail to tell | A-07, Topic 6 |
| P-20 | Replication | not enough detail to tell | one device; Topic 6 |
| P-22 | Choices disclosed | departs | snapshot time and fit window unexplained; C-01 |
| P-23 | Scatter fits method | complies | D-01 |
| P-24 | Cell against exchange length | departs, without effect here | A-12 |
| P-25 | Steady state or isolated event | departs | C-01; Topic 3 |
| P-26 | Linear superposition | complies | suppl. SV; B-03 |
| P-27 | Realisable strain | departs | F-01 |
| P-28 | Strain tensor at free surface | departs | A-09 |
| P-29 | Dispersion agrees | departs in Fig. 1 only | A-05 |
| P-30 | Gate and IDT geometry | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later revised several verdicts and severities (07_verification.md).
