# Methods

## Topic 1: 3He analyser characterization

**What the paper does.** Areal density from unpolarized and empty-cell transmission of the 102 peak; initial PHe from Eq. 9; time dependence from NMR and an exponential fit (Sec. 4.1, Fig. 5).

**What standard practice requires.** Cell characterization plus time-tracking of 3He polarization and correction with a polarization matrix [C-004, C-005].

**Assessment.** Sound for the analyser: Pa is saturated (0.99 to 0.95), so its uncertainty matters little. Gaps: one areal density for all pixels (A-08); Kenji decay not shown; Ta curve apparently omits Tcell (B-09).

**Claims affected.** A-04, A-07, A-08, B-01, B-02, B-09.

**What would close it.** A transmission map across the disc; Kenji data.

## Topic 2: polarizer calibration and validation of the correction

**What the paper does.** Pp from averaged nuclear asymmetries at 102; correction then applied to a 102 scan (Sec. 4.1, Fig. 6).

**What standard practice requires.** Efficiencies determined and the correction tested on data that did not set them; separating polarizer from analyser efficiency is not always possible from two channels [C-005].

**Assessment.** Gap. The validation reuses the calibration reflection, and Fig. 4(c) and Fig. 6(a) imply different PpPa (about 0.98 and 0.81, read from the plots).

**Claims affected.** B-03, B-07, C-05.

**What would close it.** Table of all Pp values; test on an independent reflection.

## Topic 3: processing chain and background

**What the paper does.** Midpoint-time correction per pixel, single off-Bragg background map, mapping to reciprocal space, box projections (Sec. 3, Figs. 6, 7).

**What standard practice requires.** Each step described; background behaviour tested; raw data shown beside corrected data.

**Assessment.** Sound: the algebra is correct (B-06), the midpoint approximation is negligible in error, raw and corrected nuclear data are both shown. Gap: background independence of time and spin state is assumed; raw magnetic data are not shown.

**Claims affected.** B-04, B-06, B-08, C-04.

**What would close it.** Background maps in both spin states at two cell ages; raw magnetic cuts.

## Topic 4: inference of moment direction

**What the paper does.** Fits theta, phi to two asymmetries (Table 2).

**What standard practice requires.** More independent observations than parameters, uncertainties, and a search for equivalent solutions (unverified judgement, checklist P-14).

**Assessment.** Gap. Four exact solutions exist in the review's recalculation: (50, 109), (70, 181), (56, 318), (40, 201) deg. The recalculation used a = 8.8905 A, c = 10.4734 A, vertical polarization along (K/2,-K,0), satellites (-1.059,-0.019,1.5) and (-1.019,0.078,1.5), the q3-domain moment equal to the q1 moment rotated by -120 deg about c, and asymmetry = (|M_perp . z|^2 - rest)/|M_perp|^2.

**Claims affected.** C-08, C-10, D-01.

**What would close it.** More reflections or polarization directions.

## Topic 5: statistics, availability

**What the paper does.** Error bars on plots and on most quantities.

**What standard practice requires.** Statement of how errors were obtained; data and code availability.

**Assessment.** Gap: neither is stated. Scatter in Figs. 5-7 is compatible with the error bars by eye.

**Claims affected.** C-05 and, for reuse, B-08.

**What would close it.** An error budget and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | analysis repeatable | not enough detail to tell | B-06, B-08 |
| P-3 | uncertainties propagated | departs | B-03, C-05; Topic 5 |
| P-4 | calibrations described | complies | Topic 1 |
| P-5 | control or null | departs | B-04, B-07 |
| P-6 | alternatives tested | departs | C-02, C-08 |
| P-7 | raw beside processed | departs | Fig. 6 complies; C-04 |
| P-8 | conclusions proportionate | departs | C-10, D-01 |
| P-9 | independent evidence | complies | B-02 (NMR and neutrons) |
| P-10 | internal consistency | departs | A-02, B-09, C-07, Fig. 6 caption |
| P-11 | scatter matches errors | complies | Topic 5 |
| P-12 | calibration independent of validation | departs | Topic 2 |
| P-13 | separate efficiencies measurable | complies | analyser from transmission; Topic 2 |
| P-14 | moment-fit degeneracy | departs | Topic 4 |
| P-15 | chiral and interference terms | complies | B-05 |

## Effect on verdicts

No verdict changed.
