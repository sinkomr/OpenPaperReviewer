# 05 Methods

## Topic 1: Penetration-field capacitance and the dissipative regime

**What the paper does.** Reads C_P/C_G as inverse compressibility, states that slow charging mixes in resistivity, and shows loss maps (Ext. 2, Ext. 3, SI IX).

**What standard practice requires.** Capacitance is read as compressibility where the loss component is negligible at the frequency used (Goodall et al. 1985 [C-020], unverified judgement).

**Assessment.** Sound at the FQAH states and in the EQAH region at 39 mK, where loss is small (Ext. 3). Gap: at ν = 1 and D ≈ 900–970 mV/nm the loss reaches about 0.15 of C_G (Ext. 3b), and the frequency of Fig. 4 is not stated.

**Claims affected.** E-01, E-02, E-03, E-07.

**What would close it.** State the frequency of every map; show in-phase and out-of-phase line cuts for Fig. 4 at two or more frequencies.

## Topic 2: Gap extraction and background subtraction

**What the paper does.** Subtracts a band compressibility χ_band chosen from flat windows and integrates the area above zero (SI IX A, Fig. SI 1). It says the choice has a negligible effect.

**What standard practice requires.** The result is shown to be stable against the background choice, or the spread enters the error bar. Gap extraction with a chosen background is also used in [C-003].

**Assessment.** Gap, Minor in weight. The review digitised the ν = 1/3 and 2/5 traces of Fig. SI 1 (900 dpi raster; repeated in Phase 7). With the paper's zero it recovers 0.58 and about 0.10 meV. The two background windows of the 2/3 panel sit near +0.25 and −0.19 eV nm². Moving the zero by ∓0.22 with fixed limits gives 0.52–0.65 meV for 1/3 and about 0.06–0.15 meV for 2/5 (calculation): about ±12 % and ±40 %, against quoted errors of ±3 % and ±10 %. The 2/3 and 3/5 error bars already include a two-sided background.

**Claims affected.** C-01, C-03, C-04, D-01, E-03.

**What would close it.** Gaps for each admissible window and for a sloping background, with the spread quoted.

## Topic 3: Landau-fan (Středa) slopes

**What the paper does.** Fits incompressible peak positions against field with three peak finders (Fig. 2c, Table I, SI X).

**What standard practice requires.** Slopes quantised to νh/e [C-013], with a total uncertainty covering peak-finding and capacitance calibration.

**Assessment.** The method is a sound and direct test, and 1/3, 2/3, 3/5 and 1 land near their values. Gap: quoted errors are statistical; method spread exceeds them (3/5: 0.602 against 0.640); 2/5 gives 0.465 ± 0.007 and is not discussed.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** A systematic term in Table I and a two-peak refit near 2/5.

## Topic 4: Transport in D2

**What the paper does.** Symmetrised Rxx and antisymmetrised Rxy at ±0.1 T and 300 mK, hysteresis and a fan (Fig. 2d–g, Ext. 8).

**What standard practice requires.** A plateau in Rxy with Rxx approaching zero for a quantisation statement [C-001].

**Assessment.** Sound for identifying an anomalous Hall state on the C = 1/3 fan. Gap for "dissipationless" and "quantized": Rxx ≈ 0.1 h/e² and Rxy peaks at 3.1 h/e² without a plateau; Rxx turns negative beside the peak.

**Claims affected.** A-05, A-06.

**What would close it.** Temperature and current dependence at ν = 1/3.

## Topic 5: Non-local resistance in D1

**What the paper does.** Measures R* with current on two inner contacts and voltage on two outer contacts (device picture), and refers to SI XII for how it differs from Rxx; that section points back to Methods, where no account was found.

**What standard practice requires.** A described geometry, and Hall or two-terminal conductance for a statement about edge quantisation (unverified judgement).

**Assessment.** Gap. A small R* is consistent with chiral edge transport but does not give its quantisation. The large R* near ν = 0.8 shows the probes respond in this arrangement.

**Claims affected.** E-04, E-05, E-09.

**What would close it.** A contact diagram with measured R* and Rxy on a Hall-bar device, ideally with capacitance on the same device.

## Topic 6: Devices and replication

**What the paper does.** Capacitance on D1, transport at 1/3 on D2 (the device of refs. [3, 4]), which has a different moiré period.

**What standard practice requires.** Numbers of devices stated per result.

**Assessment.** Sound for the 1/3 state, seen on two devices by two methods. Every thermodynamic result and the ν ≤ 1 crossover rest on one device. D1's moiré wavelength or twist angle is not stated, and the formula in SI XI is wrong as written although the figures use the correct conversion.

**Claims affected.** A-09, C-03, E-02.

**What would close it.** Device table with twist angles; correct the formula.

## Topic 7: Availability

**What the paper does.** No data or code availability statement was found.

**What standard practice requires.** Deposited data for the main results, or a reason why not.

**Assessment.** Gap. The background choice (Topic 2) cannot be re-examined without digitising figures.

**Claims affected.** None directly.

**What would close it.** Deposit raw capacitance traces, χ_band choices and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Systematics in headline uncertainties | departs | A-02, C-03; Topics 2, 3 |
| P-3 | Calibration and model propagation | departs | Topics 2, 3 |
| P-4 | Comparison without the effect | not enough detail to tell | B-02, B-04 |
| P-5 | Ordinary alternatives tested | departs | E-02, E-08 |
| P-6 | Processing robust to choices | departs | C-01, A-04; Topic 2 |
| P-7 | Evidence in proportion, independent methods | complies | A-01 (1/3 state); departs for E-02, Topic 6 |
| P-8 | Conclusions match results | departs | E-09, F-01, E-04 |
| P-9 | Values agree and can be recomputed | departs | A-04, A-09, E-07 |
| P-10 | Figures show what text says | departs | E-07, A-06 |
| P-11 | Device numbers behind results | complies | Topic 6 |
| P-12 | Capacitance read only at low loss | departs | E-01; Topic 1 |
| P-13 | Gap robust to zero level | departs | C-01; Topic 2 |
| P-14 | Plateau with vanishing Rxx | departs | A-06; Topic 4 |
| P-15 | Slopes agree within stated error | departs | A-02, A-03; Topic 3 |
| P-16 | Non-local signal shows quantised edge | departs | E-05; Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
