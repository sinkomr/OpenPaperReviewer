# Methods deep-dive

## Topic 1: node-impedance spectroscopy

**What the paper does.** Series 220 ohm ± 10% resistor, amplitude and phase with a generator and oscilloscope, |Z| from Eq. (5); three nodes, C3 = 33 nF, 10 nF, 1 µF (pp. 13-16).

**What standard practice requires.** A description of the drive and probe chain and its parasitics [C-002], and an ideal or simulated impedance to compare with [C-003].

**Assessment.** Sound in principle: Eq. (5) follows from the divider (Z/(Z+R) = H, so Z = R/(1/H - 1)), and node choice is well motivated. Gaps: reference-resistor value and tolerance (±10%, apparently not measured) scale every |Z|; probe capacitance, generator impedance, frequency step and drive amplitude are not given. At high frequency the points are about 10 kHz apart, which limits peak positions there.

**Claims affected.** C-04, D-04, D-09.

**What would close it.** Measured component values, the point list, probe details.

## Topic 2: circuit model and losses

**What the paper does.** Maps the lossless circuit to Heff; compares data with a tight-binding LDOS in separate panels.

**What standard practice requires.** Simulation of the circuit as built, with losses [C-003].

**Assessment.** Gap. A nodal simulation in this review (27 nodes, J = i omega C + diag[1/(R + i omega L)]) reproduces Fig. 6(c) well with R = 11 to 14 ohm and frequencies scaled by 1.04 to 1.06, so the circuit model itself is good and the experiment is largely sound. The stated 1 ohm, the term i/(omega R) and eta = 1e-8 do not fit (C-03, C-04, C-05). The DW-node trace at 33 nF does not fit (D-04).

**Claims affected.** C-03, C-04, C-05, D-04, D-09.

**What would close it.** Overlay of the simulated impedance on each trace.

Reproduction of the simulation:

```python
import numpy as np
C1, C2, L = 10e-9, 47e-9, 1e-3
def node_Z(C3, f, R):
    C = np.zeros((27, 27))
    for i in range(26):
        c = C1 if (i % 13) % 2 == 0 else C2
        C[i:i+2, i:i+2] += c * np.array([[1, -1], [-1, 1]])
    C[0, 0] += C2; C[26, 26] += C2; C[13, 13] += C3
    w = 2 * np.pi * f
    J = 1j * w * C + np.eye(27) / (R + 1j * w * L)
    return np.abs(np.diag(np.linalg.inv(J)))[[0, 7, 13]]
```

## Topic 3: controls

**What the paper does.** Varies C3 over three values; compares three nodes; compares gated and ungated ends and two chain sizes in theory.

**Assessment.** The bulk node is a useful null for gap peaks. No circuit or calculation separates topology from mirror symmetry or from an ordinary impurity state.

**Claims affected.** A-06, A-07, D-06, D-08.

**What would close it.** A circuit with unequal domain lengths, and one with uniform couplings.

## Topic 4: uncertainty and agreement

**What the paper does.** Gives part tolerances; no uncertainty on frequencies or |Z|; says peaks match.

**What standard practice requires.** Uncertainties carried into derived quantities.

**Assessment.** Gap. With independent 10% parts the frequencies can move by several percent and mirror symmetry is only approximate.

**Claims affected.** D-02, D-09.

**What would close it.** Monte Carlo over tolerances, or measured values.

## Topic 5: tight-binding calculations

**What the paper does.** Exact diagonalisation, LDOS, scattering-matrix transmission [C-004].

**Assessment.** Sound: recomputed spectra, E = 2.64 and the Fig. 7(c) frequencies agree. Some readings of them do not (A-07, A-08, B-03). t_C is not stated.

**Claims affected.** A-07, A-08, B-03.

**What would close it.** State t_C; release code.

## Topic 6: data and code

**What the paper does.** No availability statement.

**Assessment.** Gap; the traces in this review had to be digitised.

**Claims affected.** D-04, D-09.

**What would close it.** Deposit raw sweeps and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties and tolerances | departs | Topic 4 |
| P-3 | control without the effect | departs | Topic 3 |
| P-4 | alternatives tested | departs | A-06, A-07, D-06 |
| P-5 | voltage-to-impedance steps | complies | Topic 1 |
| P-6 | conclusions match results | departs | E-01 |
| P-7 | text, figures, equations agree | departs | A-08, C-01, C-03, C-05 |
| P-8 | number of measurements stated | not enough detail to tell | Topic 1 |
| P-9 | component values and resistance | departs | C-04 |
| P-10 | simulated impedance compared | departs | Topic 2 |
| P-11 | drive and probe chain | not enough detail to tell | Topic 1 |
| P-12 | peaks move with C3 | departs | D-04 (one trace) |
| P-13 | absent without topology | departs | A-07, D-06 |

## Effect on verdicts

No verdict changed.
