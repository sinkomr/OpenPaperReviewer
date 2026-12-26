# Phase 5: Methods deep-dive

## Topic 1: Concentration measurement and normalisation

**What the paper does.** Counts detected cells in the field of view, divides by channel volume and by C0 (Methods, Data analysis).

**What standard practice requires.** A stated C0 measurement, counted depth and treatment of stuck or overlapping cells (unverified judgement, P-12).

**Assessment.** Sound in part: the azide control at C/C0 ≈ 1 in all six channels is a strong check. Gap: C0, depth of field and immobile-object handling are not described.

**Claims affected.** B-01, C-05, D-10.

**What would close it.** The C0 protocol and a count of the reservoir suspension in the same optics.

## Topic 2: Flow and geometry

**What the paper does.** Bead tracking for Vmax, duct solution for Vave and γ̇; flow checked every 15 min.

**What standard practice requires.** Consistency with the rectangular-duct solution (P-14).

**Assessment.** Sound for Vmax and γ̇ (4.8% spread recomputed). Gap: the text's "nearly identical mean fluid velocities" conflicts with Fig. 3C.

**Claims affected.** A-01, C-06.

**What would close it.** Correcting the sentence.

## Topic 3: Initial and inlet conditions

**What the paper does.** Flush, step down, use the t = 0 value at 3.58 mm as Cin; images the inlet but shows no inlet data.

**What standard practice requires.** A boundary condition measured where and when it applies (unverified judgement).

**Assessment.** Gap.

**Claims affected.** A-02, D-06, D-07, D-10.

**What would close it.** Inlet-position time series.

## Topic 4: Model fitting and identifiability

**What the paper does.** Fits A and ℓc to steady-state ratios, then a to transients at 3.58 mm with b = a/A.

**What standard practice requires.** Stated inputs, error model, and validation on data not fitted (unverified judgement, P-15).

**Assessment.** Gap: per-run inputs, shallow minimum (Fig. S3), unexplained uncertainty, rate laws not compared with alternatives, downstream data unused.

**Claims affected.** D-03, D-05 to D-09.

**What would close it.** A global fit to all positions with alternatives.

## Topic 5: Consistency of parameters across panels

**What the paper does.** Quotes a = 1.24 µm/s.

**What standard practice requires.** One parameter set across figures (P-9, P-16).

**Assessment.** Gap. Three effective values appear: 1.24 in the text and Fig. S3; 1.0 in Fig. 4E (and 4F); about 2 in Figs. 4C-D and S7.

Reviewer's calculations. (i) Fig. 4E: τDU(200 µm) = 200 s, so a = 200 µm / 200 s = 1.0 µm/s. (ii) Switching term of Eq. (10): r (vD + vU)² / [(1 + r)² κ], κ = kDU (1 + 1/r), r = 1021.5/(9.8 (w + 105.3)), vD = βD Vave, vU = βU Vave from Figs. 3C and S6C. For 30 µm: r = 0.770, vD + vU = 1.153 × 32.1 = 37.0 µm/s, kDU = 1.24/30 = 0.0413 s⁻¹, κ = 0.0950 s⁻¹, result 3.5 × 10³ µm²/s against 2.3 × 10³ in Fig. S7. Ratios plotted/computed for the six widths: 0.65, 0.62, 0.62, 0.61, 0.61, 0.59. (iii) Eqs. (1)-(4) solved by explicit upwinding with exact exchange relaxation, 4 µm cells, 30 µm channel, DD = DU = 0, Cin = 3.9, vD = 0.793 × 32.1, vU = 0.36 × 32.1: Wfront² at 7 min = 55, 45 and 28.5 mm² for a = 1.0, 1.24 and 2.0 µm/s; Fig. 4D shows 30 mm², and the profiles at a = 2.0 match Fig. 4C. Because Eq. (10)'s switching term is proportional to 1/a and DD, DU ≥ 0, a smaller than about 2 cannot give the plotted widths with these velocities.

**Claims affected.** D-03, D-04, F-02, F-03.

**What would close it.** Regenerated figures and a parameter table.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** SD error bars over time, "standard errors of the mean are below 1%"; no replicate count; no data or code statement; videos not supplied.

**What standard practice requires.** Data that others can find and reuse [C-005], with data, materials and code made accessible [C-006]. That independent replicates be counted and named is the reviewer's own (unverified) judgement.

**Assessment.** Gap.

**Claims affected.** B-01, B-02, D-08.

**What would close it.** Replicate counts, and deposit of counts, trajectories and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and propagation | departs | D-03; Topic 6 |
| P-3 | C0 and calibration | departs | Topic 1 |
| P-4 | Null control | complies | B-04 |
| P-5 | Alternatives tested | departs | E-01, E-03 |
| P-6 | Processing repeatable | departs | C-05; Topic 4 |
| P-7 | Independent lines of evidence | departs | E-02, F-03 |
| P-8 | Conclusions match results | departs | D-09, G-02 |
| P-9 | Internal consistency | departs | C-06, D-04, F-02 |
| P-10 | Replicates and scatter | not enough detail to tell | B-01; Topic 6 |
| P-11 | Analysis choices disclosed | complies | Methods give the 20 min window |
| P-12 | Counted depth and detection | not enough detail to tell | Topic 1 |
| P-13 | Steady state shown | not enough detail to tell | A-02, C-02, E-03 |
| P-14 | Duct-flow consistency | departs | A-01, C-06 |
| P-15 | Identifiability and independent tests | departs | Topic 4 |
| P-16 | Dispersion at quoted rates | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
