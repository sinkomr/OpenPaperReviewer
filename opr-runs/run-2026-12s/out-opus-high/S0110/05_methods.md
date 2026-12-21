# Phase 5: Methods deep-dive

## Topic 1: I–V protocol and the figure of merit η

**What the paper does.** Four-probe DC I–V with a Keithley 6221 or 2400 current source and a 2182A nanovoltmeter, in 1 mA steps over roughly ±20 mA (p. 4). Both sweep directions are plotted (Figs. 1b, 1c, 4a–c). η is defined by Eq. 1 (p. 8): one superconducting-to-normal switching current and one normal-to-superconducting return current from the same negative-to-positive sweep.

**What standard practice requires.** The SDE efficiency compares the two critical currents of opposite sign, each a superconducting-to-normal transition, η = (Ic+ − |Ic−|)/(Ic+ + |Ic−|) [C-001, Eq. 7]. Retrapping currents are treated as a separate, heating-sensitive quantity [C-002]. Sweep timing should be stated when thermal relaxation is invoked.

**Assessment.** Gap, decisive for the paper. The instruments and four-probe arrangement are standard and appropriate, and plotting both sweep directions is what lets the reader check reciprocity. Eq. 1, however, measures hysteresis, not polarity asymmetry. Applied to the paper's own loops it returns 0.71 (Mo) and 0.85 (NbN) where the standard efficiency is 0.00 ± 0.06. Dwell time, sweep rate and loop order are not stated; Fig. 1c and Fig. 4d use ranges other than the stated ±20 mA. The 1 mA step limits every switching and retrapping current to ± 1 mA.

**Claims affected.** B-02, B-03, B-04, B-08, C-04, C-05, C-07, C-09, D-04, D-05, F-03, F-05; A-10.

**What would close it.** Ic+ and |Ic−| reported separately, each from the superconducting state, with repeated sweeps and finer current steps near the transitions; sweep timing stated.

## Topic 2: Comparing two cryostats

**What the paper does.** The same Mo film (and one NbN film) is measured in a CCR (conduction-cooled cold finger) and in a 14 T system with a VTI (conduction plus He-vapour convection) (pp. 4, 7–9, Fig. 5). The difference in hysteresis is attributed to thermalization.

**What standard practice requires.** A cross-system comparison needs a common temperature scale and evidence that the sample is unchanged: the same Tc and Isw(T) in both systems, and the same normal-state resistance. To isolate cooling, vary it within one system (exchange-gas pressure, sweep rate, pulsed bias) [C-003 measures the electron temperature directly].

**Assessment.** Gap. At the same nominal 4.5 K the switching current falls from ≈ 12 mA (CCR) to ≈ 3.5–5 mA (14 T system), and the resistive branch from ≈ 7.2 Ω (≈ Rn) to ≈ 2.8 Ω. Better cooling cannot lower a switching current reached from a zero-resistance state. On the CCR's own Isw(T), ≈ −10 mA/K between 4 and 4.5 K, the 14 T value corresponds to ≈ 5.1–5.6 K. The retrapping dissipation is ≈ 30 µW in both systems within the reading, which in the self-heating picture means similar heat escape. No R(T) from the 14 T system, no measurement order or interval, and no remounting details are given.

**Claims affected.** C-02, C-03, D-01, D-07, F-01.

**What would close it.** R(T) and Isw(T) of the same mount in both systems; or, better, a cooling change within one system at fixed switching current.

## Topic 3: The NbN reference

**What the paper does.** One 100 nm NbN film is measured in the CCR at 10 K over ±20 mA and in the 14 T system at 12 K over ±4 mA, forward sweep only (Fig. 4c, 4d). Its lack of oxide weak links is asserted (p. 7).

**What standard practice requires.** A reference sample is characterised like the test sample and compared under matched conditions (P-16).

**Assessment.** Gap. The NbN deposition, substrate, Tc and structure are not reported. The two NbN measurements differ in temperature (2 K), current range (5×) and maximum dissipation (≈ 100×: ≈ 26 mW vs ≈ 0.24 mW). The 14 T backward sweep is not shown. Methods say "identical electrical conditions" (p. 4).

**Claims affected.** A-09, C-07, C-08, C-09, C-10, C-11, D-09, F-01.

**What would close it.** NbN characterisation (R(T), Tc, XRD) and loops in both systems at the same temperature and range, in both directions.

## Topic 4: Structural characterisation

**What the paper does.** GI-XRD at RRCAT BL-2, Raman at 532 nm and plan-view and cross-sectional SEM on the Mo film (Fig. 3).

**What standard practice requires.** Wavelength, incidence angle and reference-pattern indexing for XRD; more than one characteristic mode for a Raman phase assignment; spatially resolved composition (TEM/EDS) for claims about where the phases sit.

**Assessment.** Sound for the thickness (A-01), for granular morphology (A-07) and for the presence of crystalline oxides (A-04). Gap for the weak-link picture: the wavelength is not stated; the strongest peaks carry MoO₂ labels although the text calls the prominent peaks Mo (A-05); the MoO₃ Raman assignment rests on one broad weak band, with a source about MoO₂ (A-06); and no measurement locates the oxide (A-08). The paper states some of this itself (p. 6), and its conclusion moves away from a weak-link-only explanation, so this gap does not reach the headline claims.

**Claims affected.** A-04, A-05, A-06, A-08, B-07.

**What would close it.** XRD wavelength and phase fits; a full background-subtracted Raman spectrum; cross-sectional TEM with elemental mapping.

## Topic 5: Thermal simulation

**What the paper does.** A 2D Energy2D model of the substrate–tape–holder stack with room-temperature properties, an imposed initial gradient, no Joule source, and conduction with or without convection (p. 9–10, Fig. 6).

**What standard practice requires.** Material properties at the experimental temperature, the measured dissipation as the source, stated boundary and heat-transfer coefficients, and validation against a measured thermal response.

**Assessment.** Gap. The Si heat capacity at 4 K is ≈ 2 × 10⁻⁵ of the value used (Debye estimate, Group E), so the 30 s–4 min time scales do not describe the experiment. Adding a convective sink necessarily speeds equilibration, so the qualitative result carries no information about these mounts. The paper calls the model qualitative, but the conclusion says it "reproduce[s]" the dynamics.

**Claims affected.** E-01, E-02, E-03, D-07.

**What would close it.** A cryogenic model with the measured Joule power, checked against a measured chip relaxation time.

## Topic 6: Samples, replication and uncertainty

**What the paper does.** One Mo film and one NbN film are shown. Single sweeps per condition, presented as "representative". No uncertainty on Tc, switching currents or η.

**What standard practice requires.** The number of films and sweeps per result; switching-current statistics; uncertainties on derived quantities.

**Assessment.** Gap, mostly of the optional kind: the main effects (≈ 10 mA hysteresis; equal ±12 mA switching) are many current steps wide and do not depend on precision. It matters for the 14 T Mo η (0.16), whose ± 1 mA readings allow 0–0.25, and for the plural "films" in the abstract and methods.

**Claims affected.** C-05, C-11, A-10.

**What would close it.** Number of films and sweeps; repeated sweeps with switching-current distributions.

## Topic 7: Data and code availability

**What the paper does.** No statement. No supplementary material or ancillary files.

**What standard practice requires.** Data behind the figures in a repository, or a stated reason why not.

**Assessment.** Gap. All readings in this review were taken from plotted curves at 1 mA resolution.

**Claims affected.** None directly.

**What would close it.** The raw I–V and R(T) data files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Reproducible η and simulation | not enough detail to tell | Topics 1, 5; A-10 |
| P-3 | Uncertainties stated | departs | Topic 6; A-02, C-05 |
| P-4 | Step size propagated into η | departs | C-05; Topic 6 |
| P-5 | Sample-temperature calibration in both cryostats | departs | Topic 2; C-03 |
| P-6 | Control where effect is absent | complies | Fig. 4b, 4d serve as the low-hysteresis condition; C-02, C-08 |
| P-7 | Protection against expectation bias | not enough detail to tell | Topic 6 ("representative" curves) |
| P-8 | Alternatives tested by measurement | departs | Topic 2; C-03, D-01, D-07 |
| P-9 | Switching-point extraction stated | departs | C-04, C-09 |
| P-10 | Unprocessed data shown | complies | Raw I–V curves are plotted (Fig. 4), except NbN 14 T backward sweep (C-08) |
| P-11 | η robust to reading choice | complies | C-05 (decrease exceeds reading range) |
| P-12 | Evidence proportionate (no tier 3) | complies | registry: no tier-3 claims |
| P-13 | Independent lines of evidence for electrothermal origin | departs | D-01, D-07; Topic 2 |
| P-14 | Conclusions match results | departs | F-01, F-03, F-05 |
| P-15 | Values beyond established limits | complies | A-02 (no value beyond a limit the review could identify; the paper itself notes the Tc enhancement over bulk Mo) |
| P-16 | Same samples everywhere | departs | C-11 (one NbN film, "films"); Topic 3 |
| P-17 | Recomputed η and percentages | complies | C-05, C-06, C-07 |
| P-18 | Figures show what text says | departs | B-02, B-04, B-08, A-05, C-07 |
| P-19 | Separate panels are separate data | complies | B-08 (Fig. 2b is labelled representative; it reuses the Fig. 1b forward branch) |
| P-20 | Number of films and sweeps | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | Topic 6 |
| P-22 | Choice of representative curves | not enough detail to tell | Topic 6 |
| P-23 | Scatter consistent with measurement | complies | A-10 (piecewise-linear curves at 1 mA steps) |
| P-24 | η from two critical currents | departs | Topic 1; C-04 |
| P-25 | Ic± each from the superconducting state | departs | Topic 1; B-02 |
| P-26 | Field-odd test | departs | B-04 |
| P-27 | Switching statistics | departs | Topic 6 |
| P-28 | Circuit polarity effects excluded | not applicable | no polarity asymmetry is present (B-02, D-04) |
| P-29 | Retrapping as heating-sensitive quantity | complies | D-03 |
| P-30 | Cooling varied within one cryostat | departs | Topic 2 |
| P-31 | Sample temperature verified in both systems | departs | Topic 2; C-03 |
| P-32 | Power at switching and retrapping vs heat escape | departs | Group D estimates; D-07 |
| P-33 | XRD wavelength and indexing | departs | A-04, A-05; Topic 4 |
| P-34 | Raman assignment with several modes | departs | A-06 |
| P-35 | Cryogenic material properties in model | departs | Topic 5; E-02, E-03 |
| P-36 | Heat source and boundary conditions in model | departs | Topic 5; E-01, E-03 |

## Effect on verdicts

No verdict changed.
