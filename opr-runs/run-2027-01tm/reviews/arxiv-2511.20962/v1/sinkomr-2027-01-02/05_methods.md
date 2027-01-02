# Phase 5: Methods deep-dive

## Topic 1: Nernst measurement and normalisation

**What the paper does.** Transverse voltage at 2 kOe with 10 K applied, quoted as nV mm⁻¹ K⁻¹ (Figs. 2–4); method by citation [55, 56].

**What standard practice requires.** A coefficient needs the field in the material divided by the gradient in the material, Qxy = −Ey/∂xT [C-001]. The cited setup states the sample dimensions and defines ∇T as a temperature difference [C-010].

**Assessment.** Gap. The plotted quantity lacks the factor l_z (length over which the 10 K falls). Sample, substrate and probe dimensions and the film temperature are not given. Sound: field-reversible hysteretic loops show a magnetic transverse signal.

**Claims affected.** C-05, C-06, C-09, E-03

**What would close it.** Dimensions, on-sample thermometry or a calibration film, and the definition of T.

## Topic 2: Field range and anomalous-part extraction

**What the paper does.** ±2 kOe loops; temperature sweep at 2 kOe.

**What standard practice requires.** The anomalous term is taken from saturated, field-odd data extrapolated to H = 0 [C-001]; SrRuO3 has large anisotropy [C-004].

**Assessment.** Gap. Film loops at 100 K and 55 K are unsaturated minor loops. Whether V was antisymmetrised and an ordinary or linear term removed is not stated.

**Claims affected.** C-09, D-01, D-06, D-07, D-08

**What would close it.** Fields of several tesla, or at least above closure, at every temperature.

## Topic 3: Sample preparation and structure

**What the paper does.** PLD films and a sintered pellet; XRD by citation [37].

**What standard practice requires.** Diffraction and reciprocal-space maps on the measured films.

**Assessment.** Gap. No structural data; the cited XRD is of 40 nm films [C-002]; XRR is mentioned only in the acknowledgements.

**Claims affected.** A-01, A-02, A-03, A-04, A-05, E-04

**What would close it.** XRD, XRR and reciprocal-space maps of the two films; growth conditions.

## Topic 4: Magnetometry

**What the paper does.** M(T) ZFC/FC at 2 kOe in plane (Fig. 1) and M(H) (Fig. 4).

**What standard practice requires.** Anisotropy needs at least two field directions; substrate background subtraction and remanent field should be stated.

**Assessment.** Partly sound: transitions are visible. Gap: one direction, no subtraction procedure, slab and films in different units, orientation of M(H) not stated.

**Claims affected.** B-06, B-07, D-10, E-01

**What would close it.** Out-of-plane and in-plane M(H) to high field in one unit.

## Topic 5: Mechanism analysis

**What the paper does.** Compares the shape of V(H) with M(H).

**What standard practice requires.** Decomposition of αxy or σxy against σxx [C-001, C-017].

**Assessment.** Gap. Loop overlap cannot separate intrinsic, side-jump and skew terms; no Hall or Seebeck data are shown.

**Claims affected.** D-02, D-04, D-05, D-07, D-08

**What would close it.** ρxx, ρxy, Sxx and Sxy on the same samples.

## Topic 6: Samples, replication and uncertainty

**What the paper does.** One slab and one film of each thickness; no error bars.

**What standard practice requires.** Stated number of samples and uncertainties.

**Assessment.** Gap. Differences between samples cannot be attributed to thickness, substrate or anisotropy with one of each. Sharp features are well above point scatter.

**Claims affected.** C-05, E-03, E-04

**What would close it.** Repeat samples, a thickness series, uncertainties.

## Topic 7: Availability

**What the paper does.** No data or code statement; no supplement.

**What standard practice requires.** Data for the main results in a repository.

**Assessment.** Gap.

**Claims affected.** none directly

**What would close it.** Deposit raw V(T,H), M and ρ with sample dimensions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis detail | departs | Topics 1, 2 |
| P-3 | uncertainties stated | departs | B-02, Topic 6 |
| P-4 | uncertainty propagated | departs | B-02, Topic 6 |
| P-5 | calibration described | departs | Topics 1, 4 |
| P-6 | control measurement | not enough detail to tell | C-01, Topic 1 |
| P-7 | alternatives measured | departs | D-08, E-01 |
| P-8 | processing described | departs | B-07, Topic 2 |
| P-9 | raw data shown | departs | D-08 (normalised loops; Fig. 3 gives voltages) |
| P-10 | robust to processing | not enough detail to tell | D-03, Topic 2 |
| P-11 | tier-3 evidence | departs | D-07, D-08 |
| P-12 | independent measurements | departs | E-01 |
| P-13 | conclusions match results | departs | E-01, E-03, E-04, E-05 |
| P-14 | values beyond limits | departs | A-04, B-03 |
| P-15 | samples and values consistent | departs | B-05, C-06 |
| P-16 | derived numbers recomputable | departs | A-05, C-06 |
| P-17 | figures match text | departs | C-02, C-03, C-04 |
| P-18 | panels show separate data | complies | no duplicated traces seen in Figs. 3, 4 |
| P-19 | sample number stated | departs | Topic 6 |
| P-20 | display choices disclosed | not enough detail to tell | D-03: why 145 K and 55 K is not said |
| P-21 | scatter fits measurement | complies | Figs. 1–4 show plausible noise |
| P-22 | coefficient normalised to gradient | departs | C-05, Topic 1 |
| P-23 | anomalous part isolated | departs | C-09, Topic 2 |
| P-24 | mechanism from transport scaling | departs | D-04, D-05 |
| P-25 | structure of measured films | departs | A-02 to A-04 |
| P-26 | two field directions | departs | D-10, E-01 |

## Effect on verdicts

No verdict changed.
