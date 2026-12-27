# Phase 5: Methods deep-dive

## Topic 1: Charge-stability mapping and identification of the double dot

**What the paper does.** Zero-bias G(V_G1, V_G2) maps, two slope families, anticrossings (Figs. 2c, 3a).

**What standard practice requires.** Anticrossings and two slopes for coupled dots; triple-point conductance or charge sensing to establish a series arrangement [C-001].

**Assessment.** Sound for coupled dots; gap for the series geometry.

**Claims affected.** B-01, C-01.

**What would close it.** Line intensities compared with a model whose lead couplings are stated; charge sensing.

## Topic 2: Magnetospectroscopy and the pairing field

**What the paper does.** Lorentzian fits of peak positions against field, linear extrapolation to zero splitting, weighted averages (S5).

**What standard practice requires.** The same extrapolation [C-004], with scatter consistent with the quoted errors and per-dot values.

**Assessment.** Splitting itself is clear. Gap: B_P scatters from -0.9 to 2 T, QD2 values differ from QD1, and one common value is quoted. No fit window is stated.

**Claims affected.** B-06, B-07, D-04.

**What would close it.** Per-resonance table with reduced chi-square and stated field window.

## Topic 3: Line-shape analysis and the null result on W and t_SO

**What the paper does.** Lorentzian widths and an overlap estimate (S7, Table I).

**What standard practice requires.** A detection limit for a null result.

**Assessment.** S7 is candid that no upper bound follows; the text then concludes both are negligible. Table I gives A in units of 2e²/h while Fig. 3f is in e²/h.

**Claims affected.** C-04, C-07, C-08, E-03, E-04.

**What would close it.** Forward fit of the maps with W and t_SO free.

## Topic 4: Transport simulation

**What the paper does.** Two-site Anderson model, QmeQ Pauli master equation, Table III.

**What standard practice requires.** Second-order or strong-coupling treatment at a negative-U degeneracy [C-002, C-003, C-004]; widths comparable to data.

**Assessment.** Positions are reproduced and the Hamiltonian and parameters are stated (sound). Gap: no pair tunneling; Γ = 0.12 µeV against widths of order 200 µeV; which leads couple to which dot is not stated. Widths far above 3.5 k_BT (6-12 µeV at 20-40 mK) suggest lifetime or noise broadening, so a weak-coupling picture is doubtful; this last point is the review's judgement and is not verified against a source.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Fit Γ and temperature; use a method that contains two-electron processes.

## Topic 5: Closed-form relations used for extraction

**What the paper does.** S6 gives splittings in U, W, t, t_SO.

**Assessment.** The zero-field expression is confirmed by exact diagonalization (C-02). In the (0,2)-(1,1) expression the t_SO coefficient is 2, not 2√2 (C-09). One- and three-electron states hybridized by t move the degeneracy and, for W ≠ 0, reduce the splitting below W (C-03); for W = 0 the t dependence at the renormalized point is under 10 µeV.

**Claims affected.** C-03, C-04, C-09.

**What would close it.** Use the numerical spectrum in the fit.

## Topic 6: Consistency, replication and availability

**What the paper does.** One double-gate device; lever arms from diamonds and from the B = 0 fit; no data or code repository.

**Assessment.** Lever arms from the two methods differ by 4% (α11), about 20% (α12, α22) and about 60% (α21); the paper calls them consistent, and the µeV uncertainties do not include this difference. Table III uses α12 = 10 where S5 gives 9.6. Raw data and code are not deposited.

**Claims affected.** C-05, C-07.

**What would close it.** Deposit maps, field sweeps and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code deposited | departs | Topic 6 |
| P-2 | values and units agree | departs | B-03, D-05, E-01, E-02; Topic 3 |
| P-3 | derived numbers recompute | departs | C-03, C-09, E-01 |
| P-4 | alternatives tested | departs | C-01, C-04 |
| P-5 | conclusions match results | departs | C-08, E-03, E-05 |
| P-6 | processing stated and robust | not enough detail to tell | Topic 2 |
| P-7 | device count and scatter | departs | B-06; Topic 6 |
| P-8 | uncertainties propagated | departs | B-07, C-05; Topic 6 |
| P-9 | series coupling shown | departs | C-01; Topic 1 |
| P-10 | pair tunneling in model | departs | D-01, D-02; Topic 4 |
| P-11 | couplings against linewidth | departs | C-04; Topic 3 |
| P-12 | widths against k_BT and Γ | departs | D-01; Topic 4 |

## Effect on verdicts

No verdict changed.
