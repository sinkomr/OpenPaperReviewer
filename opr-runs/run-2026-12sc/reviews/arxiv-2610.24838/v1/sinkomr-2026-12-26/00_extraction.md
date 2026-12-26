# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** An Enhanced Intersecting-Lines Method for Optical Loss Characterization in SIS Heterodyne Receivers
- **Authors (as printed):** François Joint, Magnus Strandberg, Denis Meledin, Igor Lapkin, Sven-Erik Ferm, Mathias Fredrixon, Leif Helldner, Alexei Pavolotsky, Erik Sundin, Victor Belitsky, Vincent Desmaris
- **Server and identifier:** arXiv:2610.24838v1 [astro-ph.IM], submitted 17 October 2026. Reviewed version: v1. Publicly available.
- **Published version:** Crossref lists the same title and authors in IEEE Transactions on Terahertz Science and Technology (2026), doi:10.1109/tthz.2026.3757457, pp. 1-8. The publisher's page was not opened, so differences from v1 are unknown.
- **Notices:** arXiv abstract page shows no withdrawal or correction; the Crossref record of the published version lists no update. Publisher page not opened.

## 2. Abstract (verbatim)

"Accurate knowledge of radio-frequency (RF) losses in front of superconductor–insulator–superconductor (SIS) mixers is essential for optimizing millimeter- and terahertz heterodyne receivers. However, such losses are difficult to extract from conventional hot/cold-load measurements because the measured receiver noise combines contributions from the input optics, the mixer, and the intermediate-frequency chain. In this work, we present a numerical implementation of the straight-line, or intersecting-lines, method for estimating input-referred RF noise and optical loss from standard Y-factor measurements. Hot/cold IF spectra are acquired while sweeping the local oscillator (LO) pumping level from under-pumped to over-pumped operation, so that each IF frequency bin gives a family of linear relations between receiver output power and input load temperature. We evaluate all pairwise intersections between these lines and analyze the crossing cloud to obtain the effective RF input noise. We repeat the analysis across the IF band and multiple LO tunings which provides a frequency-resolved characterisation of the input losses over the full band. Our implementation turns the straight-line technique into a reproducible framework for receiver characterisation and relative optical-loss comparison in low-loss front-end configurations."

The arXiv listing's abstract is the same.

## 3. Figures, tables, equations

- **Eq. 1 (p. 2):** TRX = TRF + T1 + (T0 + TIF)/Gmix.
- **Fig. 1 (p. 2):** pumped I-V and IF power at LO 285 GHz, several pump levels, 295 K load.
- **Eqs. 2-3 (p. 3):** Tshot = eV/2kB; PIF = kB B GIF (Tshot + TIF).
- **Fig. 2 (p. 3):** TIF and hot/cold IF power, 3-20 GHz. Text: mean TIF 14 K over 4-16 GHz. Own trace of the panel: mean about 15 K, range about 3-39 K on the traced pixels.
- **Fig. 3 (p. 3):** LO 305 GHz, IF 10 GHz. (a) nine hot/cold lines, pump 43-85 µA. (b) pairwise crossings; median TRF,eff = 30.1 K; spread of crossing temperatures about -38 to -21 K. Extreme lines read from (a): (PH, PC) = (29000, 10600) pW and 9850, 4300 pW (±200 pW).
- **Eq. 4 (p. 4):** pairwise crossing coordinates. **Eq. 5 (p. 4):** Tnoise,DSB = -T* + P*/mi.
- **Fig. 4 (p. 4):** same LO/IF bin. (a) b/(kB KIF) - TIF against m/(kB KIF), fit slope 30.2 K. Points read (±0.3 K): (0.253,15.6), (0.307,17.0), (0.371,19.2), (0.436,21.4), (0.521,23.15), (0.592,25.2), (0.678,28.5), (0.764,30.35), (0.830,33.5). (b) per-pump apparent TRF 29.2-30.8 K.
- **Eqs. 6-9 (pp. 4-5):** intercept model; TRF,eff = TRF + T1/GRF; per-pump apparent TRF.
- **Fig. 5 (p. 5):** LO 305 GHz, IF 4.3-15.7 GHz. (a) TRF line about 26-37 K, shaded spread typically about 20-43 K. (b) P* 0.7-3.6 nW, ripple peaks near 5.3, 6.7, 8.1, 9.5, 11.0, 12.6, 14.2 GHz (±0.2).
- **Eqs. 10-11 (p. 5):** DSB stitching, equal sidebands, iterative solution.
- **Fig. 6 (p. 6):** (a) stitched TRF,eff and Tnoise,DSB, 281-359 GHz; two unlabelled dotted lines. Smoothed TRF traced from the panel (±0.5 K): 28.4 (290 GHz), 28.0 (300), 30.6 (310), 34.7 (320), 38.1 (330), 37.8 (340), 41.9 (350); median 33.6 K. Tnoise median 57.7 K. (b) closure C at LO 290-350 GHz: about 6.6, 2.6, 4.65, 0.25, 2.8, -1.2, 2.3, -9.3, 0.6, -0.5, -4.25, -0.8, -3.7 K (±0.15 K); rms of these 4.0 K. Text: rms 4.1 K; C ≃ -9.7 K at 325 GHz (uncertainty 0.26 K).
- **Fig. 7 (p. 6):** (a) TRF reference and with window, 281-366 GHz. Reference traced (±0.5 K): 21.3 (290), 21.5 (300), 21.5 (310), 28.0 (320), 34.7 (330), 38.2 (340), 31.5 (350, a narrow dip); median 25.5 K. (b) ΔTRF and ΔTsys, about 4-15 K. (c) transmission: traced means over 283-364 GHz: from ΔTRF 0.970 (sd 0.005), from ΔTsys 0.964, simulation 0.971; rms difference ΔTRF result minus simulation 0.007; correlation coefficient between them about 0.1-0.2 (depends on tracing). Shaded band about ±0.01-0.015.
- **Eqs. 12-13 (pp. 6-7):** ΔTRF; τ = (TRF,ref + Tphys)/(TRF,win + Tphys), Tphys = 295 K.

## 4. Methods

- Receiver: DSB SIS mixer (twin junctions), about 220-375 GHz, IF 4-20 GHz, behind an RF quadrature hybrid with the other port terminated (p. 2). Optics: vacuum window, IR filters at 50 K and 15 K, two off-axis parabolas, corrugated horn, orthomode transducer (p. 2).
- IF: cryogenic HEMT LNA and room-temperature amplifier, about 60 dB (p. 2).
- LO: ×18 chain; synthesiser 15.8-20.3 GHz, ×6, amplifier (95-118 GHz), ×3; stated coverage 285-365 GHz (p. 2).
- Loads 295 K and 77 K, converted to Callen-Welton temperatures (p. 3).
- Grid: 15 LO frequencies at 5 GHz spacing, 9 pump settings (40-90 µA; optimum about 75 µA), IF 3-20 GHz, about 17 MHz step, 1001 points; about 90 min per set (pp. 3-4). The text also says the measurements focus on 275-375 GHz (p. 2).
- Analysis: 36 pairwise intersections per bin, ill-conditioned pairs rejected; median of T* used (p. 4). IF gain-bandwidth from shot noise at 4 and 6 mV (p. 4). Band reconstruction by iterative solution of Eq. 10, bins with at least three LO tunings kept (p. 5).
- Window test: reference and window-inserted configurations, same analysis (p. 6).
- Samples/configurations listed: one receiver (mixer and IF chain); Figs. 3-4 one LO/IF bin; Fig. 5 one LO; Fig. 6 full LO set; Fig. 7 two configurations. The paper does not say whether the Fig. 6 data are the Fig. 7 reference data.
- **Left unstated:** criterion for rejecting pairs; iteration count, α and starting vector of Eq. 11; definition of the closure C and of its 0.26 K uncertainty; pump setting used for Tnoise,DSB; confidence level of the ellipse; construction of the "overlap spread"; LO frequencies and date of the window runs; repeatability; IF compression or linearity check; meaning of the dotted lines in Fig. 6a.

## 5. Supplementary material

None referred to; none supplied; no arXiv ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Frequency-resolved characterisation of the input losses over the full band (abstract). Tier 2.
2. The implementation is a reproducible framework for receiver characterisation and relative optical-loss comparison (abstract). Tier 2.
3. Median effective input contribution TRF = 33 K, closure 4.1 K (conclusion). Tier 2.
4. Input losses are a major contribution to the measured receiver noise (conclusion). Tier 2.
5. The method resolves small additional optical losses (Sec. II-E). Tier 2.

## 8. Open questions

- Q-1: Do the Fig. 4 "consistency checks" contain information beyond the crossing itself? (pp. 4-5)
- Q-2: Why is the Fig. 7a reference TRF lower than the Fig. 6a TRF over the same band? (p. 6)
- Q-3: Which pump setting gives Tnoise,DSB, given that Eq. 5 depends on i? (p. 4)
- Q-4: The text says C ≃ -9.7 K; does Fig. 6b show that? (p. 6)
- Q-5: Does 95-118 GHz ×3 reach 365 GHz? (p. 2)
- Q-6: Does impedance mismatch bias the shot-noise TIF low, as stated? (p. 3)
- Q-7: Is ΔTsys an independent estimate, and why does it differ from ΔTRF above 325 GHz? (p. 6)
- Q-8: How can Fig. 7 extend to 366 GHz with the three-tuning rule if the LOs stop at 355 GHz? (pp. 5-6)
- Q-9: Can the method be valid with near-optimum and over-pumped settings, when it is said to apply only at low LO drive? (pp. 2-3)
- Q-10: Does a plain Y-factor comparison give the same window transmission? (p. 6)
- Q-11: How large are load-temperature and gain-compression errors in TRF? (not discussed)
