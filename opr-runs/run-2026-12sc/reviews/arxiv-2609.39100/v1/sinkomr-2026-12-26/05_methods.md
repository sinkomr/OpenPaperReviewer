# Phase 5: Methods

## Topic 1: Channel-yield census

**What the paper does.** Counts located resonators, tracked resonators and channels with an I–V transition on 38 modules, taking each module's observation with most biased optical detectors (§6.1, Fig. 9).

**What standard practice requires.** A stated denominator, per-module values and the same definition as the target [C-004][C-006].

**Assessment.** Sound in its cuts, which are written down (10–200 kHz; R_frac = 0.9 passage; 2–20 mΩ), and in disclosing the omitted module and best-case selection. Gap: Fig. 9's design line includes dark channels while the abstract says optically coupled; no per-module spread.

**Claims affected.** C-01, C-02, C-03, F-04.

**What would close it.** A table by module of optical and dark counts, all 39 modules, plus simultaneous biased counts.

## Topic 2: Spectra and quadrature subtraction

**What the paper does.** Subtracts a zero-bias spectrum in quadrature from 0.1 and 0.5 V_0.5 spectra of 500 s streams and takes a per-bin median over channels; fits 0.01–0.1 Hz and 10–30 Hz (§6.2).

**What standard practice requires.** Estimator parameters, the treatment of negative differences and a zero-minus-zero control; judgement of this review.

**Assessment.** Gap. With few averaged segments, subtracting two noisy estimates of equal power leaves a floor. A review simulation (Welch, 2^15-point Hann segments, 50% overlap, five segments, 200 Hz, absolute difference) gives 0.64 times the true spectral density, independent of channel number. With clipping or discarding negatives the value would differ. The segment length is inferred from Fig. 10's point spacing.

**Claims affected.** D-01; D-02 and D-05 survive because a floor overstates the noise.

**What would close it.** State the estimator; show the zero-minus-zero residue or use longer streams.

## Topic 3: Readout NEI from normal detectors

**What the paper does.** Raises the bath to about 200 mK, takes the 10–30 Hz median of 15 minutes, subtracts Eq. (1) in quadrature.

**What standard practice requires.** As in McCarrick et al. [C-002] and Satterthwaite et al. [C-004], with requirement comparison including the knee.

**Assessment.** Sound method: Eq. (1) is correct and the result is insensitive to T and R_N (about 1 pA/√Hz per 10%). The median is 5% above the nominal 65 pA/√Hz but within the 10% noise budget of [C-002] Sec. 4. Gap: no uncertainty or module spread on 68.1; no comparison with the earlier 57.3; 37 modules used without explanation.

**Claims affected.** E-04, E-05, E-06, E-08.

**What would close it.** Median and interquartile range per module; the knee against 0.1 Hz.

## Topic 4: Open-SQUID and on-sky noise

**What the paper does.** Dark stare and CMB scan spectra of open SQUIDs on one module (Fig. 11); attenuation optimization (Fig. 12); on-sky histogram (Fig. 13).

**What standard practice requires.** Spectra with fits and a sky-loaded and unloaded comparison.

**Assessment.** Sound: the dark and on-sky pair is a direct test of scan pickup, and fit labels recompute to the knees. Gap: spike power not integrated; one module.

**Claims affected.** E-01, E-02, E-03, E-07, E-08.

**What would close it.** Integrated variance with and without spikes.

## Topic 5: Availability and consistency

**What the paper does.** Links pysmurf and sodetlib; says some analysis software is on GitHub; no data statement.

**What standard practice requires.** A statement of where data and analysis code are.

**Assessment.** Gap. Also Fig. 2's counts are from an earlier configuration, and §2 says seven optics tubes came with the upgrade where Fig. 3 marks six.

**Claims affected.** A-04.

**What would close it.** A data statement; corrected Fig. 2 and §2.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | uncertainties on headline numbers | departs | E-04, E-05; Topic 3 |
| P-3 | calibrations described | complies | Topic 3; Fig. 6 |
| P-4 | control for claimed source | complies | D-05; Topic 2 |
| P-5 | alternatives tested | departs | E-06, C-04 |
| P-6 | processing steps described | departs | Topic 2; E-03 |
| P-7 | abstract matches results | departs | C-02, C-03 |
| P-8 | values agree and recompute | departs | A-04, C-02; otherwise recompute |
| P-9 | figures show what text says | departs | A-04 |
| P-10 | selection and exclusion rules | complies | §6.1 states them; C-02 |
| P-11 | yield denominator | departs | C-02 |
| P-12 | definition matches target | departs | C-03 |
| P-13 | both parts of requirement | departs | E-05 |
| P-14 | subtraction residue | departs | D-01; Topic 2 |
| P-15 | common-mode bias noise | not enough detail to tell | D-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed E-05 and F-04 (see 07_verification.md).
