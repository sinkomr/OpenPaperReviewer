# Methods deep-dive

## Topic 1: Pump-probe at 100 kHz with a long-lived signal

**What the paper does.** Pulses every 10 µs; chopper at 7 Hz; delay to 9.99 µs (Methods; ED9).
**What standard practice requires.** A pre-pulse level of zero, or an analysis of the accumulated steady state (unverified judgement, P-16).
**Assessment.** Gap. The pre-pulse level equals the plateau. The paper's accumulation sum treats pulses as independent and linear, which is not shown for a thresholded texture, and a Methods sentence says the system is reset after each pulse, and the switching argument leans on a near single-pulse regime. The chopper-frequency test for an upper bound is a sound idea and is well done.
**Claims affected.** A-04, A-05, A-06, C-02.
**What would close it.** Fluence and lifetime series at several repetition rates, down to well below 1/τ.

## Topic 2: Separating spin-valley from charge signal

**What the paper does.** Near-crossed versus parallel polarizers; sign reversal with φ (ED4).
**What standard practice requires.** A control that reverses or removes the magnetic contrast.
**Assessment.** Sound. Reversal with φ and with pump helicity at resonance (ED3) are good controls.
**Claims affected.** A-02, A-03, B-01.
**What would close it.** Nothing needed.

## Topic 3: Control parameters (T, Bz, D, filling, fluence)

**What the paper does.** Broad sweeps (Figs. 1-3, ED5).
**What standard practice requires.** Nulls where the effect should vanish.
**Assessment.** Sound as a map of where the slow component lives; raw data are shown. Laser heating is not bounded (P-19), so quoted temperatures are stage temperatures.
**Claims affected.** B-04, B-05, C-04, C-06, C-07, C-08.
**What would close it.** An in-situ estimate of sample temperature under the pump.

## Topic 4: Lifetime and amplitude extraction

**What the paper does.** Bi-exponential fits, equal weights, no offset; error bars from the fit.
**What standard practice requires.** Fit intervals and correlation between slow amplitude and lifetime (checklist card C-UNCERTAINTY).
**Assessment.** Gap: the slow lifetime is unconstrained by a 9 µs window; the T* criterion is not given.
**Claims affected.** B-02, C-03, D-04.
**What would close it.** Longer delays and a stated T* rule.

## Topic 5: Identification of textures and topology

**What the paper does.** Spatially averaged optical signal; theory for identity and topology.
**What standard practice requires.** A probe sensitive to spatial structure, such as imaging [C-009], and a measured Chern number at each compared condition [C-002].
**Assessment.** Gap for both.
**Claims affected.** C-09, C-10, D-01, D-07, D-08.
**What would close it.** Imaging of the long-lived state; Streda or transport at D = 60 mV/nm on D1.

## Topic 6: Replication and availability

**What the paper does.** Three devices; data and code on request; theory in a Supplementary Information that is not posted.
**What standard practice requires.** Posted derivation and, preferably, deposited data.
**Assessment.** Replication is a strength, with uneven coverage in D3; availability is a gap.
**Claims affected.** C-05, D-02, D-03, D-05.
**What would close it.** Posting the SI, parameters and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Samples and replication | complies | C-05 |
| P-2 | Internal agreement | departs | C-06, E-03, A-05 |
| P-3 | Nulls | complies | Topic 3 |
| P-4 | Alternatives measured | departs | C-09, C-10 |
| P-5 | Uncertainties and criteria | departs | Topic 4 |
| P-6 | Processing described | complies | Methods; Topic 4 |
| P-7 | Raw data shown | complies | ED5 |
| P-8 | Repeats stated | departs | E-03 |
| P-9 | Data and code | departs | Topic 6 |
| P-10 | Supplement supplied | departs | D-02, D-03 |
| P-11 | Panels separate | not enough detail to tell | no duplication seen by eye at page resolution |
| P-12 | Numbers recompute | complies | A-06, D-04 |
| P-13 | Limits exceeded | complies | none noted |
| P-14 | Discriminating evidence | departs | D-01, D-02 |
| P-15 | Independent methods | departs | Topic 5 |
| P-16 | Accumulation accounted | departs | Topic 1 |
| P-17 | Texture-sensitive probe | departs | D-01 |
| P-18 | Topology measured | departs | D-07 |
| P-19 | Heating bounded | departs | Topic 3 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 changes are logged in 07_verification.md).
