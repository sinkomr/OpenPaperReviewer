# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** "Josephson Transport in YBa2Cu3O7 weak links created by focused-helium-ion-beam irradiation: Analysis based on diffusive-SNS-junction model"
- **Authors as printed:** Tetsuro Misawa, Shigeyuki Ishida, Hiroshi Eisaki, Yukinori Morita, Shinichi Ogawa, Chiharu Urano
- **Venue:** arXiv preprint (cond-mat.supr-con; cond-mat.mes-hall)
- **Identifier / version:** arXiv:2608.20109v1, 20 Aug 2026; 11 pages. Publicly available.
- **Notices:** arXiv abstract page (https://arxiv.org/abs/2608.20109v1) opened in this run: one version, no withdrawal or correction notice, no journal reference, no ancillary files.
- No text addressed to a reviewer or AI system was found.

## 2. Abstract (verbatim, as on the listing; matches the paper)

"Fabrication of YBCO weak links by focused helium ion beam irradiation is a promising approach for realizing high-temperature superconducting Josephson junction devices. Although empirical dose-characteristic relationships have been established, the underlying transport mechanisms remain unclear. In this study, we perform a detailed investigation of the transport properties of YBCO weak links fabricated using a helium ion microscope (HIM) and provide a unified phenomenological description of the observed behavior based on the theory of SNS junctions with a diffusive metallic interlayer. We demonstrate that the temperature dependence of the critical current Ic and the IcRn product are well described by diffusive SNS junction models over a wide temperature range. Analyses show that the observed dose dependences of Ic and IcRn cannot be explained solely by variations in the effective Thouless energy ET. The discrepancy suggests reduced interface transparency and a reduction in the density of states, leading to a decrease in the effective number of conducting channels contributing to transport. This interpretation is also consistent with the observed exponential increase in Rn with irradiation dose. These results provide a diffusion-based framework for understanding Josephson transport and guiding junction design in helium-ion-irradiated YBCO weak links."

## 3. Figures, tables, equations

Values marked "vector" were extracted in this run from the marker coordinates of the PDF's vector figures (reading uncertainty about 1% or better of the value, limited by axis calibration).

- **Fig. 1 (p. 3):** I-V at 3.2-63 K for 268, 382, 421 ions/nm with RSJ fits.
- **Fig. 2 (p. 4):** 268 ions/nm, 63.1 K, 15 GHz: (a) I-V with plateaus near 31, 62, 93, 124 uV; (b) dV/dI map.
- **Fig. 3 (p. 5):** (a)-(c) Ic(T), Rn(T); (d)-(f) IcRn(T). Vector: IcRn(3.2 K) = 1721, 601, 287 uV; Ic(3.2 K) = 1.684, 0.198, 0.0676 mA; Rn(3.2 K) = 1.03, 3.07, 4.30 ohm; Rn range 0.95-1.11, 2.31-3.08, 3.22-4.31 ohm. Data reach 73 K (268) and 63 K (382, 421). At 63.1 K, Ic = 0.173, 0.0080, 0.0024 mA.
- **Fig. 4 (p. 6):** (a),(c),(e) Ic, IcRn, Rn versus dose with exponential fits (three doses); (b),(d),(f) decay doses versus T. Ic decay dose 49 (3.6 K) to 34 ions/nm (63 K); IcRn about 90 (3.6 K) to 45; Rn about 107 (3.6 K) to 136.
- **Fig. 5 (p. 7):** (Ic/Ic(36 K))^(1/n), n = 1, 2, for 36-73 K (268) and 36-63 K (382, 421) with straight-line fits (free intercept).
- **Fig. 6 (p. 7):** T^(-3/2) IcRn versus sqrt(T), semilog; filled (fitted) points about 11-41 K (7 points per device), open points excluded.
- **Fig. 7 (p. 8):** (a) ET = 0.63, 0.49, 0.49 meV (read at 300 dpi, +/-0.005); (b) eIcRn/ET = 2.7, 1.2, 0.57; (c) 1/(ET Rn) about 1550, 665, 475 /eV/ohm.
- **Eq. (1) (p. 6):** Ic = [64 pi/(3+2 sqrt2)] (kT/eRn) (L/xiN) exp(-L/xiN), xiN = sqrt(hbar D/2 pi kT), stated for kT >> hbar D/L^2 and kT << Delta.
- **Eq. (2) (p. 6):** IcRn = a T^(3/2) exp(-sqrt(2 pi kT/ET)).
- **Eq. (3) (p. 8):** Rn = L/(2 A N(0) e^2 D).

## 4. Methods

- Ceraco YBCO, 25 nm, on MgO(100), c-axis, twinned; Tc = 84.3 K, Jc(77 K) = 2.8 MA/cm2; 100 nm in-situ Au (p. 2).
- Four-terminal bars, 4 um wide, current along a or b; Au removed by Ar milling at the irradiation site (p. 2).
- Zeiss ORION, 30 kV, pitch 0.153 nm, beam waist about 0.5 nm (manufacturer), doses 153-421 ions/nm on several bars of one substrate (p. 2).
- Pulse-tube cryocooler, 3.2-75 K; Keithley 6221 and 2182A; room-temperature switch box (p. 2-3). Microwaves: E8257D, quarter-wave antenna (p. 3).
- Ic, Rn from RSJ fits; RCSJ tried and rejected (p. 3). Exclusion: devices with rounded I-V excluded (p. 3).
- Sample lists: methods give a dose range 153-421 ions/nm; results, figures and conclusion give three devices, 268, 382, 421 ions/nm. All figures show only those three (Fig. 2 only 268).
- **Not stated:** number of devices irradiated and excluded; the doses of excluded devices; current direction (a or b) of each analysed device; width of Au removed; RSJ fit current range and treatment of thermal noise; any uncertainty; fit window of Fig. 5 reference and Tc; how Eq. 2 was fitted (weights, log or linear); repeat cool-downs or ageing interval between irradiation and measurement; magnetic field environment.

## 5. Supplementary material

None referred to, none on arXiv.

## 6. Data and code availability

"available from the corresponding author upon reasonable request, subject to institutional policies and restrictions"; no code statement.

## 7. Headline claims

1. Temperature dependence of Ic and IcRn well described by diffusive SNS models over a wide range (abstract; conclusion). Tier 2.
2. ET about 0.5-0.67 meV with weak dose dependence (conclusion). Tier 2.
3. Transport governed predominantly by diffusive proximity coupling (conclusion). Tier 2.
4. Dose dependences of Ic and IcRn cannot be explained solely by ET (abstract). Tier 1.
5. Reduced interface transparency and reduced density of states suggested (abstract; conclusion). Tier 2.
6. Exponential increase of Rn with dose (abstract). Tier 1.
7. The interpretation is consistent with / accounts for the Rn increase (abstract; conclusion). Tier 2.
8. Diffusion-based framework for understanding and design (abstract; conclusion). Tier 2.

## 8. Open questions

- Q-1 (p. 6): Over which temperatures is Eq. 2 valid for ET = 0.5-0.67 meV?
- Q-2 (p. 6): Does ref. [10] say the YBCO gap is not developed above 45 K?
- Q-3 (p. 6, 8): Why is ET 0.67 meV in the text and 0.63 in Fig. 7(a)?
- Q-4 (p. 4): Does Rn = rho L/A with rho = 800 uohm cm give 15 nm?
- Q-5 (p. 4): Does ref. [25] report 800 uohm cm at the metal-insulator crossover?
- Q-6 (p. 5): Which of ref. [18]'s substrates does the 90 ions/nm IcRn decay dose agree with?
- Q-7 (p. 8): Can Rn be attributed to the bulk of the weak link if interfaces are resistive?
- Q-8 (p. 5, 7): Does thermal-noise rounding affect the small Ic values at high T?
- Q-9 (p. 3): How many devices were excluded, at which doses?
- Q-10 (p. 3): Are Shapiro data for 382 and 421 available?
- Q-11 (all): No uncertainties are given for any fitted value.
