# Methods deep-dive

## Topic 1: Transmission calibration, background and line shape

**What the paper does.** Plots |S21| with peaks near 0 dB and complex loci near unit diameter (Figs.5-8). Fig.5a is strongly asymmetric and the off-resonance point of Fig.8a sits near -0.07, not 0. Eq.1 is symmetric.

**What standard practice requires.** Calibrate out cable delay and background and model the asymmetry before extracting Q [C-009, C-010].

**Assessment.** Gap: no normalisation, rotation, background or asymmetry treatment is described.

**Claims affected.** C-01, C-02, B-09.

**What would close it.** State the processing and show raw and processed complex data.

## Topic 2: Extraction of Q and the fit

**What the paper does.** Fits "Qr/Qc" against power with a global Pc and Qother/Qc and one Qqp,th/Qc per temperature (Table 1).

**What standard practice requires.** The same quantity on both sides, the extraction method, uncertainties and residuals [C-010].

**Assessment.** Gap: the curves are model Qi/Qc and the points are measured peak |S21|, that is Qr/Qc (claim C-02); Qc, the extraction and uncertainties are missing. Sound: the model algebra and the global sharing of two parameters.

**Claims affected.** C-02, C-04, D-03, D-05.

**What would close it.** Disclose Qc and the extraction, refit like with like.

## Topic 3: Power calibration and heating

**What the paper does.** Quotes readout power from -80 to 3 dBm (5 dBm in Fig.8b) without a reference plane; Fig.4a shows 20 dB and 3 dB attenuators.

**What standard practice requires.** Power on chip and checks of local heating [C-004].

**Assessment.** Gap. If the quoted values are at the VNA port, 3 dBm is 2 mW and about 10 uW (-20 dBm) reaches the chip before cable loss (calculation from the drawn attenuators only); whether that warms the lower stages or chip is not addressed (unverified judgement).

**Claims affected.** B-06, D-05.

**What would close it.** Line attenuation, thermometry during sweeps, duty-cycle or pulsed test.

## Topic 4: Controls on the mechanism

**What the paper does.** One device; bath-temperature and power sweeps; other mechanisms named but not tested.

**What standard practice requires.** A measurement that distinguishes quasiparticle heating from other power-dependent losses [C-004, C-011].

**Assessment.** Gap for the attribution; sound that both temperature and a wide power range were swept.

**Claims affected.** B-06, D-05, D-06.

**What would close it.** Film-volume or coupling variants, pulsed readout, frequency-shift consistency.

## Topic 5: Temperature dependence and materials characterisation

**What the paper does.** Gives Tc about 8 K; attributes the fall of Q above 0.5 K to thermal quasiparticles.

**What standard practice requires.** Comparison with a Mattis-Bardeen calculation using the film's gap, including frequency shift.

**Assessment.** Gap: the size is far from the BCS expectation (claim B-04). No RRR, normal resistivity or kinetic-inductance fraction is given.

**Claims affected.** B-04, C-04.

**What would close it.** Sweep to several kelvin and report film properties.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Single device and cooldown as far as stated; no error bars; no data or code statement.

**What standard practice requires.** Stated sample count, uncertainties, and data access.

**Assessment.** Gap: scatter of a few percent in Q cannot be judged, and the temperature effect is itself only a few percent.

**Claims affected.** B-02, C-03, C-06.

**What would close it.** Repeated sweeps, error bars, deposited S21 data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, repeatability | departs | Topic 6 |
| P-2 | Uncertainties on quantities | departs | Topic 6 |
| P-3 | Power and transmission calibration | departs | Topics 1, 3 |
| P-4 | Controls for mechanism | departs | Topic 4; claim D-05 |
| P-5 | Processing steps described | departs | Topic 1 |
| P-6 | Evidence matches conclusions | departs | claims C-01, D-02, D-05 |
| P-7 | Established limits respected | departs | claims B-04, C-02, C-04 |
| P-8 | Internal consistency | departs | claims A-04, A-07, C-02 |
| P-9 | Sample size, fit choices | departs | claim D-03; Topic 6 |
| P-10 | Asymmetry and background handled | departs | Topic 1 |
| P-11 | Complex data against model | departs | claim C-01 |
| P-12 | On-chip power and heating | not enough detail to tell | Topic 3 |
| P-13 | Thermal density against BCS | departs | claims B-04, C-04 |
| P-14 | Model can produce the traces | departs | claim B-07 |

## Effect on verdicts

No verdict changed.
