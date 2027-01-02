# Phase 5: Methods

## Topic 1: Material preparation and identity

**What the paper does.** One crystal, H2 at 180 °C and 5 atm for 10 h; the powder is called Fe-Se-H (Sec. 2). Conditions are stated clearly.

**What standard practice requires.** Structure, composition, hydrogen content and secondary phases, because off-stoichiometric FeSe carries magnetic impurity phases [C-018].

**Assessment.** Gap: none of these.

**Claims affected.** B-02, B-03, D-07, G-01, G-02, G-03.

**What would close it.** XRD with refinement, elemental analysis, hydrogen assay.

## Topic 2: Microwave absorption as a probe of superconductivity

**What the paper does.** Field sweeps of dP/dH at 3.6, several temperatures to 25 K, and 295 K. Using the same spectrometer on a crystal with known Tc (Fig. 1) is a useful positive reference, and the 11 K trace shows the crystal signal vanishing above Tc.

**What standard practice requires.** A transition in the signal at Tc, hysteresis or phase behaviour, controls, and an independent method [C-015, C-019]. The requirement of a blank-resonator measurement is the reviewer's unverified judgement.

**Assessment.** Gap: no transition, no blank, no non-superconducting powder, no magnetometry or transport on the powder.

**Claims affected.** C-02, D-02, D-05, D-09, G-01.

**What would close it.** Blank and control spectra; M(T) and R(T) of the powder.

## Topic 3: Baselines, integration and re-plotting

**What the paper does.** Integrates dP/dH to P(H) (Fig. 3b); shows windows of the data (Figs. 6-9).

**What standard practice requires.** Stated baseline and offsets before integration (unverified judgement).

**Assessment.** Gap. Fig. 3a carries an undisclosed offset of about 2.2e5 a.u. that creates the monotonic form of Fig. 3b. Figs. 7-9 are the Fig. 2 sweep, not finer sweeps. See figures/offset.png and figures/zoom_overlay.png. The figures are vector graphics, which allowed this check: the plotted data survive intact in the file.

**Claims affected.** D-03, D-04, D-07, E-01.

**What would close it.** Release of raw spectra and the processing script.

## Topic 4: Fine structure and the field resolution

**What the paper does.** Reads a period of about 20 Oe from ripples.

**What standard practice requires.** Modulation amplitude small against the structure; repeated sweeps (unverified judgement).

**Assessment.** Gap. Settings for the powder are not given; [C-015] gives 20 Oe amplitude for the crystal on the same spectrometer. Digitized traces have a median peak spacing of 19 Oe at all three temperatures and no spectral peak there. One sweep each.

**Claims affected.** E-02, E-03, E-04, E-07, G-04.

**What would close it.** Repeated low-modulation sweeps with up/down field and a blank.

## Topic 5: Vortex-counting and Tc model

**What the paper does.** Eqs. (1)-(3), then T/Tc scaling.

**What standard practice requires.** A flux-entry relation using the sample cross-section, a sourced λ [C-017], uncertainties.

**Assessment.** Gap: wrong area, λ not found in the cited source [C-016], arithmetic 25.5 against 22.5 Oe, no uncertainty.

**Claims affected.** E-05, E-06, F-01, F-02, F-03.

**What would close it.** A measured Tc.

## Topic 6: Data availability and replication

**What the paper does.** No data statement; one sample; no repeats.

**What standard practice requires.** Stated sample and repeat numbers, data access.

**Assessment.** Gap.

**Claims affected.** G-01.

**What would close it.** Second preparation and deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and processing available | departs | Topic 6 |
| P-2 | Values agree across paper | departs | C-04, C-05, F-03 |
| P-3 | Separate figures, separate data | departs | E-01, D-03 |
| P-4 | Null control | departs | Topic 2 |
| P-5 | Alternatives tested by measurement | departs | C-02, D-05 |
| P-6 | Processing stated and robust | departs | Topic 3 |
| P-7 | Evidence for tier-3 claims | departs | G-01 |
| P-8 | Values within limits | departs | E-06 |
| P-9 | Samples and repeats | departs | Topic 6 |
| P-10 | Uncertainties and constants | departs | E-05, F-02 |
| P-11 | Material characterization | departs | Topic 1 |
| P-12 | Superconductivity-specific signatures | departs | Topic 2 |
| P-13 | Modulation against structure size | not enough detail to tell | Topic 4 |
| P-14 | Penetration depth sourced | departs | E-05 |

## Effect on verdicts

No verdict changed.
