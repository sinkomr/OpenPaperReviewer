# Extraction

## 1. Bibliographic header

- Title: Enhancing the Sensitivity of Amorphous MoSi SNSPDs by Helium Ion Irradiation
- Authors as printed: Fabian Wietschorke, Stefanie Grotowski, Jonas Wiebe, Julian Sickinger, Matthias Althammer, Rudolf Gross, Jonathan J. Finley, Kai Müller
- Server: arXiv (cond-mat.supr-con); identifier arXiv:2611.41014v1, dated 30 November 2026 (title page: December 1, 2026). Publicly available, 12 pages.
- Notices: the abstract page https://arxiv.org/abs/2611.41014v1 lists only v1, with no withdrawal or comment notice. No ancillary files are listed.

## 2. Abstract (arXiv listing)

Helium-ion irradiation has emerged as an effective post-processing technique for superconducting nanowire single-photon detectors (SNSPDs), but most studies have focused on polycrystalline superconductors, while the effects on amorphous materials remain less understood. This study investigates He-ion irradiation of amorphous MoSi SNSPDs with varying He fluences and examines the impact on detector sensitivity, transport properties and material composition of the thin films. The results reveal that intrinsic photon sensitivity increases with increasing He-ion fluence, while the switching current decreases substantially. Analysis of the irradiated thin films shows a significant reduction in the transition temperature and a mild increase in sheet resistance with increasing ion fluence, attributed to a decrease in the electrically active film thickness and stoichiometry changes in the superconductor. Stopping and Range of Ions in Matter (SRIM) simulations indicate irradiation-induced intermixing at the interfaces between the MoSi layer and both the capping and substrate layers. Based on these findings, a phenomenological model is proposed that relates the observed intermixing to changes in the effective superconducting thickness. These results provide insights into the mechanisms behind irradiation-induced changes in the superconducting material. He-ion irradiation can thus enhance the sensitivity of amorphous silicide-based SNSPDs, with potential for extending detection towards longer wavelengths.

The listing matches the abstract in the PDF apart from typesetting.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): count rate vs bias, 1000 ions/nm2 detector. Read at 450 dpi: I0 = 3.39, Isat = 5.19, Irel = 8.32 uA (+/-0.03); fitted plateau about 243 kcps (+/-3).
- Fig. 2a (p. 3): Idet,norm 0.535, 0.508, 0.378, 0.381; Isat,norm 0.679, 0.636, 0.489, 0.543 at F = 0, 100, 500, 1000 ions/nm2 (reading +/-0.005).
- Fig. 2b (p. 3): Isw 15.8, 15.0, 12.1, 8.36 uA (+/-0.05).
- Fig. 3a (p. 4): beta_eff 55.5+/-3.6, 71.8+/-6.2, 29.9+/-2.0, 48.8+/-8.3 W/(m2 K4). Fig. 3b: Iret 1.135, 1.185, 0.523, 0.542 uA.
- Fig. 4a (p. 4): Tc Film A 5.26, 5.03, 4.17, 3.78, 3.76 K; Film B 6.30, 5.98, 5.45, 4.74, 3.92 K at F = 0, 100, 500, 1000, 2000. Fig. 4b: Rs Film A 329, 327, 329, 338, 344; Film B 284, 286, 292, (344), 301 Ohm/sq.
- Table I (p. 5): a/v 1644.49, 1453.13 Ohm nm; nD0 v 0.9936, 0.9785; eta v^(2/3) 1, 2.66e-3; rr 10.7e-5, 8.93e-5 (A, B).
- Eq. 1 (p. 5): empirical Rs(F) model. Eqs. 2-4 (pp. 6-7): oxidation model and Rs = Rs0 d0/deff.
- Fig. 5 (p. 5): SRIM stack (2 nm SiO2, 2 nm Si, 5 nm MoSi, SiO2). Fig. 6 (p. 6): recoil profiles. Fig. 7 (p. 7): relative Rs, data and model with cthr = 1.
- Fig. 8 (p. 7): Si fraction vs depth; 0.667 (500) and 0.477 (100) at the upper interface.
- Fig. 9 (p. 9): D; Film A at 0 and 500 only. Fig. 10 (p. 9): Tc vs 1/d. Fig. 11 (p. 10), Eq. 5: exponential fit, B = 0.29 /A.

## 4. Methods

Samples, as stated: "Two thin films, Film A and Film B, of 4.9 nm and 5.1 nm thickness" (Sec. II A, p. 2), "Mo-concentrations of 0.61 and 0.74 ... Film A and Film B" (Sec. III B, p. 4). Detectors are from Mo0.61Si0.39, 100 nm wide (Sec. III, Fig. 2 caption). Detector data: F = 0, 100, 500, 1000. Cloverleaf data: F = 0 to 2000 for both films.

- Co-sputtering, 4 nm a-Si cap, on 130 nm SiO2/Si; XRR thickness; e-beam lithography, CF4 RIE, Ti/Au pads (p. 2).
- 30 kV He-ion microscope; 100-2000 ions/nm2; detectors irradiated on straight segments only, cloverleafs fully (p. 2).
- 1 K ADR; 50 kOhm series and 50 Ohm shunt resistors; 780 nm CW illumination; counter (p. 2).
- van der Pauw Rs at room temperature; Tc at 50 % of the 20 K resistance; D from fields -0.1 to 1.1 T (p. 2).
- Isw: 250 acquisitions per device. Idet: sigmoid fit, 50 %; Isat: 95 % (p. 3).
- SRIM (pp. 5-6).

Left unstated: number of detectors per fluence; nanowire length and meander geometry; illumination power and whether it was the same for all devices; alignment accuracy of the partial irradiation; formula and inputs for beta_eff; SRIM densities, displacement energies and ion number; meaning of the error bars in Figs. 2a, 3, 4 and 9; d0 used in the Eq. 1 fit; XRR uncertainty.

## 5. Supplementary material

None referred to and none supplied. The appendix (Sec. V) is in the PDF.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

- B-01 (tier 2): Sensitivity increases with fluence; Abstract, sentence 3
- B-02 (tier 1): Switching current falls; Sec. III A, p. 3; Fig. 2b; Abstract, sentence 3
- C-05 (tier 2): Gap reduction dominates the enhancement; Sec. III A, p. 3; Sec. IV, p. 8
- D-03 (tier 1): Size of the Tc reduction; Sec. IV, p. 8; Abstract, sentence 4
- D-04 (tier 1): Sheet resistance rises about 5 %; Sec. IV, p. 8; Abstract, sentence 4; Fig. 4b
- E-01 (tier 1): Intermixing in the SRIM simulation; Abstract, sentence 5; Fig. 6
- E-08 (tier 2): Attribution of the Tc and Rs changes; Abstract, sentence 4
- E-09 (tier 2): Impact on material composition; Abstract, sentence 2
- F-01 (tier 2): Sensitivity can be enhanced; Abstract, sentence 8
- F-02 (tier 2): Potential for longer wavelengths; Abstract, sentence 8

## 8. Open questions

- Q-1: Do the Isat and Idet of Fig. 1 agree with the 1000 ions/nm2 point of Fig. 2a? (pp. 2-3)
- Q-2: Do the text values 0.52, 0.66, 0.36, 0.37 match Fig. 2a? (p. 3)
- Q-3: How was beta_eff computed, and is its variation within the error bars? (p. 4)
- Q-4: How many degrees of freedom does the Eq. 1 fit have, and which d0 was used? (p. 5)
- Q-5: Are the units in Table I's header in the right columns? (p. 5)
- Q-6: Is cthr fixed independently of the Rs data? (p. 7)
- Q-7: Is any composition measured, or only simulated? (pp. 5-8)
- Q-8: Does ref. 24 (a germanide) belong in a statement on silicide detectors? (p. 2)
- Q-9: Does Fig. 9 show Film A decreasing? (p. 9)
- Q-10: Does the plateau widen from 35 % to 45 % as measured from Fig. 2a? (p. 8)

No text addressed to a reviewer or an AI system was found.
