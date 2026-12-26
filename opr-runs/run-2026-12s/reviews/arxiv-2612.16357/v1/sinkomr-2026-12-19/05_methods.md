# Phase 5: Methods deep-dive

## Topic 1: Sample preparation, thickness and composition

**What the paper does.** Single-target DC sputtering at 800 °C on Si (100), 122 W, 30 SCCM Ar; films of 15 to 9 nm; thickness by stylus profilometer; composition by EDX; grain size by Scherrer broadening; one SEM image of a 9 nm film (Methods p. 13–14; Fig. 1b inset).

**What standard practice requires.** Thickness uncertainty, since the interpretation turns on 1 nm steps; composition and phase evidence for the films analysed; stated number of films per thickness.

**Assessment.** Gap. The deposition is described in enough detail to repeat. No thickness uncertainty, no XRD pattern, EDX value or SEM for the 11 to 13 nm films is shown (Fig. S1 not supplied). A sanity check (calculation): ρ = Rsq × t ≈ 9.5 kΩ × 13 nm = 1.2×10^-2 Ω·cm for the 13 nm film and ≈ 17 kΩ × 12 nm = 2.0×10^-2 Ω·cm for the 12 nm film (peak values near 12 K, ± 5 %, not counting the thickness uncertainty). Compared with an A15 Nb3Sn metal this is about three orders of magnitude larger (from recollection of typical A15 resistivities, not checked in this run), which fits a weakly connected granular network and the kF l ≈ 0.4 to 4 reported in the authors' earlier paper (C-002), rather than a continuous A15 layer. That supports the granular reading and also means the films are far from the clean-metal conditions under which a Ginzburg-Landau ξ is usually defined (A-03).

**Claims affected.** A-01, A-02, A-03, D-04.

**What would close it.** XRD, EDX and SEM for the films measured; a thickness measurement with uncertainty (for example X-ray reflectivity).

## Topic 2: Transport measurement conditions

**What the paper does.** Four-probe dc with a Keithley 2400 source-meter, cryogen-free system to 0.3 K and 9 T; Hall bar by shadow mask (p. 14).

**What standard practice requires.** Excitation current and a check that results do not depend on it (self-heating, nonlinear response) for films of 10 to 45 kΩ per square at 0.3 K; thermometer calibration in field; magnet remanence and field calibration; field alignment; geometry factor [P-28, ad hoc, unverified judgement].

**Assessment.** Gap. None of these is stated. They matter here because the headline observables are crossings between isotherms spaced by tenths of a kelvin at 0.4 to 1 K, and critical fields of 1.4 to 14 mT for the 11 nm film. "Parallel" field is defined as parallel to the current, which does not fix the angle to the film plane.

**Claims affected.** B-02, C-02, C-06, D-02, D-03.

**What would close it.** The measurement current and a check at half and double its value; thermometer-in-field calibration; remanent field and its sign after each sweep; field alignment to the film plane.

## Topic 3: Crossing-point analysis

**What the paper does.** Points where adjacent isotherms cross are plotted as Bc(T) (Figs. 2d, 3a, 4b, 4c, 4f, 4g); crossing positions are given as markers without uncertainties.

**What standard practice requires.** A stated rule, an uncertainty from the angle between the intersecting curves, and a view of the raw isotherms [P-24; C-001 uses groups of neighbouring isotherms].

**Assessment.** Partly sound: the raw isotherms are shown next to the crossing points, so the reader can see them (Figs. 2d, 4b, 4f). Gap: no uncertainties. Isotherms at 0.4, 0.7 and 1.0 K run nearly parallel in Fig. 2d, which makes the lowest-temperature points of Fig. 3a (the downturn of the 13 nm film) the most uncertain.

**Claims affected.** B-01, B-02.

**What would close it.** Crossing positions with uncertainties and a test that the downturn survives them.

## Topic 4: Finite-size and activated scaling

**What the paper does.** Rescales isotherm groups to the lowest temperature, extracts zν from ln(T/T0) against ln(t), and fits zν = C(B − Bc**)^(−νψ) with ν = 1.2, ψ = 0.5 (p. 8–9).

**What standard practice requires.** Collapses shown, uncertainties on zν, enough points near the singular field, and a comparison against a non-divergent form [P-25, P-26; C-001, C-004].

**Assessment.** Gap. The method follows the published Pb procedure and uses a 2D exponent set that [46] supports (C-004). But the collapses are in the supplement (not supplied); the fits have 2 free parameters on 3 to 9 points with νψ fixed; no uncertainty on zν; for the 13 nm film two different divergences are fitted to one data set (Figs. 3b, 3c). The ν = 1.2 value is cited to a source for 1D wires as well (C-003). These issues carry C-02, C-03, C-05 and C-06.

**Claims affected.** C-01 to C-06, F-06.

**What would close it.** The collapses, zν with uncertainties, a non-divergent comparison fit, and a single critical field per film.

## Topic 5: Interpretation of the anomalous boundary (fluctuation, granular, spin-orbit)

**What the paper does.** Attributes the re-entrant R(T) to Josephson/charging competition (p. 5–6), the boundary to superconducting fluctuations through a reduced Js (abstract), and excludes spin-orbit coupling (p. 11, 13).

**What standard practice requires.** A quantitative test against the alternatives: fluctuation-conductivity fit as done for Pb (C-001), a WHH analysis of Hc2(T) with and without spin-orbit scattering, E_J/E_C estimate, field and current dependence of the 12 K and 4 K features [P-27, P-8].

**Assessment.** Gap. The explanation is plausible and consistent with the data qualitatively; no alternative is excluded by a measurement. One observation argues for care: the 12 K maximum identified as the onset of local pairing is insensitive to 9 T (Fig. 2c).

**Claims affected.** B-03, E-01, E-02, E-03, E-05, F-06.

**What would close it.** The tests listed in the Phase 6 "what would settle" section.

## Topic 6: Superfluid stiffness and coherence length as inputs

**What the paper does.** Takes Js(0) ≈ 8 K of a 23 nm film from [32] and ξ ≈ 3 to 4 nm without derivation (p. 3, 12).

**What standard practice requires.** Inputs measured on the films discussed, or stated as transferred from other films.

**Assessment.** Partly sound: the Js value matches [32] (C-002); the technique is established (ref. [49]). Gap: Js was measured on 55 and 23 nm films and not on those studied; ξ is not derived, and the paper's own field scale suggests ξ ≈ 10 to 12 nm (A-03, calculation).

**Claims affected.** A-03, E-01, E-04, E-06.

**What would close it.** Js(T) and Bc2⊥,∥(T) on the 11 to 13 nm films.

## Topic 7: Replication and statistics

**What the paper does.** Reports one data set per thickness as far as stated; no repeat cooldowns or sample-to-sample comparison.

**What standard practice requires.** Number of independent samples, and a comparison of repeated measurements of a nominal film [P-20, P-16].

**Assessment.** Gap. The same nominal film is plotted with different peak Rsq: 13 nm ≈ 9.5 kΩ (Fig. 1a), 10.7 kΩ (Fig. 2a), 15.2 kΩ (Fig. 2c); 12 nm ≈ 17.0 kΩ (Fig. 1b), 20.5 kΩ (Fig. 4a) (reading ± 0.3 kΩ). These are 10 to 60 % differences, which suggests different samples, contacts or cooldowns that the paper does not mention, and which sample belongs to which figure is not stated.

**Claims affected.** B-02, D-02, D-04.

**What would close it.** A table of samples, contact geometries and cooldowns, with figure assignments.

## Topic 8: Availability

**What the paper does.** Data "available from the corresponding author on reasonable request"; no code; supplementary information cited but not supplied; competing-interests statement is placeholder text.

**What standard practice requires.** Deposited data and the analysis scripts, or a stated reason [P-1, P-2].

**Assessment.** Gap. The key checks of this review (collapses, SEM of the measured films, zν fits) are in the missing supplement.

**Claims affected.** A-02, C-01.

**What would close it.** Supplement and raw R(B,T) data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topic 3, 4; C-01 |
| P-3 | Uncertainties on headline quantities | departs | Topic 3, 4; B-02, C-02 |
| P-4 | Uncertainty carried into derived quantities | departs | Topic 4; C-03, C-06 |
| P-5 | Calibration of instruments | departs | Topic 2; C-06, D-03 |
| P-6 | Control for the anomaly | departs | D-03; Topic 5 |
| P-7 | Selection choices independent of result | not enough detail to tell | Topic 4 |
| P-8 | Alternatives tested by measurement | departs | B-03, E-01, E-02; Topic 5 |
| P-9 | Processing steps described | departs | C-01; Topic 4 |
| P-10 | Raw and processed data together | complies in part | B-01 (raw isotherms with crossings); C-01 |
| P-11 | Robustness to processing choices | not enough detail to tell | C-01; Topic 4 |
| P-12 | Evidence proportionate to claims | departs | F-06, E-03 |
| P-13 | Independent lines of evidence | departs | E-01; Topic 5 |
| P-14 | Conclusions match results | departs | A-03, E-02, F-01 |
| P-15 | Values beyond established limits | departs | A-03 (ξ from field scale); Topic 1 |
| P-16 | Same samples and values everywhere | departs | A-06, A-07, B-05, D-04; Topic 7 |
| P-17 | Numbers can be recomputed | complies in part | A-06 (3.7 % vs "~3 %"); A-03; Topic 1 |
| P-18 | Figures show what text says | departs | A-07, B-05, C-03, C-04 |
| P-19 | Separate panels are separate data | complies | no repeated traces were seen on visual comparison of Figs. 1 to 4 at 300 dpi |
| P-20 | Number of independent samples | departs | D-04; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | C-02, C-05 |
| P-22 | Analysis choices disclosed | departs | C-01, C-02 |
| P-23 | Scatter fits the measurement | not enough detail to tell | B-02; the zν points follow smooth curves with no error bars to compare |
| P-24 | Crossing-point rule and uncertainty | departs | Topic 3; B-02 |
| P-25 | Activated-scaling fit constrained and compared | departs | C-02, C-05; Topic 4 |
| P-26 | Divergence reached in measured range | departs | C-02, C-05, C-06 |
| P-27 | Fluctuation and SOI alternatives tested | departs | B-03, E-01, E-02; F-01 |
| P-28 | Current, heating, thermometry stated | departs | Topic 2 |
| P-29 | Js measured on the films analysed | departs | E-01, E-06 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed F-01 and some severities; see `07_verification.md`.)
