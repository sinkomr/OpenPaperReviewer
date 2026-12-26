# Phase 5: Methods deep-dive

## Topic 1: resonator sweeps and yield

**What the paper does.** S21 of 12 networks (Fig. 5), then LED mapping (Sec. 4.1).

**What standard practice requires.** Designed, found and usable counts with the yield definition [C-008].

**Assessment.** Gap: no counts, no frequency or depth tick values, no collision fraction. The mapping work it cites supplies counts and dark collisions [C-001].

**Claims affected.** B-01 to B-04, B-07.

**What would close it.** A per-network table and labelled axes.

## Topic 2: optical loading calibration

**What the paper does.** Blackbody with filters; power steps to 66.9 pW (one resonator 86.8 pW).

**What standard practice requires.** Temperatures, measured passbands, throughput assumption and a stray-light check; a TiN feedhorn study integrates a measured filter passband and blanks the horns [C-004].

**Assessment.** Gap: none is stated. Every NEP, Qi-versus-power and efficiency value scales with this power axis.

**Claims affected.** A-06, D-03 to D-06.

**What would close it.** The power equation, passbands, uncertainty and a blanked-horn run.

## Topic 3: NEP and efficiency

**What the paper does.** White NEP against model curves (Fig. 7).

**What standard practice requires.** A fit for η including recombination and constant noise terms, with the frequency band used stated [C-004].

**Assessment.** Gap: model not written, nothing fitted, white band not defined, no error bars. The scatter of implied η (0.34 to above 1) is systematic by resonator, which suggests per-detector differences in coupling, responsivity or power and not random noise.

**Claims affected.** D-01 to D-06.

**What would close it.** Equation, fit, uncertainties, sample of many resonators.

## Topic 4: Qi extraction and design comparison

**What the paper does.** Qi for four unidentified resonators (Fig. 8).

**What standard practice requires.** Stated fit model and several resonators per group.

**Assessment.** Gap: no fit model, design labels or scatter. Qc, needed to explain dip depths, is not reported.

**Claims affected.** C-02, C-04, C-05, E-01.

**What would close it.** Labelled, population-level distributions.

## Topic 5: conditions and availability

**What the paper does.** Reports a NIST cryostat in a stable environment.

**What standard practice requires.** Bath temperature, tone power relative to bifurcation, film Tc.

**Assessment.** Gap: none given; no data or code statement. Sound: the paper labels its results preliminary and reports its own shortfalls (Qi, Qc, the scratched network).

**Claims affected.** D-02, D-03.

**What would close it.** A settings table and a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | uncertainties stated and propagated | departs | Topics 3, 4 |
| P-3 | power calibration described | departs | Topic 2 |
| P-4 | control or null | departs | D-03, D-05 |
| P-5 | alternatives tested | departs | E-01, D-05 |
| P-6 | processing steps described | departs | Topics 3, 4 |
| P-7 | conclusions match results | departs | E-02, D-06 |
| P-8 | values beyond limits | departs | D-03 (point below η = 1) |
| P-9 | values consistent everywhere | departs | B-01 |
| P-10 | figures readable and as described | departs | Fig. 5 ticks; C-02; no repeated panels seen |
| P-11 | independent units and selection | departs | A-05, C-04 |
| P-12 | efficiency obtained by fit | departs | Topic 3 |
| P-13 | yield denominator stated | departs | Topic 1 |
| P-14 | noise separated by source | departs | D-02 |

## Effect on verdicts

No verdict changed.
