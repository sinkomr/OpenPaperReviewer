# Phase 5: Methods deep-dive

## Topic 1: tilted AFM acquisition and projection

**What the paper does.** Park NX20, intermittent contact, 50° wedge, 4096 pixels per line, at least 32 lines (Sec. VI.C); acceptance criteria on phase and retrace (App. D); Eq. (B1) converts height to lateral position.

**What standard practice requires.** A conversion matching the tilt geometry, X = Z' sin θ for a vertical wall [C-007].

**Assessment.** The tilted scan and the listed acceptance checks are sensible. Gap: Eq. (B1) uses cos θ; no wall-angle dependence; step heights in Fig. 4a reach about 400 nm on devices 1, 2 and 4 although the film is 200 nm, and device 2 appears near 265 nm in Fig. 4c. A 200 nm step on a 50° wedge, levelled along the AFM axis, would read 200/cos 50° = 311 nm, close to devices 5-7; the paper does not say which frame Fig. 4 uses, or whether substrate etching or scale also enter.

**Claims affected.** B-03, C-01.

**What would close it.** The coded transformation, a step-height and line-edge reference, and an explanation of the step heights.

## Topic 2: probe radius and curvature

**What the paper does.** Half the mean observed radius on a sharp-protrusion sample; correction, floor, RMS curvature (Apps. B, C, E).

**What standard practice requires.** Dilation geometry: image protrusions bound the tip radius [C-006].

**Assessment.** Stating the probe as part of the measurand and publishing the floor are good practice. Gap: 10.9 nm does not follow from the stated sample radius and the observed radii, which point to different probe radii (u = 6.3 nm only partly spans them); curvature is a second derivative and no noise or cutoff test is shown.

**Claims affected.** B-04, B-05, B-07, B-08, D-02, F-03.

**What would close it.** Calibrated characterizer or blind reconstruction; Rρ against λS, radius and floor.

## Topic 3: filtering and bandwidth

**What the paper does.** ISO Gaussian S- and L-filters with explicit cutoffs (Sec. VI.C, App. H).

**What standard practice requires.** Comparisons at equal bandwidth (unverified judgement).

**Assessment.** Explicit cutoffs and the σ = 0.1874 λ relation are a strength. Gap: junctions use λC = 0.25 µm and linear parts 8 µm; Sec. III.B and VI.C swap λS; type-2 scan of Fig. 3e (10 µm) is shorter than two λC.

**Claims affected.** B-11, C-01, D-02.

**What would close it.** One table of cutoffs per structure and descriptor, applied in common where values are compared.

## Topic 4: repeatability and uncertainty

**What the paper does.** Table II, Apps. F-G, Fig. 3h with three probes.

**What standard practice requires.** Repeatability separated from reproducibility; combination shown (unverified judgement for the GUM; [C-007] shows a 15-repeat study).

**Assessment.** Recording which probe gave each point is a strength. Gap: the 4.1% figure and 15-30% total do not follow from the data and table shown; n and error bars undefined.

**Claims affected.** C-03, C-04, E-01, E-02, E-05.

**What would close it.** A designed probe × site × repeat study with a propagated budget.

## Topic 5: samples and availability

**What the paper does.** Seven qubits on two chips and type-2 resonators on sapphire (Sec. VI.A, C); data on request.

**What standard practice requires.** Consistent sample lists, shared data and code.

**Assessment.** Fabrication is described. Gap: six type-2 resonators in VI.A, five measured (devices 8-12); no code; "available upon reasonable request".

**Claims affected.** F-02.

**What would close it.** Deposit raw scans and the Python routine.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5; F-02 |
| P-2 | Uncertainty on values | departs | E-04, E-05, D-03 |
| P-3 | Corrections propagated | departs | B-03, E-05, E-07 |
| P-4 | Known-geometry reference | departs | B-04, F-03 |
| P-5 | Processing steps consistent | departs | B-11, B-07 |
| P-6 | Sensitivity to processing choices | departs | B-09, D-02, F-04 |
| P-7 | Conclusions matched to results | departs | F-02, F-03, F-04 |
| P-8 | Text and figures agree | departs | C-01, C-02, C-05, D-01, D-03 |
| P-9 | Derived numbers recomputable | departs | A-03, E-02, E-05 |
| P-10 | Sample numbers and units | not enough detail to tell | C-03, D-04 |
| P-11 | Tip dilation treatment | departs | B-04 |
| P-12 | Tilt projection trigonometry | departs | B-03 |
| P-13 | Equal bandwidth comparisons | departs | C-01, D-02 |
| P-14 | Curvature noise test | departs | D-02 |
| P-15 | Repeatability versus reproducibility | departs | E-02, C-04 |

## Effect on verdicts

No verdict changed.
