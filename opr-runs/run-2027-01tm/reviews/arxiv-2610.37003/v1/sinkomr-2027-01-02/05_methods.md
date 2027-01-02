# Methods deep-dive

## Topic 1: Device and samples

**What the paper does.** CVT crystals; a FIB lamella about 20 × 10 × 1 µm on Au/Ti pads on Si (p.13-14). Magnetization is from bulk crystals.

**What standard practice requires.** A statement of how many devices and field cycles, and their reproducibility.

**Assessment.** Gap: the number of devices is not stated, and main-text figures are consistent with one.

**Claims affected.** B-04, E-01.

**What would close it.** A second lamella, ideally with the opposite crystal chirality or a different geometry.

## Topic 2: Second-harmonic measurement and controls

**What the paper does.** 111 Hz current, lock-in at 1ω and 2ω with a π/2 phase (p.13-14); linearity in j0 (Fig. 3A); temperature selectivity (Fig. 3D).

**What standard practice requires.** Separation of thermal second-harmonic voltages, which can share the parity of the signal, and null or control measurements [C-005].

**Assessment.** Sound in part: linearity, the domain parity and the disappearance above TN2 are shown and are strong. Gap: no frequency dependence, second contact pair, orthogonal current direction or heating check in the main text. The dissipated power is small (about 2e-8 W, estimate in B-02), An order-odd Seebeck voltage along z is excluded by 32' symmetry in an ideal crystal; a transverse anomalous Nernst voltage picked up by offset contacts is not, and would need a coefficient of at least about 0.1 to 10 µV/K (offset comparable to the thickness; depends on the assumed heat sinking). This limits but does not exclude it.

**Claims affected.** B-02, B-04, D-03.

**What would close it.** Frequency and contact-pair dependence; a heater-driven measurement of the order-odd transverse Nernst voltage.

## Topic 3: Data processing

**What the paper does.** Anti-symmetrization in B, separately for |B|-increasing and |B|-decreasing branches (p.14).

**What standard practice requires.** Raw data for the headline result alongside the processed version.

**Assessment.** Procedure is stated clearly. Gap: no raw trace, so the size of the removed even part relative to the 2 nΩ cm signal is unknown; the remanent values of the two domains are symmetric by construction.

**Claims affected.** B-02.

**What would close it.** Raw loops in the supplement.

## Topic 4: Uncertainty and presentation

**What the paper does.** Error bars on Fig. 3A, D; none on γ/ρ0; Fig. 3B curves offset vertically.

**Assessment.** Gap: error bars are undefined, offsets in Fig. 3B are not stated, j0 for Figs. 2 and 3B-D is not given, γ/ρ0 has no uncertainty or temperature, and the TN1 marker in Fig. 3D disagrees with the text.

**Claims affected.** B-08, C-01.

**What would close it.** Define bars and conventions; correct the marker.

## Topic 5: Electronic-structure calculation

**What the paper does.** VASP-PBE with and without SOC on a 2 × 2 cell; U = 0 in the figure labels (p.14, Fig. 4).

**Assessment.** Sound for the qualitative band asymmetry. Gap: no moment size, no statement on U in Methods, no nonlinear-conductivity calculation.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** σzzz with and without SOC, compared with experiment.

## Topic 6: Availability

Data are "available from the corresponding authors on reasonable request"; no code or input files; the supplement referred to was not supplied with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter versus noise | complies | B-04, B-07 |
| P-2 | Error bars and uncertainties | departs | Topic 4 |
| P-3 | Devices and replication | departs | Topic 1 |
| P-4 | Evidence for tier-3 claims | departs | D-03, E-01 |
| P-5 | Derived numbers recompute | complies | C-01 |
| P-6 | Thermal second-harmonic artefacts | not enough detail to tell | B-02, Topic 2 |
| P-7 | Control geometries and nulls | departs | Topic 2 |
| P-8 | Separation from magnetization | complies | C-04 |
| P-9 | Symmetry selection | complies | C-05, A-04 |
| P-10 | DFT inputs and coefficient | departs | Topic 5 |
| P-11 | Like-for-like comparison | departs | C-03, E-03 |
| P-12 | Benchmarks exceeded addressed | departs | C-03 |
| P-13 | Citations under stated conditions | departs | A-03, C-02 |
| P-14 | Processing and raw data | departs | Topic 3 |
| P-15 | Internal consistency | departs | A-05, B-06, B-08 |
| P-16 | Data and code availability | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
