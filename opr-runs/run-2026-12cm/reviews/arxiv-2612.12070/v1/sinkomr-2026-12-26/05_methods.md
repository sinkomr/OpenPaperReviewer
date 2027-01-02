# Methods deep-dive

## Topic 1: MIM inversion to c_q and σxx

**What the paper does.** Axisymmetric FEA library of Re and Im against σxx, c_q and height; one gain and one Im offset fixed from the bare substrate and from graphene at B = 0, V_G = 1 V; upper limits from the Re noise band (S3.3, p. S10).

**What standard practice requires.** A stated calibration with its uncertainty and a test on a state of known impedance; for c_q, agreement with capacitance or static measurements [C-001; C-002].

**Assessment.** Gap. The procedure is described well and the detection limits are stated, which is sound. s, b_Im and their uncertainties are not quoted; no state of known c_q is inverted; the fitted c_q conflicts with capacitance data; the map is ill-conditioned at large c_q, as S3.3 itself notes.

**Claims affected.** A-03, B-01, B-02, E-01.

**What would close it.** Quote s and b_Im; propagate them; validate against capacitance on the same device.

## Topic 2: Gap extraction

**What the paper does.** dμ/dV_G = e c_b/(c_b + c_q), integrated above a background; on integer plateaus c_q is set to the detection limit (S4).

**What standard practice requires.** A static or equilibrated determination of μ, and a check of the sum of steps against the known Landau-level spectrum [C-001; C-002].

**Assessment.** Gap. The formula is the standard one, and the windows, background and the variations used for error bars are stated, so the numbers can be reproduced. They are then plateau widths times 0.71 eV/V. μ(ν) is not consistent with the paper's own Δ±2. c_b is not quoted: nominal 30 nm hBN gives 0.103 µF/cm², Fig. 2f implies about 0.12, and the plateau positions with physical μ about 0.08.

**Claims affected.** B-02, B-03, C-03, C-04.

**What would close it.** Static μ measurement, or gate-capacitance data on the same stack.

## Topic 3: Polarizability calibration

**What the paper does.** FEA with graphene's in-plane permittivity varied; offset over the off-flake substrate inverted through this curve (S6, Fig. 3a).

**What standard practice requires.** A reference that differs from the measured region only by the effect claimed.

**Assessment.** Gap. Error bars for noise are shown, which is sound, but calibration, tip height and reference-offset uncertainty are not included.

**Claims affected.** C-02 to C-06.

**What would close it.** Field sweeps on fixed pixels; several references; full uncertainty budget.

## Topic 4: Edge measurement and simulation

**What the paper does.** Line cuts across a natural edge at several f and B; 3D FEA at fixed 10 nm gap (S9).

**What standard practice requires.** The simulation should compute the quantity measured (the tapping harmonic, as in S3.3) and be compared on common axes [C-005 for tip-geometry dependence].

**Assessment.** The multi-frequency and multi-field data are a strong, well-designed test. The FEA has no tapping demodulation, no σxy = 0 control, no overlay, and hand-set strip and interval widths.

**Claims affected.** D-03, D-06, E-01 to E-03.

**What would close it.** Demodulated FEA, σxy = 0 run, overlay, fitted-or-chosen parameter table.

## Topic 5: Replication and availability

**What the paper does.** Three devices (S1); data DOI (p. 13).

**What standard practice requires.** Quantitative results on more than one device or a statement that there is one; a resolving data record.

**Assessment.** D1 and D3 edge maps agree qualitatively, which is a real replication of the edge phenomenology. Quantitative results are D1 only. The DOI did not resolve on 2026-12-26.

**Claims affected.** A-01, A-06.

**What would close it.** Publish the record; analyse D2.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code resolve | departs | A-06; Topic 5 |
| P-2 | Main text and SM agree | departs | E-02, C-03 |
| P-3 | Derived numbers recomputable | departs | B-02 (gaps reproduce, μ inconsistent) |
| P-4 | Null comparisons present | departs | C-02, E-01 |
| P-5 | Ordinary alternatives tested | departs | A-03, C-05, E-01 |
| P-6 | More than one line of evidence | departs | F-01 |
| P-7 | Values within established limits | departs | B-01, B-02 |
| P-8 | Processing steps described | departs | D-03; Topic 1 |
| P-9 | Calibration uncertainty carried | departs | Topics 1, 3 |
| P-10 | Devices behind each result | complies | S1 states it; A-01 |
| P-11 | μ and gaps match benchmarks | departs | B-02, B-03 |
| P-12 | Gap separated from localized states | departs | B-02 |
| P-13 | Edge width against geometry | complies | D-06 (via prior work and FEA) |
| P-14 | FEA mimics measurement | departs | E-03 |
| P-15 | EMP estimate includes gate | departs | D-07 |

## Effect on verdicts

No verdict changed.
