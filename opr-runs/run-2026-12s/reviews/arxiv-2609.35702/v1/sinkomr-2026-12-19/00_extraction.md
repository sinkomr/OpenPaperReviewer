# Phase 0: Extraction map

Page convention: main-text pages are the printed pages 1–10 of the arXiv PDF. Supplementary Information (SI) pages are cited as "SI p.N" (printed SI page number; PDF page = N + 10). The PDF supplied by arXiv contains both the main text and the full SI (38 PDF pages). Values "read from" a figure were read on crops rendered at 300 dpi.

## 1. Bibliographic header

- **Title:** A Si-on-SiC Platform for Interfacing with Vanadium Dopants in the Telecom O-Band
- **Authors, as printed:** Timothy Draher†, Nolan Bitner†, Vasileios Niaouris†, Claire E. McDermott, David Czaplewski, Supratik Guha, David D. Awschalom, F. Joseph Heremans, Alan M. Dibos* († equal contribution; * corresponding)
- **Server / identifier:** arXiv:2609.35702 [cond-mat.mtrl-sci; cross-list quant-ph], submitted 28 Sep 2026.
- **Version reviewed:** v1 (the only version).
- **Publicly available:** yes (arXiv).
- **Landing page (https://arxiv.org/abs/2609.35702v1, opened in this run):** no correction, expression of concern, withdrawal or retraction notice; no journal reference; no ancillary files listed. Comments field: "Main: 10 pages, 4 figures | SI: 28 pages, 12 figures, 3 tables".

## 2. Abstract (verbatim, from the PDF)

"Vanadium color centers in silicon carbide (SiC) offer telecom O-band emission, sub-microsecond optical lifetimes, and second-scale spin relaxation times, rendering them promising candidates for quantum network nodes. However, efficient photon extraction from the high-refractive-index SiC host remains challenging. Here, we introduce a silicon-on-SiC heterogeneous photonic platform in which silicon nanocavities evanescently couple to shallow vanadium dopants in commercial 4H-SiC, enabling efficient zero-phonon line (ZPL) collection under resonant excitation. In as-grown ensembles, we observe Purcell-enhanced photoluminescence with transient spectral hole burning linewidths of 50 MHz on microsecond timescales. In dilute implanted samples, we isolate individual vanadium centers with high-purity single photon emission and a Purcell-enhanced lifetime of 109 ns. The entire optical interface operates through a single lensed fiber, including a 905 nm repump laser that recovers the vanadium charge state with 95 % efficiency. These results establish Si-on-SiC as a scalable, foundry-compatible platform for telecom-wavelength spin-photon interfaces."

The abstract on the arXiv listing is the same text (only typographic differences: "4H-SiC" for "4H SiC", "95%" for "95 %").

## 3. Figures, tables and equations

### Main text

- **Fig. 1 (p.2).** (a) V in 4H-SiC lattice and level diagram (k site as labelled by the paper): ES2–ES1 = 181 GHz, GS2–GS1 = 529 GHz, GS1–ES1 at 1279 nm (234 THz). (b) Schematic: lensed fibre, inverse-tapered Si waveguide, Si cavities stamped on the edge of a pedestal etched in the SiC. (c) SEM of a stamped cavity. (d) FDTD |E|² cross-sections (TE-like mode; 220 nm thick, 700 nm wide Si waveguide); implanted V at simulated mean depth 150 nm in Sample B.
- **Text values for the design (p.3):** FDTD Q_max,ideal = 1.4 × 10⁵ (SI Fig. S2); Q_max,distorted ≈ 7 × 10⁴ (SI Fig. S3a); for 4 mirror-hole pairs Q_distorted ≈ 3.5 × 10⁴; F_P,max ≈ 980 at the Si/SiC interface, F_P ≈ 135 at 150 nm depth at cavity centre; evanescent |E|² 1/e decay length 75 nm; simulated fibre-to-waveguide coupling 63 % (SI Fig. S3d).
- **Fig. 2 (p.4).** (a) Setup. (b) Pulse sequence: 50 ns excitation; collection 250–800 ns; 1 s 905 nm repump; ~2.5 M probe cycles per repump. (c) Normalised reflection of the Sample A cavity at 3 K, Q = 12340 ± 130 at 1278.82 nm; minimum normalised reflection ≈ 0.2 (± 0.03, read). Text: FWHM 103.6 ± 1.1 pm (19.0 ± 0.2 GHz), Q = 12 × 10³, η_CW = 27 % (p.4). (d) ZPL and PSB counts vs cavity–laser detuning, Sample A: ZPL peak ≈ 0.55 Mcounts (± 0.02) on a baseline ≈ 0.005 Mcounts (± 0.003); PSB (plotted ×10) peak ≈ 0.23 on baseline ≈ 0.053, i.e. PSB peak ≈ 0.023 Mcounts. Text: ZPL up to 121× (enhancement linewidth 100 pm); PSB 4.1× (178 pm); lifetime 167 → 121 ns (ZPL), 140 ns (PSB); F_P ≤ 120/3.1 ≃ 38 (p.5). (e) PL spectra for three detunings (Δcav = 6, 78, −651 pm), four ZPLs and PSB; text: GS1–ES1 = 90 % of ZPL emission off resonance, 99.4 % on resonance. (f) TSHB: normalised intensity floor 0.944 ± 0.004, plateau 1.00 (read); Lorentzian HWHM 25 ± 3 MHz; text: "homogeneous linewidth of 50 MHz" (cites "Figure 2d", which is the wrong panel) and 1.3 MHz transform limit for τ = 121 ns.
- **Fig. 3 (p.6).** (a) Time-dependent PLE of implanted Sample B over about 2.7 h; cavity reflection overlaid; SE1 at 1278.99 nm (cavity Q ≈ 7.9 × 10³, η_CW ≈ 35 %), SE2 (1279.02 nm per SI p.27). (b) 905 nm repump efficiency vs pulse length for 1.7, 4.7, 18, 50 µW; all curves saturate at ≈ 94–95 % (read, ± 1 %); text: "saturates at 95 %"; 1 s, 4.7 µW pulses used throughout. (c) SE1 ionization rate vs resonant power, power law with exponent 1.73 ± 0.08; ≈ 0.13 Hz at 240 pW (read from plot, consistent with text, p.6).
- **Fig. 4 (p.7).** (a) Time series of PLE scans of SE1 over about 8 min, peak ≈ 2 kHz; text: cumulative linewidth 750 MHz, 675 MHz for drift-free scans (cites SI Fig. S8); 12 s scans needing two repump events. (b) SE1 lifetime 109 ± 1 ns (single-exponential fit, shown on 10⁴ → ~10 over ~700 ns); text: transform limit 1.45 MHz. (c) Pulsed autocorrelation, 992 ns per bin: g⁽²⁾(0) = 0.0184 ± 0.0082 (not background-corrected), threshold line at 0.346, bunching up to ≈ 1.45 at |n| = 1, decaying to 1 by |n| ≈ 20 (read). Text: τ_d = 40 ns, 0.346 vs 0.5.
- **Text-only values (pp.2–8):** bulk lifetime 167 ns, Debye–Waller 0.25–0.5, quantum efficiency ≈ 2–20 % (p.2, cited to [14,15]); k-site GS1–ES1 ZPL 1278.82 nm (p.3); Sample A 1.9 × 10¹⁷ cm⁻³ (p.3); Sample B fluence 1 × 10¹¹ cm⁻², 275 keV, 500 °C implant, 1400 °C Ar anneal, mean depth 150 nm (pp.3–4); surface roughness 0.7–2 nm RMS (p.4); Sample B waveguide–fibre coupling 67 % vs simulated 63 % (p.4); repump 1 s at 4.7 µW; dopant-to-fibre efficiency "at least 21 %" (p.7); reduction of dopant depth from 150 nm to 15 nm "should achieve a roughly 20-fold increase the maximum Purcell factor" (p.7); "675 MHz agrees closely with values reported for implanted V⁴⁺ centers in bulk SiC [15, 16]" (p.8).

### Supplementary Information

- **Fig. S1 (SI p.3):** process flow. **Fig. S2 (SI p.5):** simulated resonance and Q vs hole-size scale factor (0.95–1.04; Q peaks at 0.98; target wavelength at 1.02). **Fig. S3 (SI p.6):** (a) simulated Q vs number of mirror-hole pairs for the as-fabricated geometry: ≈ 3.5 × 10⁴ at 4 pairs, plateau ≈ 7.0 × 10⁴ (± 0.3, read from the axis labelled "×10⁴") from 10 pairs; the text of SI p.6 says "near 7 × 10⁵". (b) Resonance shift vs background index (N₂ tuning, 3.8 nm maximum). (c) Reflection of a Sample B cavity: Q = 7100 at 3 K (1278.838 nm), Q = 6500 at 294 K (1288.583 nm), net blueshift ≈ 9.7 nm. (d) Simulated taper-to-lensed-fibre coupling, ≈ −2 dB (63 %) for tip widths ≤ 160 nm. Text: elliptical holes distorted, "minor diameter was consistently 92 % wider than the design"; measured Q up to 3.2 × 10⁴ on smooth bulk-doped chips with 6 mirror pairs (resonance out of range).
- **Table 1 (SI p.8):** Sample A: as-grown V-doped semi-insulating, 1.9 × 10¹⁷ cm⁻³ (~4 ppm), pedestal etch only, as-received roughness, Q 1.2 × 10⁴, η_CW 0.27, waveguide–fibre 0.18, ensemble. Sample B: HPSI + V implant, "1.9 × 10¹¹ cm⁻² fluence, 150 nm mean depth", 750 °C air anneal (60 min), ~1 nm RMS, Q 7.9 × 10³, η_CW 0.35, waveguide–fibre 0.67, single V.
- **Fig. S5 (SI p.9):** ZPL and PSB PL, stretched-exponential τ and β vs cavity detuning, Sample A, 130 nW, 50 ns pulses, 800 ns window. ZPL τ far from resonance ≈ 160 ± 10 ns (scatter of individual points ±15 ns, horizontal line at 167 ns), minimum ≈ 122 ± 4 ns at zero detuning; β ≈ 1.0 off resonance, ≈ 0.9 at resonance; PSB τ dips to ≈ 145 ± 5 ns. Text (SI p.8): 121 ns (β = 0.92) and 140 ns (β = 0.95).
- **Fig. S6 (SI p.10):** 2-D PLE maps; features at 1306.5 nm (attributed to a vibronic mode plus higher-order cavity mode) and 1335.5 nm ("4H-h site").
- **Fig. S7 (SI p.11):** TSHB vs resonant power 0.23–47 nW. Lowest-power curve: floor 0.94, FWHM ≈ 52 MHz; FWHM rises to ≈ 85, 128, 165, 210, 270 MHz (± 10 MHz, read) for 0.73, 2.2, 6.6, 18, 47 nW. Text: theoretical maximum contrast √3/3 ≈ 0.577; 27 frequencies, 60 µs sweep, 1000 ns excitation, 1000 ns collection.
- **Fig. S8 (SI p.12):** SE1 PLE **without** repump; Lorentzian FWHM 675 ± 40 MHz (panel b).
- **Fig. S9 (SI p.13):** repump pulse sequences and histograms; repump efficiency = fraction of post-repump charge checks above a fixed count threshold; η_rp = α(1 − e^(−γ I τ)); residual 5 % "potentially arising from back-conversion".
- **Fig. S10–S11, Table 2 (SI p.14):** ionization decays; post-repump spectral shift Δλ0 = −0.8 pm (≈ 140 MHz; 146, 140, 141, 140 MHz for four repump powers), recovery 21.0 ± 0.4 ms of probe time at 11.4 % duty cycle (≈ 182 ms real time); fitted FWHM 737–911 MHz (mean 829 MHz).
- **Table 3 (SI p.15):** listed efficiencies: η_CW 0.35; waveguide–fibre 0.67; lensed fibre incl. feedthrough 0.88; polarization controller 0.8125; WDM 0.792; circulator 0.80; collection path 0.1875; SNSPD 0.7; "Total (on resonance) ≈ 0.0108 × P_GS1–ES1 × η_DC".
- **SI Eqs. (1)–(9) (SI pp.15–17):** (1) η_DC ∝ F_P/(F_P+1); (2) η_CW = ½(1 − √(1−V)), V = 0.91 → 0.35; (3)–(6) rate model; (7) F_P = (1/(ξ D η_QE))(τ_tot(0)/τ_tot(F_P) − 1), with ξ = 0.9, D = 0.25, η_QE = 0.02–0.2, τ(0) = 167 ns, τ(F_P) = 109 ns → F_P = 12–118 (SI p.16); (8)–(9) escape cone: critical angle 22.6°, 3.85 % escape, 2.75 % for NA 0.85, ≈ 1.9 % with 0.68 objective transmission. Text values: 0.21–0.23 dopant-to-fibre efficiency for F_P in range; F_P ≈ 30 from simulation scaled by Q (135 × 7.9/35 ≈ 30); total detection efficiency of a fibre-coupled photon 0.0108; overall ZPL detection ≈ 0.002; mean photons per probe pulse 5 × 10⁻⁴ → P_GS1–ES1 ≈ 0.25.
- **SI Eqs. (10)–(77) (SI pp.18–27):** dead-time model for pulsed g⁽²⁾ with one SNSPD; key results: threshold g_thr = ½ S_SE, S_SE = e^(−τ_d/τ_SE) (Eq. 51, 54) → 0.346 for τ_d = 40 ns, τ_SE = 109 ns; measured vs corrected g⁽²⁾ (Eqs. 56–62); uncertainty propagation (Eqs. 63–77).
- **Fig. S12 (SI p.27):** (a) g⁽²⁾ of SE2 (3 K; bunching up to ≈ 2.4 at |n| = 1; zero bin ≈ 0.15, read), SE1 (3 K; ≈ 1.45) and SE1 (6 K; ≈ 1.1); (b) SE2 lifetime 137.9 ± 1.2 ns.

## 4. Methods

Samples (pp.3–4; SI Sec. 1, Table 1)
- Sample A (Fig. 2): as-grown V-doped semi-insulating 4H-SiC (also called "HPSI" in SI p.4), ~1.9 × 10¹⁷ cm⁻³ (~4 ppm), pedestal etch only.
- Sample B (Figs. 3–4): HPSI 4H-SiC (Wolfspeed) implanted with V at 1 × 10¹¹ cm⁻² (main p.3, SI p.4) or 1.9 × 10¹¹ cm⁻² (SI Table 1), 275 keV, 500 °C; carbon cap; 1400 °C Ar anneal 30 min; cap removal at 750 °C in air (Table 1: 60 min) and buffered HF; roughness 1–2 nm RMS (SI p.4), 0.7–2 nm (main p.4), ~1 nm (Table 1); as-received 0.2–0.3 nm.
- Number of samples: two (A, B), one wafer piece each as far as stated. The number of cavities measured is not stated; data shown are for one cavity on A and one on B (SE1; SE2 in SI Fig. S12).
- The abstract, methods, results and conclusion all refer to Samples A and B only; the figures show data for A (Fig. 2, SI Figs. S5–S7) and B (Figs. 3–4, SI Figs. S8–S12). "Dilute implanted samples" in the abstract is Sample B.

Fabrication (SI Sec. 1): 100 µm deep SiC pedestals by Ni-masked ICP-RIE (SF₆), 75–100 µm tall; 220 nm SOI nanobeams (E-beam, ZEP520A, SF₆/C₄F₈ ICP), HF vapour release; flip-chip stamping with PMMA, 130 °C, 2 kg load; placement accuracy < 2 µm; yield up to 95 % on non-implanted smooth samples; cavity design 36 holes, lattice 221 → 235 nm, elliptical holes 260 × 82 nm; 4 mirror-hole pairs used throughout.

Cavity characterisation (p.4; SI Sec. 2): reflection spectra via lensed fibre, Lorentzian fit with Fabry–Perot background; η_CW from visibility (SI Eq. 2); tuning by N₂ condensation (3.8 nm maximum simulated).

Optical measurements (p.3; SI Sec. 3.1): closed-cycle cryostat at 3 K; tunable O-band laser (Santec TSL-570), 2 AOMs (rise/fall 15–20 ns), phase EOM; 905 nm diode via WDM; fibre switch to ZPL bandpass (2 × 1275 nm/50 nm), PSB longpass (2 × 1300 nm), or tunable filter (100 pm); SNSPD (Quantum Opus); time taggers quTAG, Swabian Time Tagger Ultra, Quantum Machines OPX. Collection AOM closed during excitation; 2τ_R wait before opening.

Protocols: TSHB with carrier + sidebands (SI Sec. 4.3; 27 frequencies in 60 µs, ~2.5 × 10⁶/N repetitions between repumps, 1 µs excitation/collection); repump characterisation by ionize–repump–check cycles on SE1 (SI Sec. 5.2; threshold from histograms of 10⁶ probe cycles, 500 repump sequences per condition); ionization vs power (SI Sec. 5.3); PLE of SE1 with triggered repump when signal falls below a threshold (p.6); pulsed g⁽²⁾ with 50 ns excitation, 800 ns collection, 992 ns cycle, single SNSPD, τ_d = 40 ns taken from datasheet upper bound, C_∞ from large delays, uncertainty from cycle-to-cycle spread (SI Sec. 7.1).

Statistics and processing: Lorentzian and stretched-exponential fits; error bars from fits or Poisson noise; "drift-free scans selected" for the 675 MHz value (selection rule not given); g⁽²⁾ not background-corrected; no replicate devices reported.

**Left unstated, which a reader would need:**
- Reference plane of the quoted optical powers (nW, µW) — at the cryostat fibre input, at the cavity, or at the source.
- How many cavities, emitters and spectral regions were searched; why SE1 and SE2 were chosen; rate of non-single candidates.
- Any measurement of SE1's lifetime with the cavity detuned, or of the lifetime of emitters in unstamped parts of Sample B; the 167 ns reference is a literature value for a different sample.
- How the 750 MHz and 675 MHz linewidths were fitted (uncertainty of 750 MHz; criteria for "drift-free").
- Applied magnetic field (none is stated, so zero field is presumed) and its effect on the 51V hyperfine structure.
- Background count rate and signal-to-background in the g⁽²⁾ measurement; fraction of counts from dark counts versus stray light.
- Treatment of the finite AOM rise/fall time (15–20 ns) in the lifetime fits.
- Dipole orientation and polarization overlap between the emitter and the cavity mode.
- Activation fraction of the implanted V and the resulting V⁴⁺ density in Sample B.

## 5. Supplementary material

Supplied: the full SI (28 pages: Figs. S1–S12, Tables 1–3, Eqs. 1–77, fabrication, design, setup, charge dynamics, photon budget, g⁽²⁾ theory) as part of the arXiv PDF. Items the main text refers to that are not supplied: none found; raw data and analysis code are not supplied. No ancillary files on the arXiv page.

## 6. Data and code availability

No data- or code-availability statement; only "Additional fabrication, simulation, ensemble and single emitter characterization details are available in the Supporting Information" (p.8).

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H-1 | A Si-on-SiC heterogeneous platform in which Si nanocavities evanescently couple to shallow V dopants in commercial 4H-SiC enables efficient ZPL collection under resonant excitation (abstract; p.3) | 2 |
| H-2 | In as-grown ensembles, Purcell-enhanced PL with TSHB linewidths of 50 MHz on microsecond timescales (abstract; Fig. 2) | 2 |
| H-3 | Individual V centers are isolated in dilute implanted samples, with high-purity single-photon emission (abstract; Fig. 4c) | 2 |
| H-4 | SE1 has a Purcell-enhanced lifetime of 109 ns (abstract; Fig. 4b) | 2 |
| H-5 | The whole optical interface works through one lensed fibre, including a 905 nm repump that recovers the charge state with 95 % efficiency (abstract; Fig. 3b) | 2 |
| H-6 | Dopant-to-fibre ZPL collection efficiency of at least 21 %, about an order of magnitude above confocal (p.7; SI Sec. 6) | 2 |
| H-7 | A 905 nm repump substantially reduces parasitic absorption and heating compared with visible/UV repumps (p.3, p.5) | 1 |
| H-8 | Spectral diffusion dominates the single-emitter linewidth (675 MHz vs 1.45 MHz transform limit) (pp.6–8) | 2 |
| H-9 | The 675 MHz linewidth agrees with bulk implanted V⁴⁺, so heterogeneous integration does not measurably degrade optical coherence (p.8) | 2 |
| H-10 | The results establish Si-on-SiC as a scalable, foundry-compatible platform for telecom spin-photon interfaces; and already satisfy most optical front-end requirements for an O-band quantum node (abstract; p.8) | 2 |

## 8. Open questions

- Q-1. Implant fluence is 1 × 10¹¹ cm⁻² in the main text (p.3) and SI p.4, but 1.9 × 10¹¹ cm⁻² in SI Table 1 (p.8). Which was used?
- Q-2. SI p.6 says the simulated Q saturates "near 7 × 10⁵" for 10 mirror pairs; Fig. S3a (axis ×10⁴) and the main text (p.3, 7 × 10⁴) give 7 × 10⁴. Which is correct?
- Q-3. The efficiencies listed in SI Table 3 (p.15) multiply to 0.0595 without the waveguide–fibre factor (0.0398 with it), not the stated 0.0108. Which entries enter the "0.0108", and does the derived P_GS1–ES1 ≈ 0.25 (SI p.17) change?
- Q-4. Was the lifetime of SE1 (or SE2) measured with the cavity detuned (e.g. by N₂ tuning), or of unstamped emitters in Sample B? The 167 ns reference is a literature value for a different sample.
- Q-5. At zero applied field, the 51V hyperfine structure (I = 7/2) broadens the single-V optical line by several hundred MHz in the cited works. How much of the 675–750 MHz linewidth is hyperfine and how much spectral diffusion?
- Q-6. The 675 MHz linewidth is shown in SI Fig. S8b, which is the dataset taken without repump; the main text (p.6) cites it for "drift-free scans" of the repumped series. Which dataset gave 675 MHz, and what is the fit uncertainty of 750 MHz?
- Q-7. A 150 nm → 15 nm reduction in depth with a 75 nm intensity decay length gives about e^(135/75) ≈ 6×, not "roughly 20-fold" (p.7). Is the 20-fold figure from another calculation?
- Q-8. Is there any measurement comparing 905 nm repump with a visible/UV repump in these devices (cavity drift, heating, absorption)?
- Q-9. The η_QE range 0.02–0.2 is described as an experimental estimate from [7] in SI p.15, and as "theoretically estimated" from [14, 15] on p.2. Which source supplies it for the line used here?
- Q-10. The paper labels the 1278.8 nm line the 4H-k site and the 1335.5 nm feature the 4H-h site (pp.3, SI p.9); its source for lifetime and D (ref. [15] = SI ref. 7) labels 1278.8 nm as the h site. Is the labelling consistent with the cited sources?
- Q-11. ZPL and PSB counts are about equal off resonance (SI p.8), whereas D = 0.25 implies ZPL:PSB ≈ 1:3. Does this unexplained factor affect the ZPL/PSB ratio used for F_P ≤ 38?
- Q-12. TSHB: HWHM 25 MHz is reported as "homogeneous linewidth of 50 MHz" (p.5). Is 50 MHz the FWHM of the hole (which would give a homogeneous FWHM of ≈ 25 MHz for a Lorentzian pump/probe convolution)?
- Q-13. The "at least 21 %" efficiency (p.7) is conditional on a GS1–ES1 photon being emitted and rests on literature η_QE and D; is there a direct measurement (counts per pulse against known detection efficiency) to compare?
- Q-14. How many emitter candidates and cavities were measured; why are SE1/SE2 on the red edge of the distribution representative?
- Q-15. Repump efficiency (95 %) is the fraction of charge checks above a count threshold on one emitter (SE1) in one device; what is the checking fidelity (false bright/dark rate), so that 95 % can be read as charge-state occupation?
- Q-16. No data or code availability statement.
- Q-17. Roughness of Sample B is 0.7–2 nm (p.4), 1–2 nm (SI p.4) and ~1 nm (Table 1).
- Q-18. Cross-reference slips: homogeneous linewidth cited to "Figure 2d" (p.5; TSHB is Fig. 2f); repump efficiency cited to "Figure 3c" (SI p.12; it is Fig. 3b); SI Fig. S3 caption has two panels labelled "(b)".
