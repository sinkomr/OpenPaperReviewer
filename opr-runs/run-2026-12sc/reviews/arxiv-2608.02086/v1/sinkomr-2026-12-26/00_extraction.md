# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Adaptive Spectroscopy of Fast Two-level-system Dynamics in Superconducting Qubits
- **Authors (as printed):** Fabrizio Berritta, David Pahl, Lukas Pahl, William P. Banner, Gabriel Cutter, Jan A. Krzywda, Spencer Weeden, Shravan Patel, Paul Buttles, Stanislav Eilhart, Michael Gingras, Bethany M. Niedzielski, Robert McDermott, Mollie E. Schwartz, Kyle Serniak, Max Hays, Jeffrey A. Grover, William D. Oliver
- **Server / version:** arXiv:2608.02086v1 [quant-ph], 3 Aug 2026; 20 pages (8 main, 12 supplement). Public.
- **Notices:** the arXiv abstract page (fetched this run) lists v1 only, with no withdrawal comment; no ancillary files.

## 2. Abstract (verbatim)

"Parasitic two-level-system (TLS) defects are a major source of energy relaxation and temporal instability in superconducting quantum processors. Our sub-second adaptive spectroscopy reveals telegraphic switching of TLSs with a characteristic timescale of a few seconds and spectral diffusion with diffusivity D ≈ 0.9 MHz2 s−1 . These timescales are about 3 × 102 times faster than what is observed in conventional nonadaptive spectroscopy, which typically requires hours of measurement time. We resolve such fast dynamics on a field-programmable gate array (FPGA)-based controller that enables measurement of frequency- and time-resolved relaxations with sub-second temporal resolution in flux-tunable superconducting qubits. We observe similar defect dynamics across multiple qubits in independently fabricated devices measured in different laboratories. We correlate TLS-induced fluctuations with gate-level errors using randomized benchmarking. Our results reveal a previously inaccessible regime of frequency-resolved TLS dynamics and redefine the timescales relevant to TLS-aware characterization and calibration of superconducting quantum processors."

The listing abstract is the same apart from TeX markup.

## 3. Figures, tables and equations

- **Fig. 1, p. 2:** schematic; (c) is a zoom of Fig. 2(a).
- **Fig. 2, p. 3:** Γ1(f, t) maps, Device A. (a) Q1, 500 MHz span, 0–780 s, colour 20–40 kHz; upper feature near 4.82–4.87 GHz and lower near 4.71–4.76 GHz, alternating. The upper one is on most of the time (by eye). "0.78 s" per sweep; caption τsw ≊ 2.2 s. (b) Q2 zoom, about 0–1025 s, 10–20 kHz; feature near 4.80–4.83 GHz that jumps between positions; D ≈ 0.93 MHz² s⁻¹. (c) Q3 zoom, about 0–1040 s; narrow feature near 4.90–4.91 GHz.
- **Fig. 3, p. 4:** Device B. (a) map near 6.02–6.04 GHz, about 560 s, 80–120 kHz. (b) interleaved RB infidelity (left axis, about 2.0–3.3 × 10⁻³) and tgate Γ1/3 (right axis, about 0.5–1.1 × 10⁻³), 5 s moving averages, different axis scales and offsets. ρ0 = 0.618 (on TLS), −0.0507 (off TLS).
- **Fig. S1, p. 9 of PDF:** Device A layout (six qubits); micrograph of a device "nominally identical" to Device B; "middle qubit (Q2)".
- **Fig. S2, S3:** telegraph analysis of the Fig. 2(a) data. S3: band correlation ρ = −0.36 (top-10 score), −0.52 (integrated).
- **Fig. S4, S5:** two-state Gaussian HMM; S4(b) clusters.
- **Fig. S6:** posteriors of k01, k10, τsw.
- **Fig. S7:** Allan deviation, peak near 4 s; empirical curve inside the band up to about 40 s.
- **Fig. S8, p. 17:** Q2 diffusion: tracked trajectory in a window −240 to −265 MHz detuning (the track sits flat on the −240 MHz edge around 120–180 s and 690–720 s), PSD, MSD with OU fit (plateau about 57–60 MHz²).
- **Fig. S9, p. 19:** on/off-TLS RB. Panel labels read "ρ0 = 0.118" (on) and "ρ0 = −0.002" (off), read at 400 dpi; text gives 0.618 and −0.0507.
- **Fig. S10, p. 20:** wide scans: Device A Q2, Q3; Device B Q2 (a following cooldown).
- **Eqs. S.1–S.4** (map smoothing, median-over-time subtraction, band score), **S.12–S.14** (k01 = 0.185+0.026−0.023 Hz, k10 = 0.269+0.036−0.032 Hz, τsw = 2.20+0.24−0.22 s), **S.17–S.24** (Viterbi tracker λ = 10; D = 0.93+0.18−0.22 MHz² s⁻¹, τc = 32+13−11 s; grid D 0.70–0.96), **S.25–S.29** (RB comparison; circular-shift p = 5.0×10⁻⁴ on, 0.64 off).

## 4. Methods

- **Samples.** Abstract: "multiple qubits in independently fabricated devices measured in different laboratories". Sec. II: Device A (uncoupled flux-tunable transmons, IQCC, maximum frequency near 5.1 GHz; six qubits per Fig. S1) and Device B (tunable couplers, MIT, near 6.2 GHz; three-qubit chip). Data shown: A Q1, Q2, Q3; B one qubit (Q2). No Discussion sample list.
- **Instruments.** Quantum Machines OPX1000; Bluefors XLD fridges (<10 mK; ≈13 mK); wiring in SM I.
- **Protocol (p. 2).** Two-parameter Bayesian update of Γ1 (Ref. [27]); τ_{i+1} = c/Γ̂1 with c = 0.1; prior reset per estimate; N = 30 (maps), N = 40 (RB run); 1.5 µs readout, ≈3 µs depletion, ≈2.2 µs update; ≈1.5 ms per estimate; 1 MHz steps; interleaved Ramsey check of ±1 MHz; likelihood with misclassification α, β [46].
- **RB.** 300 random sequences, depths in powers of two to 2048; ≈0.186 s per interleaved repetition; tgate ≈ 20 ns.
- **Unstated.** α and β values; prior parameters; per-point uncertainty of Γ̂1; β/α calibration; T1 range at the RB point; units of the Viterbi penalty λ and of the signal it penalizes; band and window selection rule; time step of the Q2/Q3 sweeps (5 blocks of 200 samples ≈ 204 s each implies ≈1.02 s); off-TLS detuning in MHz; number of TLSs or qubits screened before choosing those shown; cooldown dates.

## 5. Supplementary material

Supplied inside the PDF (Sections I–V, Figs. S1–S10). Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Telegraphic switching with a timescale of a few seconds (τsw ≈ 2.2 s) | Abstract; III.A; IV | 2 |
| H2 | Spectral diffusion with D ≈ 0.9 MHz² s⁻¹ | Abstract; III.A; IV | 2 |
| H3 | About 3×10² times faster than conventional nonadaptive spectroscopy | Abstract; III.A; IV | 3 |
| H4 | FPGA adaptive estimation gives sub-second frequency- and time-resolved maps | Abstract; II; III.A | 2 |
| H5 | Similar defect dynamics across qubits, devices and laboratories | Abstract; III.A | 2 |
| H6 | TLS-induced fluctuations correlate with gate errors | Abstract; III.B; IV | 2 |
| H7 | Previously inaccessible regime; redefines the relevant timescales | Abstract; IV | 3 |

## 8. Open questions

- Q-1 (p. 19): why do the S9 panel labels give ρ0 = 0.118 and −0.002 when the text gives 0.618 and −0.0507?
- Q-2 (pp. 12–13): does subtracting the median over time remove the more occupied telegraph state from the band scores?
- Q-3 (pp. 12–15): do the state populations (0.52, 0.48 hysteresis; k01/(k01+k10) = 0.41 for HMM) match the map of Fig. 2(a)?
- Q-4 (p. 17): can the OU/MSD form tell diffusion from switching among a few levels?
- Q-5 (p. 18): how does D depend on the tracker penalty outside 5–20, and what are its units?
- Q-6 (p. 2): what is the per-point uncertainty of Γ̂1 with c = 0.1 and N = 30?
- Q-7 (p. 4): are prior diffusivities converted correctly, and which values give the factor 3×10²?
- Q-8 (p. 3): Fig. 2(b),(c) sweeps appear to be ≈1.02 s apart; is "sub-second" true of them?
- Q-9 (pp. 3, 4): "approximately two orders of magnitude" (tens of minutes against 0.78 s is three).
- Q-10 (p. 4): does the RB excursion match the size predicted from Γ1, given separate axes?
- Q-11: no text addressed to a reviewer or an AI system was found.
