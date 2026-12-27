# Phase 5: Methods

## Topic 1: Local spin-injection measurement and exclusion of artefacts

**What the paper does.** Lock-in transverse resistance against in-plane field at room temperature; 2ΔR as the difference of the two saturated levels (p.6); direct/inverse exchange (S2); FEM estimate of AHE (S4).

**What standard practice requires.** A measured AHE angle used in FEM, discussion of stray-field ordinary Hall voltage and a reference stack [C-001]; or another discriminating test such as temperature dependence [C-003]. Reciprocity alone is not discriminating [C-009].

**Assessment.** Gap. No control without GeTe, no measured AHE angle, no estimate of stray-field Hall voltage in a semiconductor layer with about 3.5e20 cm^-3 carriers. Sound: the step is visible in raw traces, offsets cancel, and several devices are reported.

**Claims affected.** C-03, C-04, D-01, C-06.

**What would close it.** Same process on CoFe/Ti/TiN; AHE angle measured on the same wafer; FEM with all inputs, including fringing fields.

## Topic 2: Film preparation and characterization

**What the paper does.** Two undisclosed sputter recipes; XRD, Raman, HAADF on films whose substrate and thickness are mostly unstated; van der Pauw on 100 nm films on SiO2; devices use 10 nm GeTe on TiN.

**What standard practice requires.** Characterization of films like those in the devices, with composition and texture quantified (unverified judgement). Ref. [30] reports that an Sb2Te3 seed was central to film quality [C-006]; no seed is listed for these devices.

**Assessment.** Gap. Composition is said to differ and is not given; rotated-domain fraction is not quantified; device films are not measured. Sound: Raman and the reference-film STEM identify the rhombohedral phase; I-V and Hall data are linear and shown.

**Claims affected.** A-03, A-05, A-08, D-04, C-06.

**What would close it.** Composition, pole figures or peak fits and resistivity for 10 nm GeTe1 and GeTe2 on TiN.

## Topic 3: Interface analysis

**What the paper does.** STEM-EDX of one 250 nm GeTe1/Ti device (Figs. 3, S3-S5).

**What standard practice requires.** A side-by-side image of the stack without the interlayer (unverified judgement).

**Assessment.** Sound for what the Ti device looks like; gap for what Ti does. The interlayer contains much oxygen (Fig. S5), so it may be TiOx.

**Claims affected.** B-02, B-03, D-03.

**What would close it.** EDX of sample 1 and interface resistance for both stacks.

## Topic 4: Statistics, selection and reporting

**What the paper does.** Means and standard deviations over N = 5, 4, 3 devices at 100 nm; all device points plotted; yield 5-15 %.

**What standard practice requires.** Stated selection rules and the same statistic on both sides of a comparison (core cards C-STATISTICS).

**Assessment.** Gap. Exclusion criteria are not stated; the headline pair 3 and 24 mohm mixes a typical and a best value; one plotted point disagrees with Table 2. Sound: per-device points are shown and the Ti and GeTe2 differences exceed device spread.

**Claims affected.** C-07, C-08, C-09.

**What would close it.** A per-device table with the number fabricated and the exclusion rule.

## Topic 5: Modelling

**What the paper does.** FEM for spin Hall angle and AHE (S4, Figs. S6, S7).

**What standard practice requires.** All inputs listed, interface resistance included [C-005], sensitivity to λ.

**Assessment.** Gap. Inputs are absent; S7b and S7c cannot be reconciled from what is given; S4 is not cited from the main text.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Parameter table and code.

## Topic 6: Availability

**What the paper does.** No data or code statement; growth recipes deferred to a later publication.

**What standard practice requires.** A statement and an archive for the headline data (core card C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** None changes verdict for this alone.

**What would close it.** Deposit traces, per-device values and FEM files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topic 5; C-04 |
| P-3 | Uncertainties stated | departs | A-08; S4 values have none |
| P-4 | Uncertainty propagated | departs | A-08; C-06 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Null comparison | departs | B-03; D-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 4 |
| P-8 | Alternatives measured | departs | D-01; D-04 |
| P-9 | Processing described | complies | A-02; C-02 |
| P-10 | Unprocessed data shown | complies | Fig. 4, one device per sample |
| P-11 | Robust to processing | not enough detail to tell | 2ΔR field window not stated |
| P-12 | Tier-3 evidence | departs | D-05; C-06 |
| P-13 | Independent evidence | departs | D-01 |
| P-14 | Conclusions match results | departs | D-07; D-11; D-12 |
| P-15 | Values beyond others | departs | C-06 |
| P-16 | Same values everywhere | departs | C-07; C-08; C-09 |
| P-17 | Numbers recompute | departs | A-08; C-08 |
| P-18 | Figures show text | departs | A-03; C-05; C-09 |
| P-19 | Separate data | complies | C-01 |
| P-20 | Units and N stated | complies | Table 2; C-08 |
| P-21 | Effect sizes | complies | C-10; D-02 |
| P-22 | Selection disclosed | departs | C-07; C-08 |
| P-23 | Scatter plausible | complies | C-01 |
| P-24 | Hall artefacts bounded | departs | C-04; D-01 |
| P-25 | Reference-stack control | departs | D-01 |
| P-26 | Interface resistance in θ | departs | C-06; D-03 |
| P-27 | Reciprocity used properly | departs | C-03 |
| P-28 | Device-like film characterization | departs | A-05; D-04 |

## Effect on verdicts

No verdict changed.
