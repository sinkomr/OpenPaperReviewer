# Phase 0: Extraction

## 1. Header

- Title: High-Q Superconducting Quarter-Wave Resonator for Cavity Levitodynamics
- Authors (as printed): Nabin Raut, Uttar Pudasaini, Eric Lechner, Pashupati Dhakal, Peter Owen, Robert Rimmer, Jay Sharping, Michael E. Tobar, Andrea Vinante, Anne-Marie Valente-Feliciano, Shaoheng Wang
- Server and version: arXiv:2611.38326v1 [quant-ph], submitted 27 Nov 2026 (paper dated 1 Dec 2026); public. 9 pages.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2611.38326v1) shows no withdrawal, comment, ancillary file or journal reference.
- Scope check: the paper reports new cavity measurements (Fig. 1b), so it is in scope.

## 2. Abstract (verbatim)

"Superconducting radio-frequency (SRF) resonators with high intrinsic quality factors (Q0) provide long photon lifetimes, enabling high-coherence quantum memories and strong coupling to quantum systems. Magnetically levitated oscillators reach similarly high mechanical quality factors because they eliminate mechanical clamping and minimize thermal-contact losses, making them attractive platforms for precision sensing and hybrid quantum architectures. In this work, we present an electromechanical architecture that couples a high-Q superconducting cavity to a magnetically levitated oscillator. We develop a 5.4 GHz SRF quarter-wave resonator, fabricated from bulk niobium and processed with state-of-the-art high-Q surface treatments, that reaches an intrinsic quality factor of Q0 = 3.3 × 10^9 at 1.5 K. A nominally identical cavity coated with Nb3Sn sustains Q0 = 5 × 10^8 up to 4 K, comparable to that of a bulk-niobium cavity operated at 2 K, providing a pathway toward higher-temperature operation. We then model the integration of a 1 mm diameter spherical magnet within the cavity and find that both the cavity resonance frequency and its loaded quality factor are highly sensitive to the oscillator displacement, and we identify stable levitation equilibria within the high-field region. Integrating an ultrahigh-coherence superconducting resonator with a levitated macroscopic oscillator opens a regime of cavity levitodynamics, providing new opportunities for magnetomechanics, quantum sensing, and precision measurement."

The arXiv listing's abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1a (p. 2): pulsed self-excited-loop schematic; couplers 5 mm above the stub.
- Fig. 1b (p. 2): Q0 vs T, five curves with error bars (basis of the bars not stated). Read from the panel (±0.05 decade): curve 2 (C2 after 300 °C + BCP) has its lowest-T point at 1.55 K, Q0 ≈ 3.0×10^9, bar about 2.5–3.5×10^9, and is still rising as T falls. Curve 4 (C1) 1.4×10^9 at 1.52 K, still rising. Curve 3 ≈ 8×10^8 and curve 1 ≈ 6.4×10^8 at 1.5 K. Curve 5 (Nb3Sn) 6.4×10^8 at 1.5 K, ≈ 4.5×10^8 at 4.0 K, 2.5×10^8 at 4.27 K. At 2.0 K the bulk Nb curves are 2.7–5.5×10^8.
- Fig. 2a–c (p. 3): maps of QL (1.1×10^6–1.2×10^8), f (5.3558–5.3760 GHz) and κ/2π (46 Hz–4.7 kHz) over lateral offset x = 0–1.5 mm and gap z = 0.1–20 mm; each point is field-cooled.
- Fig. 2d (p. 3): on-axis QL, Qmag, Qflux, Q0, Qext,1, Qext,2, f, κ. Qmag crosses Qflux near z ≈ 4–5 mm. f(z) slope near 1 mm ≈ 5.5 MHz/mm (read, ±15%).
- Fig. 3a (p. 5): image-model schematic. 3b: U_tot vs gap for h = 0.5–2.5 mm; the h = 0.5 mm curve has its minimum near gap 1.0 mm and the h = 1 mm curve near 1.6–1.8 mm (broad). 3c: U_tot(x, z) for h = 1 mm. 3d: diamagnetic, frozen and total terms with FEM points; at gap 0.27 mm the model total is ≈ 14 µJ and the FEM "Descend" point ≈ 8.5 µJ (±1 µJ); diamagnetic line at 0.25 mm ≈ 22.5 µJ; frozen ≈ −6.5 µJ.
- Eqs. (1)–(4) (p. 5): image energies and fz/fx. Eqs. (5)–(8) (p. 6–7): g0, imprecision, thermal spectrum, red-sideband input power.
- Text values (p. 3–4): Qext,1 = 1.3×10^8, Qext,2 = 7.3×10^10; G = 66 Ω; α ≈ 0.7 nΩ/mG; Rs,mag ≈ 0.18 Ω; at 1 mm Qmag = 9.7×10^6, Qflux = 4.2×10^7, QL = 7.4×10^6, κ/2π = 723 Hz, 5.46 kHz/µm. (p. 5–8): fz, fx, fθ = 157, 53, 319 Hz (uncoupled fx 106, fθ 255 Hz); M = 3.9 mg; m = 6.2×10^-4 A m^2; g0/2π = 0.64 µHz; nd = 6.9×10^12; Pin = 0.6 µW; n_th = 2.0×10^8; Cq = 1 needs 102 W (present linewidth), 2.1 W (critical coupling), 2 mW (Qm = 10^7).

## 4. Methods as stated

- Samples: two "nominally identical" bulk-Nb quarter-wave cavities (outer radius 7 mm, height 36 mm, stub radius 2 mm, height 12 mm). Cavity 2 data: curves 1–3. Cavity 1 data: curves 4–5 (curve 5 is Cavity 1 after Nb3Sn vapor diffusion). Both received 100 µm BCP after machining. The abstract names one Nb cavity and one Nb3Sn-coated cavity.
- Measurement: pulsed self-excited loop; Q0 = ωτL(1+β1+β2); 1.5 K, below 10^-7 mbar; field below 5 mG; drive mW to nW.
- Modelling: two-stage FEM (static field, then eigenmode with Rs = RBCS + Ri + αB); frozen-image potential; critical-state FEM (H–φ) with Jc(B) from Ref. [32].
- Not stated: number of cooldowns per treatment; how error bars in Fig. 1b were obtained; power calibration; measured resonance frequency and coupling factors at 1.5 K; magnet coating; FEM mesh and convergence; Jc(B) values used; how Ωz(z) and G(z) vary with height.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code

No data or code availability statement.

## 7. Headline claims

A-01 (Q0 = 3.3×10^9, tier 2); A-02 (Nb3Sn, tier 2); B-05 (frequency and QL sensitivity, tier 2); C-01 (stable equilibria, tier 2); E-01 (architecture, tier 2); E-02 (regime of cavity levitodynamics, tier 2). Ids refer to the registry.

## 8. Open questions

- Q-1 (p. 3): With β1 ≈ 25 at 1.5 K, how large is the systematic uncertainty of Q0?
- Q-2 (p. 2–3): Fig. 1b has no point at 1.5 K for curve 2; where does 3.3×10^9 come from?
- Q-3 (p. 3): Does Q0 saturate below 2 K, as the text says?
- Q-4 (p. 5): Is Eq. (1) consistent with the equilibrium height and mode frequencies of p. 5?
- Q-5 (p. 5): Are the coupled and uncoupled mode frequencies mutually consistent?
- Q-6 (p. 5–6): Does Fig. 3d show the stated FEM agreement?
- Q-7 (p. 6–8): How hot does the levitated magnet get under 0.5–0.6 µW?
- Q-8 (p. 8): Can higher-Jc surfaces reduce a loss that is mostly in the magnet?
- Q-9 (p. 8): Does 102 W follow from 0.6 µW and n_th?
- Q-10 (p. 6): Do Refs. [32], [40], [31], [42] report what they are cited for?
