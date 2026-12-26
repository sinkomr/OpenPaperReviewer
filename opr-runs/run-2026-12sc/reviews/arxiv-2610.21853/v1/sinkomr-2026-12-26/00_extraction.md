# Phase 0: Extraction

## 1. Bibliographic header

- Title: Superconducting circuits host two-level systems with lifetimes exceeding one second
- Authors: Mathieu Féchant, Philipp Lenhard, Nicolas Gosling, Ritika Dhundhwal, Denis Bénâtre, Wolfgang Wernsdorfer, Thomas Reisinger, Ioan M. Pop
- Venue: arXiv preprint (quant-ph), arXiv:2610.21853v1, submitted 15 October 2026 (paper dated 16 October 2026). Publicly available.
- Notices on the landing page (https://arxiv.org/abs/2610.21853v1): none found; no journal reference, no ancillary files.

## 2. Abstract (verbatim)

"Understanding the microscopic environment of superconducting qubits is a central challenge for quantum technologies. Parasitic two-level systems (TLSs) of various microscopic origins are ubiquitous and limit qubit performance through decoherence, frequency drifts, and leakage. Recently, long-lived TLSs with lifetimes exceeding those of state-of-the-art qubits have been shown to induce correlated qubit dynamics, with direct implications for quantum error correction. Here, we perform wide-band quantum-jump correlation spectroscopy on flux-tunable transmon qubits and identify microscopic degrees of freedom that outlive the qubit by orders of magnitude. Pump–probe measurements at varying detunings from these objects reveal intrinsic lifetimes exceeding one second. Their weak coupling to the qubit, in the kilohertz range, is consistent with positional defects described by the standard tunneling model, without excluding other microscopic origins such as magnetic spin impurities or trapped quasiparticles. More broadly, these results establish superconducting qubits as a sensitive probe of exceptionally long-lived microscopic degrees of freedom and open a route toward their controlled access and functionalization."

The arXiv listing's abstract is the same.

## 3. Figures, tables and equations

- Fig. 1 (p. 1): schematic of qubit, long-lived TLS and Purcell rate.
- Fig. 2 (p. 2): passive quantum-jump spectroscopy against flux and Stark detuning, 3.92–4.00 GHz. (a) conditioned on |1⟩, colour 0.6–0.7; (b) conditioned on a downward jump, colour 0.1–0.5; lines labelled TLS 1–3 and DUST 1–2.
- Fig. 3 (p. 3): pump–probe. (b) N = 1 to 60, t_probe = 20 µs, t_delay = 600 µs, Solomon fits with Γqt = (70 µs)⁻¹, Γq = (50 µs)⁻¹. (c) N = 400, t_pump = 2 µs: return population peaks near 0.33 on resonance; off resonance it levels near 0.15.
- Fig. 4 (p. 4): (a) line profiles at δ_delay = 0.21 MHz, t_probe = 80 µs, delays 0–8 ms; FWHM ≈ 0.09–0.10 ± 0.01 MHz (read from the panel). (b) decay curves at δ_delay = 0.08, 0.21, 0.7, 4.7 MHz (longest delay ≈ 0.8 s); by the caption these belong to the 3.948 GHz TLS. (c) lifetime against detuning for three TLSs. Legend: f = 3.948 / 3.819 / 3.044 GHz, T_TLS = 0.3 / >2 / 4 s, g = 8 / 6 / 5 kHz. Longest plotted points, read from the panel (about ±10 %): 3.948 GHz: 0.36 s at 4.7 MHz; 3.819 GHz: 2.4 s at −1.4 MHz and 2.1 s at +1.7 MHz; 3.044 GHz: 3.3 s at 10.4 MHz, 1.35 s at 5.8 MHz, 1.2 s at 3.6 MHz.
- Eq. (1) (p. 4): Γ_TLS(δ) = Γ⁰_TLS + 2g²Γ/(Γ² + δ²), with Γ taken equal to the qubit Γ2.
- Fig. 5 (p. 8): devices; E_J and f01 against date (red, sample 1: E_J ≈ 14.5 then 12 GHz, f01 ≈ 3.96 then 3.81 GHz; green, sample 2: E_J ≈ 8.3 GHz, f01 ≈ 3.13 GHz).
- Fig. 6 (p. 9): setup.
- Table I (p. 9): 11 cooldowns, May 2025 to July 2026; T1 20–150 µs; T2 Ramsey 10–80 µs; TLS frequencies 3.948 (cooldown 3, T2 10–20 µs), 3.819 (cooldown 4, T2 50 µs), 3.044 GHz (cooldown 9, T2 20 µs).
- Eq. (S.1), Fig. 7 (p. 10): Stark-shift formula and calibration.
- Fig. 8 (p. 11): uncalibrated and calibrated spectroscopy against Stark-tone distance.
- Fig. 11-type unnumbered panel (p. 11): T1 and Tφ against detuning for TLS 1, and jump-conditioned decays. T1 ≈ 62 ± 8 µs off resonance, ≈ 33 ± 5 µs on resonance, dip FWHM ≈ 0.10 ± 0.02 MHz (read from the panel).
- Fig. 9 (p. 12): spectroscopy showing a line near 3.824 GHz.
- Fig. 10 (p. 13): spectroscopy showing a line near 3.0445 GHz over about ±0.08 Φ0.

## 4. Methods

- Samples: two tantalum transmons with Al/AlOx/Al SQUID junctions on sapphire (pp. 2, 8). Text (p. 2): sweet spots 3.9 GHz (sample 1) and 3.1 GHz (sample 2), E_J 8.3 and 14.42 GHz, E_c 0.164 and 0.147 GHz, resonators 6.906 and 7.493 GHz, χ ≈ 2 MHz. Three TLSs are reported, found over the two qubits (p. 12).
- Readout: 1 µs single shot, 40 µs Stark-shifted wait (p. 2). Stark tone calibrated by two-tone measurements (p. 10). The first detuning series on TLS 1 used flux offsets; later ones used the Stark shift (p. 10).
- Pump–probe: active reset to |1⟩, resonant interaction repeated N times, delay at δ_delay, M1, t_probe on resonance, M2 (pp. 3–4). Solomon-equation fits; exponential fits to decay curves; Purcell fits with Γ fixed to 15, 50 and 7 µs (p. 4).
- Left unstated: N and t_pump for Figs. 4a–c; number of shots and repetition period; how the background was removed in Fig. 4b; how lifetimes, their error bars and T_TLS, g uncertainties were obtained; which device carries which TLS in the main text; qubit state and drive during long delays; how many TLSs were seen but not measured.

## 5. Supplementary material

Sections I–IV are inside the PDF (pp. 8–13). Nothing the main text refers to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Degrees of freedom outlive the qubit by orders of magnitude (abstract; tier 2).
2. Intrinsic lifetimes exceeding one second (title, abstract, conclusion; tier 3).
3. Weak coupling, in the kHz range (abstract; tier 2).
4. Consistent with standard-tunneling-model positional defects, other origins not excluded (abstract; tier 1).
5. Qubits are a sensitive probe and open a route to controlled access (abstract; tier 1).

## 8. Open questions

- Q-1: E_J values in the text against Fig. 5 and f01 ≈ √(8 E_J E_c) − E_c (p. 2)?
- Q-2: Is a 0.1 MHz linewidth close to Γ2 = 1/(15 µs) (pp. 2, 4)?
- Q-3: Where are the raw decay curves for the lifetimes above 1 s (p. 4)?
- Q-4: Why is T2 = 7 µs used for the 3.044 GHz TLS when Table I gives 20 µs?
- Q-5: 3.819 GHz (Fig. 4, Table I) or 3.824 GHz (p. 12)?
- Q-6: Is 1 % excited population consistent with 10 mK at 3.13 GHz (p. 13)?
- Q-7: Is Eq. (S.1) the standard ac Stark shift (p. 10)?
- Q-8: Does extrapolation from Ref. [45] give seconds (p. 5)?
- Q-9: Can three points support a g–lifetime scaling (p. 5)?
- Q-10: Does the measured on-resonance rate (70 µs)⁻¹ agree with g = 8 kHz and T2 = 15 µs (pp. 3–4)?
- Q-11: Refs. [32] and [40] are the same paper.
- Q-12: TLS 2 and TLS 3 in Fig. 2 and in Figs. 9–10 appear to be different objects under the same names?

No text addressed to a reviewer or an AI system was found.
