# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Dark matter searches with a 13 meV threshold superconducting sensor array
- **Authors (as printed):** Christopher Albert, Lanqing Yuan, Jacob Harris, Ritoban Basu Thakur, Andrew Bear, Karl K. Berggren, Christopher Cappiello, Christopher Curwen, Peter Day, Byeong H. Eom, Arjun Ghosh, William Ho, Nikita Klimovich, Henry G. LeDuc, Karthik Ramanathan, Alejandro Simon
- **Server / identifier:** arXiv:2607.19319 [hep-ex]; text reviewed: v1 (21 Jul 2026), 27 pages; publicly available.
- **Notice:** v2 (23 Jul 2026) withdraws the paper. Abstract page (https://arxiv.org/abs/2607.19319v2): "This paper has been withdrawn by Lanqing Yuan". Comment, verbatim: "The authors identified a numerical problem in efficiency estimation, which may potentially impact the conclusion of this paper. The manuscript is being revised". v2 has no PDF.
- **How the notice is applied:** it withdraws an efficiency estimation without saying which. All efficiency estimates, and results computed from them, are treated as not established. Statements that do not depend on an efficiency are judged on v1.

## 2. Abstract (verbatim, v1)

"Many well-motivated dark matter models predict meV-scale energy deposits in interactions with terrestrial experiments, but this regime is challenging to probe due to a lack of mature single-quantum detectors. Here we report results from QUALIPHIDE (QUAntum LImited PHotons In the Dark Experiment), a cryogenic dark matter search using a 41-pixel array of energy-resolving microwave kinetic inductance detectors with a 13 meV threshold, simultaneously used to look for both conversion photons from THz wavelength hidden photon dark matter and phonons from particle-like light dark matter interactions. The experimental design, with on- and off-focus pixels for the hidden photon search, allows for a data-driven background model, giving the experiment discovery potential. A blind analysis of 22 hours of data shows no significant excess, setting the strongest constraints on the hidden photon kinetic mixing parameter χ over the mass range of 13–90 meV/c2, reaching 1.5 × 10−12 at 50 meV/c2. These data also yield among the first terrestrial limits on dark matter scattering off nuclei and electrons, down to 5 MeV/c2 and 20 keV/c2, respectively. The low threshold also enables future study of the low-energy excess limiting cryogenic detectors and, as we project, will allow for a terahertz-scale QCD axion search with a magnetic field."

## 3. Figures, tables, equations

- **Fig. 1 (p.3):** (a) dish and array rendering, "44-KID array"; (b) lenslet cross-section, 1 mm lenslets, 1200 µm Si, 40 nm Al; (c) hairpin schematic, 100 nm; (d) coincident pulses; (e) single pulse, template fit ≈20 meV.
- **Eq. 1 (p.4):** R = 4 photons/hour × (η/0.22)(χ/1e-12)²(50 meV/m)(ρ/0.45)(A/5163 mm²)(α/√(2/3))².
- **Fig. 2 (p.7):** top: efficiencies. Read from 300 dpi crop: analysis ≈0.65 at 13 meV, ≈0.95 above 25 meV; geometric filling 0.80 (band 0.74–0.86); lens coupling 0.46 (±0.06); total ≈0.05 at 13–30 meV, ≈0.22 at 50 meV. Middle: σtot with calibration points 6.7±1.2 meV at 22.5 meV and 9.1±1.0 meV at 49.6 meV. Bottom: signal rates per channel at the limit strengths (20 keV electron, 7 MeV nuclear, 50 meV hidden photon; hidden-photon peak ≈4.5e-5 Hz/meV).
- **Fig. 3 (p.8):** spectra; signal-like rate ≈0.16 Hz/meV at 13 meV, ≈5e-4 at 30 meV, ≈6e-5 at 50 meV (±20% reading); substrate-like ≈3–5e-4; ratio panel of four on-focus channels to the median, mostly 0.6–1.5.
- **Fig. 4 (p.9):** left: χ limit 13–500 meV; ≈1.6e-11 at 13 meV, ≈1.45e-12 at 50 meV, ≈1.5e-11 at 90 meV; XENON1T-solar line ≈1.1e-10 (13 meV), ≈3e-11 (50 meV), ≈1.7e-11 (90 meV) (±15% reading). Observed limit lies below the median sensitivity from 13 to ≈45 meV; the unconstrained (dashed) limit lies below the −1σ band. Right: axion projection, A=10 m², B=10 T; 50%-discovery curve ≈1.2e-11 GeV⁻¹ at 50 meV; no exposure stated.
- **Fig. 5 (p.10):** nuclear (heavy mediator) excluded region starts ≈5.5 MeV at the 1e-25 cm² plot ceiling, minimum ≈3e-26 cm² near 30 MeV; electron (light mediator) starts ≈21 keV at 1e-23 cm², minimum ≈5e-24. Dashed: projection with 1e-3 background rate and 1e3 exposure.
- **Eqs. 2–6 (p.12–13):** scattering-rate formulae. **Eq. 7 (p.15):** σtot = sqrt(σB² + σU² + σF² E/49.64 meV). **Eqs. 8–9 (p.18):** likelihood and PLR.
- **Fig. 6 (p.16):** Parylene-C 24 µm film, model vs FTS points from Ref. [26].
- **Fig. 7 (p.16):** 300 stacked 55 µm pulses; template; τ = 1.000±0.001 ms.
- **Fig. S1 (p.26):** α²F and phonon DOS of Al. **Fig. S2 (p.27):** readout circuit and photos.

## 4. Methods

- Dish: gold-plated spherical cap, radius 44.08 mm, polar angle 55.76°, stated area 5163 mm²; array offset 0.35 mm along axis; geometric filling 0.82±0.06 (p.11).
- Array: aluminum MKIDs, 40 nm film, 900 µm pitch, hex-packed, two rows; 41 active channels, four on-focus, 37 off-focus; four edge pixels at each end without lenses; Si microlens array with Parylene-C coating (3.4 µm); 125 mK.
- Readout: t0 CRS, 38 kHz science sampling (50 kHz in Fig. 7); tones at Pcrit − 2 dB; recalibrated every 2.5 h.
- Data: 22 hours of I/Q. δx conversion, template convolution, 4σ threshold, ≥0.25 ms above threshold, cuts (leading-edge slope, pile-up window 5.25/15.75 ms, finite κ); <5 coincident channels within 0.2 ms = signal-like (p.8, p.14).
- Efficiency: salting simulation (analysis); FTS-based absorber efficiency; thin-film model; ηo = 0.46±0.06 from Ref. [11].
- Resolution: calibrations at 25 µm (9 channels) and 55 µm (different housing); MCMC fit of two parameters to two points; σB 2.8 meV science run, 4.7 meV 55 µm run; no calibration above 70 meV.
- Statistics: extended unbinned PLR, Feldman–Cousins toys (1001 per grid point, 30 grid points), PCL at −1σ; recoil limits: counting above 30 meV and optimum interval in (13,70) meV; exposure 1.33 ng·day.
- **Sample lists:** abstract "41-pixel array"; p.5 "41 active pixels (channels)"; Fig. 1a "44-KID array"; p.17 "median of the 37 background channels".
- **Unstated:** Al inductor volume/mass per pixel; per-channel energy scale in the science data; acceptance angle of the lens-coupled absorber; exposure of the axion projection; atmospheric/shielding attenuation calculation; spectra of the calibration data; which channels are unlensed in the background model.

## 5. Supplementary material

Supplementary sections S1 and S2 are included in the PDF. No ancillary files on arXiv. Nothing referred to is missing.

## 6. Data and code availability

Data "available from the corresponding authors upon reasonable request"; code: straxion [55], inference code [63], Yellin code [66], DarkELF, CITKID.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| 13 meV threshold | title, abstract | 2 |
| On/off-focus design gives data-driven background and discovery potential | abstract | 1 |
| No significant excess | abstract | 1 |
| Strongest χ constraints over 13–90 meV | abstract | 2 |
| χ limit 1.5e-12 at 50 meV | abstract | 2 |
| Scattering limits to 5 MeV and 20 keV | abstract | 2 |
| Enables future LEE study | abstract | 1 |
| Projected THz QCD axion search | abstract | 2 |

## 8. Open questions

- Q-1 (p.2 of arXiv listing): Which efficiency has the numerical problem named in the v2 notice?
- Q-2 (p.6): Does ηo = 0.46, measured through a 200 µm aperture, apply to light arriving over the dish's 55.76° half-angle?
- Q-3 (p.4): Does the prefactor of Eq. 1 follow from its stated inputs?
- Q-4 (p.10): What exposure does the axion projection assume?
- Q-5 (p.11): What attenuation calculation sets the upper ends of the excluded cross sections?
- Q-6 (p.9): What exposure mass per pixel gives 1.33 ng·day?
- Q-7 (p.9): Why is the low-mass limit below the −1σ sensitivity band?
- Q-8 (p.15): Were the added Parylene oscillators chosen to match the data shown in Fig. 6?
- Q-9 (p.10): Is Ref. [45] a dark-matter limit?
- Q-10 (p.11): Is the stated dish area consistent with radius and polar angle?
