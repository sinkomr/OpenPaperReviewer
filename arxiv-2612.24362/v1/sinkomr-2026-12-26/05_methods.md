# Phase 5: Methods deep-dive

## Topic 1: Device statistics, selection and replication

**What the paper does.** 135 devices per encapsulated recipe and 60 unencapsulated; devices failing on/off > 4, Rsh < 10 kΩ or leakage < 100 nA are excluded (p. 3–4). Accepted counts: VDirac 133/110/108 (E1–E3), 53 (none); hysteresis 131/93/87; mobility sets 27/20/22.

**What standard practice requires.** Exclusion rules with counts per condition, the independent unit of replication, and yield by condition; the authors' earlier paper reports yield per run [C-001].

**Assessment.** Gap. The rules are stated in advance form (a strength), but counts per rule, the reason for the smaller hysteresis sets, the mobility unit, and the number of chips are not given. Seeded recipes lose far more devices.

**Claims affected.** A-02, B-04, C-02, D-04, D-06.

**What would close it.** A yield table per recipe and criterion; uncut distributions; chip identities and at least a few chips per recipe.

## Topic 2: Transfer and hysteresis measurement

**What the paper does.** VDS = 100 mV, VGS −2 to 5 V, forward and backward sweeps (p. 3–4).

**What standard practice requires.** Sweep rate, range, start point, dwell and ambient, because hysteresis depends on them [C-006].

**Assessment.** Gap. None of rate, ambient, or the direction used for VDirac is stated. Sound: same nominal bias and a large number of devices; raw curves are overlaid (Fig. 2a–d).

**Claims affected.** B-03, C-01, C-02.

**What would close it.** State the protocol; show that the E1–E3 ordering holds at a second sweep rate.

## Topic 3: Gated TLM, capacitance and mobility

**What the paper does.** Rsh and Rc from Rtotal against L at each VGSO; n from the integral of measured Cg; µ at |n| = 1e12 cm-2 (p. 4). SEM-based dimension offsets are applied.

**What standard practice requires.** Report Cg, check µ against n and residual density, and give fit uncertainties [C-001, C-002].

**Assessment.** Method sound in kind: gated TLM removes contact resistance and measured capacitance is preferable to a parallel-plate estimate. Gaps: no Cg value or curve for any recipe; Eq. (3) lacks e; no Rc, fit uncertainty or µ(n); n0 ignored; the chosen density lies near the resistance peak (rough estimate in A-07).

**Claims affected.** A-05, A-06, A-07, D-02, D-04, D-06.

**What would close it.** Cg(V) for each recipe; µ(n) curves; Rc and fit residuals.

## Topic 4: Controls and materials characterisation

**What the paper does.** Direct ALD (E1) is the control for seeding; E2 the control for annealing; unencapsulated devices for VDirac.

**What standard practice requires.** Baselines for every quantity claimed to be preserved or improved, and a check that films are continuous.

**Assessment.** Partly sound: the three-recipe design is informative. Gaps: no unencapsulated mobility or hysteresis; no AFM, TEM or Raman of E1–E3; no ageing or bias stress.

**Claims affected.** B-05, D-05, D-08, E-02.

**What would close it.** Unencapsulated baseline; film imaging; Raman before and after Al deposition; repeat measurements.

## Topic 5: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results or a reason.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit the transfer curves, capacitance data and device table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Consistency across sections | departs | D-03, D-06, E-03 |
| P-4 | Equations and numbers recompute | departs | A-06 (Eq. 3); other numbers agree |
| P-5 | Figures show what text says | departs | B-06, C-04 |
| P-6 | Panels show different data | complies | Figs. 2–5 show distinct data by inspection |
| P-7 | Null or baseline comparison | departs | D-08 |
| P-8 | Randomisation or blinding | not enough detail to tell | A-01 |
| P-9 | Alternatives measured | departs | D-04, D-05 |
| P-10 | Independent lines of evidence | departs | B-05, D-05, E-02 |
| P-11 | Conclusions match results | departs | D-06, E-02, E-03 |
| P-12 | Values beyond limits | complies | D-07; values are moderate |
| P-13 | Processing steps stated | not enough detail to tell | Topics 2, 3 |
| P-14 | Raw data | departs | raw curves overlaid for Fig. 2 only |
| P-15 | Robust to processing choices | departs | A-07, Topic 1 |
| P-16 | Unit of replication | departs | Topic 1 |
| P-17 | Effect sizes with uncertainty | departs | D-02; SDs given, no difference uncertainties |
| P-18 | Exclusions and examples disclosed | departs | A-02, C-04 |
| P-19 | Scatter fits measurement | complies | no scatter implausibly small for the method; E1 hysteresis is two-clustered (C-01) |
| P-20 | Derived uncertainties | departs | D-02 |
| P-21 | Calibration described | not enough detail to tell | A-05 |
| P-22 | Sweep protocol stated | departs | Topic 2 |
| P-23 | Capacitance per condition reported | departs | A-05 |
| P-24 | Residual density handled | departs | A-07 |
| P-25 | Yield per condition | departs | Topic 1 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 later changed some; see 07_verification.md).
