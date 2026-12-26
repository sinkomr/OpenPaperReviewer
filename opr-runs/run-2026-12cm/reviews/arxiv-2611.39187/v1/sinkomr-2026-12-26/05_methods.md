# Phase 5: Methods deep-dive

## Topic 1: conospherical indentation

**What the paper does.** Load-controlled NanoTest, Rockwell conosphere of nominal R = 10 µm, five loads, ten indents each, 10 s segments (p. 5). All curves are plotted (Figs. 4–7).

**What standard practice requires.** Area function or radius verification, frame compliance, thermal drift and contact-point procedure (ISO 14577 practice; from recollection, unverified [C-008]; Oliver–Pharr analysis [C-009, record only]).

**Assessment.** Sound: full curves shown, load series spanning a factor of 20. Gap: none of the calibrations is reported. The tip stops being spherical at h = R(1 − sin 60°) = 10 µm × 0.134 = 1.34 µm, assuming a 120° cone and the nominal radius; 250 and 500 mN depths exceed it.

**Claims affected.** B-03, B-04, D-06.

**What would close it.** Report calibrations; image the tip; run a homogeneous reference.

## Topic 2: confocal depth and thermal recovery

**What the paper does.** Same imprints measured twice before annealing and once after; depth from two cross-sections (p. 6, p. 19).

**What standard practice requires.** A null repeat, a depth noise floor, and validation against an independent method.

**Assessment.** Sound: following the same imprints through annealing, the four-month repeat and the roughness control are good design. Gap: no noise floor; validation on one sample; Fig. 9 conflicts with the curves for sample 2; "~100 %" entries are below-detection results written as values.

**Claims affected.** C-01, C-04, C-06, C-09.

**What would close it.** Per-indent depth table, noise floor, AFM of shallow imprints.

## Topic 3: composition, phases and transformation

**What the paper does.** Semi-quantitative XRD, DSC, EDX in TEM.

**What standard practice requires.** Rietveld or reference-intensity method stated, with fit and uncertainties, and a composition check.

**Assessment.** Gap: see A-06 and A-03. The DSC heating and cooling curves are shown, which is good practice; Fig. 2b has an unlabelled black curve.

**Claims affected.** A-03, A-04, A-06, D-02, D-05, E-03.

**What would close it.** Rietveld fits, bulk chemistry including oxygen, XRD of the indented faces.

## Topic 4: porosity and local probes

**What the paper does.** Image-analysis porosity on cross-sections; EBSD (sample 2); HSNI maps (samples 1–3); TEM (samples 1, 2).

**What standard practice requires.** Sampling stated; local probes co-located with the measurements they are used to explain.

**Assessment.** Gap: probes are not co-located with the indents analysed, and not all samples are covered. Porosity is measured on cross-sections while indents are on a polished face of unstated depth.

**Claims affected.** A-01, B-03, E-01 to E-07, D-04.

**What would close it.** Per-indent site characterisation; porosity on the indented face.

## Topic 5: replication and statistics

**What the paper does.** One deposit per spray condition; 10 indents per load; ± values not defined; no tests.

**What standard practice requires.** Replicate deposits for claims about spray conditions or composition; defined uncertainties [C-010].

**Assessment.** Sound: n = 10 per load is stated and the outlier is disclosed in text. Gap: the unit of replication for cross-deposit statements is one.

**Claims affected.** D-01, D-02, D-04, D-05.

**What would close it.** Repeat sprays; report intervals.

## Topic 6: consistency and data availability

**What the paper does.** Tables 4–6, Figs. 4–9, Zenodo DOI (p. 29).

**Assessment.** Gap: several sentences conflict with Table 5; Fig. 9 conflicts with Table 6 for sample 2; Fig. 6c omits a reported curve; the Zenodo record is restricted [C-011].

**Claims affected.** B-05, B-07 to B-09, B-12, C-04, C-06, F-02.

**What would close it.** Open the data; regenerate figures and text from it.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs (restricted) | F-02; Topic 6 |
| P-2 | analysis repeatable | departs | Topics 1, 3; A-05 |
| P-3 | consistent values | departs | B-05, C-04 |
| P-4 | numbers recompute | departs in places | B-07, B-08, C-06 |
| P-5 | figures match text | departs | B-12, C-04, E-06 |
| P-6 | null comparison | not enough detail to tell for scatter; complies for ageing | B-03, C-07 |
| P-7 | alternatives tested | departs | B-03, D-05, D-06 |
| P-8 | conclusions match results | departs | B-05, D-01, D-04 |
| P-9 | independent evidence | departs for heterogeneity link | B-03 |
| P-10 | processing and raw data | not enough detail to tell | Topic 2 |
| P-11 | replication | departs | Topic 5 |
| P-12 | exclusions and choices | complies for outlier and EBSD choice (stated); departs for Fig. 6c | B-12, E-01 |
| P-13 | scatter against capability | not enough detail to tell | B-04 |
| P-14 | uncertainties defined | departs | Topic 5 |
| P-15 | calibration | departs | Topics 1, 2 |
| P-16 | tip geometry and depth range | departs | D-06; Topic 1 |
| P-17 | depth against roughness | departs | C-01, C-09 |
| P-18 | representative strain | departs | D-06 |
| P-19 | XRD method and mass balance | departs | A-06 |

## Effect on verdicts

No verdict changed.
