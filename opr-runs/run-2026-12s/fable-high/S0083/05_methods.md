# Phase 5: Methods deep-dive

Digitized values come from panels cropped at 400 dpi and calibrated on the axis ticks; fits to digitized curves are the reviewer's and are least-squares fits on a grid of time constants. They are checks on the paper's numbers, not replacements for fits to the raw data.

## Topic 1: On-chip sampling: time resolution, circuit and baseline

**What the paper does.** A pump pulse excites the device; a delayed probe pulse gates an LT-GaAs switch in the read-out line; a lock-in records the sampled current against delay (pp. 4, 11-12; Fig. 1a). The switch lifetime is given as "<2 ps" and the resolution as "sub-picosecond" (p. 4). Lifetimes are obtained by "Deconvolution" (p. 4).

**What standard practice requires.** The response function of the circuit measured and shown, the line geometry and device-to-switch distance stated, and any constant level in the signal identified. A comparable study states a resolution of about 1 ps, gives the stripline dimensions and the 400 µm distance to the switch, and separates and assigns an offset [C-003].

**Assessment.** gap. No response function is shown and the deconvolution is not described. The traces rise over 6 to 9 ps (10% to 90%; Figs. 1b, 2c, 3a), several times the stated resolution. No line geometry, distance or device resistance is given. Every zero-bias MoS2/Au trace sits on a constant level of about 0.12 of the peak that is also present before the pulse (Fig. 2b: 0.117 ± 0.006 after 200 ps, mean 0.12 before -8 ps; Fig. 2c: about 25 of 235 pA); the paper does not mention it. What is sound: on-chip sampling is the right tool for picosecond photocurrents, the laser and detection chain are specified, and the signal-to-noise ratio of the main traces is good (noise of a few percent of the peak).

**Claims affected.** A-03, A-05, B-03, B-04, C-02.

**What would close it.** The measured response function (for example from a fast reference emitter on the same lines), a description of the circuit, and traces taken with the pump blocked and with the pump on bare substrate to identify the constant level.

## Topic 2: Samples and contacts

**What the paper does.** Exfoliated MoS2 and MoSe2 flakes on SiO2/Si, contacts by e-beam lithography and slow thermal evaporation (Ni/Au; Ag), no encapsulation, measurements in ambient (p. 11). Contacts are called Ohmic. A WSe2/Au device serves as the Schottky comparison (Fig. 2b).

**What standard practice requires.** Contact type shown by transport data, since deposited metals on TMDCs usually give pinned Schottky contacts [C-011, C-012]; thickness and geometry of each device; the number of devices; a comparison device that differs from the test device in one respect.

**Assessment.** gap. No current-voltage curve, contact resistance or barrier height is shown for any device. No thickness is given for the devices of Figs. 1 to 3 or for the MoSe2 and WSe2 devices, although Fig. 4c shows thickness alone changing the lifetime from 29 to 70 ps. No device count is given; each result appears to come from one device. The WSe2 device is not described in the Methods and differs from the MoS2 device in material as well as contact. What is sound: the fabrication parameters of the MoS2 and MoSe2 devices are stated fully, and thickness was measured by AFM for the Fig. 4 flakes.

**Claims affected.** A-04, B-02, B-03, C-01, C-03, D-01, E-10.

**What would close it.** Dark current-voltage curves and extracted barrier heights; a table of devices with thickness, channel length and contact metal; repeats.

## Topic 3: Lifetime extraction and Fourier analysis

**What the paper does.** One lifetime per trace by "Deconvolution"; an FFT of "background-subtracted" pulses; "3-dB" read where the normalized curve crosses 0.5 (p. 4; Fig. 1b-c).

**What standard practice requires.** The fit drawn on the data with model, window and uncertainty; the bandwidth convention stated; a record long compared with the reciprocal of the quoted frequency. For a single exponential the amplitude spectrum is 1/√(1 + (2πfτ)²).

**Assessment.** gap.

- No fit is drawn in Fig. 1b and no uncertainty is given. Reviewer fits to the digitized MoS2/Au trace: 72 to 79 ps without a constant, 54 ± 5 ps with a constant of 0.11. The paper gives 48.5 ps (Fig. 1b) and 38 ps (Fig. 2c inset, 0 µm) for what is the same trace.
- The MoSe2/Ag trace is not a single exponential: 1/e at 14 ps, then 0.17, 0.14 and 0.10 at 30, 50 and 65 ps.
- Bandwidth convention: a current amplitude of 0.5 is -6 dB in electrical power. At 0.707 the curves cross at 3.1 and 5.1 GHz. Half current is the 3-dB point only if the decibels refer to optical power (reviewer's recollection; no source opened); the paper states no convention.
- Record length: about 165 ps for MoS2/Au (reciprocal 6.1 GHz) and about 80 to 90 ps of dense sampling for MoSe2/Ag. The spectra carry ripples with those periods (MoS2: minima at 7.5, 13.8, 18.8 GHz; MoSe2: minima at 10.0 and 22.7 GHz). The plotted point spacing of 0.73 GHz implies padding to about 1.4 ns, which is not stated.
- Consistency: 48.5 ps gives 3.28 GHz (at 0.707) or 5.68 GHz (at 0.5); 14.2 ps gives 11.2 or 19.4 GHz. The quoted 7.5 GHz for MoSe2/Ag matches neither.

What is sound: the quoted bandwidths are what Fig. 1c shows at the 0.5 level, and the MoS2/Au spectrum at 3 GHz (0.72) agrees with a 48.5 ps exponential (0.74).

**Claims affected.** B-02, B-03, B-04, B-05, F-04.

**What would close it.** Fits on the raw traces with stated models; spectra from records of several nanoseconds without padding, baseline included; or a direct small-signal frequency response.

## Topic 4: Position scan

**What the paper does.** The pump is moved across the contact edge and a transient taken at each position; peak current and fitted lifetime are plotted against position (p. 6; Fig. 2c-d). The objective is 50×, NA 0.5 (p. 12).

**What standard practice requires.** A measured spot size small compared with the step; an account of any signal with the beam on opaque metal [C-007 states its spot radius and discusses photocurrent inside the electrode area]; panels that agree with each other and with the text.

**Assessment.** gap.

- Spot size is not stated. The peak-current profile (Fig. 2d) has a full width at half maximum of about 4.9 µm (half maximum of 117 pA crossed at -2.6 and +2.35 µm), against about 0.51λ/NA = 0.51 × 0.68 µm / 0.5 = 0.7 µm for a diffraction-limited spot.
- Half the profile lies on the electrode (200, 180, 68, 98 pA at -1 to -4 µm), with the same peak time and decay time as at the junction. The electrode is 10 nm Ni plus 200 nm Au on top of the flake.
- Heat in the electrode cannot reach the junction from those positions within the rise time. With the diffusivities measured in gold films [C-016], √(95 cm²s⁻¹ × 2 × 10⁻¹² s) = 0.14 µm in the fast phase and √(1.1 cm²s⁻¹ × 10⁻¹¹ s) = 0.03 µm in 10 ps of the slow phase. These figures take the spread as √(Dt) and the fast phase as 2 ps. With √(4Dt) and a fast phase of 5 ps they become 0.44 µm and 0.05 µm, so the spread stays below 0.5 µm on any of these choices, against the 1 to 4 µm needed. The measurement in [C-016] is on a 50 nm film.
- Fig. 2c and 2d disagree at ±4 µm: 82 against 12.5 pA at +4 µm, 131 against 98 pA at -4 µm (reading uncertainty 5 pA).
- The text says the scan was ±4 µm and the fall-off exponential; Fig. 2d covers ±6 µm and the MoS2-side points (235, 224, 162, 34, 12.5, 13 pA) are a plateau and a drop.
- Lifetimes in the inset have no error bars; reviewer fits to the five plotted traces give about 68, 62, 55, 55 and 41 ps (±10 ps, traces overlap).

What is sound: transients were taken at many positions on both sides of the edge, which is the right experiment; with a characterized spot it would discriminate between mechanisms.

**Claims affected.** C-04, C-05, C-06, D-01, D-02.

**What would close it.** A knife-edge spot measurement; a table of peak, onset delay and lifetime with uncertainties at each position; a statement of what produces signal on the electrode.

## Topic 5: Bias series and two-component fits

**What the paper does.** Transients at biases from -1 V to +1 V are fitted with a fast and a slow component; the fast amplitude and the slow amplitude are plotted against bias (p. 6; Fig. 3).

**What standard practice requires.** The fit function stated; residuals small compared with the effect claimed; each plotted quantity defined; the quantity named in a caption being the one plotted.

**Assessment.** gap, with a sound core. Sound: the raw traces at ±0.3 V show the decomposition without any fit (a bias-even part of about 150 pA and a bias-odd part of about 62 pA at the peak), and 21 bias points is a dense series. Gaps:

- The fit function is not given. The curves in Fig. 3a-d have a rise and a decay for each component, so "bi-exponential" is not a full description.
- Residuals: at -0.3 V the fit lies 15 to 25 pA below the data between 40 and 120 ps; at +0.3 V it lies about 10 pA below between 60 and 170 ps.
- Fig. 3e is captioned as the response time of the fast component and plots a current. The lifetime of the fast component against bias is not shown anywhere.
- The Fig. 3e amplitudes step from a mean of 154.8 pA (negative bias) to 164.1 pA (positive bias), with a spread of about 3.5 pA in each group.
- Scales differ between panels: fast peak 160 and 128 pA in panels a and c against about 164 and 160 pA in panel e; slow peak +88 and -82 pA in panels a to d against about +150 and -160 pA in panel f.
- The fast components drawn in Fig. 3a and 3c differ in decay as well: between 30 and 50 ps the curve at +0.3 V falls from 142 to 92 pA (about 46 ps) and the curve at -0.3 V from 88 to 39 pA (about 25 ps), read in Phase 7 from the drawn curves.
- The channel length is not given, so the field corresponding to ±1 V is unknown.

**Claims affected.** C-07, C-08, C-09, D-01.

**What would close it.** The fit function, all fitted parameters with uncertainties at each bias, and the fast lifetime plotted against bias.

## Topic 6: Pump-probe fitting and the comparison in Fig. 4

**What the paper does.** ΔR/R traces at 400 nm pump and 680 nm probe for flakes of 5, 13 and 30 nm, fitted "using a bi-exponential relaxation function" (p. 12). One time constant per flake is called τph-ph and compared with τPTE (Fig. 4c).

**What standard practice requires.** Each time constant assigned on independent evidence; the cited literature assigns such decays to exciton and carrier processes and to surface recombination [C-009, C-008]. All fit parameters reported; the decomposition shown to be determined by the data.

**Assessment.** gap. Digitized values of Fig. 4a (normalized, ±0.01):

| Curve as labelled | 10 ps | 50 ps | 100 ps | 148 ps | Time to 1/e | Tail fit, t > 50 ps | Free bi-exponential |
|---|---|---|---|---|---|---|---|
| 5 nm | 0.85 | 0.53 | 0.37 | 0.28 | about 100 ps | 152 ps | 23 ps and 170 ps |
| 13 nm | 0.59 | 0.37 | 0.20 | 0.14 | about 50 ps | 93 ps | 8 ps and 92 ps |
| 30 nm | 0.47 | 0.13 | 0.05 | 0.03 | about 16 ps | 58 ps | 10 ps and 54 ps |

Fig. 4c gives τph-ph = 32, 45 and 65 ps for 5, 13 and 30 nm.

- By every measure that does not depend on a model, the curve labelled 5 nm is the slowest and the one labelled 30 nm the fastest; Fig. 4c has the lifetime rising with thickness.
- The bi-exponential decomposition is not determined over 150 ps. Holding one time constant at 32, 45 or 65 ps and fitting the rest reproduces each curve with a residual of 0.008 to 0.012, the size of the digitizing noise; two of the nine combinations (32 ps on the 30 nm curve, 65 ps on the 5 nm curve) need a constant term to reach that level.
- With one constant held at the Fig. 4c value, the partner is 219 ps for 5 nm (32 ps is the faster component), 134 ps for 13 nm (45 ps is the faster), and 12.5 ps for 30 nm (65 ps is the slower). No single rule, fast or slow, yields all three values.
- If the legend of Fig. 4a were reversed, the slow components would rise with thickness (about 54, 92, 170 ps) but would be 1.7 to 2.6 times the Fig. 4c values.
- τph-ph carries no error bar; τPTE error bars are 3 to 6 ps.
- The photocurrent transients behind τPTE are not shown. The text refers to panels (a dispersion in "Fig. 4a", a "Fig. 4d") that the figure does not have.
- The pump-probe and photocurrent experiments use different pump wavelengths (400 and 680 nm) and unstated fluences and spot sizes.

What is sound: the traces are clean, the fits drawn through them follow the data, and measuring ΔR/R on the same flakes as the photocurrent is a reasonable design.

**Claims affected.** E-06, E-07, E-08, F-05.

**What would close it.** A table of both amplitudes and both time constants with uncertainties for each flake; traces to a nanosecond; the photocurrent traces; a stated rule for which component is compared; fluence and temperature series.

## Topic 7: Controls and alternatives for the mechanism

**What the paper does.** Three observations are offered against drift and for super-diffusion: the Ohmic against Schottky comparison, the position scan and the bias series (pp. 5-6). The phonon bottleneck is inferred from the agreement of two time constants (p. 9).

**What standard practice requires.** For each ordinary alternative, a measurement whose outcome differs between it and the claimed mechanism (P-7), and a direct observation of the claimed effect. Published observations of super-diffusion image the carrier distribution in space and time [C-014, C-015].

**Assessment.** gap.

| Alternative | What would distinguish it | Done? |
|---|---|---|
| Junction photovoltaic current in a built-in field, ended by carrier loss | Measured barrier; sign against gate; excitation below the gap | No |
| Thermoelectric current from lattice or electrode heating | Excitation below the gap; fluence dependence; substrate with different thermal contact | No |
| Thermoelectric current from hot carriers without anomalous transport | Carrier temperature in time; Seebeck coefficient against gate | No |
| Circuit or device time constant | Response function; device resistance and capacitance | No |
| Common carrier-lifetime origin of τPTE and the optical time constant | Temperature dependence; surface passivation; thickness series with repeats | No |
| Super-diffusion (claimed) | Imaging of carrier spreading; dependence on excess photon energy | No |

The paper varies position, bias and thickness. It does not vary fluence, photon energy, temperature or gate voltage, which are the variables that act on carrier temperature and on phonon decay. The figures label the fast signal "PTE" while the text calls it super-diffusion; these are different statements, and the paper does not say how one leads to the other.

**Claims affected.** D-01, D-02, D-04, E-04, E-08, F-05.

**What would close it.** At minimum: fluence and photon-energy dependence of the fast component, its gate dependence, and its temperature dependence compared with the anharmonic-decay prediction of [C-017].

## Topic 8: Excitation conditions

**What the paper does.** Photocurrent: 680 nm, about 100 fs, 80 MHz, 1.0 mW average through a 50×, NA 0.5 objective, chopped at 1 kHz, ambient (p. 12). Pump-probe: 400 nm pump at ten times the probe fluence; no absolute value.

**What standard practice requires.** Pulse fluence at the sample, since carrier density, heating and damage depend on it. Earlier work states 8 µJ/cm² [C-001] and 210 µJ/cm² [C-003]; the latter estimates a lattice temperature rise of about 150 K per pulse for a monolayer and reports that focused illumination alters metal contacts.

**Assessment.** gap. The fluence is not stated and cannot be derived, because the spot size is not stated. Reviewer estimate: 1.0 mW / 80 MHz = 12.5 pJ per pulse. In a diffraction-limited Airy disc of radius 0.61λ/NA = 0.83 µm (area 2.2 × 10⁻⁸ cm²) that is about 0.6 mJ/cm². In a Gaussian spot of 4.9 µm full width at half maximum (1/e² radius 4.2 µm), the peak fluence is 2 × 12.5 pJ / (π × (4.2 × 10⁻⁴ cm)²) = 0.05 mJ/cm². The fluence is therefore uncertain by about a factor of ten, and at the upper end it is several times the value at which [C-003] reports substantial heating. Whether 1.0 mW is measured before or after the objective is not said. No fluence dependence of any quantity is shown.

**Claims affected.** D-02, E-04, E-07 (as an untested variable); no verdict rests on this topic alone.

**What would close it.** The spot size and power at the sample, and the lifetime and amplitude against fluence over at least a decade.

## Topic 9: Availability of data and analysis

**What the paper does.** "The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement, no supplementary material.

**What standard practice requires.** Data for the main results in a repository, and analysis described well enough to repeat.

**Assessment.** gap. The raw transients, the fit procedures (deconvolution, bi-exponential fits, FFT) and the photocurrent traces behind Fig. 4c are not available, and several of this review's findings (Topics 3, 4 and 6) could be settled in minutes with them.

**Claims affected.** B-02, B-03, B-04, C-05, E-06, E-07.

**What would close it.** Deposit of the raw traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topics 3, 5, 6, 9 |
| P-3 | Uncertainty on each quantity | departs | B-02, B-03, C-05, E-07; Topics 3, 6 |
| P-4 | Uncertainty carried through | departs | B-04, E-07; Topic 3 |
| P-5 | Instrument calibration described | departs | A-03; Topic 1 |
| P-6 | Control where effect is absent | departs | C-01, C-03; Topics 2, 7 |
| P-7 | Alternatives tested by measurement | departs | D-01, D-02, E-08; Topic 7 |
| P-8 | Processing steps described | departs | Topics 1, 3, 5, 6 |
| P-9 | Unprocessed data shown | departs | E-07 (no photocurrent traces for Fig. 4c); Topic 9 |
| P-10 | Robust to processing choices | departs | B-02, E-06; Topics 3, 6 |
| P-11 | Evidence for tier-3 claims | departs | D-02, E-07, E-08; Topic 7 |
| P-12 | Independent lines of evidence | departs | D-02, E-08, F-05; Topic 7 |
| P-13 | Conclusions match results | departs | B-07, D-02, F-04, F-05 |
| P-14 | Values against limits and prior work | departs | F-03, F-04; D-02 (hot-carrier duration) |
| P-15 | Same samples and values everywhere | departs | B-02, C-04, C-08; Topics 2, 4, 5 |
| P-16 | Numbers recomputable | departs | B-05; complies for B-06 |
| P-17 | Figures show what text says | departs | C-09 (Fig. 3e), E-02 (Fig. 4 call-outs), C-04 |
| P-18 | Separate panels, separate data | complies | B-02: the MoS2/Au trace recurs in Figs. 1b, 2b and 2c at 0 µm, each time as the same device at the junction, not as a separate measurement |
| P-19 | Number of independent devices | not enough detail to tell | Topic 2 |
| P-20 | Effect sizes with uncertainties | departs | C-05, C-09, E-07 |
| P-21 | Analysis choices disclosed | not enough detail to tell | Topics 2, 9: how the shown devices and traces were chosen is not stated |
| P-22 | Scatter fits the measurement | complies | Fig. 2c inset (SD 3.2 ps), Fig. 3e (SD 3.5 pA within each sign), Fig. 3f: scatter is of the size the trace noise suggests; the step in Fig. 3e is noted under C-09 |
| P-23 | Time resolution measured and shown | departs | A-03; Topic 1 |
| P-24 | Circuit contributions described | departs | A-05; Topic 1 |
| P-25 | Constant level assigned | departs | C-02; Topic 1 |
| P-26 | Fluence and heating | departs | Topic 8 |
| P-27 | Contact type shown by transport | departs | A-04; Topic 2 |
| P-28 | Spot size and signal on electrode | departs | C-06; Topic 4 |
| P-29 | Bandwidth convention and record length | departs | B-04, B-05; Topic 3 |
| P-30 | Time constants assigned on evidence | departs | E-06; Topic 6 |
| P-31 | Fit parameters and uniqueness | departs | E-06; Topic 6 |
| P-32 | Phonon energy condition and lifetime | departs | E-03, E-09 |

## Effect on verdicts

No verdict changed. The topics collect the evidence already used in the Phase 3 blocks; Topic 8 adds an untested variable (fluence) that no verdict rests on.

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
| none | none | n/a | n/a | none |
