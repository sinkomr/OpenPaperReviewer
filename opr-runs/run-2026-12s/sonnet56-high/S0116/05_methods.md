# 05 Methods

## Topic 1: Hydrogenation and sample verification

**What the paper does.** Flux-grown crystals immersed in aqueous HCl, 46 h (FM) and 93 h (AFM), then cleaved in UHV (Sec. II).

**What standard practice requires.** Independent evidence of uptake and of surface chemistry: the protocol's own sources used transport and magnetometry [C-001] and TOF-SIMS and XPS, noting that HCl also removes native oxide [C-002].

**Assessment.** Gap. No hydrogen detection, carrier density or magnetization is reported for the measured crystals; no concentration, rinse or delay; no non-acidic or dehydrogenated control. Sound in one respect: cleaving after treatment exposes a fresh surface.

**Claims affected.** A-07, B-04, D-03, E-01, F-01, F-02, F-04.

**What would close it.** Magnetometry and Hall data on the same crystals, a mass-spectrometry depth profile, and a dehydrogenated sample that recovers the original spectra.

## Topic 2: Comparing photoemission intensities

**What the paper does.** Difference of integrated spectra (Fig. 1g), overlays (Fig. 4a,b), core-level overlays (Fig. 5).

**What standard practice requires.** Stated normalization; intensity is modulated by matrix elements and geometry [C-014].

**Assessment.** Gap. No normalization is stated anywhere; the zero-sum result of Fig. 1g is what area normalization would force; the difference trace is scaled about three times without saying so. Sound: the near-EF to -9 eV ratio change (about 1.36) is independent of normalization.

**Claims affected.** B-04, B-05, D-01, D-02.

**What would close it.** State normalization and repeat on several cleaves.

## Topic 3: Time-resolved ARPES

**What the paper does.** 6.2 eV probe, 1.55 eV pump at 20 and 400 µJ/cm2, ΔI/I0, exponential fits (Sec. II, Figs. 3, 4c,d).

**What standard practice requires.** Matched fluence and delay; separation of population, matrix element and spectral function [C-015].

**Assessment.** Gap. The fluence of each dataset is not stated; the fit model is not described; ΔI/I0 above EF divides by near-background intensity; E2 - E1 is called a band gap although the valence band crosses EF. Sound: instrument resolutions are given, time constants carry fit uncertainties, and the plotted fits reproduce the printed values.

**Claims affected.** C-02, C-05, C-08, C-09, C-12, D-03, D-05.

**What would close it.** Fluence per panel, a fluence series, the fit function, raw intensity maps, and a valence-band-maximum measurement.

## Topic 4: Core-level spectroscopy

**What the paper does.** Mn 2p, Te 3d, Sb 3d at 850 eV and Te 4d, Sb 4d at 95 eV; Shirley background; interpretation without fits (Fig. 5).

**What standard practice requires.** Peak fitting to good practice (guide [C-016], read as an abstract only), with stated line shapes and constraints and a check for overlapping levels; O 1s overlaps Sb 3d5/2 [C-013].

**Assessment.** Gap. No fits, energy reference, resolution, survey or O 1s spectrum. Sound: two photon energies were used, which is what exposes the Sb 3d / Sb 4d mismatch.

**Claims affected.** E-01 to E-07.

**What would close it.** Published fits with constraints, O 1s and Cl 2p, several spots.

## Topic 5: Design, replication and uncertainty

**What the paper does.** One crystal per composition and state is shown; no number of cleaves is given.

**What standard practice requires.** Repeats sufficient to separate a treatment effect from sample variation.

**Assessment.** Gap. Composition is confounded with immersion time (46 vs 93 h). No uncertainty on gaps, spectral-weight ratios or core-level shifts.

**Claims affected.** B-04, C-10, D-03, D-04, D-07.

**What would close it.** Equal dose for both compositions, at least three cleaves per state.

## Topic 6: Internal consistency and figures

**What the paper does.** Text, figure labels and captions across pp. 3-6.

**What standard practice requires.** One value per quantity and labels that match.

**Assessment.** Gap. (a) Fig. 3 legends swap E1 and E2 relative to the brackets and text. (b) Fig. 5 caption assigns Te 4d/Sb 4d to (a), Mn 2p to (b), Te 3d to (c), Sb 3d to (d); the figure has Mn 2p, Te 3d, Sb 3d, 4d in (a) to (d). (c) "extracted from the transients shown in Fig. 4" means Fig. 3. (d) Gap difference 100 meV against 67 meV. (e) "slower by 1 ps" against 0.7 ps. (f) Fig. 1e is labelled T = 77 K, while the methods give 15-20 K for CASSIOPEE and 75 K for ANTARES. (g) CBM energies above EF are called "binding energy". (h) Reference entries [2], [4] and [22] are garbled.

**Claims affected.** C-07, C-11, C-13.

**What would close it.** Correct labels, captions and numbers.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results in a repository or a stated reason.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit spectra, maps and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis described | departs | Topics 2-4 |
| P-3 | Uncertainties carried | departs | C-05, C-10, Topic 5 |
| P-4 | Energy calibration | not enough detail to tell | Topic 4 |
| P-5 | Control without hydrogen effect | departs | Topic 1 |
| P-6 | Ordinary alternatives excluded | departs | B-04, E-05, D-03 |
| P-7 | Processing choices tested | departs | Topic 2 |
| P-8 | Conclusions match results | departs | F-01 to F-04, B-06 |
| P-9 | Numbers agree | departs | Topic 6 |
| P-10 | Figures labelled correctly | departs | Topic 6 |
| P-11 | Separate panels, separate data | complies | Figs. 1, 3, 4 compared; Fig. 4c,d agree with Fig. 3 as the same data should |
| P-12 | Sample and repeat numbers | departs | Topic 5 |
| P-13 | Scatter fits measurement | complies | noise in Figs. 3, 5 is in keeping with the counting; no anomaly seen |
| P-14 | Values within limits | departs | E-05 |
| P-15 | Matrix elements, normalization, depth | departs | Topic 2, E-07 |
| P-16 | Matched pump-probe conditions | not enough detail to tell | Topic 3 |
| P-17 | Constrained XPS fits, overlaps | departs | Topic 4 |
| P-18 | Hydrogen uptake shown | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
