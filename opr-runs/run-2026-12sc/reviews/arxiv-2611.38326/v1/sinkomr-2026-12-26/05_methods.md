# Phase 5: Methods deep-dive

## Topic 1: Q0 measurement

**What the paper does.** Pulsed self-excited loop, decay time fit, Q0 = ωτL(1+β1+β2), with β1 ≈ 25 at 1.5 K (p. 2–3).

**What standard practice requires.** Coupling near unity or an explicit propagation of the coupling-factor error, which grows with β [C-007].

**Assessment.** Gap. Sound: three fluxgates and an active coil limit ambient field; five temperature sweeps are shown with error bars. Missing: calibration, the basis of the bars, repeat cooldowns.

**Claims affected.** A-01, A-07, E-04.

**What would close it.** A measurement with β1 near 1, or a stated calibration and uncertainty budget.

## Topic 2: Samples and replication

**What the paper does.** Two cavities, sequential treatments, one curve per treatment.

**What standard practice requires.** Stating the number of cooldowns and cavities behind each value.

**Assessment.** Gap for recipe comparisons; adequate for existence of a high-Q cavity. Curve 3 is about four times below curve 2 on the same cavity, so treatment-to-treatment or cooldown-to-cooldown variation is large.

**Claims affected.** A-05, A-09.

**What would close it.** Repeat cooldowns of the best state.

## Topic 3: RF loss model with magnet

**What the paper does.** FEM with field-dependent surface resistance and a normal-metal magnet (p. 3–4).

**What standard practice requires.** Stated inputs, mesh convergence, sensitivity to uncertain inputs.

**Assessment.** Loss budget is internally consistent (B-04 recomputes). Gap: no convergence or sensitivity study; α is used far outside its measured field range [C-003]; magnet coating unstated; the surface-normal or total field entering αB is not stated.

**Claims affected.** B-01, B-03, B-05.

**What would close it.** Sensitivity table for α and magnet surface resistance; a room-temperature bead-pull style check of frequency against magnet height.

## Topic 4: Levitation model

**What the paper does.** Frozen-image potential (Eqs. 1–3), stiffness matrix, critical-state FEM (p. 4–6).

**What standard practice requires.** Half-energy for induced images [C-006]; fixed frozen moment; a validated FEM.

**Assessment.** Mode frequencies are correct and reproducible. Gap: Eq. (1) and Fig. 3b,d carry a factor of two; Eq. (3) rotates the frozen image; FEM agreement is not as stated; Jc(B) is not given [C-004]; the cited benchmark fits its parameters on a calibration test [C-005].

**Claims affected.** C-01, C-02, C-05, C-06, C-07, C-08.

**What would close it.** Corrected Fig. 3, forces from both methods, listed Jc(B).

## Topic 5: Readout and quantum-regime estimates

**What the paper does.** Eqs. (5)–(8) with Qm from [9, 10].

**What standard practice requires.** An energy balance for any element that absorbs drive power and has no thermal anchor.

**Assessment.** Arithmetic is sound except 102 W. Gap: magnet heating. Source-phase-noise limit is mentioned (p. 8), which is good.

**Claims affected.** D-05, D-06.

**What would close it.** Magnet heat balance.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for Fig. 1b and model inputs.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** A repository with raw decay traces, powers and FEM files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty on Q0 | not enough detail to tell | A-01; Topic 1 |
| P-3 | Power and coupling calibration | departs | Topic 1 |
| P-4 | Repeat or reference measurements | departs | Topic 2 |
| P-5 | Fitting and processing described | not enough detail to tell | Topic 1 |
| P-6 | Evidence proportionate to headlines | departs | C-01; E-01; E-02 |
| P-7 | Values agree and recompute | departs | C-02; C-04; D-06 |
| P-8 | Replication count | departs | Topic 2 |
| P-9 | Coupling near unity | departs | A-01 |
| P-10 | Image model against textbook | departs | C-02; C-05 |
| P-11 | Absorbed power and heating | departs | D-05 |

## Effect on verdicts

No verdict changed.
