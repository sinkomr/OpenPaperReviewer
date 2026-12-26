# 05 Methods deep-dive

## Topic 1: AFM heights and morphology

**What the paper does.** Semi-contact AFM in air over 1-485 days at two locations, plus a third sample at 2 y 10 months (Figs. 1, S1-S4, S7a).

**What standard practice requires.** A stable height reference and stated tapping parameters; tapping-mode heights of 2D flakes can shift by about 1 nm with free amplitude [C-007].

**Assessment.** Sound for morphology: repeated imaging of the same areas, several thicknesses in one frame, long duration. Gap for heights: the thicknesses mostly rise and fall together, by about 1 nm or more between sessions (Fig. S7a) and no amplitude, setpoint, tip or levelling procedure is given.

**Claims affected.** A-05, A-06, E-04.

**What would close it.** Fixed amplitude and setpoint ratio, stated; heights referenced to an internal standard; repeat scans to show session-to-session scatter.

## Topic 2: KPFM

**What the paper does.** Two-pass AM-KPFM, SP referenced to BLG (Figs. 1, 3, S4-S7, S10, Table S1).

**What standard practice requires.** FM-KPFM gives better resolution and quantitative potentials; AM averages over neighbouring areas [C-008]. A reference of known work function for absolute comparisons.

**Assessment.** Sound for large-area trends: two locations, a 1L-minus-FL difference that removes common offsets (Fig. S7c), and open statement that BLG is unreliable after 202 days. Gaps: no tip calibration; the raw graphene value moves from 0.22 to 0.40 V between days 3 and 95 (Table S1); 3-day SP of thin regions is 0.2-0.3 V above BLG on location 3 (Fig. S4b) against about 0.05-0.1 V on location 1 (Fig. S7b); humidity is not logged.

**Claims affected.** B-02, B-04, B-06, G-04, E-04.

**What would close it.** Calibrated tip on a reference surface each session; FM-KPFM; controlled humidity.

## Topic 3: XPS

**What the paper does.** Ta 4f at 200 eV on bulk crystals at four exposure times; Beer-Lambert oxide thickness with SESSA mean free paths.

**What standard practice requires.** Stated geometry, densities and peak areas; more than one core level for composition. (Unverified judgement.)

**Assessment.** Sound: the appearance and growth of oxidized Ta components is clear. Gaps: no O 1s or S 2p; no formula or areas; the 1.5-2.5 nm range is not reproduced by a rough reading (D-04); 1-year and short-time samples not identified as the same or different crystals.

**Claims affected.** D-03, D-04, D-06.

**What would close it.** Area table, emission angle, formula; O 1s and S 2p.

## Topic 4: STXM

**What the paper does.** O-sensitive map "538 eV normalized to 520 eV" (Fig. 2d); spectra from a 20-30 nm flake (Fig. S8).

**What standard practice requires.** An edge-jump optical density with background removal, against measured thickness. (Unverified judgement.)

**Assessment.** Sound: Fig. S8c shows an oxygen-specific edge that is larger in regions of stronger signal. Gap: normalization operation not stated, no thicknesses for the spectral regions, no air-free reference. An explanation by available volume sits uneasily with a day-3 oxide of about 0.2 nm estimated from Fig. 2a (bulk crystals).

**Claims affected.** D-07, D-08.

**What would close it.** O edge jump versus thickness, including an unexposed flake.

## Topic 5: STM

**What the paper does.** Repeated scanning to remove oxide; step histogram; atomic resolution on 1L, 3L, 4L (Figs. 3a, 4, S9, S12c).

**What standard practice requires.** Matched tunnelling conditions for comparisons; z calibration; raw beside filtered images. (Unverified judgement.)

**Assessment.** Sound: tip removal is shown by three methods. Gaps: conditions of Fig. 4a, c, d unstated while Fig. 4e is 78 K, 0.9 V; thick steps read 0.54 nm against 0.59 nm bulk spacing [C-011]; FFT-enhanced images shown without raw data.

**Claims affected.** E-06, F-01, F-04.

**What would close it.** Same-session, same-bias images of 1L and 3L with raw data.

## Topic 6: DFT

**What the paper does.** Relaxed 1L TaS2 on 5x5 graphene in three registries; bands and work functions of TaS2, TaSO, TaO2, Ta2O5.

**What standard practice requires.** Images compared via simulated LDOS [C-009]; formation energies or barriers for a proposed reaction path. (Second part is unverified judgement.)

**Assessment.** Sound: several registries and TaSO polytypes compared; the omission of CDW and substrate in the oxide work functions is stated. Gaps: no simulated STM image; no reaction energetics; one twist angle; graphene absent from the oxide models.

**Claims affected.** F-05, F-06, G-03, G-04, G-05.

**What would close it.** Tersoff-Hamann images; O2/H2O adsorption and substitution barriers with and without graphene.

## Topic 7: Sampling, controls and availability

**What the paper does.** Follows a few flakes; location 1 has one monolayer.

**What standard practice requires.** Stated numbers of flakes; a substrate or inert-atmosphere control; a data statement.

**Assessment.** Gap: number of monolayers is not stated (two locations and possibly one flake each); no 1L on a second substrate; no inert-storage control for the 1L height and SP changes; no data or code availability statement, and the "MAS software" is not supplied.

**Claims affected.** C-02, G-05.

**What would close it.** Several monolayers on graphene and on SiO2 or hBN, a control stored in argon, deposited raw SPM files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties on values | departs | D-04, E-03, Topics 1-3 |
| P-3 | instrument calibration | departs | Topics 2, 5; B-01, F-01 |
| P-4 | controls for absence | departs | C-02, G-05, Topic 7 |
| P-5 | region choice protected | not enough detail to tell | Topic 7 |
| P-6 | alternatives measured | departs | B-06, F-04, G-03 |
| P-7 | processing and raw data | departs | D-07, Topic 5 |
| P-8 | evidence for exceptional claims | departs | G-03, F-06 |
| P-9 | two independent methods | departs | G-03 (none for 1L chemistry); E-02 complies |
| P-10 | conclusions match results | departs | G-03, G-05 |
| P-11 | values within known limits | departs | F-01 |
| P-12 | internal consistency | departs | A-05, B-02, E-03 |
| P-13 | number of flakes | departs | Topic 7 |
| P-14 | AFM height reference | departs | A-05, A-06, Topic 1 |
| P-15 | KPFM mode and averaging | departs | B-06, Topic 2 |
| P-16 | SP reference stability | departs | E-04, Topic 2 |
| P-17 | XPS thickness inputs | departs | D-04 |
| P-18 | STXM edge jump | not enough detail to tell | D-07 |
| P-19 | simulated STM images | departs | F-06 |
| P-20 | matched STM conditions | not enough detail to tell | F-04 |
| P-21 | DFT model matches system | departs | G-03, G-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed several (see 07_verification.md).
