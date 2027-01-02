# Phase 0: Extraction

Page numbers are the paper's printed numbers (PDF page = printed + 2).

## Bibliographic header
- **Title:** Pulse Shape Model for a Light Enhanced Phonon Detector
- **Authors (as printed):** The COSINUS Collaboration: G. Angloher, M. R. Bharadwaj, A. Böhmer, S. Braun, M. R. Cababie, I. Colantoni, I. Dafinei, N. Di Marco, C. Dittmar, F. Ferella, F. Ferroni, S. Fichtinger, A. Filipponi, M. Friedl, D. Fuchs, L. Gai, M. Gapp, M. Heikinheimo, K. Heim, M. N. Hughes, K. Huitu, M. Kellermann, M. Mancuso, L. Pagnanini, F. Petricca, C. Petrucci, S. Pirro, F. Pröbst, G. Profeta, A. Puiu, F. Reindl, K. Schäffner, J. Schieck, P. Schreiner, C. Schwertner, P. Settembri, K. Shera, M. Stahlberg, A. Stendahl, M. Stukel, C. Tresca, S. Yue, V. Zema, Y. Zhu, L. Ziegele, N. Zimmermann, O. Schulz
- **Venue:** arXiv preprint, physics.ins-det, "Prepared for submission to JINST"
- **Identifier and version:** arXiv:2610.28161v1, 20 Oct 2026. Publicly available.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2610.28161v1) on 2026-12-26; one version; no ancillary files.

## Abstract (verbatim)
"COSINUS has tested prototype NaI-based cryogenic scintillating calorimeters with a composite design, in which the transition edge sensor (TES) is fabricated on a separate carrier crystal coupled to the NaI target. Measurements with the composite detectors showed deviations from the known pulse shape description for cryogenic calorimeters and did not reveal an identifiable nuclear recoil population during a neutron calibration. In this work we present a new pulse shape model which provides an explanation to these observations and that laid the foundation for the development of the final COSINUS phonon detector design named remote TES (remoTES). We demonstrate that the first COSINUS detector prototypes featured a phonon channel with signal enhancement by light absorption in the carrier, namely a light enhanced phonon detector. This design offers for the first time the chance to use a single channel phonon detector for particle discrimination. We present recent results using a novel pulse shape fitting method based on the Bayesian inference software package BAT.jl."

The arXiv listing abstract has the same wording (the last link is rendered "this http URL").

## Figures, tables and equations
- **Fig. 1 (p.2):** schematic of composite detector.
- **Fig. 2 (p.3):** photographs of NaIce6 carrier (TES, NTD) and absorber.
- **Table 1 (p.4):** NaIce2 absorber (30×30) mm², 20 mm, CdWO4 carrier D 39.2 mm × 1.6 mm; NaIce6 absorber **(20×20) mm²**, 20 mm, Al2O3 carrier D 40 mm × 0.45 mm; interface EpoTek 301-2; W-TES 200 nm.
- **Fig. 3 (p.5):** transmittance curves. Al2O3 ≈ 75 ± 3 % and CdWO4 ≈ 0 at 300 nm (pure NaI line), read at 300 dpi.
- **Fig. 4 (p.6):** three-body thermal network.
- **Eqs. 4.1–4.4 (p.5–7):** ODE system, power inputs, τn′ = (1/τfilm + 1/τc + 1/τa)⁻¹, τℓ = (1/τfilm + 1/τc)⁻¹.
- **Eqs. 4.11–4.14 (p.8–9):** TES solution, parts A (light) and B (absorber phonons).
- **Eqs. 4.15–4.21 (p.9–10):** light yield LY = E_ℓb/(E_p + E_ℓc), LY ≃ κ, Pℓ/P0.
- **Table 2 (p.11):** free parameters: t_onset, τn′, τℓ, five rates, a1, a2, b1, b2, b3 (13).
- **Fig. 5 (p.12):** one fitted event each: NaIce2 (320 ms record, peak 0.255 mV), NaIce6 e⁻/γ (640 ms; spike 0.44 mV; plateau ≈ 0.15 mV), NaIce6 neutron (640 ms; noise ± 0.035 mV; model ≤ 0.03 mV). Read at 300–1200 dpi, ± 0.005 mV.
- **Table 3 (p.12), Table 4 (p.18):** posterior modes ± std. τn′ = 2960±40, 2960±60, 2940±70 ms; τℓ = 0.038±0.004, 0.023±0.003, 0.04±0.01 ms; S = 0.172±0.002, 0.023±0.002, 0.021±0.007; Amax/Bmax = 83.7±0.9, 2.97±0.02, 1.7±0.3; Efit = 12.9±0.5, 2100±100, 240±30 mV; ε, η, ξ, τa, τc, τfilm, τcℓ, τfilmℓ, a_i, b_i, G/C.
- **Fig. 6 (p.14):** (a) NaIce6 A/B vs Efit: 10 e⁻/γ (A/B 2.4–4.3; Efit ≈ 310–2100 mV), 10 neutron (A/B 0.85–2.15; Efit ≈ 170–240 mV); (b) A/B vs S: e 0.017–0.027, n 0.004–0.021; (c) NaIce2 A/B vs Efit: 9 events 67–97, Efit 10–17.5 mV, one outlier 128 at 10.2 mV; (d) A/B vs S: S 0.142–0.192, outlier 0.240. Reading uncertainty ≈ 2 % of axis range.
- **Appendix A (p.16–17):** Pröbst two-body model, Eqs. A.1–A.10.

## Methods
- **Detectors:** NaIce2, NaIce6. NaI size for NaIce6 given as (30×30×20) mm³ in text (p.3) and (20×20) mm² × 20 mm in Table 1 (p.4).
- **Samples of events:** abstract gives none; p.13: ten NTD-tagged e⁻/γ and ten neutron NaIce6 events "randomly selected"; p.14: ten NaIce2 events; Fig. 5 one event each; Fig. 6 shows 20 + 10 events; conclusion: "two detector modules".
- **Fitting:** Bayesian, BAT.jl MCMC, waveforms in voltage units, identical priors between event classes except broader for a_i, b_i; manual tuning for convergence; uncertainties by posterior sampling.
- **Unstated:** prior distributions; noise model and likelihood; sampling rate; TES operating point and linearity; goodness of fit or residuals; convergence diagnostics; data-taking conditions and origin of the NaIce2 events; NaIce6 neutron source and NTD tagging cuts; how NaIce6 events were drawn across energy; whether G_ab and G_cb are fixed to zero; relations used to derive ε, η, τa, τc, τfilm from τn′.

## Supplementary material
None referred to. A referenced "dedicated publication in preparation" on the fitting procedure (footnote 2, p.10; thesis [31]) is not available.

## Data and code availability
No statement.

## Headline claims (tier)
1. The model explains the pulse-shape deviation and the missing nuclear-recoil band (2).
2. Both are explained by partial absorption of NaI scintillation light in the carrier (2).
3. The prototypes are light-enhanced phonon detectors (2).
4. The phonon signal is dominated by light absorbed in the carrier (2).
5. Bayesian fits validate the model and give physically interpretable parameters (2).
6. Fit-derived Amax/Bmax separates neutron and e⁻/γ events; TES pulse shape alone can discriminate particles (2).
7. First chance to use a single-channel phonon detector for particle discrimination (3).

## Open questions
- Q-1 (p.12): Can τn′ ≈ 3 s be determined from 0.32 s and 0.64 s records, and why is it the same for all three?
- Q-2 (p.11): Are the 13 parameters identifiable from one TES waveform?
- Q-3 (p.4): Which NaI face size does NaIce6 have?
- Q-4 (p.4): Was NaIce2 coupled with EpoTek 301-2 or as described in [16]?
- Q-5 (p.14): Do neutron and e⁻/γ samples overlap in energy?
- Q-6 (p.15): What supports that the NaIce2 data contain only neutrons but one event?
- Q-7 (p.3–4): Where are the neutron-calibration light-yield data?
- Q-8 (p.13): Can τℓ ≈ 30 µs be distinguished from the scintillation emission time, which the model omits?
- Q-9 (p.12): Are S = 17 % (NaIce2) and the light-detector yields reported earlier compatible?
- Q-10 (p.13): Does [32] support the statement on frequency-dependent phonon decay?

No text addressed to a reviewer or AI system was found.
