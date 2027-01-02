# Phase 5: Methods deep-dive

## Topic 1: Etch characterization and ALE criteria

**What the paper does.** Nine-point ellipsometry on sputtered Nb on SiO2; half-step controls; dose curves for both steps (Fig. 2); native oxide stripped by 10 pre-cycles.

**What standard practice requires.** Sequential self-limiting steps [C-010], with synergy as the usual further test.

**Assessment.** Sound: a consistent starting surface, half-step controls, synergy of 90%, and disclosure of chamber-history variation. Gap: the fluorination step does not level off (Fig. 2d); error bars are within-chip spreads, not run-to-run.

**Claims affected.** A-01, A-02, A-07, A-08.

**What would close it.** Longer doses, replicated runs, and an ellipsometry check against XRR or TEM.

## Topic 2: Film thickness for the TLE (transport and AFM) samples

**What the paper does.** Quotes 22.5 and 18.5 nm. The only thickness method described uses a SiO2/Si optical model; the TLE films are on sapphire.

**What standard practice requires.** Sample thickness is one of the corrections needed to derive resistivity from resistance [C-013], so its value and method should be stated.

**Assessment.** Gap. In the TLE film paper 22.47 nm is an XRR total of 19.77 nm Nb and 2.70 nm Nb2O5 [C-002].

**Claims affected.** D-01, D-04, D-06.

**What would close it.** XRR on the measured chips before and after ALE, metal and overlayer separately.

## Topic 3: Transport

**What the paper does.** Van der Pauw at 300 K, then four-point in a PPMS; one chip per state.

**What standard practice requires.** Geometry correction factors applied [C-013] and stated.

**Assessment.** Gap. Conversion to resistivity is not described. Sheet resistances implied by Table II (9.60 → 8.97 Ω/sq at 300 K) say the thinned film conducts better, if the quoted thicknesses entered the conversion. RRR, which needs no geometry factor, moves in the expected direction. RRR values use a 10 K denominator, not the stated 20 K. Sound: full R(T) curves are shown and the transitions are sharp.

**Claims affected.** D-03, D-04, D-09, D-10.

**What would close it.** Before/after measurement of one chip with fixed contacts.

## Topic 4: XPS

**What the paper does.** Stated instrument, line shapes, constraints and calibration.

**What standard practice requires.** Good peak-fitting practice [C-011]; this review also expects the Nb 3d model to be consistent with the F 1s signal.

**Assessment.** Sound description; gap in the Nb 3d model, which has no Nb–F component although F/Nb ≈ 1.1. No fit uncertainties. The 6 at.% N is not discussed. XPS was done on sputtered films only, while transport and AFM were done on TLE films.

**Claims affected.** B-01, B-04, D-10.

**What would close it.** An Nb–O–F component, angle-resolved data, and XPS on the transport chip.

## Topic 5: AFM and PSD

**What the paper does.** One 2 × 2 µm2 image per state, PSD by NanoScope Analysis.

**What standard practice requires.** Artefacts at small scales identified, and PSD compared over matched scales [C-012].

**Assessment.** Gap: tip, mode, pixel number, flattening, noise floor and number of locations are not given; the as-grown image looks speckle-dominated.

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** Same-region imaging before and after with one tip, several scan sizes and locations.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Error bars on Fig. 2 only; Tables I and II and roughness have none; data on request; no code.

**What standard practice requires.** Uncertainties on reported quantities and an account of independent samples.

**Assessment.** Gap for the headline transport and roughness numbers, which rest on one chip pair.

**Claims affected.** C-02, D-06, D-09.

**What would close it.** Replicates and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 3, 5, 6 |
| P-3 | Controls and alternatives | departs | A-01, C-04, D-06 |
| P-4 | Processing steps described | departs | Topics 4, 5 |
| P-5 | Conclusions match results | departs | D-04, D-09 |
| P-6 | Internal consistency | departs | D-03, D-04, D-05; D-02 reuses ref. 17 data |
| P-7 | Sample number and scatter | not enough detail to tell | Topic 6 |
| P-8 | Self-limitation and synergy | departs | A-01, A-08 |
| P-9 | XPS model completeness | departs | B-01 |
| P-10 | Matched AFM comparison, artefacts | not enough detail to tell | C-01 |
| P-11 | Geometry and thickness for resistivity | departs | D-01, D-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
