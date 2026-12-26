# Phase 0: Extraction

## Bibliographic header

- Title: Kilopixel Performance of the Kinetic Inductance Detectors for the Terahertz Intensity Mapper
- Authors as printed: Justin S. Bracks, Reinier M. J. Janssen, Steve Hailey-Dunsheath, Talia Saeid, Bruce Bumble, Logan Foote, Elijah Kane, Lun-Jun Liu, Charles M. Bradford, Shubh Agrawal, James E. Aguirre, Hrushi Athreya, Brockton S. Brendal, Karia Dibert, Peter Dow, Jeffrey P. Filippini, Jianyang Fu, Karolina G. Garcia, Christopher E. Groppi, Bradley Johnson, Dylan Joralmon, Wooseok Kang, Garrett K. Keating, Ryan P. Keenan, Ian N. Lowe, Alex Manduca, Aashrita Mangu, Daniel P. Marrone, Philip D. Mauskopf, Evan C. Mayer, Sydnee O'Donnell, Simon Tartakovsky, Mathilde Van Cuyck, Joaquin D. Vieira, Jessica A. Zebrowski
- Server: arXiv:2609.38769v2 [physics.ins-det], 7 Oct 2026 (v1 30 Sep 2026). Public.
- Landing page (https://arxiv.org/abs/2609.38769v2): no correction, withdrawal or retraction notice seen; no ancillary files listed.
- 8 pages.

## Abstract

"We characterize a flight-grade array of lumped-element kinetic inductance detectors (LEKIDs) developed for the long-wavelength module of the Terahertz Intensity Mapper (TIM). From an 864-pixel science array, we select 490 well-isolated resonators spanning the focal plane and readout band and measure their thermal response, optical responsivity, and noise using a ZCU111-based multitone readout system intended for flight. The thermal and optical response of the detector population is consistent with previous single-pixel measurements and can be described by Mattis-Bardeen theory under the influence of a change in Cooper pair or quasi-particle density. Under increasing blackbody loading, the measured noise transitions from a thermal generation-recombination-dominated floor to photon-noise-limited scaling, with the majority of detectors achieving photon-noise limited operation by approximately 400 fW incident power, with a median detector noise limited NEP of NEPdet = 1.1 x 10^-17 W sqrt(Hz). The measured photon-noise scaling implies a median optical efficiency of approximately 0.67, indicating additional unknown loss sources between the detectors and blackbody radiator, tentatively attributed to losses in the waveguide. These results demonstrate that the TIM LEKID architecture retains the required sensitivity when scaled to kilopixel-class arrays; the principal remaining challenges are array-level tone optimization, resonator tracking, and identification of frequency-domain collisions."

The arXiv listing's abstract is the same apart from typesetting.

## Figures, tables and equations

- Fig. 1 (p. 2): filter and test-optics transmission vs wavelength. Total transmission about 0.75-0.85 from about 280 to 430 um (about 0.70-1.07 THz), so it includes part of the short-wavelength band (240-317 um).
- Fig. 2 (p. 4): 490 KIDs, df/f (left) and dQ = 1/Qr - 1/Qr0 (right) vs stage temperature, 205-280 mK. Read from 300 dpi crop: at 250 mK median dQ 0.48e-5, Mattis-Bardeen (MB) curve 1.05e-5; at 280 mK median 1.77e-5, curve 3.08e-5 (+-0.05e-5). df/f at 280 mK -1.84e-4, on the fit.
- Eqs. 1-7 (pp. 3-4): MB thermal response and the two-parameter (R0, P0) optical model. Eq. 3 has no left-hand side.
- Fig. 3 (p. 5): df/f and dx/dP vs incident power, 6.44e-15 to 1.88e-12 W (ten loadings).
- Fig. 4 (p. 5): NEP spectra of one representative KID at 4.2, 210, 376, 600 fW; single-tone and RFSoC.
- Eqs. 8-10 (p. 5): x(t), NEP_inc, photon NEP.
- Fig. 5 (p. 7): NEP at 10 Hz vs incident power for 490 KIDs. Top axis: blackbody 3.65, 4.00, ..., 8.00 K. Medians read from a 400 dpi render (+-2%), W/sqrt(Hz): 1.12, 1.20, 1.43, 1.79, 2.28, 2.90, 3.56, 4.26, 5.0, 6.05 (x 1e-17). GR floor line 1.10e-17. Left panel: dashed "LW Limit" at 1.54e-17, dotted "SW Limit" at 2.31e-17 (+-0.03e-17).
- No tables.

## Methods

- Sample: one 864-pixel LW array; 30 nm Al, single front-side layer; chain-link absorber; horn and 254 um waveguide; DRIE backshort (p. 2).
- Cryogenics: He sorption cooler, about 210 mK base; optical data at 250 mK; blackbody behind metal-mesh low-pass filters (pp. 2-4).
- Readout: ZCU111 RFSoC, 488 Hz sampling; added variable attenuator and amplifier for optical runs (p. 3); single-tone homodyne for comparison (Fig. 4).
- Samples each time: abstract "From an 864-pixel science array, we select 490"; p. 3 "we identify 776 individual resonances features ... 759/864 KIDs (88%)", "a population of 490 KIDs"; results "490-KID analysis population"; conclusion "490 ... from an 864-pixel flight-time science array", "approximately 759 resonators". Data shown for 490 (Figs. 2, 3, 5) and one KID (Fig. 4).
- Selection: no neighbour within 100 kHz; spatial and frequency coverage.
- Analysis: MB fit of median df/f; per-KID fit of R0, P0; white noise around 10 Hz; NEP_inc = sqrt(Sxx)/|dx/dP|; fit of K and photon term.

Unstated: N_m in Eq. 3; blackbody thermometry and emissivity; photon frequency and eta_pb used for Eq. 10; how many tones were on at once; tone power at each loading; how many KIDs dropped out of fits; uncertainties on K and eta; spread of R0, P0, NEP; numerical value of the NEP requirement; how "majority photon-noise limited" is defined.

## Supplementary material

None referred to, none supplied.

## Data and code availability

No statement.

## Headline claims

1. MB description of thermal and optical response, consistent with single pixel (abstract) - tier 2
2. Noise goes from GR floor to photon-noise scaling (abstract) - tier 1
3. Majority photon-noise limited by about 400 fW (abstract) - tier 2
4. Median detector-noise NEP 1.1e-17 (abstract) - tier 2
5. Median optical efficiency about 0.67 (abstract) - tier 2
6. Required sensitivity retained on scaling to kilopixel arrays (abstract, conclusion) - tier 2
7. Behaviour persists with the flight RFSoC readout (discussion) - tier 2
8. Nearly all detectors meet the LW requirement at flight loading (discussion) - tier 2

## Open questions

- Q-1 (p. 3): is "3.5 K loading (~6 x 10^-13 W)" consistent with the 6.44e-15 W of Figs. 3 and 5?
- Q-2 (pp. 4, 7): text gives 3.5-7.5 K; Fig. 5 shows ten loadings from 3.65 to 8.00 K. Which?
- Q-3 (p. 7): caption says the LW line sits on the GR floor line; does it?
- Q-4: what is the LW requirement, at what loading, and on which NEP?
- Q-5: how does 1.1e-17 compare with the single-pixel detector NEP?
- Q-6 (p. 6): is "~15% contribution" an amplitude or a power fraction?
- Q-7 (p. 4): MB description claimed although dQ is well below the MB curve.
- Q-8 (p. 1): NEP unit printed as W sqrt(Hz).
- Q-9 (p. 5): Eq. 10 adds K, not K^2.
- Q-10 (p. 3): 776 resonances against 759 yielded KIDs.
- Q-11 (p. 5): does reference [11] support the TLS spectral shape?
- No text addressed to a reviewer or an AI system was found.
