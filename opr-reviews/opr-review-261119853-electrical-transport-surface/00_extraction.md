# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Electrical transport of surface-bound electrons on annealed solid neon
- **Authors (as printed):** Ka Wing Yip, Tomoyuki Tani, Jui-Yin Lin, Mikhail Belianchikov, and Denis Konstantinov
- **Affiliation (as printed):** Quantum Dynamics Unit, Okinawa Institute of Science and Technology (OIST) Graduate University, Onna, 904-0495 Okinawa, Japan (two authors list current addresses at Hokkaido University and the OIST Fluid Mechanics Unit).
- **Venue:** arXiv preprint, cond-mat.mes-hall.
- **Identifier:** arXiv:2611.19853
- **Version reviewed:** v1 (submitted 15 Nov 2026; manuscript dated November 17, 2026). 9 pages, 5 figures.
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2611.19853v1), opened in this run, shows only v1, no withdrawal, no ancillary files, no journal reference. No correction, expression of concern or retraction found.

## 2. Abstract (verbatim)

"We study the dc transport of electrons bound to the surface of solid neon using the conventional Sommer-Tanner method. First, we find that the capacitive cross-talk for the thickness of solid samples on the order of a millimeter varies substantially with the temperature and is strongly affected by the sample annealing. Second, we find that, even for the annealed samples, the observed response of electrons differs significantly from that of the surface-bound electrons on liquid helium and cannot be satisfactorily described by conventional models. Despite this, we managed to extract the resistance of the electron system from its in-phase response and investigate the temperature dependence in a wide range between 1.4 and 20 K. In a high-temperature range between 16 and 20 K, the resistance behavior is found to agree very well with the vapor-atom scattering mechanism, while at lower temperatures it is consistent with temperature-dependent scattering by surface roughness. Our analysis indicates a high electron mobility of electrons on solid neon but two orders of magnitude lower density than expected. These results suggest surface electrons as a suitable probe for studying the morphology of the neon surface but call for a better understanding of the experimental method applicable to such systems."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I Introduction | pp. 1-2 | Motivation (electrons on neon for qubits; surface morphology), prior Sommer-Tanner work on solid Ne/H2 with mobility < 10 m^2/Vs; summary of findings. |
| II Setup and method | p. 2 | Cell, Corbino disks (D = 5.8 mm, electrodes 14/20/26 mm), filling, thickness from capacitance (Eq. 1), density from screening (Eq. 2), lumped-element model (Eq. 3), Cc = 1.932 pF, C0 = 164.674 pF. |
| III Response of electrons on liquid helium | pp. 2-4 | Benchmark on He-4 (d = 1.3 mm, 1.1 MHz): Argand plot, Bessel-series model fit, sigma^-1 vs mu^-1 (ns = 1.2e12 m^-2), lumped model with V0 = 13 uV, C = 0.214 pF, in-phase R extraction (Eq. 5), gamma ~ 0.29. |
| IV Annealing of solid neon | pp. 4-5 | Cc(T) hysteresis on cooling/warming 25 -> 4.75 -> 25 K; Cc decrease during anneal at 18.2 K; thermal-history effect reduced after anneals; Delta Cc/Cc ~ 7e-3 for annealed samples between 1.4 and 20 K. |
| V Response of electrons on solid neon | pp. 5-7 | Three annealed samples; Argand plots (Fig. 4) deviate from He and from lumped model with estimated C = 0.42 pF, V0 = 255 uV; R(T) from in-phase (Fig. 5); fit Eq. 7 at 16-20 K: RS = 1.18 MOhm, ns/gamma = 5.6e10 m^-2; ns = 1.6e10 m^-2 (others 2.2, 2.4e10); mu = 94 m^2/Vs (others 41, 48); excess R between 10 and 16 K. |
| VI Discussion and conclusion | pp. 7-8 | Low density attributed possibly to bulk charging by energetic electrons or trapping; T-dependent roughness scattering (Eq. 8, Sokolov et al.); high mobility vs prior <= 10 m^2/Vs; caveats; magnetoresistance proposed. |
| References | pp. 8-9 | 39 references. |

## 4. Figures, tables and numbered equations

- **Fig. 1:** (a) cell schematic; (b) Corbino disk rendering and block diagram; (c) lumped-element circuit. Basis of the method.
- **Fig. 2:** He-4 benchmark. (a) Argand plot 1.17-2.3 K (caption) with Bessel-series fit (solid) and lumped model (dashed); (b) sigma^-1 from numerical fit vs calculated mu^-1 for vapor scattering, linear; (c) R from in-phase (circles) and phase (triangles) vs mu^-1, linear fit. Validates the in-phase R extraction used later for neon; gives gamma ~ 0.29.
- **Fig. 3:** Cc of neon-covered Corbino disk. (a) cooling/warming hysteresis 25 -> 4.75 -> 25 K for d = 1.23 mm; (b) Cc vs time at 18.2 K over 18 h (decreases ~1.5%); (c) traces 1-3 showing reduced hysteresis after 18 h and 2 h anneals. Supports H1, H2.
- **Fig. 4:** Argand plots for three annealed neon samples, 1.4-20 K; inset: lumped-element prediction (V0 = 255 uV) on the same axes. Measured in-phase signal peaks at ~45 uV (open circles) and quadrature at most ~ -8 uV; other samples smaller. Supports H3.
- **Fig. 5:** R(T) (semi-log) for the open-circle sample from Eq. 5; dashed line Eq. 7 fit; inset R vs calculated mu^-1 (0 to ~0.11 Vs/m^2) with linear fit. Supports H5-H8.
- **Eq. 1:** thickness from capacitance. **Eq. 2:** ns = eps0 eps V/(e d). **Eq. 3:** lumped-element normalised response. **Eq. 4:** He vapour density. **Eq. 5:** R from in-phase response. **Eq. 6:** Antoine equation for Ne vapour pressure (A = 3.7564, B = 95.599 K, C = -1.503 K, from NIST [30]). **Eq. 7:** Matthiessen sum R = RS + gamma/(e ns mu). **Eq. 8:** kinetic-equation mobility with energy-dependent roughness scattering rate.

## 5. Methods summary

- **Samples:** liquid He-4, d = 1.3 mm (from capacitance); solid neon grown from liquid at ~25 K then cooled; Fig. 3 sample d = 1.23 mm; three annealed samples "of comparable thickness" for transport, one with d = 0.78 mm annealed at 20 K for 36 h. Thicknesses of the other two transport samples, their anneal protocols, and neon gas purity are not stated.
- **Cryostat:** continuous-flow 1 K refrigerator (ICEoxford 1.0K Dry Systems); lowest T ~1.2 K. Thermometry (sensor type, location, calibration) not stated.
- **Electrodes:** Corbino disks, 26 mm diameter, gaps 0.2 mm at 14 and 20 mm diameter; D = 5.8 mm.
- **Charging:** thermionic emission from tungsten filament at 1.2 K, V = +32 V on bottom electrodes; then VBO = -32 V. Filament power/duration not stated.
- **Transport:** Sommer-Tanner, Vin = 10 mVrms; He at 1.1 MHz, gain 1; neon at 750 kHz, gain G = 10; lock-in detection. Cross-talk measured separately at each T (neon) and subtracted. Cc = 1.932 pF (empty cell, capacitance bridge), C0 = 164.674 pF from cross-talk.
- **Models:** Bessel-series (Refs. 19, 26) with pool diameter as adjustable parameter (He only); lumped-element circuit (Eq. 3); in-phase R (Eq. 5); vapour-scattering mobility mu = 8eb/(3 pi hbar A nG) with He b = 7.6 nm, A = 4.98e-20 m^2, Q/kB = 7.17 K; Ne b = 1.9 nm, A = 4 pi as^2 = 1.815e-20 m^2, as = 0.38 A (Ref. 29), nG from Antoine equation (Ref. 30).
- **Neon C estimate:** C = 0.214 pF x 1.18 (dielectric ratio) x 1.67 (thickness ratio) = 0.42 pF; V0 = 255 uV. Not measured.
- **Fits:** linear fits (Fig. 2(b), 2(c), Fig. 5 inset); no fit uncertainties, residuals or fit ranges beyond "16 and 20 K" given. No error bars on any figure.
- **Statistics:** one sample shown in Fig. 5; results for two other samples quoted as numbers only (ns 2.2, 2.4e10; mu 41, 48).

## 6. Supplementary material

None supplied and none referred to in the text. arXiv lists no ancillary files.

## 7. Data and code availability

No data or code availability statement.

## 8. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | "the capacitive cross-talk for the thickness of solid samples on the order of a millimeter varies substantially with the temperature and is strongly affected by the sample annealing" | Abstract; Sec. IV, Fig. 3 | 2 |
| H2 | "sufficiently long annealing at high temperature removes the thermal-history effect almost completely" | Sec. IV p. 5 | 2 |
| H3 | "the observed response of electrons differs significantly from that of the surface-bound electrons on liquid helium and cannot be satisfactorily described by conventional models" | Abstract; Sec. V, Fig. 4 | 2 |
| H4 | "we managed to extract the resistance of the electron system from its in-phase response" | Abstract; Secs. III, V | 2 |
| H5 | "In a high-temperature range between 16 and 20 K, the resistance behavior is found to agree very well with the vapor-atom scattering mechanism" | Abstract; Sec. V, Fig. 5 | 2 |
| H6 | "at lower temperatures it is consistent with temperature-dependent scattering by surface roughness" | Abstract; Secs. V, VI | 2 |
| H7 | "two orders of magnitude lower density than expected" (ns = 1.6e10 m^-2 vs 2.7e12 m^-2) | Abstract; Sec. V p. 6 | 3 |
| H8 | "a high electron mobility of electrons on solid neon" (94 m^2/Vs; "significantly larger than previously reported") | Abstract; Sec. V p. 7; Sec. VI | 3 |
| H9 | "These results suggest surface electrons as a suitable probe for studying the morphology of the neon surface" | Abstract | 1 |
| H10 | "the analysis based on the in-phase response of the electron system in our Sommer-Tanner setup can provide an adequate description of the dc transport of the surface electrons on liquid helium" | Sec. III p. 4 | 1 |

## 9. Open questions

- Q-1. The lumped-element model predicts V0 = 255 uV for neon, but the measured in-phase signal never exceeds ~45 uV (Fig. 4). Is Eq. 5, with V0 = 255 uV, valid for extracting R when the same model's quadrature prediction is off by an order of magnitude?
- Q-2. With the paper's own numbers (omega C ~ 2.0e-6 S, R ~ 1.18 MOhm), the lumped model would give Vy ~ -90 uV at low T; Fig. 4 shows ~ -6 uV. Does the paper state or analyse this mismatch quantitatively?
- Q-3. C = 0.42 pF is estimated by scaling the helium value; it is not measured. How sensitive are RS, ns/gamma and mu to this estimate?
- Q-4. gamma = 0.29 was obtained on helium, with the pool diameter tuned in the Bessel fit. Is it transferable to a neon sample of different thickness and possibly different electron pool size?
- Q-5. ns/gamma depends inversely on the calculated vapour-scattering mobility. How reliable are the inputs as = 0.38 A (Ref. 29) and b = 1.9 nm for neon? What is the uncertainty?
- Q-6. Is the Antoine equation from NIST (Ref. 30) valid for the sublimation pressure of solid neon between 16 and 20 K?
- Q-7. No uncertainties are given for RS, ns/gamma, ns, mu or gamma, and no error bars appear in Figs. 2-5. How large are they?
- Q-8. Only one of three samples is shown in Fig. 5; the Argand plots of the other two samples (Fig. 4) look different in magnitude and shape. Are their R(T) curves similar?
- Q-9. The "high mobility" depends on the "low density"; both come from the same fit. Is there any independent determination of ns (e.g. magnetoresistance) or of mu?
- Q-10. Alternative explanations for the small response: partial coverage of the electrode by electrons, electrons in the bulk or trapped, or a distributed (transmission-line) response. Does the paper test any of them?
- Q-11. Is the excess R between 10 and 16 K above the Eq. 7 fit distinguishable from a T-dependent cross-talk residual or from the assumed T-independent RS?
- Q-12. Text says the helium measurement spans 1.17-2.17 K; the Fig. 2 caption says 1.17-2.3 K. Which is correct?
- Q-13. Sec. III cites "dashed line in Fig. 2(c)" for the sigma^-1 fit, but the dashed line is in Fig. 2(b). Typo?
- Q-14. Several reference entries look incomplete or malformed ([3] "W. C. S." and "J. D"; [9] "S. X."; [35] author formatting; [30] a bare URL).
- Q-15. Thermometry: where is the thermometer and how well does cell temperature represent the neon surface temperature, especially when the exponential vapour dependence makes R sensitive to T?

No text addressed to a reviewer or an AI system was found.

## 10. Summary

The authors measure the Sommer-Tanner (capacitive Corbino) response of electrons on liquid helium and on solid neon films of about 1 mm. On helium the response is well described by standard models and gives the expected density. On solid neon the capacitive cross-talk between electrodes depends on thermal history, which long annealing near 18-20 K largely removes. Even on annealed neon the electron response is much smaller and differently shaped than standard models predict. Extracting a resistance from the in-phase signal alone, they find an exponential rise between 16 and 20 K matching neon-vapour scattering, and a weak dependence below 10 K attributed to surface roughness. Matching the slope to calculated vapour-scattering mobility gives a mobile-electron density about 100 times below the screening estimate and a roughness-limited mobility of 41-94 m^2/Vs, higher than earlier reports.
