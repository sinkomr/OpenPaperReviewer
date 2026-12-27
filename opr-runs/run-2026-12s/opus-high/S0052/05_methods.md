# Phase 5: Methods deep-dive

## Topic 1: SAW delay-line design and acoustic mode

**What the paper does.** 128° Y-X LiNbO3 with Al IDTs, w = g = 4 µm, λ = 16 µm (p. 3); harmonics in Fig. 1(b) at odd multiples of ≈ 0.32 GHz; delay line 4.2 mm, a 4 × 4 mm² Co film "separated from the nearest IDTs by approximately 1 mm" (p. 3).

**What standard practice requires.** The fundamental frequency, the velocity it implies and its agreement with the substrate's Rayleigh velocity are stated [C-001] (3912 m/s on 127.86° Y-X LiNbO3); the geometry is reported consistently. The choice of 128° Y-X LiNbO3 for efficient Rayleigh-wave generation is sound and is the substrate used in [C-001].

**Assessment.** Gap. λ = 16 µm with f₁ ≈ 0.32 GHz implies ≈ 5.1 km/s, ≈ 30 % above the Rayleigh velocity (A-03); 1 + 4 + 1 mm does not fit in 4.2 mm (A-04). Either the wavelength or the mode identity is misreported. Harmonic strengths at a 0.5 metallization ratio differ between [C-003] (5th, 9th, 13th strongest) and [C-001] (3rd, 5th, 7th, 11th used; 9th, 13th weak), so the presence of a strong 11th harmonic is not itself a finding.

**Claims affected.** A-03, A-04; through the mode identity, E-03.

**What would close it.** Measured f₁ (from S11), the derived velocity, and the IDT and film dimensions measured on the device.

## Topic 2: Time gating and separation from electromagnetic crosstalk

**What the paper does.** A gate "centered at 145 ns with a width of 45 ns" (p. 3). No time-domain trace is shown.

**What standard practice requires.** Gating that places the window on the acoustic transit and excludes the prompt electromagnetic signal and triple transits [C-002], [C-003]; the gate in [C-001] (same centre and width) was used with L = 438 µm, where the transit is ≈ 112 ns.

**Assessment.** Gap. For 4.2 mm at 3912 m/s the transit is ≈ 1.07 µs (≈ 0.82 µs even at 5120 m/s); the stated gate corresponds to 0.48–0.66 mm of acoustic path (A-05). Every SAW result depends on this step; as reported it does not isolate the acoustic signal through the Co film.

**Claims affected.** A-05, C-06, C-08, E-03, E-05, E-06.

**What would close it.** The time-domain S21 with the acoustic pulse, the prompt crosstalk and the gate marked; ideally ΔS21 for gates on and off the acoustic pulse.

## Topic 3: Normalization and definition of ΔS21

**What the paper does.** dB → linear, subtract reference device from Co device, show the result "in logarithmic units" (p. 6). S21 is plotted in positive dB (Figs. 1(b), 3).

**What standard practice requires.** A same-device normalization S21(H)/S21(H_off) [C-002], a stated reference level, and raw traces beside processed ones.

**Assessment.** Gap. The stated procedure cannot give the 0 dB baselines of Fig. 4 for "no difference" and loses the sign of the difference; the positive dB values need an unstated reference (C-01). The cross-device subtraction mixes device-to-device differences (IDT insertion loss, film loading) into ΔS21. Sound aspect: the raw-looking S21 maps of both devices (Fig. 3(a)–(b)) are shown beside the difference (Fig. 3(c)), so the field-localized maximum can be seen without the subtraction.

**Claims affected.** C-01, C-06, D-04 (magnitude only), E-06.

**What would close it.** The exact formula, the reference level, and ΔS21 recomputed as a same-device normalization.

## Topic 4: Controls and tests of the acoustic, magnetoelastic origin

**What the paper does.** A bare LiNbO3 device as reference (Fig. 3(b)); three harmonics (Fig. 4).

**What standard practice requires.** The field-orientation dependence as the fingerprint of acoustically driven FMR [C-003], with the drive vanishing at particular angles [C-002] (Eq. 11), [C-001] (θ = 90°); stating θ.

**Assessment.** Gap. The bare device is a sound null for the substrate (C-04, C-05). But θ is never stated (A-07), no angle series is shown, and no test separates acoustic excitation from direct electromagnetic excitation of the Co film, which the paper's own Fig. 2(a) shows produces a resonance at the same field and frequency (C-08, C-09). The harmonic series, meant as a control, contradicts its own explanation (D-02, D-03).

**Claims affected.** A-07, C-08, C-09, E-03, E-04, E-05.

**What would close it.** ΔS21 peak height vs θ, compared with the magnetoelastic prediction; a field-reversal sweep.

## Topic 5: Conventional FMR and the Kittel fit

**What the paper does.** A "representative" spectrum at 3.52 GHz (Fig. 2(a)); five resonance points with a Kittel fit, γ fixed at 2.8 GHz/kOe, 4πM_eff = 6900 G (Fig. 2(b)).

**What standard practice requires.** Fitted H_res and ΔH with uncertainties; a two-parameter Kittel fit (g and M_eff) or a justified γ (unverified judgement, P-29).

**Assessment.** Sound in its core: the Kittel curve describes the points within ± 0.1 GHz (B-04), and using independent conventional FMR to predict where SAW features should occur is good design. Gaps: the Lorentzian fit the caption describes is not shown (B-02); no linewidth or uncertainty is given (B-03, B-05); fixing γ moves 4πM_eff by ≈ 20 % per 10 % in γ (B-05); Fig. 2(b)'s vertical axis is mislabelled (B-07).

**Claims affected.** B-02, B-03, B-05, B-07.

**What would close it.** Fit curves and parameters with uncertainties; a free-g fit.

## Topic 6: Consistency between the FMR and SAW measurements

**What the paper does.** Compares the field of the SAW feature with the Kittel curve (Figs. 3–4).

**What standard practice requires.** Agreement of both position and width between the SAW-driven response and conventional FMR ([C-001]: SAW-FMR linewidth "very similar to those from waveguide FMR"), at every frequency used.

**Assessment.** Gap. Position agrees at 3.52 GHz (220.7 vs 221.9 Oe, D-04), a sound and checkable result. Width does not: ≈ 11 Oe for the SAW feature against ≈ 120 Oe for FMR at the same frequency (C-03). At the 7th and 9th harmonics the Kittel fields (91.5, 150.1 Oe) are inside the scanned windows but no feature appears (D-02, D-03).

**Claims affected.** C-03, C-07, D-02, D-03, D-06, E-04, E-09.

**What would close it.** Field position and width of the SAW feature vs frequency across several harmonics and within each passband, against H_res(f) and ΔH(f).

## Topic 7: Replication, uncertainty and statistics

**What the paper does.** One Co device, one bare device, one sweep per harmonic shown; no error bars or uncertainties.

**What standard practice requires.** Repeated sweeps (up and down), a second device, noise levels and uncertainties on headline values.

**Assessment.** Gap. The single-device design limits every claim, though for a resonance coinciding with an independently measured field this is ordinarily a Minor matter; it does not by itself change a verdict here. The Fig. 4 baselines (± 0.05 dB) indicate low noise.

**Claims affected.** C-06, E-05 (the "systematic comparison" is one pair of devices).

**What would close it.** Repeat sweeps and a second Co device.

## Topic 8: Availability

**What the paper does.** "Data will be made available on reasonable request." No code.

**What standard practice requires.** A repository with an identifier for the data behind the main results.

**Assessment.** Gap. The raw time-domain data needed to resolve Topics 2 and 3 are not available to a reader.

**Claims affected.** none directly.

**What would close it.** Deposit the raw VNA data (frequency and time domain) and the FMR spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail or code | departs | Topics 3, 8; C-01 |
| P-3 | Uncertainty on quantities | departs | B-02, B-03, B-05; Topic 7 |
| P-4 | Uncertainty propagated | departs | B-05 |
| P-5 | Calibration and S21 reference | departs | C-01; Topic 3 |
| P-6 | Null control | complies | C-04, C-05 |
| P-7 | Protection against expectation | not enough detail to tell | not stated in the paper |
| P-8 | Alternatives tested by measurement | departs | C-08, C-09; Topic 4 |
| P-9 | Processing steps described | departs | C-01, A-05; Topics 2–3 |
| P-10 | Unprocessed data shown | complies | Fig. 3(a)–(b); Topic 3 |
| P-11 | Robustness to processing | departs | A-05; Topic 2 |
| P-12 | Tier-3 evidence strength | departs | E-01, E-06, C-07 |
| P-13 | Independent lines of evidence | departs | E-03, E-04, D-06; Topic 6 |
| P-14 | Conclusions matched to results | departs | E-01, E-06, E-08, E-09 |
| P-15 | Values beyond limits | departs | C-01 (positive dB S21); C-07 |
| P-16 | Same samples and values everywhere | departs | A-03, A-04 |
| P-17 | Numbers recomputable | departs | A-05, D-02, D-03 |
| P-18 | Figures show what text says | departs | B-02, B-07, C-03 |
| P-19 | Separate panels, separate data | complies | Fig. 3(a) vs 3(b) differ (C-04) |
| P-20 | Number of independent samples | departs | Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | C-06; Topic 7 |
| P-22 | Analysis choices disclosed | not enough detail to tell | B-01 ("representative"); D-01 |
| P-23 | Scatter fits the measurement | complies | D-01, D-04 (baseline ± 0.05 dB) |
| P-24 | Gate matches acoustic transit | departs | A-05; Topic 2 |
| P-25 | Same-device normalization | departs | C-01; Topic 3 |
| P-26 | Field-angle dependence | departs | A-07, C-08; Topic 4 |
| P-27 | SAW feature width vs FMR linewidth | departs | C-03; Topic 6 |
| P-28 | Wavelength, frequency, velocity consistent | departs | A-03; Topic 1 |
| P-29 | γ and M_eff fitted with uncertainties | departs | B-05; Topic 5 |

## Effect on verdicts

No verdict changed.
