# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Search for dark photon dark matter near 1 meV using a superconducting mixer
- **Authors (as printed):** K. Hanimura, S. Adachi, Y. Hasegawa, S. Honda, T. Nakajima, H. Ogawa, J. Suzuki, O. Tajima, H. Takeuchi (The DOSUE-RR Collaboration)
- **Venue:** arXiv preprint, hep-ex
- **Identifier:** arXiv:2611.02734v1, submitted 2 Nov 2026; 13 pages, 6 figures; publicly available
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2611.02734v1); no correction or withdrawal
- **Ancillary files:** none listed

## 2. Abstract (verbatim)

"We demonstrate the use of a superconducting mixer for direct searches for dark photon dark matter (DPDM) in the meV mass range. DPDM couples to the ordinary electromagnetic field through kinetic mixing with a coupling constant χ and can convert into ordinary photons at the surface of a metal plate. For DPDM masses of 1 meV, the conversion photons have frequencies of around 240 GHz. At such frequencies, superconducting mixers enable low-noise spectroscopic measurements. We performed a direct search for DPDM in the mass range 1.0047578–1.0047598 meV, corresponding to the frequency range 242.94935–242.94983 GHz, using approximately one hour of data obtained with a cryogenic millimeter-wave receiver based on a superconducting mixer. No significant excess was found, and we set upper limits of χ < (1.6–1.9) × 10−9 at the 95% confidence level. These limits are comparable to existing constraints from solar dark photons. By applying this method, we plan to extend the search to the wider mass range of 0.7–1.1 meV, corresponding to 170–260 GHz, with improved sensitivity."

The arXiv listing's abstract agrees.

## 3. Figures, tables and equations

- **Eq. (1), p.2:** P_DP = 1.1e-19 W (χ/1e-9)^2 (A_eff/18 mm2)(ρ/0.39 GeV/cm3)(α/(1/3)); α = 1/3 "assuming randomly oriented DPDM polarization".
- **Fig. 1, p.4:** photograph and schematic: Al plate, window (80.0 mm), horn at 210 mm from plate, 4 K stage, LO and IF chains.
- **Fig. 2, p.5:** RF section: horn, 2SB filter, SIS mixer, waveguide load on LSB port.
- **Fig. 3, p.6:** 2SB filter transmission to USB and LSB ports, 220–250 GHz; 239–247 GHz shaded.
- **Fig. 4, p.7:** left, simulated and measured horn beam patterns (measured points span about ±9°); right, gain G ≈ 1.8e6 (1.65–1.93e6 over ±1.25 MHz, reading ±0.02e6) and T_rx ≈ 141 ± 3 K.
- **Eq. (2), p.7:** P_out = G [P_in + k_B T_rx Δν].
- **Fig. 5, p.8:** left, P_in spectrum, 7.20–7.28e-17 W per 20 kHz bin (reading ±0.01e-17); right, fitted P_DP (25 points, −650 to −170 kHz from 242.95 GHz; minimum ≈ −4e-19 W near −450 kHz; maximum ≈ +0.8e-19 W near −190 kHz) and local p-values (0.33 to ≈1).
- **Eqs. (3)–(6), pp.8–9:** signal plus cubic baseline; template from a boosted Maxwellian with v_c = |v_E| = 220 km/s.
- **Table 1, p.10:** systematics in χ (%): A_eff 2.4; gain 2.9; LSB leakage <0.1; binning 2.2; pointing 0.35; photon direction <0.1; v_E <0.1; ρ 3.8; total 5.8.
- **Eq. (7), p.10:** P95 = max(0, P_DP) + 1.89 σ.
- **Fig. 6, p.12:** χ versus mass with cosmological, solar, XENON1T and direct-search constraints; hatched projection 0.7–1.1 meV reaching ≈ 3.9–4.3e-12. Lower panel: this work's limit 0.16–0.19e-8 (reading ±0.005e-8), solar line ≈ 0.18e-8, XENON1T line ≈ 0.145e-8.

## 4. Methods

- **Apparatus (pp.4–6):** WR-4.3 conical horn, 7.1 mm aperture; 2SB filter with separation at 235 GHz; four-junction SIS mixer, 170–260 GHz (T. Nakajima et al., in preparation); LO 235 GHz from a Gunn oscillator ×3, phase locked; cryogenic isolator, HEMT, 4–12 GHz IF; Anritsu MS2840A analyzer; 280 × 280 × 5 mm Al plate; 25 µm Kapton window; multilayer insulation; Eccosorb AN-73 around the path.
- **Characterization (pp.6–7):** HFSS beam pattern, A_eff = 18.4 mm2 (47%); VNA beam measurement at room temperature, HPBW 12.3°/13.4° measured against 12.8°/13.7° simulated; hot (room temperature) and cold (77 K) load calibration, T_rx ≈ 140 K, G ≈ 60 dB.
- **Data (pp.7–8):** 6 December 2024, Kyoto (35.03° N); antenna polarization axis at azimuth 97°; 1800 spectra of 2 s, 1580 used (≈53 min); span 242.94875–242.95125 GHz, RBW 300 Hz, 32,769 points; calibration before and after, 10 s per load.
- **Analysis (pp.8–11):** time average, rebin to 20 kHz, convert with linear G and T_rx; fit signal plus cubic over ν0 −100 kHz to ν0 +900 kHz; errors from residuals in adjacent 500 kHz regions; scan 242.94935–242.94983 GHz in 20 kHz steps; 1,247,410 pairwise-difference null samples; one-sided local p; 95% bound by Eq. (7); χ by Eq. (1) with total systematic "incorporated".
- **Sample list:** one data set (one plate, one antenna orientation, one 53 min selection) in abstract, methods, results and conclusion.
- **Unstated:** where the hot and cold loads sit relative to window and plate; the criterion that selected 1580 of 1800 spectra; how the systematic total enters the limit; whether the signal analyzer shares the frequency reference; the treatment of fixed (non-random) DPDM polarization; inputs of the projection other than A_eff, T_rx and load temperature (confidence level, α, line width, baseline treatment).

## 5. Supplementary material

None supplied and none referred to. The SIS mixer description is deferred to a paper in preparation.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A direct search with an SIS-mixer receiver was carried out over 242.94935–242.94983 GHz (abstract, Sect. 7). Tier 1.
2. No significant excess was found (abstract, Sects. 4, 7). Tier 1.
3. χ < (1.6–1.9)e-9 at 95% CL (abstract, Sects. 5, 7). Tier 2.
4. The limits are comparable to existing solar dark photon constraints (abstract, Sect. 5). Tier 2.
5. SIS-mixer receivers are a demonstrated, viable platform for meV DPDM searches (abstract, Sects. 5, 7). Tier 1.

## 8. Open questions

- Q-1 (p.2, p.7): Does the limit hold if the DPDM polarization is fixed over the 53 min rather than random?
- Q-2 (p.11): Can χ ≲ 3.9e-12 be obtained from the stated assumptions with the paper's own analysis?
- Q-3 (p.10–11): Does a 300 mm equivalent aperture fit the 80 mm window and 280 mm plate described?
- Q-4 (p.11): What supports a 40 K loading temperature, given the loading implied by Fig. 5 now?
- Q-5 (p.12): Does Fig. 6 include the constraint of Ref. [10] near 1 meV?
- Q-6 (p.7): How were the 1580 spectra selected?
- Q-7 (p.7): Where were the calibration loads placed?
- Q-8 (p.6): Do the quoted HPBWs give the quoted 4.3% E-plane difference?
- Q-9 (p.10): Does the dark-matter density uncertainty match Ref. [7]?
- Q-10 (p.2, p.6): Are standing waves between plate, window and horn included in the systematics?
- No text addressed to a reviewer or AI system was found.
