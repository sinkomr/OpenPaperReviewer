# Phase 5: Methods deep-dive

## Topic 1: Film growth and device preparation

**What the paper does.** MBE Bi0.85Sb0.15 on InSb(111)B, RBS thickness, XRD (not shown), wet-etched Hall bars (p. 6).

**What standard practice requires.** Structure and composition of the measured wafers, shown or cited [C-002].

**Assessment.** Sound for growth, supported by Ref. 14 and Refs. 15, 22. Gap: composition and thickness uncertainty of the two transport wafers are not given; only one device per thickness is reported, out of ten.

**Claims affected.** A-01, C-05.

**What would close it.** Give wafer identifiers, compositions and why the two devices were chosen.

## Topic 2: Contact geometry, field symmetry and the resistivity tensor

**What the paper does.** Symmetrizes at 27° only; says other signals had correct symmetry (p. 7).

**What standard practice requires.** ±B symmetrization and antisymmetrization, or a reciprocity check, before converting to conductivity (unverified judgement, Onsager reciprocity); σxx-based indexing [C-001].

**Assessment.** Gap, and the most consequential one for the 4 BL results. At 27.3° the 4 BL ρxx differs by factors of 1.3 to 2.8 between field directions and the raw Hall signal is mostly even in B from 17 to 27 T [C-017]. The sheet conversion uses one L/W per device although "between 3.1 and 8.5" is quoted for the contact sets and the deposit's reader uses 8.5 and 8.0.

**Claims affected.** A-03, C-03, C-06, C-07.

**What would close it.** Report both field directions for each contact set; a second 4 BL device.

## Topic 3: Landau indexing and fan fits

**What the paper does.** Indexes minima sequentially and draws lines at a common slope (Fig. 2d).

**What standard practice requires.** Index by conductivity, fit with free slope and intercept, quote uncertainties [C-001].

**Assessment.** Gap. The 100 BL low-field minima are misindexed (B-06); the stated 4 BL fit is recovered only without its fifth point and has no uncertainty (C-02); no FFT is shown. The 100 BL high-field plateaus and periodicity are sound.

**Claims affected.** B-06, C-01, C-02, C-03, E-01.

**What would close it.** Table of extrema, indices and free fits; FFT spectra.

## Topic 4: Tilted-field coincidence analysis

**What the paper does.** Reads θc at which odd-filling gaps close; Eq. (3).

**What standard practice requires.** One calibrated angle per sweep, an objective criterion for extrema, uncertainties (unverified judgement).

**Assessment.** The level-crossing logic and arithmetic are sound for the 100 BL film. Gaps: angle labels differ between Figs. 4 and 6 for the same sweeps; Fig. 7 plots as minima 4 BL points that are shoulders or a sweep end.

**Claims affected.** D-01 to D-06.

**What would close it.** Publish the extrema table and angle assignment.

## Topic 5: Uncertainties and internal consistency

**What the paper does.** Gives uncertainties on RH, densities, Bf, θc.

**What standard practice requires.** Stated origin and propagation.

**Assessment.** Partial. Bf appears as 41.2±0.4, 41.2±0.6, 40.9±1.3 T (the deposit's file list says 41.0±0.6); RH as 522 and 506 Ω/T; N as 1.99±0.04 and 1.98±0.03; P as 0.76±0.08 and 0.75±0.07 (quadrature of the inputs gives about 0.05); Figs. 2, 4, 6 place filling-factor lines with F of about 82, 80 and 82 T.

**Claims affected.** B-04, C-01, C-08.

**What would close it.** One value per quantity with its error budget.

## Topic 6: Data availability

**What the paper does.** Zenodo deposit of raw sweeps.

**What standard practice requires.** Open raw data with identifiers.

**Assessment.** Sound, and well above common practice: it made the checks in this review possible. The analysis scripts are not included.

**Claims affected.** A-05.

**What would close it.** Add analysis scripts and the sweep-to-figure map.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | complies | Topic 6; A-05 |
| P-2 | Uncertainties propagated | departs | Topic 5 |
| P-3 | Control without TSS | departs | C-03; the 100 BL film shows the same densities and spin pattern |
| P-4 | Ordinary alternatives tested | departs | B-05, C-03, C-04, C-05 |
| P-5 | Processing robust | departs | Topics 2, 3 |
| P-6 | Evidence matches tier-3 claims | departs | C-03, C-04, C-05, D-07 |
| P-7 | Values consistent | departs | Topic 5; D-08, E-02 |
| P-8 | Labelled traces identified | departs | D-01, D-06 |
| P-9 | Number of devices | departs | Topic 1 (one device per thickness) |
| P-10 | SdH indexing method | departs | Topic 3 |
| P-11 | Tensor reliability | departs | Topic 2 |
| P-12 | Coincidence method and angles | departs | Topic 4 |
| P-13 | Topological versus 2DEG | departs | C-03, C-05 |

## Effect on verdicts

No verdict changed.
