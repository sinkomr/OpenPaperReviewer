# Review of "Phonon-Bottleneck-Governed Ultrafast Hot-Carrier Super-Diffusion in Transition Metal Dichalcogenides"

| | |
|---|---|
| Paper | arXiv:2609.10500, v1 (9 September 2026) |
| Notices on the paper | none found (arXiv abstract page, read 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures picosecond photocurrents at MoS2/Au and MoSe2/Ag contacts with an on-chip sampling switch. It attributes them to hot-carrier super-diffusion whose duration is set by a hot-phonon bottleneck. The measured decays stand: about 50 ps and 14 ps at zero bias, nearly independent of where the light falls, with a fast part that keeps its sign under bias. The explanation does not stand on the evidence shown. The most important reason is in Fig. 4. The optical traces in Fig. 4a decay faster in thicker flakes, while Fig. 4c plots lifetimes from them that grow with thickness, and the claimed match with the electrical response rests on those lifetimes. Super-diffusion is not measured either: no carrier spread, electron temperature or diffusion constant is reported, and the two references cited for it could not be found.

**In plain language.** The authors shine very short laser pulses on the edge between a metal and an atomically layered semiconductor, and see an electrical pulse that lasts tens of trillionths of a second. That measurement looks sound. They then say the pulse is short because energetic electrons race into the metal, and that vibrations of the crystal set the timing. The graph meant to show the link to vibrations disagrees with the raw curves beside it, and simpler causes, such as electrons being lost at surface defects, were not tested.

## 2. What the paper establishes

- **Zero-bias picosecond photocurrents (B-01).** One MoS2/Au and one MoSe2/Ag device have decays of the stated sizes. The on-chip switch removes the slow external electronics, and the 14 ps decay shows that the readout does not limit the 48.5 ps one (part of A-02).
- **A decay constant that hardly depends on position (C-01).** Eleven positions across the MoS2/Au edge give 38–50 ps.
- **Two components with different bias behaviour (C-06, part of C-04 and C-09).** A slow component is linear in bias and reverses with it. A fast one keeps its sign. Drift in the applied field is therefore not the source of the zero-bias signal.

Together these are compatible with a photothermoelectric current, which is already known at MoS2 contacts [C-010], [C-011].

## 3. Main problems

### 3.1 Critical

#### I-1: The optical lifetimes in Fig. 4c do not follow from the traces in Fig. 4a (D-04, D-05)

The abstract says the electrical response time is "quantitatively synchronized" with the phonon scattering lifetime. Fig. 4c supports this with optical lifetimes of 32, 45 and 65 ps for 5, 13 and 30 nm. The traces they come from run the other way (Fig. 4a, p. 10). After 50 ps the remaining signal is 0.53, 0.36 and 0.12 for 5, 13 and 30 nm.

Free bi-exponential fits to the digitized traces give slow constants near 173, 91 and 58 ps and fast ones near 23, 8 and 12 ps. The plotted values can be reached only by taking the faster constant for the two thin flakes and the slower one for the thick flake. Swapped labels in Fig. 4a would repair the order but not the values. The paper does not say which constant it uses.

As plotted, the optical decay shortens with thickness while the electrical one lengthens from 29 to 70 ps. The comparison also has only three points, no uncertainty on the optical values, and different pump wavelengths (680 and 400 nm).

*What would resolve it:* the raw traces and fit parameters for all three flakes, optical and electrical.

#### I-2: No evidence ties the decay to phonons, so the title claim and the design principle do not stand (D-02, D-03, D-06, D-08, E-01)

Even with matching times, the probe is not specific to phonons. It sits on the A exciton (p. 12) and responds to carriers. Published pump–probe work on MoS2 finds lifetimes that grow with layer number and assigns them to recombination at surface defects [C-002]. The photocurrent times in Fig. 4c run in that direction, and the paper does not consider this cause.

Known phonon data do not help the claim. The E2g mode has the same dephasing time, about 7 ps, in monolayer and bulk [C-003]. Calculated lifetimes are about 5 ps for the polar modes, although one non-polar mode reaches 38 ps [C-004].

The argument for a blocked Klemens channel uses the wrong condition. The channel closes when an optical phonon has more than twice the highest acoustic frequency. In MoS2 twice the top acoustic frequency is about 480 cm⁻¹, above the modes at 403 and 424 cm⁻¹ [C-004]. Hot carriers in few-layer MoS2 are reported to cool in about 0.6 ps with hot phonons involved [C-005], some 80 times faster than the decay they are said to sustain.

MoSe2 does not test the idea: there is one photocurrent trace, no optical measurement, a different metal and no stated thickness. With the link unproven, "phonon engineering" is a proposal. No device is changed through its phonons alone.

*What would resolve it:* the decay against fluence, temperature and encapsulation, and a phonon-specific measurement.

#### I-3: Super-diffusion is named but not measured (B-04, C-03, C-08, C-10)

Super-diffusion is a statement about how a carrier cloud spreads with time. The paper shows no spread, electron temperature or diffusion constant (p. 6). It infers the mechanism from a fast decay, a constant lifetime and bias immunity.

- A fast decay also results when carriers recombine before collection. A 3–5 ps response in MoS2 detectors has been explained by capture at defects, at the cost of efficiency [C-001]. No efficiency is reported here.
- A constant lifetime does not test transit, which shows as a delay. Reaching the contact from 2 µm away within 45 ps would need about 440 cm²/s, and from 4 µm about 1800 cm²/s. Values that high are known for electronic heat in graphene, about 2,000 cm²/s [C-014], but in gold the fast regime is 95 cm²/s and lasts a few picoseconds [C-006]. The paper's own numbers, a mobility below 100 cm²/Vs and a tenfold hot-carrier gain, give at most 26 cm²/s, or about 0.5 µm in 45 ps. Scattered light reaching the junction would also give a constant lifetime, and there is a signal with the spot 4 µm inside a 200 nm Au electrode.
- The photocurrent pump is resonant with the A exciton, so carriers start with little excess energy at that valley.
- References 14 and 21, cited for the large hot-carrier diffusion coefficient, do not match any work that could be found. The nearest works by the same first authors concern graphene [C-014], gold [C-006] and a perovskite [C-012].

*What would resolve it:* time-resolved imaging of the carriers in the channel under the device pump conditions.

### 3.2 Major

#### I-4: A built-in contact field is not excluded (A-01, C-07, C-09)

The contacts are called Ohmic throughout, but no current–voltage data are shown. The control compares WSe2/Au with MoS2/Au, which changes the semiconductor along with the contact. The paper's own reference 10 finds that the photovoltaic effect dominates at multilayer MoS2 contacts in one gate regime [C-011]. The devices have a gate, and only 0 V is reported. *What would resolve it:* I–V curves, and the transient of one flake against gate voltage.

#### I-5: The fast component is not shown to be bias-immune (C-04, C-05)

The caption of Fig. 3e promises response time, but the axis is current. No lifetime against bias is shown. The two fits that are drawn give about 40 ps at +0.3 V (Fig. 3a) and 20 ps at −0.3 V (Fig. 3c). The fast amplitude at −0.3 V is 127 pA in Fig. 3c and 160 pA in Fig. 3e. The fit at −0.3 V is poor, so the change may not be real, but no figure shows a constant lifetime. Only the constant sign is clear. *What would resolve it:* all fits with parameters, uncertainties and residuals.

#### I-6: The bandwidths and the word "intrinsic" need qualification (A-02, B-02)

The "3-dB" line in Fig. 1c is at half current amplitude, which is −6 dB in electrical power. At 0.707 the curves give 3.2 ± 0.2 and 5.1 ± 0.3 GHz. For single exponentials with the stated lifetimes the half-amplitude points would be 5.7 and 19.4 GHz, so the quoted values depend on how the tails were handled. An offset of 10% of the peak is enough to bring 19.4 down to about 4 GHz, and the background subtraction is not described. No instrument response or device RC is given. *What would resolve it:* a longer raw record, a stated criterion and a measured impulse response.

## 4. Minor and cosmetic points

- B-03: the decay is not free of a tail. Fig. 2b levels at 12% of the peak out to 350 ps.
- C-02: the amplitude in Fig. 2d does not fall exponentially. It is flat for 1 µm and then drops sharply.
- C-01: the 4 µm peak is 82 pA in Fig. 2c and 12 pA in Fig. 2d.
- D-01: Fig. 4a shows no phonon dispersion. The 1.0 THz gap has no source; a calculation gives about 1.5 THz [C-004].
- D-07: references 5 and 6 do not treat MoSe2.
- A-03: sub-picosecond resolution is stated but not shown, and nothing depends on it.
- A-04: reference 7, cited for slow detectors, reports a 3 ps response.
- E-02: references 7 and 15 had already studied TMDC photocurrent in the picosecond time domain.
- E-03: dark current and responsivity are not reported.
- C-06: the slow amplitudes in Fig. 3f are larger than those drawn in Fig. 3a and 3c.
- The text cites Fig. 2d for lifetimes (inset of Fig. 2c) and a Fig. 4d that does not exist. WSe2 is missing from the Methods.
- The titles of references 19, 22, 24 and 25 differ from the published ones. References 17, 23 and 24 have a single author, not "et al."

## 5. Concerns raised at intake

None: standard review.

## 6. References

- **Could not be found as cited:** 14, 21 and 28. The cited pages belong to unrelated papers. They are the main support for super-diffusion (14, 21) and for faster cooling in MoSe2 (28).
- **Support in part:** 5 (a gap in MoS2, no value, no MoSe2), 10 (both contact effects, no nanosecond tails), 15, and 25 (fast phonon emission, but a 0.6 ps cooling time).
- **Does not support:** 6, for MoSe2.
- **Contradicts its use on p. 2:** 7.
- All other records match, apart from the title errors listed in section 4.

## 7. Methods

- **Sampling:** a suitable technique; response function missing.
- **Contacts and devices:** no electrical characterization, thickness for Figs. 1–3, or device count.
- **Spectra and fits:** window, baseline and fit choices interact and are not described.
- **Scanning:** a useful test with a stable result; spot profile and arrival times are missing.
- **Transient reflectance:** no test separates carriers from phonons.
- **Matching the experiments:** different pump wavelengths, three devices.
- **Availability:** data on request only.

## 8. What would settle the open questions

1. **(Resolves I-1)** Raw ΔR/R and photocurrent traces with fits for the 5, 13 and 30 nm devices.
2. **(Resolves I-2)** Decay time against fluence, temperature and encapsulation at one thickness, with a phonon-specific probe.
3. **(Resolves I-3)** Time-resolved imaging of the carrier spread in the channel, with 680 nm pumping.
4. I–V curves and the gate dependence of the zero-bias transient on one flake.
5. Fast lifetime and amplitude against bias, with uncertainties and residuals.
6. Impulse response of the line and traces to at least 1 ns.
7. MoSe2 and MoS2 at equal thickness with the same metal.
8. Correct citations for references 14, 21 and 28.

Items 1 to 3 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: parasitic delays eliminated, intrinsic response captured | established in part |
| B-01: lifetimes of 48.5 and 14.2 ps | established |
| B-02: intrinsic bandwidths of 4.4 and 7.5 GHz | established in part |
| C-01: lifetime independent of position | established |
| C-04: fast component immune to bias | established in part |
| C-08: hot-carrier super-diffusion is the mechanism | not established |
| C-09: conventional drift ruled out | established in part |
| D-05: response synchronized with phonon lifetime | contradicted |
| D-06: phonon bottleneck is rate-limiting | not established |
| E-01: phonon engineering established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ohmic contacts | 2 | Unsupported | Major | High |
| A-02 | Parasitic delays eliminated | 2 | Partially Supported | Major | Medium |
| A-03 | Sub-picosecond resolution | 1 | Unsupported | Minor | Medium |
| A-04 | Response times of earlier TMDC detectors | 1 | Partially Supported | Minor | High |
| B-01 | Relaxation lifetimes | 2 | Supported | none | Medium |
| B-02 | 3-dB bandwidths | 2 | Partially Supported | Major | High |
| B-03 | No slow tail | 1 | Contradicted | Minor | High |
| B-04 | Multi-GHz response proves hot-carrier extraction | 3 | Unsupported | Major | High |
| C-01 | Lifetime constant with position | 2 | Supported | none | Medium |
| C-02 | Exponential fall of the amplitude | 1 | Contradicted | Minor | High |
| C-03 | Constant lifetime excludes transit | 2 | Unsupported | Major | High |
| C-04 | Fast component amplitude and polarity under bias | 2 | Partially Supported | Major | High |
| C-05 | Fast component lifetime under bias | 2 | Contradicted | Major | Medium |
| C-06 | Slow component is photoconductive | 1 | Supported | none | High |
| C-07 | Schottky comparison | 2 | Unsupported | Major | High |
| C-08 | Hot-carrier super-diffusion as the mechanism | 3 | Unsupported | Critical | High |
| C-09 | Conventional drift excluded | 2 | Partially Supported | Major | High |
| C-10 | Hot diffusion coefficient | 3 | Unsupported | Major | High |
| D-01 | Phonon bandgap of MoS2 | 1 | Partially Supported | Minor | High |
| D-02 | Gap blocks the Klemens channel | 2 | Contradicted | Major | Medium |
| D-03 | Hot-phonon reservoir sustains the carriers | 3 | Unsupported | Major | High |
| D-04 | Phonon lifetime from ΔR/R against thickness | 2 | Contradicted | Major | Medium |
| D-05 | Response time synchronized with phonon lifetime | 3 | Contradicted | Critical | Medium |
| D-06 | Bottleneck as the rate-limiting step | 3 | Unsupported | Critical | High |
| D-07 | Narrower gap in MoSe2 | 1 | Partially Supported | Minor | High |
| D-08 | MoSe2 corroborates the framework | 2 | Unsupported | Major | High |
| E-01 | Phonon engineering established | 3 | Unsupported | Critical | High |
| E-02 | Gap in earlier work | 2 | Partially Supported | Minor | Medium |
| E-03 | Speed, dark current and self-power together | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Wang, C. Zhang, W. Chan, S. Tiwari, F. Rana, Ultrafast response of monolayer molybdenum disulfide photodetectors, Nature Communications 6, 8831 (2015) | full_text | confirmed |
| C-002 | H. Wang, C. Zhang, F. Rana, Surface Recombination Limited Lifetimes of Photoexcited Carriers in Few-Layer Transition Metal Dichalcogenide MoS2, Nano Letters 15, 8204 (2015) | full_text | confirmed |
| C-003 | L. Sun et al., Phonon Dephasing Dynamics in MoS2, Nano Letters 21, 1434 (2021) | abstract | confirmed |
| C-004 | Y. Cai, J. Lan, G. Zhang, Y.-W. Zhang, Lattice vibrational modes and phonon thermal conductivity of monolayer MoS2, Physical Review B 89, 035438 (2014) | full_text | confirmed |
| C-005 | Z. Nie et al., Ultrafast Carrier Thermalization and Cooling Dynamics in Few-Layer MoS2, ACS Nano 8, 10931 (2014) | abstract | confirmed |
| C-006 | A. Block et al., Tracking ultrafast hot-electron diffusion in space and time by ultrafast thermomodulation microscopy, Science Advances 5, eaav8965 (2019) | full_text | corrected |
| C-007 | M. Massicotte et al., Picosecond photoresponse in van der Waals heterostructures, Nature Nanotechnology 11, 42 (2016) | full_text | confirmed |
| C-008 | K. Kaasbjerg, K. S. Thygesen, K. W. Jacobsen, Phonon-limited mobility in n-type single-layer MoS2 from first principles, Physical Review B 85, 115317 (2012) | full_text | confirmed |
| C-009 | X. Li et al., Intrinsic electrical transport properties of monolayer silicene and MoS2 from first principles, Physical Review B 87, 115418 (2013) | full_text | confirmed |
| C-010 | M. Buscema et al., Large and tunable photothermoelectric effect in single-layer MoS2, Nano Letters 13, 358 (2013) | abstract | confirmed |
| C-011 | Y. Zhang et al., Photothermoelectric and photovoltaic effects both present in MoS2, Scientific Reports 5, 7938 (2015) | full_text | confirmed |
| C-012 | J. Sung et al., Long-range ballistic propagation of carriers in methylammonium lead iodide perovskite thin films, Nature Physics 16, 171 (2020) | abstract | confirmed |
| C-013 | K. Kaasbjerg, K. S. Bhargavi, S. S. Kubakaddi, Hot-electron cooling by acoustic and optical phonons in monolayers of MoS2 and other transition-metal dichalcogenides, Physical Review B 90, 165436 (2014) | abstract | confirmed |
| C-014 | A. Block et al., Observation of giant and tunable thermal diffusivity of a Dirac fluid at room temperature, Nature Nanotechnology 16, 1195 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Plot values were digitized from raster figures. Readings carry the uncertainties given in `00_extraction.md`. The fits to Fig. 4a are the reviewer's own, to digitized curves.
- Raw data were not available, and the paper has no supplementary material.
- C-003, C-005, C-010, C-012 and C-013 were read as abstracts only.
- Of the paper's references, 1–4, 8, 11–13, 16–20, 22–24, 26, 27, 29 and 30 were checked as records but not read. No verdict rests on what they say.
- References 14, 21 and 28 were searched for in Crossref, Europe PMC and arXiv. A work missing from those indexes would not have been found.
- The carrier density estimate in B-04 assumes a diffraction-limited spot and 5–10% absorption. The paper gives neither.
