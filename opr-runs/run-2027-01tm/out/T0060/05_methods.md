# Methods deep-dive

## Topic 1: Transport and phase mapping

**What the paper does.** One dual-graphite-gated Hall bar; lock-in at 1 nA; symmetrized Rxx, Rxy (p.11).

**What standard practice requires.** Filtering, low excitation, field symmetrization; capacitance calibration; replication.

**Assessment.** Sound measurement practice. Gap: capacitances, hBN thickness, offset determination and electron temperature are not given, and only one device is shown.

**Claims affected.** D-01.

**What would close it.** Report calibration and a second device.

## Topic 2: Quantum-oscillation fermiology

**What the paper does.** FFT of Rxx(1/B) normalized to fv (Figs. 3a,b, ED Fig. 2).

**Assessment.** Sound: the counting rules fv = 1 and fv1 − fv2 = 1 are met at several D. Gap: the windows are above 1.3 T, and near the superconductors the assignment rests on continuity in B.

**Claims affected.** A-01, C-02.

**What would close it.** Low-field oscillations or a thermodynamic probe near the domes.

## Topic 3: Effective mass

**What the paper does.** LK fits of single peak-to-valley amplitudes in n-sweeps at 4 T after a shifted 4 K background (ED Fig. 3).

**Assessment.** Fits and uncertainties are shown. Gaps: one field only; finite-density quantity; CQM/CQM′ labels disagree between panels.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** m*(B) at fixed (n, D) and consistent labels.

## Topic 4: Superconductivity criteria and field response

**What the paper does.** Tc and Bc from single traces (Fig. 3e,f); dV/dI and hysteresis (ED Figs. 6, 8).

**Assessment.** Zero resistance, critical current and hysteresis are well documented. Gaps: no Tc or Bc criterion, no BKT or coherence-length analysis, one point per dome, no treatment of vortex depairing.

**Claims affected.** C-03, C-04, D-01, D-02.

**What would close it.** Stated criteria, Bc(T) slopes and dome-wide maps of Bc/Tc.

## Topic 5: Pairing calculation

**What the paper does.** Static RPA, one flavour, linearized gap equation, orbital-Zeeman field only (Eqs. 1–11).

**Assessment.** The band model is reproducible from the text (reviewer's diagonalization matches the described flattening and inversion). Gaps: model points differ from the measured domes; one εr and gate distance; no convergence test; no code.

**Reviewer's calculation.** 10×10 matrix of Eq. (1) at the stated parameters on a 241×241 mesh, |kx|, |ky| ≤ 0.6 nm⁻¹, single particle, B = 0. E(K) − Emin = 0, 0, 1.4, 4.2 meV at Δ = 115, 135, 150, 170 meV; density filled to E(K) = 0.42e12 at 150 meV and 1.22e12 at 170 meV; density within 1 meV of the minimum at 135 meV is 0.60e12. E(K) filling is not the topology change, because the hump is broad and trigonally warped: counting holes in the Fermi sea at n = 0.975e12 gives three small holes from about 145 meV and one annular hole by about 162 meV, with E_F − Emin ≈ 1.7–3.0 meV.

**Claims affected.** B-02, D-03, D-04, D-05.

**What would close it.** Runs at the measured (n, D), parameter sweeps, Chern numbers, released code.

## Topic 6: Availability

**What the paper does.** Data on request (p.14); no code statement.

**Assessment.** Gap: neither data nor code can be checked.

**Claims affected.** None directly.

**What would close it.** Deposit of source data and gap-equation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties and criteria stated | departs | C-03, C-04 |
| P-3 | calibrations described | departs | Topic 1 |
| P-4 | comparison without the effect | not enough detail to tell | D-01, E-02 |
| P-5 | alternatives tested by measurement | departs | D-02, E-06 |
| P-6 | processing described and robust | not enough detail to tell | Topics 2, 3 |
| P-7 | evidence matches claim size | departs | D-01, E-06 |
| P-8 | values and labels agree | departs | B-03, D-03 |
| P-9 | separate panels, separate data | complies | no repeated panel seen on inspection |
| P-10 | independent devices and points | departs | D-01 |
| P-11 | choice of representative points | not enough detail to tell | C-03 |
| P-12 | fermiology where superconductivity lives | departs | C-02 |
| P-13 | mass-fit assumptions checked | not enough detail to tell | B-01 |
| P-14 | Tc criterion | departs | C-03, C-05 |
| P-15 | uniform Bc criterion, vortex depairing | departs | C-04, D-02 |
| P-16 | calculation at measured densities, sensitivity | departs | D-03 |
| P-17 | topological invariant computed | departs | D-05 |

## Effect on verdicts

No verdict changed.
