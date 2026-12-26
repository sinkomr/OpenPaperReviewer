# Phase 0: Extraction

## 1. Bibliographic header

- Title: Phonon-dominated thermal conductivity of a superconducting amorphous MoSi thin film
- Authors as printed: Jacopo Piantanida Chiesa, Tom Q. Post, Martin P. van Exter, Michiel J.A. de Dood
- Server: arXiv, physics.ins-det; arXiv:2610.26136v1, submitted 19 Oct 2026. Publicly available.
- Notices: none found on the abstract page https://arxiv.org/abs/2610.26136v1 (read 2026-12-26). No ancillary files listed there.
- Scope check: the paper reports new measurements (3ω and resistivity), so it is in scope.

## 2. Abstract (verbatim)

"We use the differential 3ω method to directly measure the temperature dependent thermal conductivity for ∼ 90 nm Mo0.78Si0.22 thin films. The measurements are performed in a closed-cycle cryostat to access the temperature range between 50 K and 300 K. The MoSi thin films are capped with Al2O3 and probed with a Pt wire. The results show that the thermal conductivity does not satisfy the Wiedemann-Franz law. This implies that thermal transport in MoSi is not dominated by electrons but by phonon-like excitations, contrary to what is assumed in many electro-thermal models of superconducting devices. We argue that this property might be related to the weak localization visible in the resistivity as a function of temperature curves of the superconductor."

The listing abstract is the same in content.

## 3. Figures, tables and equations

- **Fig. 1 (p. 2):** ρ(T) of a separate van der Pauw sample. Axis Ω·µm. ρ ≈ 8.0 Ω·µm at 10 K, max ≈ 8.15 near 60 K, ≈ 7.65 near 300 K (±0.1). That is ≈ 800 µΩ·cm (1 Ω·µm = 100 µΩ·cm). Inset: Tc; text TC = (7.2 ± 0.1) K. RRR = ρ300K/ρ10K = 0.95 (p. 2).
- **Fig. 2a (p. 3):** schematic of film stack (Pt/Al2O3/MoSi/SiO2/Si) and reference stack without MoSi.
- **Fig. 2b (p. 3):** ΔT against ω at T ≃ 260 K, 41 points per wire. Values below were extracted from the vector drawing (marker centres, axis ticks; uncertainty of order the line width, ≈ 0.0002 K).
  - Reference: 0.3106 K at 126 rad/s, 0.2858 K at 1.0×10³, 0.2671 K at 1.26×10⁴.
  - MoSi stack: 0.3287, 0.3119, 0.2838 K at the same ω.
  - Offset MoSi − reference: 0.0180 K (126 rad/s), 0.0261 K (10³), 0.0167 K (1.26×10⁴).
  - Least-squares slope dΔT/dln ω (K), reference / MoSi: whole range −0.0093 / −0.0091; ω < 500: −0.0130 / −0.0086; 500–3000: −0.0094 / −0.0085; > 3000: −0.0063 / −0.0126.
  - Caption: the offset "corresponds to a thermal conductivity of MoSi κ ≃ 4.8 W/mK".
- **Fig. 2c (p. 3):** optical image of the Pt wire; 830 µm arrow between the current pads, 10 µm width. The voltage taps are inside that span (≈ 0.4 of it, measured on the image).
- **Fig. 3 (p. 4):** κ(T), 36 points from 54.5 to 293.5 K, no error bars. Extracted from the vector drawing (±0.05 W/mK, ±0.3 K):
  - 54.5 K: 5.15; 59.4: 6.12; 64.4: 6.66; 69.4: 9.48; 74.7: 12.4; 79.7: 14.91; 84.6: 15.59; 89.6: 16.03; 94.6: 12.65; 99.6: 15.99; 104.5: 15.44; 109.5: 18.93; 114.5: 14.6; 134.3: 12.33; 144.2: 11.61; 164.1: 9.62; 174.0: 8.89; 189.0: 7.73; 199.0: 7.07; 209.0: 6.58; 219.0: 8.16; 223.9: 6.01; ... 263.6: 4.76; 293.5: 4.13.
  - Orange line: κ = 2060/T − 3.0 (W/mK), drawn ≈ 125–297 K. Green line: κ = 2.8×10⁻⁵ T³, drawn to ≈ 78 K.
  - Red dashed line, Wiedemann–Franz: ≈ 0.92 W/mK at 300 K.
- **Eq. 1 (p. 1):** ΔT(t) line-heater expression, limit a ≪ √(D/2ω) ≪ {ds, l}.
- **Eq. 2 (p. 1):** voltage with 3ω term. Z = V3ω/(P0 I0 dR/dT) (p. 2).
- **Eq. 3 (p. 2):** Zf = (1/κf l)(df/2a), "frequency-independent".
- **Eq. 4 (p. 2):** κe = LT/ρ(T) ≃ LT/ρ10K, L = 2.44×10⁻⁸ V²/K².

## 4. Methods

- Substrate (p. 2): 525 µm Si(100), ρ_Si = 0.001–0.005 Ω·cm, 300 nm wet thermal oxide.
- Deposition: RF diode sputtering, Ar 7.5×10⁻³ mbar, base < 10⁻⁵ mbar, 1 kV; composite target; x ≃ 0.78 by EDX.
- One 10×10 mm chip: MoSi on a ~2.5×10 mm stripe through a mask; mask removed (< 5 min in air); ~100 nm Al2O3 over all; ~180 nm Pt wires by e-beam lithography and liftoff.
- Thickness by AFM: MoSi (91 ± 1) nm, Pt (182 ± 1) nm; Al2O3 (100 ± 8) nm from sputter rate.
- Sample lists: abstract "∼ 90 nm Mo0.78Si0.22 thin films"; p. 2 one film stack plus reference on one chip, plus a separate vdP sample; Fig. 3 "a Mo0.78Si0.22 film of thickness d = 91 nm"; p. 3 "from the samples described in section II"; conclusion one "(91±1) nm thick" film. Fig. 2b and 3 show one film.
- Resistivity: Oxford Teslatron pulse tube cryostat, to 1.4 K, 10 µA (Keithley 6221), Keithley 2182A.
- 3ω (p. 2–3): SR830 lock-in as source and detector; four-point wire; PCB active 1ω subtraction (details in "supplemental info"); V3ω ∝ V1ω³ check at room temperature; He exchange gas; cryostat 1.5–300 K, ±0.1 K; data 50–295 K. Z "corrects for small differences between the two wires (see supplemental info)". Straight lines fitted to Z(ln ω) to obtain Zf.

Not stated: drive current or power; wire length l used (voltage-tap spacing); calibration of dR/dT; frequency range used in the fits; how the offset is taken from two non-parallel lines; uncertainty of κ; number of chips, wires or cooldowns; evidence of amorphous structure (XRD/TEM); how the 36 temperature points were selected; interface (boundary) resistances; MoSi thickness of the vdP sample as measured.

## 5. Supplementary material

None supplied; none among the arXiv ancillary files. The text refers to "supplemental info" twice (p. 2 and p. 3): PCB subtraction circuit, and the wire-difference correction. No published version known to the reviewer (preprint dated October 2026).

## 6. Data and code availability

"available from the corresponding author upon reasonable request" (p. 4). Code not mentioned.

## 7. Headline claims

1. Differential 3ω directly measures κ(T) of ~90 nm Mo0.78Si0.22, 50–300 K (abstract; p. 4). Tier 2.
2. κ(T) values: rises on cooling, peaks near 95 K, falls (p. 3, Fig. 3). Tier 3: a crystal-like peak of ≈ 16 W/mK in an amorphous film.
3. κ does not satisfy the Wiedemann–Franz law (abstract). Tier 2.
4. Thermal transport in MoSi is dominated by phonon-like excitations (title, abstract, p. 4). Tier 3.
5. T³ law at low T and 1/T at high T (p. 3, Fig. 3). Tier 3.
6. Electrothermal models relying on Wiedemann–Franz are incomplete (p. 4). Tier 2.
7. Phonon dominance relates to weak localization / short electron scattering length (abstract, p. 4; hedged). Tier 2.

## 8. Open questions

- Q-1 (p. 3): Why are the two data sets in Fig. 2b not parallel, when Eq. 3 gives a frequency-independent offset?
- Q-2 (p. 3): How was κ ≃ 4.8 W/mK obtained from an offset that changes by a factor ~1.6 with ω?
- Q-3 (p. 4): What uncertainty do the κ values carry, and what causes the point-to-point jumps near 90–115 K and at 219 K?
- Q-4 (p. 2): Is ρ ≈ 800 µΩ·cm consistent with other reports for a-MoSi?
- Q-5 (p. 4): Is a peak of 16–19 W/mK possible in an amorphous solid?
- Q-6 (p. 2): How are interface resistances separated from the film's resistance with one thickness?
- Q-7 (p. 4): Is the WF contribution "insignificant" when it is ≈ 0.9 of 4.1 W/mK at 295 K?
- Q-8 (p. 4): Over what temperature range does T³ actually hold, and is a 2060/T − 3.0 fit a 1/T law?
- Q-9 (p. 4): By the paper's own T³ fit, which carrier dominates near and below Tc?
- Q-10 (p. 1): Is the limit √(D/2ω) ≪ ds met at the low-frequency end of Fig. 2b?
- Q-11 (p. 3): The cryostat is called "closed-cycle" (abstract) while the pulse tube cryostat is named for resistivity; is it the same one, with He exchange gas?
- Q-12 (p. 2): Does ref. [12] treat MoSi, and does it attribute weak localization to electron-electron scattering?
- Q-13 (p. 4): Cross-plane κ on a 91 nm film vs in-plane transport in devices of a few nm: is the transfer justified?
