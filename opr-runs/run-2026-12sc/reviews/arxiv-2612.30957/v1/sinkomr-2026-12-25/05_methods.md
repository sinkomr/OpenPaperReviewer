# Phase 5: Methods

## Topic 1: resonator loss extraction

**What the paper does.** Circle fits [36] of hanger S21 at <n> ≈ 0.01, Qi/Qc ≈ 19 (Fig. 2c, Fig. 6).

**What standard practice requires.** Bounding the background-interference systematic for over-coupled fits [C-001].

**Assessment.** Gap. Only fit errors are quoted; the over-coupling caveat is stated but not quantified. Sound: a reference CPW on the same chip and five resonators are shown.

**Claims affected.** B-01, B-02, D-01.

**What would close it.** Background calibration or near-critical coupling.

## Topic 2: power and photon-number calibration

**What the paper does.** Power from cold cable attenuation plus nominal component values (App. C); displacement calibration for bosonic devices (Fig. 7).

**What standard practice requires.** An independent check of the line attenuation, for example from a Kerr or dispersive shift [C-006].

**Assessment.** Gap for the transmission-line devices; no uncertainty on <n>. The Fig. 7 calibration is sound in form. The -153 dBm figure recomputes.

**Claims affected.** B-04, B-05.

**What would close it.** An in-situ calibration with its uncertainty.

## Topic 3: time-domain decay and fitting

**What the paper does.** Number-selective readout, decay from coherent and Fock states, Poisson quasiparticle model, 16 h repeats for device A.

**What standard practice requires.** Full fit function stated; alternatives compared [C-004, C-005].

**Assessment.** The measurements are a strength: two different initial states, three devices, repeated runs. Gaps: unstated amplitude in Fig. 3b; no model comparison; no control that changes quasiparticle or TLS conditions; no cooldown data.

**Claims affected.** C-04, C-05.

**What would close it.** State the fit; compare models; temperature or pumping study.

## Topic 4: fabrication and sample reporting

**What the paper does.** Process described in App. B with layer thicknesses and junction size.

**What standard practice requires.** Resistance spread and yield for a robustness claim.

**Assessment.** The recipe is described usefully; no statistics.

**Claims affected.** A-03, A-06.

**What would close it.** Room-temperature resistance data and device counts.

## Topic 5: consistency across sections

**What the paper does.** Summarises three bosonic devices and five line-coupled ones.

**What standard practice requires.** Ranges that match the tables.

**Assessment.** Q values recompute. Gaps: T2 quoted from the best device; C_J does not recompute; appendix figure references "E 1", "E 4" for Figs. 6, 9.

**Claims affected.** C-07, C-10.

**What would close it.** Correct the values and references.

## Topic 6: availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis available or described.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit S21 traces, decay data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code or repeatable analysis | departs | Topics 3, 6 |
| P-3 | Uncertainty on headline values | departs | B-01; Topic 1 |
| P-4 | Calibration uncertainty carried through | departs | B-04; Topic 2 |
| P-5 | Calibrations described | complies | Topic 2 |
| P-6 | Reference measurement | complies | B-02 |
| P-7 | Analysis choices disclosed | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested by measurement | departs | C-05, D-01 |
| P-9 | Processing repeatable | departs | C-04 |
| P-10 | Unprocessed data shown | complies | Figs. 2, 3 |
| P-11 | Robust to processing choices | not enough detail to tell | C-03, C-05 |
| P-12 | Evidence proportionate | departs | A-03 |
| P-13 | Independent lines for headlines | complies | D-02 |
| P-14 | Conclusions match results | departs | C-07, D-01 |
| P-15 | Values beyond limits | complies | none found |
| P-16 | Same values everywhere | departs | C-07 |
| P-17 | Numbers recompute | departs | C-10; C-02 recomputes |
| P-18 | Figures show what text says | departs | C-04 |
| P-19 | Separate data in separate panels | complies | no repeats seen |
| P-20 | Units of replication | departs | A-03, C-02 |
| P-21 | Effect sizes with uncertainty | departs | B-02, D-01 |
| P-22 | Representative examples disclosed | not enough detail to tell | Fig. 2 device choice |
| P-23 | Scatter fits errors | complies | Figs. 6, 9 |
| P-24 | Fano systematic bounded | departs | B-01 |
| P-25 | Alternative decay models | departs | C-05 |
| P-26 | All fit parameters stated | departs | C-04 |
| P-27 | Independent photon-number check for K_J | departs | B-04 |

## Effect on verdicts

No verdict changed.
