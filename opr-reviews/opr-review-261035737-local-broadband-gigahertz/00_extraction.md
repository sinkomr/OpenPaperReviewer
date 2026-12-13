# Phase 0: Intake and extraction

Intake: standard review, stated in the request ("do a standard review, do not wait for answers"). No concerns were given; the intake question was not asked.

## 1. Bibliographic header

- **Title:** Local Broadband Gigahertz Spectroscopy via SQUID-on-Tip DC Readout
- **Authors (as printed):** Senne Vervoort (1), Lukas Nulens (1), Julia Baumgarten (2), Daan B. Boltje (4), Jessalyn DeVine (4), Alejandro V. Silhanek (2), Joris Van de Vondel (1), Kaveh Lahabi (3,4, corresponding)
- **Affiliations (as printed):** (1) Quantum Solid-State Physics, Department of Physics and Astronomy, KU Leuven, Belgium; (2) Experimental Physics of Nanostructured Materials, Q-MAT, Université de Liège, Belgium; (3) Huygens-Kamerlingh Onnes Laboratory, Leiden University, The Netherlands; (4) QuantaMap BV, Leiden, The Netherlands
- **Venue:** arXiv preprint, cond-mat.supr-con
- **Identifier:** arXiv:2610.35737
- **Version reviewed:** v1, submitted 26 Oct 2026 (PDF dated 27 Oct 2026); 22 pages including a Supplementary Information section (SI 7.1–7.8) and 66 references
- **Public:** yes
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2610.35737, opened 2026-12-13) shows only v1, no comments field, no journal reference, no ancillary files and no correction, withdrawal or other notice.
- **Disclosed affiliation of note:** two authors and the corresponding author list QuantaMap BV, the company whose commercial microscope is used (p. 3, ref. 39). Recorded as a bibliographic fact only.

## 2. Abstract (verbatim)

"Superconducting microwave circuits are shaped by their local electromagnetic environment, yet standard microwave measurements do not resolve the local fields and device features that govern their behavior. Here, we combine microwave spectroscopy, nanoscale magnetic sensing, and topographic imaging in a single tapping-mode SQUID-on-tip microscope. The nonlinear Josephson response converts local GHz excitations into Shapiro steps, enabling quantitative measurements of microwave frequency signals and their excitation strength using only DC readout. Applied to a superconducting coplanar waveguide resonator, local spectroscopy reproduces the power-dependent resonance and nonlinear bifurcation observed in microwave transmission measurements. Spatially resolved measurements map the microwave response while simultaneously recording topography and static magnetic features, including vortices and Meissner screening currents. Electromagnetic simulations reveal how coupling through the superconducting probe leads limits spatial resolution and guides localized detector designs. Together, these capabilities establish a platform for correlating microwave circuit dynamics with the local structural and magnetic environment of superconducting devices."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | Summary |
| 1 Introduction | pp. 2–3 | Motivation; limits of near-field microwave microscopy, NV and scanning-gate methods; prior SQUID approaches |
| 2 Measurement principle – SQUID-on-tip | pp. 3–5 | SQUID characterisation (Ic(B), IV, Rn, Vc, fc); Shapiro steps at 2.873 GHz; even/odd-step argument for current coupling; RSJ comparison to extract Iµw; PID scheme |
| 3 Broadband Microwave Spectroscopy with SQUID-on-tip | pp. 6–7 | λ/4 CPW resonator; S21 vs local ΔIc(f) at three powers, bifurcation |
| 4 Spatially resolved probing | pp. 7–8 | ΔIc, dV/dI and topography maps at shorted end; line scans vs Sonnet field and probe-flux model; Meissner currents and vortices |
| 5 Effect of point spread function | pp. 9–10 | ΔIc map at the 180° bend vs probe-flux simulation; discrepancy at position 1 |
| 6 Conclusion and outlook | pp. 10–11 | Summary and outlook |
| SI 7.1 | p. 11 | Fabrication |
| SI 7.2 | pp. 11–12 | Setup, wiring, filters, lock-in, RF chain |
| SI 7.3 | pp. 13–14 | Diode transmission baseline; Ic vs f 2–6 GHz; probe self-resonances |
| SI 7.4 | pp. 14–15 | RSJ model; current drive vs flux drive simulation |
| SI 7.5 | pp. 15–16 | Sonnet + Biot–Savart flux model of probe |
| SI 7.6 | pp. 16–17 | Power-to-field conversion, Table 1 |
| SI 7.7 | pp. 17–18 | Simulation vs experiment near resonator end |
| SI 7.8 | p. 18–19 | Field vs height |

## 4. Figures, tables, equations

- **Fig. 1a** (p. 4): probe sketch, 66° tilt, SEM of Nb/Cu nano-SQUID. Basis of B·n geometry.
- **Fig. 1b**: dV/dI vs I and By with −20 dBm at 2.873 GHz, plus Ic(By) without microwaves (period 28.3 mT). Basis of SQUID area and of Ic suppression.
- **Fig. 1c**: IV curves at 0, −20.8, −17 dBm with grey lines at V_n = nΦ0 f (n = 1–3), PID set point. Basis of frequency-quantised steps and of odd steps.
- **Fig. 1d**: measured dV/dI vs I and √P (threshold −31.8 dBm) and RSJ current-drive simulation. Basis of Iµw calibration and linear Ic suppression.
- **Fig. 2a**: resonator layout, SQUID position at shorted end. **2b**: Sonnet field through SQUID along resonator (13 dBm). **2c**: S21·Pin vs f at −40, −33, −26 dBm. **2d**: ΔIc vs f at same powers. **2e**: dV/dI vs I and f at −26 dBm, steps to n = 7. Basis of the headline "local spectroscopy reproduces ... bifurcation".
- **Fig. 3a–c** (p. 9): topography, ΔIc, dV/dI maps at shorted end (−29 dBm). **3d,e**: normalised line scans vs simulated B and simulated probe flux. **3f**: dV/dI map at x = −2155 µm showing vortices. Basis of imaging, PSF and static-feature claims.
- **Fig. 4a–c** (p. 10): ΔIc map at 180° bend; simulated probe flux; flux distributions at six positions. Basis of lead-coupling PSF claim.
- **Fig. 5** (SI): wiring and filter schematic. **Fig. 6**: dV/dI curves integrated to give Fig. 1c. **Fig. 7**: Schottky-diode transmission, 2.5–5 GHz, with strong baseline ripple. **Fig. 8**: Ic vs f, 2–6 GHz, probe resonances 2–3.1 GHz, resonator seen non-locally. **Fig. 9**: RSJ IV for no drive, current drive, flux drive. **Fig. 10**: probe geometric model. **Fig. 11**: simulated flux and measured Ic near resonator end. **Fig. 12**: field vs height, 1% at 80 µm.
- **Table 1** (p. 17): Pin → Psamp → Bµw conversion.
- **Eqs. 1–6** (SI 7.4): RSJ and SQUID-interference relations.

## 5. Methods summary

- **Sample:** one λ/4 hanger CPW resonator, 50 nm Nb on 4 nm Ti, high-resistivity Si (ρ > 20 kΩ·cm), EBL + MBE + lift-off; length 6.18 mm; designed 4.8 GHz; measured fr = 4.1024 GHz, loaded Q = 5030. Flux line at shorted end.
- **Probe:** commercial QuantaMap tapping-mode SOT; Nb/Cu/Nb proximity-junction DC SQUID on Akiyama self-sensing AFM probe; Ic = 76.5 µA, Rn = 2.6 Ω, Vc = 199 µV, fc = 96.2 GHz; area 0.08 µm² from oscillation period (0.06 µm² from SEM).
- **Conditions:** SQUID at 2.9 K, sample at 870 mK, Bluefors cryostat (SI 7.2 says "closed-cycle helium refrigerator"); tip at 300 nm in tapping mode (Section 2); By = 0 mT for all microwave measurements.
- **Electronics:** current bias via Zurich MFLI with 10.4 kΩ series resistor; dI = 48 nA at 123 Hz lock-in; ~1 kHz ladder filters on SQUID lines. RF: SignalCore SC5511A source, 3 × 6 dB attenuators, bandpass filters, diode detector on output; VNA for global S21 (Section 3).
- **Imaging:** PID holds voltage at V1/2 and records bias current as proxy for Ic; simultaneous lock-in dV/dI and AFM topography. Pixel counts, scan speed, PID parameters and acquisition times are not stated.
- **Calibration:** power at sample = source − 5 dB (cable, "from transmission measurements") − 18 dB; Bµw from Sonnet scaling (1 µT at −25 dBm at 100 nm above centre conductor). No uncertainties.
- **Simulation:** RSJ model (no thermal noise) for current drive and flux drive; Sonnet method-of-moments with perfect conductor (fr 4.8 GHz), Biot–Savart FFT to 3D field, flux integrated over a 2D probe model excluding the SQUID, tip at 100 nm.
- **Statistics:** none; no repeated measurements, error bars or sample-to-sample comparison. One probe and one resonator.
- **Unstated:** whether S21 and SOT data were taken simultaneously or with the tip retracted; whether the tip detunes the resonator; temperature-dependence of the detection threshold; frequency at which the maps of Fig. 3/4 were taken relative to the bifurcation; power used in Fig. 11 simulation; processing of maps (background removal, normalisation method for line scans).

## 6. Supplementary material

Supplied: SI sections 7.1–7.8 are in the same PDF. The arXiv page lists no ancillary files. No supplementary item referred to by the text is missing.

## 7. Data and code availability

No data- or code-availability statement appears in the paper.

## 8. Headline claims

- **H-1** (Abstract; Sec. 2, p. 4–5): Shapiro steps give "quantitative measurements of microwave frequency signals and their excitation strength using only DC readout." Tier 2.
- **H-2** (Abstract; Sec. 3, p. 6; Conclusion): "local spectroscopy reproduces the power-dependent resonance and nonlinear bifurcation observed in microwave transmission measurements." Tier 2.
- **H-3** (Title; Sec. 3 p. 6): the SOT "can serve as a local broadband microwave probe." Tier 2.
- **H-4** (Sec. 2, p. 5; SI 7.4): the SQUID is driven by a microwave current (odd and even steps), not by flux through the loop; leads act as antennas. Tier 2.
- **H-5** (Abstract; Sec. 4): spatially resolved maps of the microwave response with simultaneous topography and static magnetic features (vortices, Meissner currents). Tier 2.
- **H-6** (Abstract; Sec. 5; Conclusion): "coupling through the superconducting contact leads dominates the point spread function and currently limits spatial resolution", from "experimentally validated electromagnetic simulations." Tier 2.
- **H-7** (Conclusion, p. 10): "the current detection sensitivity is limited primarily by the probe temperature." Tier 2.
- **H-8** (Abstract; Sec. 1; Conclusion): combination of "microwave spectroscopy, nanoscale magnetic sensing, and topographic imaging in a single" SOT microscope; "establish a platform". Tier 2.

## 9. Open questions

- Q-1: Is the flux-drive-gives-only-even-steps argument (SI 7.4) robust for a real, possibly asymmetric SQUID? Fig. 1b's Ic(B) minimum does not reach zero.
- Q-2: Could Ic suppression contain a heating contribution (tip at 2.9 K, sample at 870 mK) that biases the Iµw estimate?
- Q-3: Was the open end of the λ/4 resonator (electric-field maximum) ever measured, as the text says the geometry "enables distinguishing the sensitivity of the probe to electric and magnetic components"?
- Q-4: Fig. 3b's colour bar begins at about 2.5 µA, while the text says ΔIc "recovers to zero" in the ground plane. Which is right?
- Q-5: Tip height is 300 nm (Sec. 2) but 100 nm in simulations (SI 7.5, 7.6). Does it matter?
- Q-6: How is a 12.3 µA Ic reduction mapped to 13.9 µA microwave current, given the threshold discrepancy between experiment and simulation in Fig. 1d? SI 7.4 calls the agreement "excellent", Sec. 2 notes a discrepancy.
- Q-7: Fig. 4b (13 dBm) flux scale reaches 400 fWb, Fig. 11a reaches 4 fWb; Fig. 11's simulation power is not stated.
- Q-8: Is the "1–20 GHz" range demonstrated, or inferred from fc? Measurements cover 2–6 GHz with probe self-resonances.
- Q-9: Is "detection sensitivity limited primarily by the probe temperature" measured (e.g. threshold vs temperature) or only argued?
- Q-10: Are the red and white dots in Fig. 3f individual vortices? Any control (different cooling field, vortex density)?
- Q-11: No uncertainties for Bµw, Psamp, cable loss (−5 dB) or the detection threshold.
- Q-12: Does the probe perturb the resonator (frequency shift, Q change) when positioned at the shorted end?
- Q-13: Fig. 4b x-axis label reads "250" at the left end where −250 is expected; SI 7.2 gives attenuators as "−6 dBm".
- No text addressed to reviewers or AI systems was found.

## 10. Summary

The authors use a commercial tapping-mode SQUID-on-tip microscope whose Nb/Cu nano-SQUID develops Shapiro steps when it picks up microwaves. Step voltages match the drive frequency, and the critical-current reduction, compared with an RSJ model, gives the microwave current in the SQUID. Parked at the shorted end of a niobium λ/4 coplanar resonator, the probe reproduces the resonator's power-dependent and bifurcating resonance seen in transmission. Scanning gives maps of the microwave response together with topography, Meissner currents and vortices. The maps are much broader than the simulated field; a model that integrates the microwave flux over the probe's superconducting leads reproduces the broadening, so the authors conclude that the leads, acting as antennas, set the spatial resolution and that smaller leads would improve it.
