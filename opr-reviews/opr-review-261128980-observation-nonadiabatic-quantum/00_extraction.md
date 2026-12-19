# Phase 0: Intake and extraction

Intake: standard review, stated in the request (automated run; the intake question was not asked). No concerns given.

## 1. Bibliographic header

- **Title:** Observation of nonadiabatic quantum tunneling in a driven correlated insulator
- **Authors and affiliations (as printed):** Mingyao Guo (1,2), Radu Andrei (3), Jaena Park (4), Je-Geun Park (4), Eugene Demler (3), David Hsieh (1,2). (1) Department of Physics, California Institute of Technology, Pasadena; (2) Institute for Quantum Information and Matter, California Institute of Technology; (3) Institute for Theoretical Physics, ETH Zurich; (4) Center for Quantum Materials, Department of Physics and Astronomy, Seoul National University.
- **Venue:** arXiv preprint, cond-mat.str-el (cross-listed cond-mat.mes-hall, physics.optics).
- **Identifier:** arXiv:2611.28980; DOI 10.48550/arXiv.2611.28980 (pending registration).
- **Version reviewed:** v1, submitted 21 Nov 2026 (the only version listed).
- **Public:** yes.
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2611.28980v1, opened 2026-12-12) shows no correction, withdrawal or other notice. Comments line: "9 pages main text, 4 figures, 33 pages supplementary information". No ancillary files are listed.

## 2. Abstract (verbatim)

"Many emerging solid-state platforms for Floquet engineering, nonlinear transport, and high-harmonic generation operate near the Keldysh crossover, where optical fields are sufficiently strong and fast to reshape electronic states on sub-cycle timescales. Despite its importance, the microscopic pathways for photocarrier generation in this regime remain poorly understood, as neither perturbative multiphoton absorption nor adiabatic tunneling provides an adequate description. Here, we perform time-resolved optical spectroscopy on the correlated van der Waals insulator NiPS3 while systematically tuning the drive electric field and frequency over a wide range. In the crossover regime, we observe multiphoton-like resonances that are blue-shifted by ponderomotive effects within an otherwise tunneling-dominated absorption channel — a clear spectroscopic signature of adiabaticity breakdown. Hubbard-model simulations based on a time-dependent Gaussian variational approach qualitatively reproduce these features. Together, our results elucidate the microscopic mechanisms of charge excitation in the Keldysh crossover regime and identify a key ingredient for controlling strong-field nonlinear dynamics in correlated materials."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Introduction | pp. 1–2 | Keldysh parameter γK, multiphoton vs tunneling limits, crossover regime; frequency-domain approach proposed; NiPS3 chosen. |
| Results: linear absorption calibration | p. 2, Fig. 1 | 2 eV above-gap pump; ΔR/R and coherent LA phonon (27 GHz) both scale as E², used as relative probes of carrier density n. |
| Results: multiphoton regime | pp. 2–3, Fig. 2 | 0.97 eV (E⁴) and 0.71 eV (E⁶) scaling; step across Δ/2; polarization anisotropy consistent with 2/m. |
| Results: Keldysh crossover | pp. 3–4, Fig. 3 | Steps near Δ/3, Δ/5, Δ/6 at fixed high field; field dependences at 0.56, 0.42, 0.38 eV fitted with tunneling form; polarization isotropy; avalanche argued minor; blue-shift attributed to ponderomotive energy. |
| Results: Hubbard simulations | pp. 4–6, Fig. 4 | Time-dependent Gaussian variational simulation of 2D square-lattice Hubbard model (U/τ = 10); resonances persist into γK < 1, tunneling-form field dependence; simulated redshift attributed to gap suppression. |
| Discussion | p. 6 | Three-regime picture; robustness "down to at least γK ∼ 0.3"; tunneling time; implications for HHG and Brunel harmonics. |
| Materials and Methods | pp. 6–7 | CVT crystal growth; pump–probe setup (1 kHz Ti:sapphire, OPA, DFG); Hubbard model equations. |
| References | pp. 8–9 | 51 references. |
| Supplementary Materials S1–S12 | pp. 10–42 | S1 crystal orientation by SHG; S2 pulse durations; S3 probes of photoexcitation yield (SBE simulations, CAP generation); S4 fitting; S5 full datasets, fit forms, polarization noise (Table I); S6 temperature dependence and 2.22 eV feature; S7 polarization-resolved field scaling; S8 oblique incidence; S9 Keldysh-parameter definitions and Gaussian-pulse toy model; S10 Hubbard details; S11 Keldysh-formula simulations; S12 avalanche; supplementary references [1]–[33]. |

## 4. Figures, tables and numbered equations

| Item | What it shows | Argument that relies on it |
|---|---|---|
| Fig. 1a | σ1(ω) of NiPS3 at 100 K; gap Δ = 1.8 eV marked; schematics of barrier. | Gap value used for Δ/N. |
| Fig. 1b | 2 eV pump ΔR/R at 1.9 MV/cm; insets: phonon oscillation and FFT (27 GHz). | Phonon proxy for n. |
| Fig. 1c | |ΔR/R|max and Aphonon vs E, log-log, slope E². | Calibration of both proxies against linear absorption. |
| Fig. 2a,b | Background-subtracted oscillations at 0.97 and 0.71 eV at several fields. | Multiphoton datasets. |
| Fig. 2c,d | n vs E, E⁴ (0.97 eV) and E⁶ (0.71 eV), both proxies. | Two- and three-photon identification. |
| Fig. 2e | |ΔR/R|max vs ħω across Δ/2 at 7.5 MV/cm with γK top axis (2.2–2.8); inset polar plots (0.97, 0.71 eV); inset α vs ħω. | Step at Δ/2; anisotropy; α 3→2. |
| Fig. 3a,d,g | n vs ħω across Δ/3, Δ/5, Δ/6 at E = 14, 17.8, 19 MV/cm with γK top axes (≈0.7–0.9, 0.37–0.43, 0.3–0.38). | Multiphoton-like steps in γK < 1 regime; blue-shifts. |
| Fig. 3b,e,h | Polar plots of n at 0.56, 0.42, 0.38 eV. | Suppressed anisotropy. |
| Fig. 3c,f,i | n vs E at 0.56, 0.42, 0.38 eV with tunneling-form fit (solid) and fixed-order power law (dashed). | Tunneling-dominated field dependence. |
| Fig. 4a–d | Simulated n vs ħω/Δ and eEa/Δ; constant-field cuts; power-law and tunneling-form cuts. | Theory support. |
| Fig. 4e | Schematic of barrier in three regimes. | Illustration. |
| Eq. (1)–(2) | Hubbard Hamiltonian; Gaussian variational wavefunction. | Simulation method. |
| Figs. S1–S4 | SHG orientation; probe FROG; coherent artefact and SFG pulse duration (NIR 75 fs, MIR 125 fs). | Pulse-duration constancy, field calibration. |
| Figs. S5–S8 | SBE two-band model; momentum distributions; N vs δEexc; Hubbard-based CAP generation maps. | Proxies track n. |
| Fig. S9 | Background fit of 2 eV trace. | Phonon extraction. |
| Figs. S10–S12 | Raw ΔR/R vs photon energy, field and polarization. | Raw data for Figs. 2–3. |
| Eq. S15–S16 | Tunneling form A E0² exp(−Eth,eff/E0) and fixed-order power law. | Fits in Fig. 3c,f,i; Eth,eff = 6.57, 7.53, 9.02 MV/cm. |
| Table I | Polarization harmonic fits: S2/S0, S4/S0 = 17.0±1.4%, 16.1±1.4% (0.56 eV); 3.2±5.6%, 1.3±5.6% (0.42 eV); 1.0±7.2%, 6.8±7.2% (0.38 eV); noise 4.1%, 13.7%, 17.7%. | Isotropy within resolution. |
| Fig. S13 | CAP amplitude vs temperature 80–290 K at 0.38 eV, 18 MV/cm. | Not controlled exclusively by 2.22 eV feature. |
| Eq. S21–S22 | Resonance energies for 2.22 eV maximum vs dressed onset. | Step positions tied to 1.8 eV onset. |
| Fig. S14 | Field scaling at 7 polarization angles for 0.97 and 0.71 eV. | Multiphoton at all angles. |
| Fig. S15 | 2 eV pump polarization dependence (oblique incidence check, <10%). | Excludes geometric anisotropy. |
| Eq. S23–S24 | Keldysh parameter: band form ω√(mΔ)/(eE) and many-body form ħω/(eEξ), ξ = 1.96a; Eint = Ea/2. | Placement of data in γK. |
| Fig. S16 | Gaussian pulse/beam toy model of multiphoton/tunneling mixture at γK,peak = 0.7 and 0.35. | Peak-field description; 25% multiphoton share at 0.7. |
| Figs. S17, Eq. S31–S41 | Hubbard DOS; variational equations; analytic multiphoton and tunneling rates. | Theory. |
| Fig. S18, Eq. S42–S49 | Keldysh formula simulations (atomic units). | Blue-shift and persistence of resonances in Keldysh theory. |
| Table II, Eq. S50–S51 | Maximal quiver energies vs impact-ionization thresholds. | Avalanche argued minor. |

## 5. Methods summary

- **Samples:** bulk NiPS3 single crystals grown by chemical vapour transport (750→700 °C, 7 days); stoichiometry checked by SEM-EDX; Raman at room temperature; XRD (Rigaku Miniflex II). Cleaved along [001]; kept below 7×10⁻⁷ torr. Data on composition, Raman or XRD are not shown. Number of crystals measured, and whether datasets come from one or several crystals, is not stated.
- **Orientation:** rotational-anisotropy SHG at 250 K (Fig. S1).
- **Pump–probe:** Ti:sapphire amplifier, 35 fs, 1.55 eV, 1 kHz. OPA 0.56–1.03 eV; DFG 0.29–0.42 eV. Pump duration stated as "∼100 fs" in Methods; S2 gives 75 fs (NIR) and 125 fs (MIR). Pump spot 130 µm, incidence ~15°; probe 800 nm, 65 fs, 80 µm, 10°, < 10 µJ/cm². Pump ∥ b, probe ∥ a unless stated. Fluence from 1/e² diameter. 90 K unless stated. How fluence was converted to peak field (which pulse duration, which spatial definition) is not given explicitly.
- **Fields:** vacuum peak field E quoted throughout; internal field Eint = Ea/2 (ε1 ≈ 9) used for γK and Ep.
- **Observables:** |ΔR/R|max (Fig. 1 caption: "near time-zero"; S3A: evaluated at 500 fs) and coherent acoustic phonon amplitude Aphonon (bi-exponential background subtraction + damped cosine fit, S4). Fig. 3a–c uses |ΔR/R|max; Fig. 3d–i uses Aphonon only.
- **Fits:** power law n ∝ E^{2α}; tunneling form A E0² exp(−Eth,eff/E0) with A and Eth,eff free; fixed-order power law with only BN free; polarization fit S0 + S2 cos2φ + S4 cos4φ with noise estimate (Eq. S20).
- **Statistics:** error bars appear on some points (Fig. 2e, Fig. 3c); Table I gives 1σ on harmonics. No uncertainties are given on step energies, Eth,eff, exponents α or the field calibration. Number of repeats per point not stated.
- **Theory:** 2D square-lattice half-filled Hubbard model, U/τ = 10 (U = 1.93 eV), time-dependent Gaussian variational (mean-field) density-matrix dynamics, decoherence Γ = 1.64 meV, 100 fs pulse. Details deferred to ref. [36] (Andrei et al., Rep. Prog. Phys. 2026). SBE 1D two-band model (S3B). Keldysh-formula toy calculation in atomic units (S11). Gaussian pulse/beam toy integration (S9).
- **Unstated:** sample-to-sample reproducibility; field calibration uncertainty; pulse duration used for each field conversion; the γK convention used in Fig. 4 versus experiment (see Q-8).

## 6. Supplementary material

The Supplementary Materials (S1–S12, Figs. S1–S18, Tables I–II) are included in the reviewed PDF (pp. 10–42). The text refers to no supplementary item that is missing. Ref. [36]/S[3] (Andrei et al.) holds further details of the Hubbard approach and the CAP calculation adapted in Fig. S8 and Fig. S17.

## 7. Data and code availability

"All data and code needed to evaluate and reproduce the results in the paper are present in the paper and/or the Supplementary Materials. This study did not generate new materials." No repository is given; numerical data and simulation code are not deposited.

## 8. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Observation of nonadiabatic quantum tunneling in a driven correlated insulator (title); "constitutes direct experimental evidence of nonadiabatic quantum tunneling" | Title; p. 4 | 3 |
| H2 | Multiphoton-like resonances in the crossover regime | Abstract; Fig. 3a,d,g | 2 |
| H3 | Resonances blue-shifted by ponderomotive effects | Abstract; p. 4–5 | 2 |
| H4 | Absorption channel is tunneling-dominated (field dependence, isotropy, γK < 1) | Abstract; Fig. 3 | 2 |
| H5 | Hubbard simulations qualitatively reproduce these features | Abstract; Fig. 4 | 2 |
| H6 | Results elucidate microscopic mechanisms of charge excitation in the crossover regime | Abstract | 2 |
| H7 | Nonadiabatic tunneling regime robust down to at least γK ∼ 0.3 | Discussion | 2 |
| H8 | Multiphoton calibration: two- and three-photon absorption at 0.97, 0.71 eV with anisotropy | Fig. 2 | 1 |

## 9. Open questions

- Q-1. The fitted Eth,eff for 0.56 eV is stated as 6.57 MV/cm (S5). Is that consistent with the solid curve and data in Fig. 3c, which rise roughly tenfold between 9.5 and 14 MV/cm?
- Q-2. Over the measured field ranges, can the tunneling form E² exp(−Eth/E) be distinguished from a free power law of low exponent, or from linear-like E² scaling (for 0.42 eV, Eth ≈ 7.5 MV/cm against E = 7–18 MV/cm)?
- Q-3. The γK < 1 placement uses the many-body formula ħω/(eEξ) with ξ = 1.96a from a 1D Hubbard result. What does the band Keldysh formula (Eq. S23) with the paper's own m* ≈ 0.45 me give for the Fig. 3 conditions?
- Q-4. In the tunneling regime (Fig. 3), each dataset uses only one proxy (|ΔR/R|max or Aphonon). Is the agreement between the two proxies shown there, as it is in Figs. 1c, 2c, 2d?
- Q-5. Pump duration is "∼100 fs" in Methods but 75 fs (NIR) and 125 fs (MIR) in S2. Which duration was used to convert fluence to field, and what is the field uncertainty? Ep scales with E².
- Q-6. Is the ponderomotive assignment tested by moving the step with field at a fixed photon order, or only by comparing one field per order with a computed Ep?
- Q-7. No uncertainty is given on the step energies, field values or Ep; how is "quantitative agreement" judged?
- Q-8. Fig. 4b caption gives γK ranges consistent with γK = ħω/(eEa) (ξ = a), whereas experiment uses ξ = 1.96a and the Hubbard U/τ = 10 (S10) differs from U/τ ≈ 7.3 used to obtain ξ (S9). Are the simulated and experimental γK comparable?
- Q-9. The Hubbard simulations show a redshift of resonances at high field, while the experiment shows a blueshift. Does "qualitatively reproduce these features" in the abstract include the blueshift?
- Q-10. Fig. 2e top axis gives γK ≈ 2.2–2.8 for 0.79–1.0 eV at 7.5 MV/cm; with ξ = 1.96a and a ≈ 5.8 Å, ħω/(eEintξ) gives ≈1.9–2.4. Which lattice constant or field was used?
- Q-11. Fig. 1 caption defines |ΔR/R|max as the "transient extremum ... near time-zero", while S3A states ΔR/R "is evaluated at a pump–probe delay of 500 fs". Which was used?
- Q-12. Fig. 4b, orange curve (eEa/Δ = 0.15): n has a floor near 10⁻⁴ that does not decrease with photon order; Fig. 4c red points lie above E⁴ at the lowest fields. Is there a numerical background floor, and does it affect the "near-plateau" in the blue curve?
- Q-13. How many crystals were measured, and were the Fig. 3 datasets reproduced on more than one sample or cleave?
- Q-14. Are there alternative routes to sub-perturbative field scaling at 0.56, 0.42, 0.38 eV, such as resonance-enhanced (sequential) absorption via Ni d–d states (2×0.56 ≈ 1.12 eV, 3×0.38 ≈ 1.14 eV) or in-gap defect states, saturation, or pump propagation effects?
- Q-15. The stated "excellent agreement with Keldysh theory" (p. 4) — is any quantitative Keldysh prediction compared with the data, given S11 calls the calculation "paradigmatic" and not parameter-free?
- Q-16. No text addressed to reviewers or AI systems was found.

## 10. Summary

The paper pumps the correlated insulator NiPS3 (gap 1.8 eV) with infrared pulses below the gap and uses the change in reflectivity and a laser-launched sound wave as measures of how many electron–hole pairs are created. At higher photon energies and weaker fields the yield grows as E⁴ or E⁶, as expected for two- or three-photon absorption. At lower photon energies and stronger fields the yield grows much more slowly with field, as a tunneling formula predicts, and depends little on polarization, but it still jumps when the photon energy crosses fractions of the gap. These jumps sit above the bare fractions by amounts matching the computed ponderomotive energy. The authors read this as the signature of nonadiabatic tunneling, which Keldysh theory predicts, and support it with Hubbard-model and Keldysh-formula simulations.
