# Phase 0: Extraction

## 1. Bibliographic header

- Title: Out-of-equilibrium relaxation dynamics of the superconducting order parameter in CsV3Sb5
- Authors (as printed): Avi Shragai, Alexander Won, Jonathan M. DeStefano, Andrea Capa Salinas, Ganesh Pokharel, Stephen D. Wilson, B. J. Ramshaw
- Server: arXiv (cond-mat.supr-con). Identifier: arXiv:2609.11686. Version reviewed: v1 (submitted 10 Sep 2026; PDF dated September 11, 2026). Publicly available: yes.
- Landing page https://arxiv.org/abs/2609.11686 opened on 2026-12-26: no correction, concern, withdrawal or retraction notice; no ancillary files; one version.

## 2. Abstract (verbatim; the listing's abstract is the same)

"The application of a time-varying strain field drives a superconducting order parameter out of equilibrium. How the order parameter relaxes back to equilibrium depends both on the structure of the superconducting gap and on the nature of quasiparticle scattering. We report the discovery of an ultrasonic attenuation peak inside the superconducting state of the kagome superconductor CsV3Sb5. This peak is the natural consequence of the order parameter relaxation time matching the ultrasonic drive frequency near Tc. From the measured frequency dependence of the peak, we extract a microscopic scattering time of τN = 25 ps. This timescale is two orders of magnitude longer than the elastic scattering time as determined by resistivity measurements, but is comparable to the inelastic scattering time determined by thermal transport. Within the conventional framework of order-parameter relaxation, this implies that elastic scattering is ineffective at relaxing the superconducting condensate, consistent with a sign-preserving s-wave state obeying Anderson's theorem."

## 3. Figures, tables, equations

- Fig. 1 (p. 1): crystal structure and the c33 and c44 strains. Schematic.
- Fig. 2a (p. 2): δc33/c33 of CsV3Sb5, 2.2–3.0 K. Drawn bar Δc33/c33 spans 72 ± 2 ppm (bar length against the axis ticks, vector graphics); transition runs from about 2.55 to 2.66 K. Frequency of this trace not stated. Text (p. 2): "approximately 60 parts per million".
- Fig. 2b (p. 2): same for RbV3Sb5, 0.5–1.3 K. Drawn bar spans 6.9 ± 0.3 ppm; transition onset about 0.92 K. Text: 10 ppm.
- Fig. 3a (p. 3): Δα33(T), CsV3Sb5, 0.83, 1.00, 1.27, 1.46, 1.93, 2.42 GHz, clipped at −1 Np/cm. Tc marked at 2.67 K. Peaks (from the vector curves): 0.36 Np/cm at 2.565 K (0.83 GHz), 0.34 at 2.561 K (1.00), 0.28 at 2.571 K (1.27), 0.17 at 2.581 K (1.46); no positive peak above 0.03 Np/cm at 1.93 and 2.42 GHz.
- Fig. 3b (p. 3): RbV3Sb5, 0.78, 0.91, 1.35, 1.50, 2.00, 2.50 GHz; Tc marked 0.94 K; no peak (all values ≤ 0.03 Np/cm below 0.945 K).
- Fig. 4a,b (p. 4): data and "model" (sum of Eqs. 1 and 2), CsV3Sb5, 0.35–3.0 K and 2.0–3.0 K. At 0.35 K data run from −1.66 (0.83 GHz) to −12.7 Np/cm (2.42 GHz). The model curves are smooth through Tc and reach zero near 2.70 K.
- Eq. (1) (p. 3): α_LK = (2/v)|Δv/v| ω²τΔ/(1+(ωτΔ)²), with Δv/v = (Δc/c)/2.
- Eq. (2) (p. 3): α_SC = 2Anω²/(1+exp(Δ(T)/kBT)), Δ(T) = Δ0 tanh(1.74 sqrt(Tc/T − 1)).
- Eq. (3) (p. 4): τΔ = τN/sqrt(1 − T/Tc), τN = 25 ps (no uncertainty).
- Eq. (4) (p. 4): τΔ ~ (ħ/kBTc)/(1 − T/Tc) for Δ(T)τN/ħ ≪ 1; τN/sqrt(1 − T/Tc) for ≫ 1.
- Numbers in text (p. 5): τel = m*/ne²ρ0 ≈ 0.6 ps; τin ≈ 26 ps near Tc [51].

No tables.

## 4. Methods

Stated:
- Crystals: CsV3Sb5 and RbV3Sb5, self-flux (p. 2).
- Transducers: ZnO thin films sputtered at an angle on the (001) surface, mixed-mode (p. 2).
- Pulse-echo; phase and amplitude of echoes give velocity and attenuation changes (p. 2).
- Fit: all six frequencies of CsV3Sb5 fitted simultaneously with one parameter set, Eqs. 1–3 (p. 4).
- Sample lists: abstract names CsV3Sb5 only; methods (p. 2) "CsV3Sb5 and RbV3Sb5 single crystals"; results use one CsV3Sb5 and one RbV3Sb5 sample in Figs. 2–4, plus "a second sample shown in the SI" (p. 3); the discussion's conclusions concern CsV3Sb5. No count of samples, no identifiers.

Left unstated in the main text: sample thickness and echo used; sound velocity v; number of samples; temperature measurement and ultrasound power or heating checks; how Δα is referenced; how attenuation is computed from echoes; frequency of the Fig. 2 traces; fit parameters other than τN (Δ0, An, Tc, any Tc broadening), fit range, weighting and uncertainties; resistivity ρ0, m*, n used for τel; how τin follows from the Lorenz number; residual-resistivity ratio or Tc of the crystals.

## 5. Supplementary material

None supplied, none found (no ancillary files; no published version located). The main text points to the SI for: synthesis and transducers; further measurement details; raw pulse train (Supplementary Figure 3); velocity at 0.46–2.44 GHz (Supplementary Figure 8); second sample; derivation of Eq. 1; fit parameters; shear (c44) attenuation; the RbV3Sb5 suppression argument; the (1 − T/Tc)^−1 fits; resistivity data; the τin estimate.

## 6. Data and code availability

"Data measured in this work are freely available at http://github.com/CHiLL-Ramshaw/manuscripts-supporting_data/tree/main/2026_CsV3Sb5_LK" (p. 6). No code statement. The repository was not opened: access to it was not permitted in this review session.

## 7. Headline claims

1. An ultrasonic attenuation peak exists inside the superconducting state of CsV3Sb5 (title/abstract, Fig. 3a). Tier 2.
2. The peak is order-parameter relaxation with ωτΔ matching near Tc (abstract, Fig. 4). Tier 2.
3. τN = 25 ps from the frequency dependence (abstract, p. 4). Tier 2.
4. τN is about two orders of magnitude longer than τel ≈ 0.6 ps (abstract, p. 5). Tier 2.
5. τN is comparable to τin ≈ 26 ps from thermal transport (abstract, p. 5). Tier 2.
6. Elastic scattering is ineffective at relaxing the condensate, consistent with sign-preserving s-wave (abstract, p. 5). Tier 3: bears on the pairing symmetry of a disputed superconductor.

## 8. Open questions

- Q-1 (p. 2): Text gives Δc33/c33 of 60 and 10 ppm; the Fig. 2 bars read 72 and 7 ppm. Which values enter the fit and the Cs/Rb comparison?
- Q-2 (p. 4): Can the smooth model curves above Tc come from Eqs. 1–3 with a single sharp Tc?
- Q-3 (p. 3–4): What are Δ0, An and Tc in the fit, and is Δ0 compatible with the interpretation?
- Q-4 (p. 4): What uncertainty does τN carry, and how does it move with the model choices?
- Q-5 (p. 4–5): Is Δ(T)τN/ħ ≫ 1 at the temperatures of the peak?
- Q-6 (p. 3): Is the factor 2 in Eq. 1 right for an amplitude attenuation in Np/cm?
- Q-7 (p. 5): Do s-wave superconductors with Tc of a few kelvin typically have τin of nanoseconds?
- Q-8 (p. 5): Do refs. 53–55 show that LK peaks were never seen in conventional superconductors?
- Q-9 (p. 5): Does ref. 51 give τin ≈ 26 ps near 2.6 K?
- Q-10 (p. 2): Do refs. 34–36 cover pressure dependence of Tc in both compounds?
- Q-11 (p. 4): "kBTc/Δ(T) ∼ sqrt(1 − T/Tc)" appears inverted.
- Q-12 (p. 3): Do refs. 40–41 report attenuation peaks in both UBe13 and UPt3?
- Q-13 (p. 2): Is the velocity step of Fig. 2 consistent with the relaxation time fitted from attenuation?

No text addressed to a reviewer or an AI system was found.
