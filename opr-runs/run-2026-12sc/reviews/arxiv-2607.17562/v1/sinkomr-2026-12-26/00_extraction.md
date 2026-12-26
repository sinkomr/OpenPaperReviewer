# Phase 0: Extraction

## 1. Bibliographic header

- Title: Temporal Diffraction Grating for Engineered Superconducting Qubit Dissipation
- Authors as printed: Pratik J. Barge, Kater W. Murch
- Server: arXiv, quant-ph. Identifier: arXiv:2607.17562, v1 (submitted 20 Jul 2026; dated July 21, 2026 on the paper)
- Public: yes
- Notices: arXiv abstract page (https://arxiv.org/abs/2607.17562v1) read on 2026-12-26: no withdrawal, correction or comment other than "10 pages, 4 figures". No journal reference shown. No ancillary files listed.
- Experimental: yes (new measurements on one transmon–resonator device), so in scope for the batch.

## 2. Abstract (verbatim)

"Parametric frequency modulation is a standard tool in superconducting circuits for activating tunable interactions and implementing quantum gates. Here, we engineer dissipation in a flux-tunable transmon qubit by using sideband modulation to bring it into resonance with a lossy resonator, opening an on-demand Purcell decay channel. We find that pulsing this channel on and off does not simply lower the time-averaged decay rate; instead, it reorganizes the dissipation spectrum into a structured interference pattern. A Chebyshev-propagator model for the repeated on/off block reproduces the measured spectra and reveals a close structural correspondence to N-slit Fraunhofer diffraction, with each on-window acting as a temporal aperture. By varying the pulse duration and duty cycle, we demonstrate control over the spacing, contrast, and envelope of the dissipation spectrum. These results establish pulsed parametric modulation as a direct method for shaping engineered dissipation in superconducting circuits and provide a new control knob for open quantum system dynamics."

The listing abstract matches.

## 3. Figures, tables, equations

No tables. The line plots of Figs. 1b and 3a–c are vector graphics in the PDF; values marked "extracted" below were taken from the path coordinates and calibrated on the axis tick marks (reading uncertainty about ±0.02 MHz and ±0.01 in Pe). Heat maps are raster images.

- Fig. 1a (p. 2): schematic of flux-modulation setup (source, switch, bias tee, fast flux line).
- Fig. 1b (p. 2): Pe vs Δm/2π, continuous (black) and pulsed (red), τon = τoff = 400 ns; N and total duration not given. Extracted: continuous minimum ≈ 0.0; pulsed minima at −5.92, −4.80, −3.52, −2.32, (−1.1), −0.60, 0.00, 0.64, 1.28, 2.52, 3.68 (4.9, 6.15 marked by dots) MHz. Arrows label spacings 1/2tc (centre) and 1/tc (outer).
- Fig. 1c (p. 2): experimental map Pe(Δm, τ), τ = τon = τoff from 200 to 500 ns, Δm from −5 to 5 MHz; diagonal fringes.
- Fig. 2 (p. 4): frequency diagram, ωr/2π = 6.876, ωq,off/2π = 4.271, ωq,on/2π = 4.259 GHz.
- Fig. 3a (p. 5): continuous data and model; dip reaches ≈ 0.02 (data), baseline ≈ 0.77. Duration not given.
- Fig. 3b (p. 5): data and model for τon = τoff = 440 ns, N = 1, 2, 3, Δm ±1 MHz. Extracted model minima: N = 1 at +0.18 MHz (0.79); N = 2 at 0.06 (0.59) and 0.56 (0.67); N = 3 at −0.44 (0.46), 0.10 (0.13), 0.66 (0.31). Extracted data for N = 3: central minimum ≈ 0.23, side minima ≈ 0.39 (negative side) and 0.44 (positive side).
- Fig. 3c (p. 5): one pulsed spectrum, Δm ±7 MHz, data with piecewise-constant (cyan dashed) and switching-edge (red) models; τ, N not given. Extracted data minima: −5.96, −4.80, −3.60, −2.40, −0.64, −0.04, 0.56, 1.28, 2.44, 3.68, 5.80 MHz. Extracted switching-edge model minima: −6.24, −5.00, −3.76, −2.48, −1.24, −0.60, 0, 0.60, 1.24, 2.48, 3.76, 5.00, 6.24 MHz. Piecewise model minima: 0, ±0.60, ±1.88 MHz.
- Fig. 3d (p. 5): experimental and simulated maps, τ = τon = τoff 204–500 ns, Δm ±1.5 MHz; dashed envelope curves. From the embedded images and colour bar: 1st-percentile Pe 0.20 (experiment), 0.34 (simulation).
- Fig. 4a, b (p. 6): experimental and simulated maps for two duty cycles. Schematic (a): pulse τ, gap 2τ; (b): gap τ, pulse 2τ. Caption: (a) "(τon, τoff) = (2τ, τ)" longer-off; (b) "(τ, 2τ)" longer-on. Fringes in (b) are much deeper and the envelope narrower than in (a).
- Eqs. (1)–(3) (p. 3–4): on/off Hamiltonians, block propagator, Chebyshev expression for Pe(N). δon/off = nωm − ωr − ωq,on/off as printed (p. 4).
- Eqs. (4)–(6) (p. 4): Φ = n Δm tc + d τoff, d = ωq,off − ωq,on; central dip spacing δ(Δm/2π) = 1/(2tc).
- Eqs. (7)–(9) (p. 5): switching-edge model, Pe = Pe,smooth exp(−Γsw Tseq), Lorentzian rates at kωc with |ck|² from two delta-function edge transients.
- Eqs. (A1)–(A10), (B1)–(B6) (pp. 8–10): derivation and the N-slit correspondence.

## 4. Methods as stated

- Device: one flux-tunable transmon dispersively coupled to a readout resonator, ωr/2π = 6.8759 GHz (p. 2); fabricated at the SQUILL foundry (p. 7).
- Bias: qubit at flux sweet spot, ωq,off/2π = 4.2713 GHz (p. 2); on-state ωq,on/2π = 4.259 GHz "due to modulation-induced AC Stark shift" (p. 3).
- Drive: RF source gated by a fast microwave switch with a square-wave gate, combined with DC bias through a bias tee into the fast flux line (p. 3). Modulation ωm,0/2π ≈ 1.308 GHz = (ωr − ωq,on)/2.
- geff/2π = 0.14 MHz, κ/2π = 0.375 MHz (p. 3).
- Sequence: π pulse, modulation (continuous or gated), readout (Fig. 1b).
- Samples/conditions quoted: one qubit–resonator pair (conclusion p. 7: "a single Floquet-modulated qubit-resonator pair"). Data shown: τ = 400 ns (Fig. 1b), 440 ns with N = 1–3 (Fig. 3b), 200–500 ns (Figs. 1c, 3d), duty cycles 1:2 and 2:1 (Fig. 4).
- Left unstated: how geff, κ and ωq,on were measured and their uncertainties; qubit T1 and T2; number of blocks N or total duration for Figs. 1b, 1c, 3c, 3d, 4; continuous-drive duration (Fig. 3a); number of averages; readout calibration and the meaning of the baselines below 1; modulation amplitude; switch model and edge times; fitted or scale parameters in the simulations (baseline factor, frequency offset); gb, Aoff (amplitude and phase) and truncation of the sum in Eq. (8); the definition (level) of the dashed envelope curves.

## 5. Supplementary material

None supplied; the text refers to none beyond Appendices A and B, which are in the PDF. No ancillary files on arXiv.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Sideband flux modulation brings the qubit into resonance with the resonator and opens an on-demand Purcell decay channel (abstract; Sec. II.A). Tier 1.
2. Pulsing the channel reorganizes the spectrum into an interference pattern rather than only lowering the average rate (abstract; Sec. II.C). Tier 2.
3. Central dips are spaced 1/(2tc), set by the cycle time (Sec. II.C, III.B; conclusion). Tier 2.
4. The Chebyshev block model reproduces the measured spectra (abstract; Sec. III.A). Tier 2.
5. The process corresponds structurally to N-slit Fraunhofer diffraction (abstract; App. B; conclusion). Tier 2.
6. Pulse duration and duty cycle control spacing, contrast and envelope (abstract; Sec. III.D; conclusion). Tier 2.
7. The weaker outer dips come from the sharp switching edges and are reproduced by the switching-edge model (Sec. III.C; Fig. 3c). Tier 2. (Secondary: not in the abstract or conclusion, so not marked headline in the registry.)
8. Pulsed modulation is established as a method of shaping engineered dissipation, a new control knob (abstract; conclusion). Tier 2.

## 8. Open questions

- Q-1 (p. 2): At a flux sweet spot, does a flux tone at ωm modulate the qubit frequency at ωm, as ωq(t) ≈ ωq + Am cos ωm t assumes, or at 2ωm?
- Q-2 (p. 3): How were geff, κ and ωq,on obtained, and with what uncertainty?
- Q-3 (pp. 2–6): What N or total duration was used for Figs. 1b, 1c, 3c, 3d and 4?
- Q-4 (p. 5): Does Eq. (3) with the stated parameters give the plotted N = 3 curve of Fig. 3b?
- Q-5 (p. 5): Do the switching-edge model's outer dips fall where the data's outer dips are?
- Q-6 (p. 5): "where we assume smooth switching" — is the piecewise-constant model not the case of instantaneous switching?
- Q-7 (p. 5): Which parameters in Eqs. (7)–(9) were fitted, and to what values?
- Q-8 (p. 5): Is there a measurement with smoother edges showing suppression of the outer dips?
- Q-9 (p. 6): Caption of Fig. 4 against its schematics: which panel is (τ, 2τ)?
- Q-10 (p. 4): Sign in δon/off = nωm − ωr − ωq?
- Q-11 (p. 6): Does duty cycle at fixed tc change the fringe spacing, as the last sentence of Sec. III.D says?
- Q-12 (p. 5): At what level of sinc² are the dashed envelope curves drawn?
- Q-13 (p. 3, p. 5): Fig. 1 uses 400 ns and Fig. 3b 440 ns; are both consistent with one d = ωq,off − ωq,on?
- No text addressed to a reviewer or an AI system was found.
