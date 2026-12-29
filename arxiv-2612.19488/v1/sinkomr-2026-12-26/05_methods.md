# Methods

## Topic 1: Threshold counting of conductance increments

**What the paper does.** Counts |ΔG| > 0.005 G0 between consecutive 20–25-ms samples, or k × initial-air scaled MAD on a 40-Hz grid (Methods S2.3, S5.3).

**What standard practice requires.** Fluctuation statistics as a sensing signal are an established idea [C-001]; counts from a finite sampling rate need a noise-floor control and a statement of saturation.

**Assessment.** Sound for a window statistic: a matched resistor and blank give no counts, thresholds are varied, and the 40–50 Hz ceiling is stated. Gap: the counts are not resolved events. Two readout chains on the same device correlate at only r = 0.29–0.34 per increment (fig. S18b), and crossing occupancy reaches 81–92.5 % (fig. S33). The paper says so.

**Claims affected.** B-01, D-05.

**What would close it.** Faster sampling on a subset, showing the event-duration distribution.

## Topic 2: Gas protocol and controls

**What the paper does.** MFC mixing into air; commands define labels; matched sham only in the conditioning and I–V experiments.

**What standard practice requires.** A comparison where the effect should be absent.

**Assessment.** Sound for the existence of H2-linked recruitment (sham-subtracted, fig. S32c). Gap: the decoder and concentration runs have no air-only switch, one timetable is used, and gas arrival is not measured. The mechanism (hydride uptake versus catalytic oxidation and heating) is not separated; weaker recruitment in N2 (fig. S15) is a lead, not a test.

**Claims affected.** B-01, D-01, F-02.

**What would close it.** Randomized exposure timing with matched air-only switches (the paper proposes this); device temperature or an inert-carrier series.

## Topic 3: Decoder design and baseline

**What the paper does.** Four L2 logistic regressions, grouped validation, frozen before a held-out test (Methods S5.3–S5.7).

**What standard practice requires.** Device-level splits, frozen models, and baselines matched in normalization and capacity (unverified judgement).

**Assessment.** Splits, freezing, the disclosed cutoff change and the refits are sound. Gap: the conductance baseline is referenced to conductance level, not to its fluctuation in air, and lists a relative mean change with no absolute value; no nonlinear baseline; continuous increments without a stated noise normalization already reach 88.0 %, so noise referencing is not the whole gap; no combined conductance-plus-activity decoder for the classification task.

**Claims affected.** D-02, D-03, D-04.

**What would close it.** The refit described under D-02.

## Topic 4: Environmental TEM

**What the paper does.** One field, three images at 300 kV, ~0.4 mbar H2 (Methods S6.2–S6.3).

**What standard practice requires.** A beam-only control and stated dose (unverified judgement); gas conditions comparable to the device test, given that hydride formation sets in near 20–30 mbar [C-002].

**Assessment.** Gap on all three. The paper does state that the images are projections, unsynchronized and not mechanism-proving.

**Claims affected.** E-01, E-03. No verdict is lowered: the paper states that the images do not establish a hydrogen-specific mechanism (Methods S6.2).

**What would close it.** Repeated fields with and without H2 at equal dose.

## Topic 5: Statistics and replication

**What the paper does.** Device as unit; whole-pair bootstrap within batch; exclusions listed.

**What standard practice requires.** Independent units named, intervals, disclosed choices.

**Assessment.** Largely sound. Gaps: three held-out batches; the rule choosing the 26 evaluation devices is referred to a source-data manifest that is not supplied; negative or weak cycling records (T13/T14, T16, T47/T48) are mentioned and not shown.

**Claims affected.** C-01, D-01.

**What would close it.** A fabrication-to-analysis device flow table and the omitted records.

## Topic 6: Network models

**What the paper does.** Static linear-network sensitivities and several distinct dynamic models (Methods S6.4–S6.11).

**What standard practice requires.** Stated assumptions, selection and failed cases.

**Assessment.** Sound as illustrations: selection (2 of 48 pairs) and a failed transport model are reported. Parameters are not fitted to data, and one global observation factor (15.4868) sets how many jumps exceed 0.005 G0.

**Claims affected.** E-02 to E-04.

**What would close it.** Synchronized imaging and electrical data (the paper says so).

## Topic 7: Availability

**What the paper does.** States that data and code "will be deposited before publication" in Zenodo; the paragraph ends with "[ACCESS TO PHYSICAL SAMPLES TO BE CONFIRMED.]" (p. 26).

**What standard practice requires.** An archive that resolves.

**Assessment.** Gap: the DOI 10.5281/zenodo.25079120 had no record on 2026-12-26; an unfinished placeholder is in the text.

**Claims affected.** D-06 (per-device values are only in Source Data).

**What would close it.** Publish the archive; complete the sentence.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Code or analysis detail | complies | Methods S2–S6 are detailed; code not yet deposited |
| P-3 | Consistent samples and values | complies | group A to F |
| P-4 | Numbers recompute | complies | A-03, B-05, D-01, D-07 |
| P-5 | Figures match text | complies | groups B to E |
| P-6 | Separate panels, separate data | complies | no duplication noticed in main figures |
| P-7 | Null control | departs | Topics 2, 4 |
| P-8 | Frozen or blinded analysis | complies | D-01 |
| P-9 | Alternatives tested | departs | B-01, E-01 |
| P-10 | Processing described | complies | Methods |
| P-11 | Raw data shown | complies | figs. S7, S12, S14 |
| P-12 | Robust to processing | complies | fig. S4, Table S5 |
| P-13 | Independent lines | complies | F-01 |
| P-14 | Conclusions match results | departs | D-02 |
| P-15 | Values beyond limits | departs | E-01 |
| P-16 | Units, intervals | complies | Topic 5 |
| P-17 | Choices disclosed | departs | Topic 5 |
| P-18 | Uncertainties | departs | E-01 (no dimension uncertainty) |
| P-19 | Calibration | complies | Methods S3.1, S5.1 |
| P-20 | Prior fluctuation sensing | departs | Part B; F-01 |
| P-21 | Sampling adequacy | departs | Topic 1 |
| P-22 | Matched baseline | departs | D-02 |
| P-23 | Schedule predictability | departs | D-01; stated by the paper |
| P-24 | ETEM controls | departs | E-01 |

## Effect on verdicts

No verdict changed.
