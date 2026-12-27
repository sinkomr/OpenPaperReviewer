# Phase 5: Methods deep-dive

## Topic 1: On-chip time-resolved photocurrent sampling

**What the paper does.** LT-GaAs photoconductive switch (MBE, 2 µm, "<2 ps" lifetime) in the readout line, sampled by a delayed probe; pump on the TMDC/metal edge; lock-in detection at 1 kHz chopping (p. 4, p. 11–12; Fig. 1a).

**What standard practice requires.** The established route to ps electrical resolution, the approach of the cited [17], [18] (records only, not opened). A careful use shows the system impulse response, and estimates the device's own RC before calling a response intrinsic, as Wang et al. do for MoS2 photodetectors (C-003).

**Assessment.** Sound in approach: it resolves 14–70 ps decays that differ by material and thickness, which external readout could not. Gap: no impulse response, no device impedance or RC estimate, no deconvolution kernel. The measured rise (≈ 10 ps) shows the effective resolution is several ps, not sub-ps. The same lifetime appears with the pump 2–4 µm onto the opaque Au electrode (Fig. 2c–d), which a circuit-limited response would also show.

**Claims affected.** A-03, A-04, B-01, B-02.

**What would close it.** The measured system response (switch autocorrelation or metal-gap reference), device R and C, and an RC estimate.

## Topic 2: Devices, contacts and sample characterization

**What the paper does.** Exfoliated MoS2 and MoSe2 on SiO2/Si; evaporated Ni/Au (MoS2) and Ag (MoSe2) contacts; thickness by AFM (p. 11). A WSe2/Au "Schottky" device appears only in Fig. 2b.

**What standard practice requires.** Contact type shown by I–V and barrier extraction (P-26; C-017, unverified); same-material controls when the contact type is the variable (P-6).

**Assessment.** Gap. No I–V or contact data for any device; the WSe2 device is not described in the Methods; the MoS2 thickness for Figs. 1–3 and the MoSe2 thickness are not given; the number of devices is not given. The contact claims that the mechanism argument starts from are therefore assertions.

**Claims affected.** A-01, A-02, C-01, C-03, E-10.

**What would close it.** I–V (with gate) of every device used, thickness and geometry of each, and a same-material Schottky control.

## Topic 3: Excitation conditions

**What the paper does.** 680 nm, ~100 fs, 80 MHz, 1.0 mW average, 50× NA 0.5 objective (photocurrent); 400 nm pump at "10 times" the probe fluence (pump-probe) (p. 11–12). No spot size, no absolute fluence, no power dependence.

**What standard practice requires.** Stated fluence and a power series, because hot-carrier and hot-phonon effects depend on density (C-006 uses fluence dependence to reveal hot phonons) and because high fluence can damage TMDCs (C-003 kept to ≤ 16 µJ cm⁻² "to avoid optical damage").

**Assessment.** Gap. Pulse energy E = 1.0 mW / 80 MHz = 12.5 pJ. Peak fluence of a Gaussian spot, F = 2E/(πw²):

| 1/e² radius w | 0.5 µm | 1 µm | 2 µm | 5 µm |
|---|---|---|---|---|
| Peak fluence | 3.2 mJ cm⁻² | 0.80 mJ cm⁻² | 0.20 mJ cm⁻² | 32 µJ cm⁻² |

For any plausible spot at NA 0.5 this is 2–200 times the highest fluence used in C-003. The two experiments of Fig. 4c use different pump wavelengths (680 vs 400 nm) and unstated fluences, so the carrier densities compared are unknown.

**Claims affected.** D-01, E-03, E-05, E-06, E-07.

**What would close it.** Spot profile, absolute fluence for both experiments, and the photocurrent amplitude and decay vs pump power.

## Topic 4: Processing of the photocurrent transients

**What the paper does.** "Deconvolution" (p. 4); FFT of "background-subtracted" pulses (p. 4); single-exponential fits (Fig. 2, Fig. 4c); bi-exponential decomposition into Ifast and Islow (Fig. 3).

**What standard practice requires.** Each step and its parameters stated (P-9); robustness to the window and model (P-11); for bandwidth, the half-power point (P-25; C-018, unverified).

**Assessment.** Gap. The 3-dB line is drawn at 0.5 of the current spectrum, which is −6 dB; at 1/√2 the bandwidths are ≈ 3.0 and ≈ 5.1 GHz (B-02). The window, zero padding and background are not stated, and both traces still hold 10–15 % of the peak at the end of the 150 ps window. The MoSe2 bandwidth is set by its tail, not by its 14.2 ps lifetime (B-03). In Fig. 3 the fitted sum misses the data by 10–20 pA over 50–150 ps, and the fast-component amplitudes in panels a and c disagree with panel e (C-07). Sound: the bias decomposition gives a slow component that is cleanly linear in bias (C-06).

**Claims affected.** B-01, B-02, B-03, C-02, C-06, C-07.

**What would close it.** Processing parameters; |I(f)|² spectra; Fig. 3 residuals; a robustness check with different windows and models.

## Topic 5: Pump-probe analysis and the τph-ph assignment

**What the paper does.** ΔR/R at the A exciton (680 nm probe) for 5, 13, 30 nm flakes, fitted with bi-exponentials (p. 12); one time constant per flake plotted as τph-ph (Fig. 4c).

**What standard practice requires.** Both components with uncertainties, the same component across samples, and an assignment backed by a dependence that singles out the process (P-28; C-006, C-007).

**Assessment.** Gap. Digitized Fig. 4a traces are fitted almost equally well with the Fig. 4c values fixed, but only if τph-ph is the faster component for 5 and 13 nm and the slower one for 30 nm; the raw decays get faster with thickness (1/e at ≈ 111, 79, 22 ps) while τph-ph rises (E-05). The cited basis [26] assigns such dynamics to recombination and trapping (C-007). A phonon-decay time is not expected to double between 5 and 30 nm (E-07).

**Claims affected.** E-05, E-06, E-07, F-06.

**What would close it.** Both fit components with uncertainties for each flake; fluence and temperature series; a phonon-specific probe.

## Topic 6: Internal consistency of figures and text

**What the paper does.** Text, captions and panels cross-refer.

**What standard practice requires.** Figures that show what the text says (P-16, P-18).

**Assessment.** Gap. Text cites "Fig. 4a" for a phonon dispersion and "Fig. 4d" for the tracking; Fig. 4 has panels a–c and no dispersion. Text cites Fig. 2d for the lifetime, which is in the Fig. 2c inset. Fig. 2c (+4 µm, ≈ 80 pA) and Fig. 2d (+4 µm, 13 pA) disagree. Fig. 3e's caption says response time, its axis says current. Fig. 3f's Islow (±150 pA at ±0.3 V) is about twice the levels in Figs. 3a, 3c. Fig. 4 is captioned "photothermoelectric" while the text argues for super-diffusion. The MoS2/Au lifetime is 48.5 ps (Fig. 1) and 44.6 ps (Fig. 2), consistent within ≈ 10 %, which is sound. The separate panels (Figs. 1b, 2b, 2c, 3) show different noise and are not duplicates (P-19).

**Claims affected.** C-04, C-06, C-07, E-01, E-06.

**What would close it.** Corrected figure references and captions, and amplitudes taken from one set of fits.

## Topic 7: Replication and uncertainty

**What the paper does.** One trace per material (Fig. 1b), one device for the position and bias series, one flake per thickness (Fig. 4c). Error bars only on τPTE (Fig. 4c).

**What standard practice requires.** Number of independent devices per result and uncertainties on headline values (P-3, P-20).

**Assessment.** Gap. No uncertainty on 48.5 ps, 14.2 ps, 4.4/7.5 GHz or τph-ph; the three-point correlation of Fig. 4c is from three flakes; the MoS2/MoSe2 comparison is one device each. The scatter of the position series (38–50 ps, Fig. 2c inset) and of Fig. 3e (150–168 pA) is plausible for the measurement (P-22).

**Claims affected.** B-01, E-06, E-07, E-10.

**What would close it.** Several devices per material and thickness, and uncertainties.

## Topic 8: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; no code; no supplementary material.

**What standard practice requires.** Data in a repository with an identifier (P-1); analysis code or an equivalent description (P-2).

**Assessment.** Gap. Raw traces and fits are not available to check the bandwidth and the τph-ph component choices.

**Claims affected.** B-02, E-05, E-06.

**What would close it.** Deposit the raw transients, ΔR/R traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis code or detail | departs | Topics 4, 5, 8 |
| P-3 | Uncertainties on headline values | departs | Topic 7; B-01, E-05, E-06 |
| P-4 | Uncertainty through deconvolution/fits | not enough detail to tell | Topic 4; B-01 |
| P-5 | Time base and system response | departs | Topic 1; A-03, A-04 |
| P-6 | Control without the effect | departs | Topic 2; C-01, C-03 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 7 (selection of representative traces not stated) |
| P-8 | Alternatives tested | departs | B-05, C-05, D-01, E-07 |
| P-9 | Processing steps described | departs | Topic 4 |
| P-10 | Unprocessed data shown | departs | C-02; Topic 8 |
| P-11 | Robustness to processing | departs | Topics 4, 5; E-05 |
| P-12 | Tier-3 evidence strength | departs | D-01, E-07, F-01 |
| P-13 | Independent lines of evidence | departs | E-06, E-07, F-06 |
| P-14 | Conclusions matched to results | departs | F-01, F-02, F-05 |
| P-15 | Values beyond established limits | departs | D-01 (hot carriers for ≈ 20–120× the ≈ 0.6 ps cooling of C-006); E-02 |
| P-16 | Same samples and values throughout | departs | Topic 2, Topic 6; C-04 |
| P-17 | Derived numbers recomputable | departs | B-02, B-03 |
| P-18 | Figures show what text says | departs | Topic 6 |
| P-19 | Separate measurements, separate data | complies | Topic 6 |
| P-20 | Number of independent devices | departs | Topic 7 |
| P-21 | Choice of data shown disclosed | not enough detail to tell | Topic 7 |
| P-22 | Scatter fits the measurement | complies | Topic 7 |
| P-23 | Device RC and system response | departs | Topic 1; A-04 |
| P-24 | Fluence stated and varied | departs | Topic 3 |
| P-25 | 3-dB as half-power point | departs | Topic 4; B-02 |
| P-26 | Contact type characterized | departs | Topic 2; A-01 |
| P-27 | Spot size and reflection map | departs | C-04, C-05; Topic 3 |
| P-28 | Pump-probe component assignment | departs | Topic 5; E-05 |

## Effect on verdicts

No verdict changed.
