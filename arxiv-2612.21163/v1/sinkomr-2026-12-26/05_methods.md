# Phase 5: Methods deep-dive

## Topic 1: cavity characterization

**What the paper does.** β1 every 5 MHz by reflection; Q0 taken from [17]; Qeff measured with pulse tube on (p. 2). Veff from simulation.

**What standard practice requires.** Q, β and Veff at each scanned frequency, since the limit depends on them [C-003].

**Assessment.** Gap: no plot or table of Q or Veff; the linewidth range and Q0 ≥ 10^6 do not fit (A-01).

**Claims affected.** A-01, A-02, C-04.

**What would close it.** Q, β1, Veff against frequency for this campaign.

## Topic 2: gain and noise calibration

**What the paper does.** Three-line measurement about daily, reference tone for drift (p. 3).

**What standard practice requires.** Calibration with its uncertainty carried into the result [C-003].

**Assessment.** Method sound and the noise temperature agrees with the Fig. 3 floor; the uncertainties are not carried into ε.

**Claims affected.** B-06, B-07, C-04.

**What would close it.** An error budget on ε.

## Topic 3: continuous scanning and injected noise

**What the paper does.** Noise through the weak port, fit of the Lorentzian in each 0.7 s spectrum (p. 3).

**What standard practice requires.** A time cost derived from the radiometer relation [C-003].

**Assessment.** Tracking is sound. Gap: the 23% cost does not follow (B-03); scan-rate numbers disagree (B-05). Each 0.7 s acquisition holds 0.2 s of FFT data (20 × 10 ms); the paper does not say how this enters its time budget.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** A time budget.

## Topic 4: binning, baseline and limit setting

**What the paper does.** One representative spectrum per bin; local mean of 2M bins with M chosen to minimise residual spread; 5σR threshold (pp. 3–4). Spectra not chosen as representative are not combined.

**What standard practice requires.** Signal attenuation and recovery determined by simulation or injection, per-bin noise weighting and line-shape-weighted combination [C-003], [C-004].

**Assessment.** Gap: no recovery test; one σR for bins with unequal averaging; signal assumed at bin centre. Discarding data only loses sensitivity and does not bias the limit.

**Claims affected.** C-01, C-03, C-04.

**What would close it.** Injection study; weighted combination of all spectra.

## Topic 5: availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A statement and, ideally, the limit curve in machine-readable form.

**Assessment.** Gap.

**Claims affected.** C-04, C-06.

**What would close it.** Release of the limit curve, gap list and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on headline numbers | departs | C-04; Topic 2 |
| P-3 | Calibration described | complies | B-06, B-07 |
| P-4 | Positive control for signal | departs | C-03 |
| P-5 | Analysis choices disclosed | complies | C-02 |
| P-6 | Processing steps described | complies | B-01; Topic 4 |
| P-7 | Conclusions matched to results | departs | C-06, D-04 |
| P-8 | Values consistent and recomputable | departs | A-02, A-04, B-05, C-07 |
| P-9 | Threshold statistics per bin | departs | C-01 |
| P-10 | Recovery efficiency measured | departs | C-03 |
| P-11 | Line shape and bin position | departs | C-03 |
| P-12 | Polarization factor matches confidence level | departs | C-05 |
| P-13 | Q, β, Veff per frequency | not enough detail to tell | A-01; Topic 1 |
| P-14 | Radiometer cost of injected noise | departs | B-03 |

## Effect on verdicts

No verdict changed.
