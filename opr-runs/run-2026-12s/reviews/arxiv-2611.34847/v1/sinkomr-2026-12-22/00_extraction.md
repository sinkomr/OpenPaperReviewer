# Extraction

## 1. Bibliographic header

- Title: Measuring a buried Bi2Te3 epitaxial film through a protective Te cap: an exact three-layer terahertz analysis
- Authors as printed: Guilherme R. Russo, Laura O. Dias, Eduardo D. Stefanato, Nicolas M. Kawahala, Sukarno O. Ferreira, Leonarde N. Rodrigues, Felix G. G. Hernandez
- Server: arXiv:2611.34847v1 [cond-mat.mtrl-sci], submitted 25 Nov 2026 (paper dated 26 November 2026). Public.
- Landing page https://arxiv.org/abs/2611.34847v1: one version listed; no comment, correction or withdrawal notice; no ancillary files found on the page.

## 2. Abstract (verbatim, symbols as plain text)

"Air-sensitive chalcogenide films are routinely protected by a capping layer, which must then be removed, or contacted through, before electronic transport can be measured, destroying the surface the cap was meant to preserve. Terahertz time-domain spectroscopy requires neither, but using it quantitatively demands a transmission model in which cap, film and substrate are treated on an equal footing. We formulate the cap/film/substrate problem exactly using a transfer matrix with a time-gated substrate, and show that the intuitive construction in which each thin layer contributes an independent Fabry–Pérot factor fails for two adjacent thin films. In the thin-film limit we obtain a closed-form inversion together with a criterion for the error incurred by ignoring the cap. We apply the framework to Bi2Te3 films grown by molecular beam epitaxy on GaAs at three thicknesses, each prepared with and without a 25 nm Te cap. A Te-on-GaAs witness shows the cap to be optically indistinguishable from bare substrate, transmitting 1.00 ± 0.04 of the substrate amplitude between 0.2 and 1.5 THz, which limits the error from neglecting it to 3.6 % for the 90 nm film, although the same estimate reaches 48 % at 25 nm. In this matched set, the capped films form an ordered series, monotonic in thickness in both conductance magnitude and lineshape, whereas the uncapped films do not. The capping layer therefore presents no obstacle to terahertz characterization, and in this set it coincides with a more reproducible film response."

The arXiv listing abstract matches except that it writes the witness value as "1.00(4)".

## 3. Figures, tables, equations

- Eqs. (1)-(8), pp. 3-4: e^(-iwt) convention; sigma = -i w eps0 (eps - 1); transfer matrix (5); references Eq. (7) bare GaAs, Eq. (8) Te/GaAs witness.
- Eq. (9), p. 4: cascaded Fabry-Perot product.
- Eqs. (10)-(13), pp. 4-5: thin-film inversion Gs = (1+N)/Z0 (1/T - 1) - sigma_c delta; cap-neglect error |sigma_c delta|/|sigma_f d|.
- Eq. (14), p. 5: Lorentzian plus baseline for Re Gs. Eq. (15), p. 7: 3.6, 8.4, 48 %.
- Fig. 1, p. 3: geometry of sample and both references.
- Fig. 2, p. 4: synthetic stack; cascaded error about 40 % peak; cap-neglect error up to about 2 %.
- Fig. 3, p. 5: (a) waveforms; (b) amplitude spectra of air, bare GaAs and six films.
- Fig. 4, p. 6: witness |T| against bare GaAs, 0.2-1.5 THz: minimum 0.96, maximum 1.11 near 1.33 THz, mean 1.033, standard deviation 0.039 (read from the vector curve; reading uncertainty about 0.001).
- Fig. 5, p. 7: |T1| of capped/uncapped pairs, captioned as referenced to bare GaAs.
- Fig. 6, p. 7: Re and Im Gs of all films, each "referenced to its own matched stack"; gray: witness (Re mean -0.43 mS, sd 0.48 mS; modulus median 1.2 mS).
- Fig. 7, p. 8: A, nu0, Gamma against thickness.
- Fig. 8, p. 9: A639 inverted three ways; (b) deviations and the Eq. (13) bound (gray, maximum about 18 %; two-layer deviation maximum about 9 %).
- Table I, p. 6: GaAs D = 504.7 um; A637 (witness) 503.3; capped A639/A641/A642 (90/60/25 nm) 505.0/506.8/508.9; uncapped A638/A656/A643 505.3/509.7/504.3.
- Table II, p. 6: Gs median (mS) capped 13.70, 5.95, 1.05; uncapped 1.95, 11.19, 6.62. G0, A, nu0, Gamma for each.

Plot values above and elsewhere in this review were taken from the vector paths in the PDF, calibrated on the axis tick marks. The calibration reproduces the six Table II medians and the witness mean and standard deviation to within 0.07 mS.

## 4. Methods

- MBE Bi2Te3 on semi-insulating GaAs, nominal 25, 60, 90 nm; one capped and one uncapped piece per thickness; cap nominally 25 nm Te (p. 5).
- References: bare substrate and Te-on-GaAs witness A637 from the same wafer (p. 5).
- THz-TDS transmission, 294 K, 2.5 mm aperture, dry N2, 40 ps scans in 33 fs steps, every configuration measured twice (pp. 5-6).
- Time window truncated before the substrate echo (Ref. 39). N = 3.634 and D from pulse delays. Band 0.2-1.5 THz (p. 6).
- A642: linear-in-frequency phase correction chosen so Re Gs stays non-negative (p. 6).
- Floor 0.5 mS from two consecutive bare-substrate scans (p. 6).

Sample lists: abstract: three thicknesses, capped and uncapped; methods/Table I: six films plus bare GaAs and A637; results: all six in Figs. 3, 5, 6, 7 and Table II; Fig. 8: A639 only (60 nm "not shown"); conclusion: "matched Bi2Te3/GaAs films".

Left unstated: how (or whether) sample-reference substrate thickness differences are corrected; the size of the A642 phase correction; the Lorentzian fit window; the eta and delta used in the cascaded inversion of Fig. 8; the oscillator strengths and widths of the synthetic model; the cap thickness measurement; whether the witness was grown in the same run as the caps; how the two repeat scans were combined.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

1. Exact three-layer transfer-matrix formulation (title, abstract). Tier 1.
2. Cascaded Fabry-Perot construction fails for two adjacent thin films (abstract, VIII). Tier 2.
3. Witness shows the cap optically indistinguishable from substrate (abstract, V, VIII). Tier 2.
4. |T| = 1.00 ± 0.04 (abstract, V). Tier 2.
5. Neglect error limited to 3.6 % at 90 nm, 48 % at 25 nm (abstract, V, VIII). Tier 2.
6. Capped series monotonic in conductance, uncapped not (abstract, VI A). Tier 2.
7. Capped series monotonic in lineshape, uncapped not (abstract, VI B). Tier 2.
8. Cap is no obstacle to THz characterization (abstract, VIII). Tier 2.
9. Cap coincides with a more reproducible film response (abstract, VIII). Tier 2.
10. Cascaded construction returns essentially zero conductance on the data (VII, VIII). Tier 2.

## 8. Open questions

- Q-1 (p. 6): Are substrate thickness differences up to 5.6 um corrected in any sample other than A642?
- Q-2 (p. 6): Why does the passive witness show |T| above 1 and negative Re Gs?
- Q-3 (p. 7): Do the capped curves in Figs. 5 and 6 use the reference their captions state?
- Q-4 (p. 9): Is the "exact" curve of Fig. 8 on the correct side of the two-layer curve, given the sign of the witness Re Gs?
- Q-5 (p. 9): Which eta and delta give a cascaded conductance near zero?
- Q-6 (p. 7): Does Im Gs in Fig. 6(b) have the sign that the stated e^(-iwt) convention requires?
- Q-7 (p. 6): Does D = 504.7 um follow from the two stated delays?
- Q-8 (p. 5): Over what window was Eq. (14) fitted?
- Q-9 (p. 6): Was the witness grown in the same run?
- No text addressed to a reviewer or an AI system was found.
