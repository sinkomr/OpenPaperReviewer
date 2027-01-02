# Methods deep-dive

The PDF has no Methods section, so several items below can only be judged from the main text and captions.

## Topic 1: Transport evidence for superconductivity

**What the paper does.** Zero-resistance maps and linecuts (Figs. 1b–d, 2a,b), field hysteresis for SC1 and SC2 (Fig. 1e,f), dV/dI against current and temperature for SCH (Fig. 2c).

**What standard practice requires.** Zero within noise, current and temperature dependence, a stated Tc and critical-field criterion [C-001].

**Assessment.** Sound for the existence of the superconducting regions. Gap: no Tc for SCH, no criterion or uncertainty for Tc and critical field, no excitation current or electron temperature.

**Claims affected.** A-02, A-03, B-02, B-03, B-04.

**What would close it.** Rxx(T, H) traces with stated criteria; measurement settings.

## Topic 2: Quantum oscillations

**What the paper does.** A fan along a tilted line in (n, D) and its FFT in normalized frequency (Fig. 3b,c).

**What standard practice requires.** Normalized frequency f_ν = f_B/(φ0 n) [C-008], taken where the state being diagnosed lives.

**Assessment.** The normalized-frequency analysis is sound, and the HM to QM change on the same cut is a clear internal control. Gap: the cut lies at D/ε0 ≈ 0.50–0.66 V/nm and n ≥ 0.63 ×10¹² cm⁻², outside SCH's footprint; the white line in Fig. 3a also appears to end near n = 1.14 while the fan runs to 1.33. FFT window and background are not stated.

**Claims affected.** C-04, C-05, C-06, C-11.

**What would close it.** Fans at D/ε0 = 0.79 V/nm.

## Topic 3: Anomalous Hall separation

**What the paper does.** Subtracts an ordinary term assumed linear in H from the total Hall signal at 0.8 T and 700 mK (Fig. 3d–f).

**What standard practice requires.** The two terms are separated using the field dependence [C-007].

**Assessment.** Gap. The procedure is in absent Methods. The ordinary term (about 800–900 Ω in QM′) is about twenty times the residual there (about 40 Ω), and the residual changes sign within QM′. No hysteresis or antisymmetrization is described.

**Claims affected.** C-01, C-07, C-10, C-11, D-06, E-01.

**What would close it.** Rxy(H) loops and the fitted ordinary slope at several points in both phases.

## Topic 4: Level model and its parameters

**What the paper does.** A linear spin, valley and spin-orbit level scheme (p. 11–12, Fig. 4a,b).

**What standard practice requires.** Parameters checked against independent values [C-004, C-005, C-003, C-002].

**Assessment.** The formula and the 93 µeV coefficient are correct. Gap: no g_orb is fixed; the regime selected needs g_orb < 1 while the text quotes a few µB.

**Claims affected.** D-02, D-03, D-04, D-06, E-01.

**What would close it.** A stated, computed or measured g_orb and λ_I, and a tilted-field test.

## Topic 5: Devices, replication and availability

**What the paper does.** Main-text data are from device D1; a second device is mentioned. Data on request.

**What standard practice requires.** Sample identification and replication that a reader can inspect.

**Assessment.** Gap: Methods and all Extended Data figures are missing from arXiv v1; no code statement.

**Claims affected.** A-01, C-03, C-04, C-09, C-12, D-02.

**What would close it.** A revised version that includes them, and deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement availability | departs | Topic 5 |
| P-2 | Uncertainties and criteria | departs | B-02, B-03; Topic 1 |
| P-3 | Controls and alternatives | not enough detail to tell | B-01, C-07 |
| P-4 | Processing described | departs | C-06, C-07; Topics 2, 3 |
| P-5 | Evidence proportionate to claims | departs | E-01, E-02 |
| P-6 | Internal consistency | departs | B-02, D-06, E-05 |
| P-7 | Devices and repeats | not enough detail to tell | C-12; Topic 5 |
| P-8 | Zero resistance, dV/dI, Tc | complies for zero resistance; no Tc for SCH | B-01, B-07; Topic 1 |
| P-9 | TRS breaking in each superconductor | departs for SCH | A-05, E-02 |
| P-10 | Oscillations over the right region | departs | C-04, C-05; Topic 2 |
| P-11 | Anomalous Hall separation | not enough detail to tell | C-07; Topic 3 |
| P-12 | Model parameters consistent | departs | D-04, D-06; Topic 4 |

## Effect on verdicts

No verdict changed.
