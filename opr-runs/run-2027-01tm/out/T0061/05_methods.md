# Phase 5: Methods deep-dive

## Topic 1: THz Faraday polarimetry

**What the paper does.** Field-cools at 2 T to 50 K, measures at zero field with a polarizer at ±45°, takes θF = arctan(Ey/Ex) (p. 7).

**What standard practice requires.** Antisymmetrization between opposite magnetizations, as in Ref. 22 on films of this compound [C-002].

**Assessment.** Gap: no opposite-field run, no above-Tc or bare-substrate null, no uncertainty. The sum/difference extraction itself is sound.

**Claims affected.** A-03, E-01, F-01.

**What would close it.** Repeat with −2 T cooling; show Re and Im θF above 180 K.

## Topic 2: Conductivity from transmission

**What the paper does.** Tinkham equation with a bare sapphire reference (p. 7); d = 50 nm and ns = 1.6 in a caption (p. 4).

**What standard practice requires.** The substrate index and thickness match, and the film thickness, stated and used correctly. Sapphire n⊥ ≈ 3.07 [C-005]; Ref. 22 states the same formula with the sapphire index [C-002].

**Assessment.** Gap. A time-of-flight mismatch between sample and reference substrates, and the index, are not discussed. The measured curves spread strongly above 1.5 THz.

**Claims affected.** A-02, C-01, C-02.

**What would close it.** State the inputs, substrate thicknesses, time window and repeatability.

## Topic 3: Sample

**What the paper does.** Names the compound, a 50 nm thickness and a sapphire reference only.

**What standard practice requires.** Growth, structure, dc resistivity, Hall response, Tc and magnetization, as reported for the film in Ref. 22 [C-002].

**Assessment.** Gap. Without these the difference from earlier data cannot be interpreted.

**Claims affected.** C-01, E-01, F-01.

**What would close it.** A sample section with dc σxx, σxy and M(T).

## Topic 4: The model calculation

**What the paper does.** Two-band Kubo model, three pairs, hand-chosen parameters, g unspecified.

**What standard practice requires.** Stated degeneracy, a check against the topological limit [C-001], and a stated fit with uncertainties.

**Assessment.** Mixed. Eqs. 1–4, A7, A11, A12 and A19 are correct, and I reproduced Figs. 3(b), 4, 5(b) and 6 from them, which is to the paper's credit. The reproduction needs g = 2 (no basis for spin-polarized nodes [C-003]) and µ(T). Fig. 6 omits the interband part of σxx and its frequency is not stated (about 1.2–1.3 THz by reproduction).

**Claims affected.** B-01, C-03, C-05, D-01, D-05, F-02, F-04.

**What would close it.** Publish the code; redo with g = 1; fit with confidence regions.

## Topic 5: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Access to data behind the figures, or a reason (checklist C-AVAILABILITY).

**Assessment.** Gap for the data; the model is described well enough to re-implement apart from g and the Fig. 6 frequency.

**Claims affected.** None changes verdict.

**What would close it.** A data repository with time traces.

## Numerical check used in this review

Own Python code: two-band Kubo integrals on a 1600 × 1600 grid in (k∥, kz), |k|a up to 6, three pairs, Γinter = 10 meV, Γintra = 7 + 0.034 T meV. Validation: at µ → 0 and Γinter → 0.5 meV it returns 738.8 Ω−1cm−1 for g = 1, against the analytic 739.9.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5; F-01 |
| P-2 | uncertainties and calibration | departs | C-01, E-01, F-04 |
| P-3 | null measurement | departs | A-03; Topic 1 |
| P-4 | processing described and robust | not enough detail to tell | A-04 |
| P-5 | conclusions match results | departs | D-04, F-02, F-04 |
| P-6 | internal consistency | departs | B-01, C-03 to C-06 |
| P-7 | samples, repeats, scatter | departs | C-01, E-01 |
| P-8 | magnetization antisymmetrization | departs | A-03 |
| P-9 | sample and substrate stated | departs | A-02; Topics 2, 3 |
| P-10 | topological Hall limit | departs | B-01, D-01 |
| P-11 | fit procedure and correlations | departs | D-05, F-04 |
| P-12 | curves reproducible from stated inputs | departs (needs g = 2, µ(T)) | C-03; Topic 4 |

## Effect on verdicts

No verdict changed.
