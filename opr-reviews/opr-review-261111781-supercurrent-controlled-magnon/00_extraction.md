# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Supercurrent-controlled magnon transport via suppression of the superconducting gap
- **Authors (as printed):** Tetsuma Mandokoro, Yoichi Shiota, Hisakazu Matsuki, Ryusuke Hisatomi, Shutaro Karube, Akito Daido, Youichi Yanase, Teruo Ono
- **Affiliations (as printed):** Institute for Chemical Research, Kyoto University; Center for Spintronics Research Network, Kyoto University; Department of Physics, Graduate School of Science, Kyoto University; International Center for Synchrotron Radiation Innovation Smart, Tohoku University
- **Venue:** arXiv preprint; the arXiv comment says "Accepted for publication in Physical Review Applied"; related DOI 10.1103/jlhg-yy14 (Crossref record: Physical Review Applied, published 2026-11-13).
- **Identifier:** arXiv:2611.11781, version v1 (submitted 9 Nov 2026). Only v1 exists on the abstract page.
- **Public:** yes (arXiv).
- **Notices:** The arXiv abstract page (https://arxiv.org/abs/2611.11781) shows no withdrawal or correction notice; the Crossref record for doi:10.1103/jlhg-yy14 has no `update-to` or relation entries. None found.

## 2. Abstract (verbatim)

"Understanding interactions between different low-energy excitations is a central theme in condensed-matter physics. Magnons and superconducting condensates represent two distinct macroscopic quantum states, yet their mutual interaction remains largely unexplored. Here, we demonstrate supercurrent-controlled magnon transport in a ferromagnet/superconductor heterostructure. We observe that the magnon transport signal decreases as the supercurrent increases. This suppression originates from a supercurrent-induced reduction of the superconducting gap, which enhances magnon dissipation into the superconductor via Bogoliubov quasiparticles. Our results provide direct experimental evidence of a supercurrent-controlled interaction between magnons and quasiparticles in the superconductor. The approach used in this study relies on supercurrents, enabling magnon modulation without Joule heating. These findings establish a new route to control magnons via superconductivity and pave the way for energy-efficient magnonic devices."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | As above. |
| I. Introduction | pp. 1-2 | Magnon control by currents causes Joule heating; superconductors as dissipationless control; magnons excite Bogoliubov quasiparticles [20,21]; supercurrent suppresses the gap [22,23]; summary of result. |
| II. Device fabrication and measurement methods | p. 2-3 | 300 nm sputtered YIG on GGG(111), annealed; Pt injector/detector (10 nm) and Nb modulator (20 nm); control sample with 20 nm AlOx under Nb; nonlocal 1omega/2omega lock-in measurement; Fig. 1(c) angular dependence, fit to -A2w cos(alpha)+Voffset. |
| III. Superconducting properties | p. 3 | R(T) of Nb on both samples (Tc lower by ~2 K on YIG/Nb); angular Vth of Nb wire (quasiparticle ISHE) only on YIG/Nb, at 2-3 K. |
| IV. Supercurrent-controlled magnon transport | pp. 3-4 | A2w vs supercurrent at 2-5 K for both samples (Fig. 3); decrease at 2-3 K in YIG/Nb only; Oersted field ruled out (Appendix C). |
| V. Theoretical model | pp. 4-5 | Decomposition A(Is), B; M(Is) = (B-A(Is))/(B-A(0)); Eq. (2) gap vs current; Eq. (3) quasiparticle spin current ratio; comparison in Fig. 4(b); explanation of 4-5 K null. |
| VI. Summary | p. 5 | Restates findings and outlook. |
| Data availability | p. 6 | No public data. |
| Appendix A | p. 6 | VNA-FMR damping of YIG at 2 K and 300 K (Fig. 5). |
| Appendix B | p. 6 | Coercive field of YIG ~0.2 mT from local SSE hysteresis (Fig. 6). |
| Appendix C | pp. 6-7 | Oersted field estimate for 1.5 mA (Fig. 7). |
| Appendix D | p. 7 | Correction of B for device-to-device variation using local SSE (Fig. 8); current factor sqrt(40.584/32.186); B measured at 1.347 mA. |
| Appendix E | p. 7 | Temperature rise from Pt ac current estimated from Ic(T) with and without ac current (Fig. 9, Eq. E1). |
| References | pp. 8-10 | 41 references. |

## 4. Figures, tables and equations

- **Fig. 1** (p. 2): (a) device schematic; (b) micrograph and circuit; (c) 1omega and 2omega nonlocal signals vs field angle in YIG/Nb at 2 K, 30 mT; fit of 2omega. Basis for using the 2omega amplitude A2w as the magnon signal.
- **Fig. 2** (p. 3): (a) normalized Nb resistance vs T for both samples (Tc ~6.6 K for YIG/Nb, ~8.8 K for YIG/AlOx/Nb as read from the plot); (b) Vth of the Nb wire vs angle at 2-5 K, 5 mT, both samples. Basis for interfacial coupling and quasiparticle excitation by magnons.
- **Fig. 3** (p. 3): A2w vs supercurrent (-1.5 to 1.5 mA; to about +/-0.9 mA at 5 K) for both samples at 2, 3, 4, 5 K. The central experimental result.
- **Fig. 4** (p. 4): (a) schematic of A(Is) and B; (b) M(Is) data and Eq. (3) curves for delta-mu = 0.1, 1, 10, 100 ueV at 2-5 K. Basis for the "quantitatively reproduce" and gap-suppression mechanism claims.
- **Fig. 5** (p. 6): FMR frequency vs field and linewidth vs frequency at 2 K and 300 K; damping 0.00191 (2 K), 0.00139 (300 K).
- **Fig. 6** (p. 7): local SSE hysteresis of Pt on YIG/Nb sample at 2-5 K; coercive field ~0.2 mT.
- **Fig. 7** (p. 7): calculated Oersted field (x and z) for 1.5 mA in both samples.
- **Fig. 8** (p. 8): local Pt Vth vs angle for devices with and without Nb at 2 K, 30 mT; amplitudes 40.584 uV and 32.186 uV.
- **Fig. 9** (p. 8): Nb critical current vs T with and without ac current on Pt, with fit of Eq. (E1).
- **Eq. (1):** M(Is) = J(Is)/J(0) = (B-A(Is))/(B-A(0)).
- **Eq. (2):** Delta(T,Is) = Delta0(T) sqrt(1 - Is^2/Ic^2), cited to [29]; Delta0(T) = 1.76 kB Tc tanh(1.74 sqrt(1 - T/Tc)) [30,31].
- **Eq. (3):** ratio of integrals with coherence factor [1 + Delta^2/(eps(eps+dmu))], Fermi factors and BCS DOS, extended from [19,20,32,33].
- **Eq. (E1):** Ic(T) = Ic(0)[1-(T/Tc)^2]^beta, cited to [29]; fit beta = 0.504 +/- 0.012, Tc = 6.5 K.

## 5. Methods summary

- **Samples:** 300 nm YIG(111) by rf sputtering on GGG(111), annealed 700 C 1 h in air. Pt (10 nm, 3 um x 300 um) injector and detector; Nb (20 nm, 10 um x 400 um) modulator; injector-detector edge spacing 20 um; Nb to each Pt 5 um. Oxygen plasma ashing before deposition; Ti/Cu/Au contacts. Control sample: 20 nm AlOx between YIG and Nb, otherwise identical. Nb and AlOx/Nb deposited at room temperature.
- **Number of devices:** one YIG/Nb device and one YIG/AlOx/Nb device are implied; the number of devices measured, and whether any result was reproduced on a second device, is not stated. Appendix D refers to "the device used in the experiment with and without Nb"; whether "without Nb" is the YIG/AlOx/Nb sample or a separate device is not stated.
- **Nonlocal measurement:** ac current 17 Hz, 1.2 mA (4.0e10 A/m^2) in the injector; lock-in detection of 1omega and 2omega at the detector; in-plane field 30 mT rotated; A2w from fit to -A2w cos(alpha) + Voffset. Number of angle sweeps averaged, lock-in time constant and error-bar definition not stated.
- **Supercurrent:** dc current in Nb up to +/-1.5 mA (7.5e9 A/m^2); superconducting state monitored with a nanovoltmeter; threshold voltage used to decide "superconducting" not stated. Only data in the superconducting state shown.
- **Nb characterization:** R(T) for both samples; Ic(T) with and without the Pt ac current (Fig. 9, YIG/Nb sample presumably; not stated which sample). Ic of the YIG/AlOx/Nb Nb wire not reported.
- **Quasiparticle signal:** dc 1 mA in Pt, Vth = [V(+I)+V(-I)]/2 measured along Nb at 5 mT.
- **Model:** Eqs. (1)-(3); inputs Tc (6.5 K), T plus estimated heating (1.35, 0.96, 0.75, 0.71 K), Ic (which values, with or without ac current, not stated), delta-mu 0.1-100 ueV. B from YIG/AlOx/Nb with injector current scaled to 1.347 mA; the numerical value of B used at each temperature is not stated, and the B measurement at 1.347 mA is not shown.
- **Statistics:** error bars shown in Figs. 3 and 4(b) without definition; no fit uncertainties for A2w, no goodness-of-fit for Eq. (3).
- **FMR:** VNA-FMR on unprocessed film, Lorentzian with linear background, Kittel fit, linear linewidth fit.
- **Oersted field:** calculated with the method of [41]; current distribution assumed in the calculation not stated (Fig. 7 profile looks uniform).

## 6. Supplementary material

None supplied and none referred to; the arXiv abstract page lists no ancillary files. All appendices are in the PDF.

## 7. Data and code availability

"There is no publicly available research data or software supporting this manuscript. Requests for further information or data should be sent to the authors." (p. 6)

## 8. Headline claims

1. "we demonstrate supercurrent-controlled magnon transport in a ferromagnet/superconductor heterostructure" (Abstract; Sec. VI). Tier 2.
2. "We observe that the magnon transport signal decreases as the supercurrent increases." (Abstract; Sec. IV, Fig. 3). Tier 2.
3. "This suppression originates from a supercurrent-induced reduction of the superconducting gap, which enhances magnon dissipation into the superconductor via Bogoliubov quasiparticles." (Abstract). Tier 3: a new mechanism of magnon control.
4. "no supercurrent dependence is observed at any temperature in the YIG/AlOx/Nb control sample. This result rules out Joule heating of the contact electrodes and indicates that the modulation originates from an interfacial interaction" (Sec. IV). Tier 2.
5. Oersted field ruled out (Sec. IV; Appendix C). Tier 1.
6. "by using a model that accounts for changes in the superconducting gap due to the supercurrent, we quantitatively reproduce the experimental results." (Sec. I; Sec. V; Sec. VI). Tier 2.
7. Absence of modulation at 4-5 K attributed to small DOS overlap (Sec. V). Tier 2.
8. "Our results provide direct experimental evidence of a supercurrent-controlled interaction between magnons and quasiparticles in the superconductor." (Abstract). Tier 2.
9. "enabling magnon modulation without Joule heating" (Abstract; Sec. I; Sec. VI). Tier 2.
10. "These findings establish a new route to control magnons via superconductivity and pave the way for energy-efficient magnonic devices." (Abstract). Tier 2.

## 9. Open questions

- Q-1. How many devices of each type were measured, and was the Fig. 3 modulation reproduced on more than one YIG/Nb device?
- Q-2. What do the error bars in Figs. 3 and 4(b) represent (lock-in noise, fit uncertainty, repeat scatter)?
- Q-3. What value of B was used at each temperature, and where is the B measurement at 1.347 mA shown? M(Is) in Fig. 4(b) depends directly on B - A(0). In Fig. 3(a) the YIG/AlOx/Nb signal (~97-100 nV) is smaller than A(0) of YIG/Nb (~125 nV), so B must be larger than the uncorrected control signal.
- Q-4. Is "the device without Nb" in Appendix D the YIG/AlOx/Nb sample or another device?
- Q-5. Does a correction applied only to the injector current (heating) account for device-to-device differences at the detector (spin Hall angle, spin-mixing conductance, resistance), which Appendix D names as the reason for correction?
- Q-6. Eq. (2) makes the gap vanish at Is = Ic. Is that consistent with the cited source [29] and with depairing theory, and is the measured Ic of a 10 um wide, 20 nm thick Nb strip the depairing current? The fitted exponent beta = 0.504 in Eq. (E1) may be compared with the depairing-current temperature dependence.
- Q-7. Which Ic values (with or without the ac current on Pt) were used in Eq. (2) for each temperature?
- Q-8. Are there any adjustable parameters in the Eq. (3) curves besides delta-mu, and how much would the curves change for plausible variation of Tc, heating and Ic?
- Q-9. The explanation of the 4-5 K null says the DOS overlap n(eps)n(eps+dmu) "is already small" at Is = 0. In BCS theory the gap shrinks and thermal quasiparticles increase as T approaches Tc. Does Eq. (3) itself support this verbal explanation, or does the null follow from a smaller relative sensitivity?
- Q-10. Why is the quasiparticle Vth signal in the Nb (Fig. 2b) largest at 3 K and negligible at 4-5 K, and how is a dc voltage measured along a Nb wire that is well below Tc?
- Q-11. The YIG/AlOx/Nb Nb has a Tc ~2 K higher, so at a given T and current its I/Ic and gap suppression differ. Was Ic of the control Nb measured?
- Q-12. What threshold on the nanovoltmeter defined "superconducting state", and could flux-flow or vortex motion in the 30 mT in-plane field (with any out-of-plane misalignment) contribute near the largest currents?
- Q-13. Main text says Oersted fields are "more than two orders of magnitude smaller" than 30 mT; Appendix C says the inter-sample difference is "more than three orders of magnitude smaller". These refer to different quantities; are both right?
- Q-14. Fig. 7 caption text contains overlapping current-density values (7.5e9 and 3.75e9 A/m^2 in the extracted text); the rendered caption shows 7.5e9. Cosmetic check.
- Q-15. No text addressed to reviewers or AI systems was found.

## 10. Summary

The paper places a superconducting Nb strip between a Pt magnon injector and a Pt detector on a YIG film. Thermally excited magnons travel from injector to detector. Passing a dc supercurrent through the Nb reduces the detected magnon signal at 2 K and 3 K, symmetrically in current, by up to about 15%. A control device with an AlOx spacer between YIG and Nb shows no such change, and at 4-5 K the YIG/Nb device shows none either. The authors attribute the reduction to the supercurrent lowering the Nb superconducting gap, which lets more magnon angular momentum leak into the Nb as quasiparticles. A BCS-based model with the gap reduced by the current reproduces the normalized change. They argue this gives a way to control magnons without Joule heating.
