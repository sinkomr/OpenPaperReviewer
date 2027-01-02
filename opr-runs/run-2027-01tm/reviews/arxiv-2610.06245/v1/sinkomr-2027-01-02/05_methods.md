# Phase 5: Methods

## Topic 1: pump delivery and power calibration

**What the paper does.** CW pump into port 1, settings −80 to −15 dBm, 1 to 10 GHz (Figs. 4, S3). Supplementary I lists input attenuation for the setup; no pump power at the device and no line transmission against frequency.

**What standard practice requires.** Comparison between drive frequencies at calibrated amplitude at the sample, as in a related QAH study [C-002].

**Assessment.** Gap. It decides whether "frequency selectivity" belongs to the device (claim D-01). The traces for different frequencies resemble one curve shifted in power.

**Claims affected.** C-02, D-01, D-02, D-03, D-06, F-01.

**What would close it.** Pump transmission to the sample plane against frequency (through line, detector or an on-chip witness), then response against delivered power.

## Topic 2: response measure near deep notches

**What the paper does.** Compares dB excursions of |S32| at two notches of depth about −20 and −45 dB (Fig. 5).

**What standard practice requires.** A sensitivity comparison includes signal and noise [C-003].

**Assessment.** Gap. The linear change is smaller at the deeper notch and the dB scatter larger.

**Claims affected.** E-02, E-03, F-01.

**What would close it.** Complex S32 with repeats; smallest detectable delivered power at each frequency.

## Topic 3: mode analysis and exceptional point

**What the paper does.** Fits two branches of |S31| − |S32| to Eq. (2), drops losses in Eq. S2, and asserts exceptional-point proximity from an |S32| minimum.

**What standard practice requires.** An exceptional point located where eigenvalues and eigenvectors coalesce [C-003].

**Assessment.** Gap.

**Claims affected.** A-05, A-06, B-01, B-02, B-03.

**What would close it.** Joint complex fit of all measured S parameters including losses and a parasitic path; poles tracked against two control parameters; Q values of uncoupled resonators.

## Topic 4: operating conditions of the pump–probe runs

**What the paper does.** QICK pulsed probe, 2.2 µs, into port 2. Probe power not stated; temperature not given; sample mounted on the mixing-chamber stage, facing the still stage (Sec. II, Supp. I).

**What standard practice requires.** State drive and probe powers and temperature, since the response depends on input power [C-001].

**Assessment.** Gap. The nonreciprocal notches depend on input power (Figs. 2, 3), so the operating point of Figs. 4 and 5 cannot be reconstructed.

**Claims affected.** C-04, B-02.

**What would close it.** Probe power at the device, stage temperature against pump setting.

## Topic 5: replication, statistics and data

**What the paper does.** One device; one sweep per condition shown; uncertainties only on g f; no data or code statement.

**What standard practice requires.** Repeats where conclusions rest on single points or small differences; available data.

**Assessment.** Partly sound: the large changes repeat across many pump frequencies and two data sets (Figs. 4, S3), and null settings act as a built-in comparison. Gap: no repeats of the notch values or of the temperature trend, no data statement.

**Claims affected.** A-07, E-01, E-02.

**What would close it.** Repeated sweeps and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | analysis described | departs | A-05, E-02 |
| P-3 | uncertainties given | departs | A-06, E-02 |
| P-4 | uncertainty propagation | departs | A-06 |
| P-5 | power calibration and plane | departs | Topic 1 |
| P-6 | processing and reference choices | departs | E-02 |
| P-7 | controls | not enough detail to tell | C-01, B-03 |
| P-8 | ordinary alternatives tested | departs | D-01, E-03 |
| P-9 | evidence for tier-3 claims | departs | B-02, E-03 |
| P-10 | conclusions match results | departs | E-03, F-01 |
| P-11 | same conditions everywhere | not enough detail to tell | C-04, Topic 4 |
| P-12 | numbers follow from inputs | complies | A-06, C-06 |
| P-13 | figures, text, instruments agree | departs | C-09; Fig. 2 caption sign |
| P-14 | sample size and scatter | departs | Topic 5 |
| P-15 | delivered pump power | departs | Topic 1 |
| P-16 | heating monitored | departs | C-04, D-03 |
| P-17 | probe power stated | departs | Topic 4 |
| P-18 | EP located from eigenvalues | departs | Topic 3 |
| P-19 | sensing tested against noise | departs | E-03 |
| P-20 | model consistent with fit | departs | Topic 3 |

## Effect on verdicts

No verdict changed in this phase.
