# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Generation of finite-wave-vector spin waves by magnetoacoustic spin-Cherenkov excitation
- **Authors (as printed):** Kawa Noman, Matthias R. Schweizer, Vitaliy I. Vasyuchka, Mathias Weiler (RPTU Kaiserslautern-Landau)
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2612.07746v2 (https://arxiv.org/abs/2612.07746v2); v2 of 9 December 2026 reviewed
- **Public:** yes
- **Notices:** none on the arXiv abstract page (no withdrawal or comment), read in this run
- **Scope check (batch rule):** passes. The paper is mostly micromagnetic simulation, but Fig. 3 reports the authors' own new S21 measurement of a fabricated split-finger IDT.

## 2. Abstract (verbatim, from the paper)

"Conventional microwave antennas select the wave vector of excited spin waves primarily through their geometry, limiting tunability. In the spin-Cherenkov effect, the wave vector is instead selected by matching the velocity of a moving source to the spin-wave phase velocity. This effect was recently demonstrated using optically induced picosecond strain pulses propagating through the thickness of a dielectric ferrimagnet, but the influence of their spatiotemporal confinement on spin-wave dynamics remains largely unexplored. Here, we use micromagnetic simulations of a 10-nm-thick CoFeB film driven by localized traveling strain pulses synthesized from ten surface acoustic wave (SAW) harmonics. Tuning the external magnetic field shifts the spin-wave dispersion relative to the fixed acoustic spectrum: at 5 mT, the spin-wave branch lies between harmonics; at 9.5 mT, it approaches the tenth harmonic; and at 13 mT, it lies above the highest harmonic. The Fourier-synthesized source excites finite-wave-vector spin waves when its velocity matches the spin-wave phase velocity; at 9.5 mT, this results in a direct resonant excitation by the tenth harmonic of the magnetoelastic excitation. Multiharmonic excitation produces a magnetization wake trailing the localized strain pulse, whereas continuous driving at the tenth SAW harmonic alone, with the same total acoustic energy, produces a conventional periodic magnetoelastic response. At large drive amplitudes, harmonics absent from the drive emerge in the magnetization response with superquadratic power scaling, signaling nonlinear spin dynamics. We discuss detection by Brillouin light scattering and spin pumping, and experimentally demonstrate multiharmonic SAW generation using broadband interdigital transducers (IDTs)."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** calculated f(k) and v_ph(k) for 10 nm CoFeB, backward volume, 10 mT; v_SAW = 3.4 km/s line; two crossings I, II. Read from the vector paths (reading uncertainty of order 2 % in f): main panel f ≈ 1.6 GHz at k = 3 rad/µm (crossing I marked there), flat at ≈ 1.53–1.57 GHz to k ≈ 30 rad/µm; inset (same field) f ≈ 3.5–4.0 GHz with crossing I at k ≈ 6–7 rad/µm; crossing II at k ≈ 1.2 rad/nm, f ≈ 700 GHz; panel (b) minimum v_ph ≈ 230 m/s at k ≈ 55 rad/µm.
- **Fig. 2 (p. 3):** simulation geometry; 16 µm × 100 nm × 10 nm periodic cell; H and k_SAW along x.
- **Fig. 3 (p. 4):** measured |S21| 0–8 GHz, raw and time-gated. Gated peaks read from the vector path (±0.02 GHz, ±2 dB): 0.29 (−38), 0.85 (−27), 1.43 (−28), 2.00 (−49), 2.57 (−50), 3.14 (−53), 3.70 (−52), 4.27 (−48), 4.84 (−58) dB; weaker features 0.58 (−52), 2.30 (−65) dB; 5.4 and 6.0 GHz below −80 dB.
- **Fig. 4 (p. 6):** (a–c) FFT of m_z, ten harmonics, 5/9.5/13 mT; (d–f) m_z(x), ε_xz(x) at t = 2.2 ns, multiharmonic; (g–i) same for the n = 10 control. Read from vector paths (±3 %): multiharmonic strain peak 1.00 × 10⁻², minimum −2.8 × 10⁻³; control strain amplitude 0.99 × 10⁻³ (all three fields); control m_z amplitude ≈ 0.6 × 10⁻³ (5 mT), 4.7–5.1 × 10⁻³ (9.5 mT), 1.2 × 10⁻³ (13 mT); multiharmonic peak |m_z| 8.5 × 10⁻³, 1.03 × 10⁻², 6.2 × 10⁻³.
- **Fig. 5 (p. 7):** FFT maps for A_ε = 10⁻⁴, 10⁻³, 10⁻² at three fields.
- **Fig. 6 (p. 7):** global exponent p of P_n ∝ A^p against n; driven n ≤ 10 near 2 (n = 10 at 9.5 mT: 1.47), n = 11 ≈ 3.7–4.3 at 5 and 9.5 mT, 2.05 at 13 mT.
- **Eqs. (1)–(5) (pp. 3–4):** LLG; H_eff; u_me = 2 B2 ε_xz m_x m_z; H_me = −(2 B2 ε_xz/µ0 Ms)(m_z x̂ + m_x ẑ); ε_xz = W(x) A Σ_{n=1}^{10} cos[k_n x − ω_n(t − t0)].
- **Supplement Fig. S1:** reference dispersion from sinc excitation. **Figs. S2, S3 (pp. iii–iv):** damped-cosine fits, linewidth, dispersion. S2(e) right axis "v_g = L_decay/τ (m/s)" runs ≈ 380–780. **Fig. S4:** 0°, 45°, 90°; 90° panel blank. **Fig. S5:** caption "harmonics 1–8, 1–9, 1–10, and 1–11"; panels are labelled n = 1–6, 8–11. **Fig. S6:** n = 9 only, n = 10 only. **Fig. S7:** thickness 10/50/100 nm. **Fig. S8:** P_n against amplitude.
- **Table S1:** parameters. **Table S2:** fits: k = 4.979, 5.763, 5.956, 6.463 rad/µm; L_decay = 3.956, 6.378, 7.091, 7.917 µm; v_g = 2.38, 3.83, 4.26, 4.76 km/s at 5, 7, 7.5, 9.5 mT. **Table S3:** τ = 1.66 ns (analytic), 1.385 ns (Lorentzian); v_g = 4.76, 5.71, 0.314 km/s.

## 4. Methods

- **Simulation (pp. 3–5):** MuMax3 within "Aithericon"; 4096 × 32 × 4 cells (3.91 × 3.13 × 2.50 nm); Ms = 1.288 MA/m, Aex = 15 pJ/m, α = 0.0043 (from ref. [30]); B2 = −8.8 MJ/m³ (ref. [34]); only ε_xz kept; no anisotropy; no backaction; Tukey window W(x); increased damping at cell edges; 10 harmonics of f1 = 354.167 MHz, A = 10⁻³ each; v_SAW = 3.4 km/s, λ1 = 9.60 µm; control: n = 10 only, amplitude √10 × 10⁻³ ≈ 3.2 × 10⁻³ (p. 5); fields 5, 9.5, 13 mT; snapshots at t = 2.2 ns.
- **Sample list:** one simulated film (10 nm; 50 and 100 nm in the supplement). Fields: abstract, Sec. II, III list 5, 9.5, 13 mT; supplement also uses 7 and 7.5 mT (Fig. S2, Table S2).
- **Experiment (p. 4):** split-finger IDTs, six fingers per period, finger width 1 µm; Al(70 nm)/Ti(10 nm); 500 µm Y-cut LiNbO3, propagation Z; EBL and e-beam evaporation; IDT separation 1.2 mm; VNA S21 with time gating. Section III C (p. 8) calls the device a "floating-electrode broadband IDT".
- **Unstated:** IDT period, metallization ratio, aperture, number of finger pairs; VNA power, calibration, IF bandwidth; time-gate window; number of devices measured; simulation ramp-up, t0, window taper widths, damping profile, total run time and solver settings for the driven runs; FFT time window for Figs. 4–6; random seed/temperature (presumably 0 K).

## 5. Supplementary material

Supplied: arXiv ancillary file supplement.pdf (8 pages, dated 4 December 2026). The main text also mentions an "accompanying animation" (p. 6); it is not among the ancillary files. The supplement's Table S1 refers to "Eq. (8) of main text"; the main text has Eqs. (1)–(5) only.

## 6. Data and code availability

"The simulation data and MuMax3 input files supporting the findings of this study are openly available [60]"; [60] is "Zenodo (2026)" with no DOI or link.

## 7. Headline claims

| H | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Field shifts the branch: between harmonics at 5 mT, at the tenth at 9.5 mT, above all at 13 mT | abstract; III A | 1 |
| H2 | Fourier-synthesised source excites finite-k spin waves by velocity matching (spin-Cherenkov) | abstract; IV | 2 |
| H3 | Multiharmonic drive gives a wake trailing the pulse; an equal-energy n = 10 drive gives a periodic response | abstract; III A; IV | 2 |
| H4 | The wake decays with L ≈ 7.9 µm | III A; IV | 2 |
| H5 | The wake is evidence for a Cherenkov-type mechanism | III A; IV | 2 |
| H6 | Undriven harmonics with superquadratic scaling show nonlinear dynamics | abstract; III B; IV | 2 |
| H7 | Multiharmonic SAW generation experimentally demonstrated with broadband IDTs | abstract; II B; IV | 1 |

## 8. Open questions

- Q-1 (p. 5, Fig. 4g–i): is the control strain amplitude really √10 × 10⁻³? The plotted curves read ≈ 1.0 × 10⁻³.
- Q-2 (Fig. 4): does the control m_z equal the n = 10 component of the multiharmonic run, as it would if both used 10⁻³?
- Q-3 (p. 6): is the multiharmonic profile periodic with λ1 = 9.6 µm inside the window, i.e. an interference pattern rather than a decaying wake?
- Q-4 (p. 2): why do the main panels and inset of Fig. 1 give different f(k) and crossing I?
- Q-5 (p. 4): is the plotted |m_z| consistent with a drive of 2|B2|A/Ms ≈ 13.7 mT per harmonic on a 9.5 mT bias?
- Q-6 (suppl. p. v): why is L_decay/τ 15–18 times the dispersion slope, and why does the Fig. S2(e) axis (m/s) differ from Table S2 (km/s)?
- Q-7 (suppl. p. iii): Eq. (S2) has exp(+s/L_decay); is the sign a misprint?
- Q-8 (Fig. 3): do the measured peaks match the ten equal harmonics of 354 MHz assumed in the simulation?
- Q-9 (suppl. Figs. S5, S6): do these panels show m_z or the drive spectrum?
- Q-10 (p. 6): "|m_x|, |m_z| ≲ 10⁻²" although m_x ≈ 1; is m_y meant?
- Q-11 (p. 9): the Zenodo record [60] has no identifier.
- Q-12 (refs. [61]–[63]): listed but not cited.
- Q-13 (Fig. 4, t = 2.2 ns < one drive period of 2.82 ns): is the state shown still transient?
- Q-14 (p. 2 vs p. 3): Introduction says the film thickness, angle, harmonic dependence is in the supplement; "Eq. (8)" in Table S1 does not exist.
