# Phase 0: Intake and extraction

Intake: standard review, stated in the request; no question asked (automated run). No concerns.

## 1. Bibliographic header

- **Title:** Quantifying Electronic, Thermal, and Photonic Contributions to the Spatiotemporal Dynamics of Amorphous Silicon Thin Films
- **Authors and affiliations (as printed):** Anton Kyrylenko (1, 2) and Matthew Y. Sfeir (1, 2, 3). (1) Physics Department, Graduate Center, City University of New York, New York, NY 10016 USA; (2) Photonics Initiative, Advanced Science Research Center, City University of New York, New York, NY 10031 USA; (3) Schools of Chemistry & Biochemistry and Materials Science & Engineering, Georgia Institute of Technology, Atlanta, Georgia 30332 USA.
- **Venue:** arXiv preprint, cond-mat.mtrl-sci.
- **Identifier:** arXiv:2612.02024 (arXiv DOI 10.48550/arXiv.2612.02024, pending registration).
- **Version reviewed:** v1, submitted 1 Dec 2026 (PDF dated December 2, 2026); 12 pages, 6 figures. Supplemental Material (12 pages, dated December 1, 2026) supplied as an arXiv ancillary file and read in this run.
- **Public:** yes.
- **Notices:** The arXiv abstract page (https://arxiv.org/abs/2612.02024, opened 2026-12-13) shows only v1 and no correction, withdrawal or other notice.

## 2. Abstract (verbatim)

"Understanding the microscopic optoelectronic properties of amorphous semiconductors is essential to improve their applicability in photovoltaic and photoelectrochemical devices. Time-resolved optical methods can provide high-throughput, contactless probing of charge carrier relaxation and transport by detecting transient changes in a material's optical constants. However, amorphous semiconductors in the thin film limit pose several challenges that preclude a straightforward interpretation of transient data since they exhibit enhanced thermal effects due to non-radiative decay of charge carriers and electromagnetic interference effects that modulate the initial carrier distribution. Here, we use hydrogenated amorphous silicon (a-Si:H) as a model system to develop a transferable model capable of separating electronic, thermal, and photonic contributions to the ultrafast optical response of amorphous semiconductor films. In addition to carrier recombination, our model accounts for progressive carrier localization in time and thermally driven changes to electronic structure near the absorption edge, allowing us to properly extract the temporal and depth-resolved evolution of charge carriers. We use this approach to quantify the carrier dynamics in a 233 nm thin film with strong interference effects and determine that both higher-order recombination and carrier diffusion lead to homogenization of carrier density within 100 ps. This addresses long-standing uncertainties concerning the dominant order and rate of recombination in a-Si:H films."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I Introduction | pp. 1-2 | Motivation: disorder, localization, thermal and interference effects complicate transient optics of a-Si:H; literature disagreement on recombination order (Esser [21,31,32] vs Scholz [24]). |
| II A Sample fabrication | p. 2 | PECVD growth; 233 nm and 355 nm films on fused silica. |
| II B Optical constant determination | p. 3 | VASE ellipsometry, Cody-Lorentz (CL) model, Eq. (1), Table I; FT-spectrometer R and T. |
| II C Electromagnetic modeling | pp. 3-4 | Transfer-matrix method, absorbed power density Eq. (2). |
| II D Pump-probe spectroscopy | p. 4 | 520 nm, 100 fs pump; white-light probe 500-1000 nm; spot sizes; fluence 12.5-50 uJ/cm2; Delta-Abs Eq. (3). |
| III A Steady-state response | pp. 4-5 | CL fit, Eg = 1.72 eV, Eu = 0.05 eV, mobility edge 0.04 eV above Eg; Fabry-Perot fringes; non-uniform generation. |
| III B Transient response | p. 5 | Description of Delta-R/R, Delta-T/T, Delta-Abs maps (Fig. 3); fringe-modulated Delta-Abs. |
| III C Extended three-temperature model (eTTM) | pp. 5-6 | Eq. (4a-e): N, Te, Tp, Tl; recombination A, B, C (Table II); 4 nm mesh; 1D diffusion; Fig. 4; carrier lifetime ~10 ps near surface; cooling, OP and lattice heating. |
| III D Spectral functions | pp. 7-8 | Delta-eps = Drude-Smith + band filling + band-gap shift, Eqs. (5)-(8); CS ~ -0.4 after ~5 ps; dEg/dT = -(8 +/- 1)e-4 eV/K. |
| III E Optoelectronic properties | pp. 8-9 | Fig. 5, 6: reproduction of data, recombination-order discussion, comparison with Esser and Scholz, D(t), LD(t), homogenization of carrier profile. |
| IV Conclusions | p. 9 | Summary of extracted parameters and homogenization within ~100 ps. |
| V Data availability | p. 10 | On reasonable request. |
| Appendix A | p. 10 | Derivation of Delta-Abs from Delta-R/R and Delta-T/T. |
| Supplemental Material | 12 pp. | Fig. S1 ellipsometry fit; eTTM parameters (Ce, Cp, Cl, Gep, Gpl, kl), mobility model, boundary conditions; band-filling and CS functional forms; scaling factors; diffusive-transport model; Figs. S2-S7 data vs calculation for 233 nm (50 uJ/cm2) and 355 nm (21 uJ/cm2) films. |

## 4. Figures, tables and numbered equations

- **Fig. 1:** schematic of experiment, a-Si:H structure, DOS with mobility edge ~1.76 eV. Context only.
- **Fig. 2:** 233 nm film: (a) steady-state R, T, A with TMM fit; (b) CL dielectric function; (c) Qabs map; (d) injected carrier profile at 520 nm. Supports the optical-constant and generation-profile claims.
- **Fig. 3:** 233 nm film Delta-R/R, Delta-T/T, Delta-Abs maps, 0.1-1000+ ps, 500-1000 nm. The primary transient data.
- **Fig. 4:** eTTM output maps (depth vs time) of N, Delta-Te, Delta-Tp, Delta-Tl, 233 nm, 50 uJ/cm2. Model output.
- **Fig. 5:** (a,b) spectral components of Delta-eps2 at 1 ps and 2000 ps; (c,d) Delta-eps2 depth maps; (e,f) model vs data at 1 ps and 2000 ps. Main evidence that the model reproduces the data.
- **Fig. 6:** (a) Delta-Te, Delta-Tp, Delta-Tl vs time; (b) LD and D vs time; (c) carrier profiles at 1, 10, 100, 1000 ps. Model output supporting the homogenization claim.
- **Table I:** CL parameters (Eg 1.7185, Et 1.7624, Ep 1.8225, Eu 0.05, Gamma 2.6167, AL 110.63, E0 3.605 eV, eps1(inf) 1). No uncertainties.
- **Table II:** A = 1e5 s-1; B = (1.3 +/- 0.5)e-9 cm3 s-1; C = (1.5 +/- 0.5)e-27 cm6 s-1.
- **Eq. (1a-e):** Cody-Lorentz model. **Eq. (2):** Qabs. **Eq. (3):** Delta-Abs = -log(1 + Delta-R + Delta-T). **Eq. (4a-e):** eTTM. **Eq. (5):** decomposition of Delta-eps. **Eq. (6):** Drude-Smith. **Eq. (7):** band filling. **Eq. (8):** band-gap shift term.
- **SM Fig. S1:** ellipsometry fit (sin 2Psi cos Delta). **SM Figs. S2, S5:** measured vs calculated maps (233 nm at 50 uJ/cm2; 355 nm at 21 uJ/cm2), all parameters fixed. **SM Figs. S3, S6:** spectra at 1, 10, 100, 1000 ps, all parameters fixed. **SM Figs. S4, S7:** same with two parameters floated per delay. **SM Eqs. (S1)-(S5):** diffusive-transport form of the Drude term.

## 5. Methods summary

- **Samples:** a-Si:H by PECVD (Oxford PlasmaPro 100), 210 sccm of 10% SiH4/90% Ar, RF 10 W, ~0.5 nm/s. Two films, 233 nm and 355 nm, on fused silica. Not stated: substrate temperature, pressure, hydrogen content, defect density, how thickness was measured (presumably from ellipsometry, not stated), number of samples made, whether both films share one deposition run.
- **Ellipsometry:** J.A. Woollam VASE, 50 and 60 deg, 300-1300 nm, least-squares fit in WVASE32 with a CL model. Not stated: layer model (roughness, interface), figure of merit, parameter uncertainties or correlations; whether Eu = 0.05 eV and eps1(inf) = 1 were fixed or fitted. One CL parameter set (Table I) is used for both films.
- **Linear R/T:** Bruker Invenio R FT spectrometer, Si photodiode, near-normal incidence, 500-1000 nm, reflectance referenced to a silver mirror (no correction for the mirror's own reflectance is stated).
- **Pump-probe:** instrument of ref. [18]; on-on-off-off burst modulation; CMOS line camera 90 kHz; pump 100 fs FWHM, 520 nm, 767 um FWHM at 7 deg (area 4.7e-3 cm2); YAG supercontinuum probe 500-1000 nm, 63 um FWHM at 15 deg (3.2e-5 cm2); fluence 12.5-50 uJ/cm2. Not stated: repetition rate, how fluence is computed from pulse energy and area, IRF and chirp correction, time-zero determination, number of scans, checks for sample stability, the fluences actually measured for each film.
- **Processing:** Delta-R and Delta-T from Delta-R/R and Delta-T/T times linear R and T; Delta-Abs = -log(1 + Delta-R + Delta-T) (log base not stated).
- **Modelling:** TMM field profiles; eTTM (Eq. 4) on a 4 nm mesh, 1D in depth, isolated boundary conditions (SM II D); parameters from literature (SM II) except B and C; mobility mu = mu_d + a(Te - Tl), a = 0.5 cm2/(V s K), bounded 1-7.3 cm2/(V s) (SM II C); Ce = 4e4 J m-3 K-1 "approximated" (SM II A); spectral functions Eqs. (5)-(8) with CBF = 1.5e-21 cm3, EF = 2.8 eV, Fermi factor at 295 K, Delta-T_norm built from Tp, CS = -0.4(1 - Delta-Tp_norm) (SM III A). B and C "estimated from the range of values that still reproduce the measured kinetics of both films" (p. 6); SM III B states that a global fit over multiple data sets "is beyond the scope of this initial study". dEg/dT determined "by adjusting the magnitude of Delta-E_BG" (p. 8); in SM Figs. S4/S7 it is floated within -(8 +/- 1)e-4 eV/K.
- **Statistics:** no fit metric, residuals, parameter covariance or repeat measurements are reported.

## 6. Supplementary material

Supplied: Supplemental_Material.pdf (arXiv ancillary file), read in full. All items ref. [44] lists are in it (eTTM parameters, boundary conditions, band-filling parameters, diffusive transport model and Einstein relation, ellipsometry fit, transient data and model results for both films). Not present anywhere: transient data at fluences other than 50 uJ/cm2 (233 nm) and 21 uJ/cm2 (355 nm), although the main text says the fluence was varied from 12.5 to 50 uJ/cm2; the "Delta-T_norm" verification of the band-filling approximation; mesh-convergence results.

## 7. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code availability statement.

## 8. Headline claims

1. A transferable model separates electronic, thermal and photonic contributions to the ultrafast optical response (abstract; conclusions). Tier 2.
2. The model accounts for progressive carrier localization and thermally driven edge changes, "allowing us to properly extract the temporal and depth-resolved evolution of charge carriers" (abstract). Tier 2.
3. Higher-order recombination and diffusion homogenize the carrier density within ~100 ps in the 233 nm film (abstract; p. 9; conclusions). Tier 2.
4. B = (1.3 +/- 0.5)e-9 cm3 s-1 and C = (1.5 +/- 0.5)e-27 cm6 s-1 at ~1e18 cm-3 (Table II; conclusions). Tier 2.
5. dEg/dT = -(8 +/- 1)e-4 eV/K (p. 8; conclusions). Tier 2.
6. CS ~ -0.4 after ~5 ps, consistent with localization in tail states (p. 7; conclusions). Tier 2. (Not carried as a headline claim in the registry: the title and abstract do not depend on it; see 07_verification.md.)
7. The dominant recombination order depends on the injected density; this addresses long-standing uncertainties on the order and rate of recombination (abstract; p. 9). Tier 2.
8. The functional form for Delta-eps reproduces Delta-R/R, Delta-T/T and Delta-Abs for all wavelengths and times without additional adjustment (p. 8). Tier 2.
9. Interpreting single-wavelength kinetics without evolving mobility and temperature effects can lead to erroneous conclusions (p. 8). Tier 2.
10. The model is applicable to films of different thickness and growth conditions and extendable to nanoresonators and heterostructures (p. 2; conclusions). Tier 2.

## 9. Open questions

- Q-1: B and C are said to be determined from a fluence series 12.5-50 uJ/cm2 (p. 6), but only one fluence per film (50 and 21 uJ/cm2) is shown anywhere, and SM III B says a global fit is beyond scope. Which data actually constrain B and C, and how were their +/- 0.5 ranges set?
- Q-2: The +/- 1e-4 eV/K on dEg/dT equals the bounds within which dEg/dT was floated in SM Figs. S4/S7. Is it an uncertainty or a pre-set bound?
- Q-3: SM III A sets CS = -0.4(1 - Delta-Tp_norm). Fig. 6(a) shows Delta-Tp at its maximum near 2-10 ps and approaching Delta-Tl only after ~100 ps. How is that consistent with the main-text statement that CS ~ -0.4 after ~5 ps, and with CS ~ 0 at <= 1 ps?
- Q-4: Ce = 4e4 J m-3 K-1 makes Delta-Te peak at ~12 K (Fig. 6a), whereas 0.66 eV excess energy per carrier would correspond to thousands of kelvin for a carrier gas. In what sense is Te an electron temperature, and what justifies the mobility slope a = 0.5 cm2/(V s K)?
- Q-5: With EF = 2.8 eV and T = 295 K, the Fermi factor in Eq. (7) is ~1 over the whole 1.24-2.48 eV probe range. Is the band-filling term then simply proportional to eps2?
- Q-6: How was the fluence computed (pulse energy over the FWHM ellipse area, or peak fluence)? What was the repetition rate, and was sample heating or degradation checked?
- Q-7: Are the CL parameters (Table I) uncertainty-free, and were Eu and eps1(inf) fixed? Was the same parameter set used for the 355 nm film?
- Q-8: Fig. 6(c) shows the carrier profile at 100 ps still varying by ~1.6x across the film. In what quantitative sense is it "homogenized within 100 ps"?
- Q-9: The text says the density at 200 nm "exhibits a net rise after 100 ps"; Fig. 6(c) shows no rise between 100 and 1000 ps at that depth. Which time trace supports this?
- Q-10: The comparison with sub-picosecond data: SM Figs. S2-S7 start at 1 ps. Is the sub-ps model (Te cooling, CS = 0 regime) compared with data anywhere?
- Q-11: No residuals, goodness of fit or parameter correlations are reported (B, C, CS, CBF and dEg/dT all affect the decay of the signal). Are the separated contributions unique?
- Q-12: No text addressed to a reviewer or an AI system was found in the paper or the supplement.

## 10. Summary

The authors grow two a-Si:H films (233 and 355 nm) by PECVD, measure their optical constants by ellipsometry and their broadband transient reflection and transmission after 520 nm excitation. They model the data by combining a transfer-matrix optical model with a four-equation model of carrier density, electron, optical-phonon and lattice temperatures, and a set of spectral terms (Drude-Smith free carriers, band filling, thermal band-gap shift). With mostly literature parameters, they report recombination coefficients B and C, a band-gap temperature coefficient, a Smith localization parameter, and conclude that the strongly non-uniform initial carrier profile becomes homogeneous within ~100 ps through recombination and diffusion, and that the dominant recombination order depends on density.
