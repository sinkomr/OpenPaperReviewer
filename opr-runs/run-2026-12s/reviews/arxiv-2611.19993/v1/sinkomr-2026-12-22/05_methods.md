# Phase 5: Methods deep-dive

## Topic 1: Magnetometry and AC susceptibility

**What the paper does.** DC extraction magnetization, numerical dM/dH, AC at 120 Hz and 0.5 mT, ZFC then full reversal in 1 mT steps, α from −40° to 95° (II.A).

**What standard practice requires.** Stated protocol and history, comparison of DC and AC response, stated criteria for feature positions [C-002].

**Assessment.** Sound protocol, fine angle step, both signs of angle measured. Gap: no uncertainty or criterion for the located fields, in particular the Hs2 shoulder; whether DC and AC were taken in the same sweep is not stated.

**Claims affected.** C-07, E-06.

**What would close it.** Criteria and uncertainties per field; dM/dH − Re χ plots; a sweep without AC drive.

## Topic 2: Microwave spectroscopy and field-cycling protocol

**What the paper does.** CPW S21 maps, normalised at 700 mT; 100 cycles of ±4 mT at Hcyc for α ≤ 30° (II.B).

**What standard practice requires.** Cycling window and cycle number stated [C-003, C-004] and, when angles are compared, controlled; yield depends on cycle number [C-004].

**Assessment.** With and without cycling on the same set-up is a good control. Gap: Hcyc is not tabulated and sits at a different distance from Ht2 at different angles; one cycle number; no 25° result.

**Claims affected.** D-06, E-05; bears on E-04.

**What would close it.** Window fixed relative to Ht1 and Ht2 at each angle, an Hcyc scan, and a cycle-number series with fitted line areas.

## Topic 3: Field and angle calibration

**What the paper does.** Laue orientation; an angle offset of 2–3° estimated from ±α; a 15 mT high-angle shift in the vector magnet assigned to remanence.

**What standard practice requires.** A field and alignment check independent of the sample.

**Assessment.** The angular estimate is sound for magnetometry. Gap: no field calibration or angle uncertainty for the microwave set-up.

**Claims affected.** A-03, D-07, D-08.

**What would close it.** Resonance standard at several angles.

## Topic 4: Sample and shape

**What the paper does.** One cuboid, about equal edges, no demagnetisation correction, rotation in one plane.

**What standard practice requires.** Attention to shape effects, which are strong for these signatures [C-002].

**Assessment.** Using one crystal for both techniques aids comparison. Internal-field non-uniformity changes with angle in a cuboid; the paper says so and limits its conclusions.

**Claims affected.** E-11.

**What would close it.** A spherical sample.

## Topic 5: Data availability and processing

**What the paper does.** Describes normalisation and numerical derivative; no data or code availability statement.

**What standard practice requires.** A statement of where data can be obtained.

**Assessment.** Gap: no statement; the ZFC sweeps are not shown.

**Claims affected.** B-03.

**What would close it.** Deposit of M(H), χ(H) and S21 data with the field-extraction script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties on fields, angles | departs | A-03; Topic 1 |
| P-3 | Field calibration and alignment | departs | D-08; Topic 3 |
| P-4 | Signature-absent control | complies | D-02; Topic 2 |
| P-5 | Alternatives for lost signature | departs | D-06, E-06 |
| P-6 | Processing described | not enough detail to tell | C-07; Topic 1 |
| P-7 | Two kinds of measurement | complies | E-02, E-05 |
| P-8 | Conclusions match results | complies | E-02, E-03, E-04 |
| P-9 | Values agree across paper | departs | C-10 |
| P-10 | Separate panels, separate data | complies | Figs. 1, 4, 5 show distinct traces; Fig. 4(a) repeats Fig. 3(b), same 0° condition |
| P-11 | Samples and repeats stated | departs | E-11; Topic 4 |
| P-12 | Cycling window placed alike | departs | D-06; Topic 2 |
| P-13 | Cycle-number dependence considered | departs | D-05, E-04 |
| P-14 | Excitation geometry stated | complies | A-02 |
| P-15 | Shape and demagnetisation | complies | B-02; Topic 4 |

## Effect on verdicts

No verdict changed.
