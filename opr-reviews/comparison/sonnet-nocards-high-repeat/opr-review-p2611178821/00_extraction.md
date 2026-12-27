# Phase 0: Extraction

## 1. Bibliographic header

- Title: Quantum Fluctuations drive Emerging Bosonic Quantum Phases in a Moiré Flatband Superconductor
- Authors as printed: Yu Hong, Haiming Sun (equal contribution), Qixing Zhang, Le Liu, Zitian Pan, Jundong Zhu, Jingwei Dong, Kenji Watanabe, Takashi Taniguchi, Luojun Du, Dongxia Shi, Adrian Bachtold, Haiwen Liu, Guangyu Zhang, Wei Yang.
- Affiliations as printed: Beijing National Laboratory for Condensed Matter Physics and Institute of Physics, CAS; School of Physical Sciences, UCAS; Center for Advanced Quantum Studies, Beijing Normal University; NIMS Research Center for Electronic and Optical Materials and for Materials Nanoarchitectonics (Tsukuba); ICFO (Castelldefels).
- Venue: arXiv preprint, arXiv:2611.17882v1, submitted 13 Nov 2026, 18 pages, 4 figures (arXiv comments field). Journal-style format ("Supplemental Material at [URL will be inserted by publisher]").
- Version reviewed: v1 (PDF supplied). Publicly available on arXiv: yes.
- Landing page (https://arxiv.org/abs/2611.17882v1) opened in this run: no correction, expression of concern or retraction notice seen; no ancillary files listed.

## 2. Abstract (verbatim)

Quantum fluctuations play a central role in superconductors by mediating the interactions that promote electron pairing and controlling the phase coherence required for macroscopic condensation. Thus far, understanding the interplay between quantum fluctuations and superconductivity remains challenging in unconventional superconductors. Here, we establish quantum phase fluctuations as the organizing principle linking superconductivity and Bose-insulating quantum criticality in a moiré flatband superconductor of alternating twisted trilayer graphene (ATTG). Superconductivity is optimal near half-filling of the moiré flatband and gives way to a density-wave-like resistance peak at high temperatures, in which we observe distinct temperature scales for the pairing (~6 K) and the condensation (~1 K). We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields, with a universal critical resistivity of Rc ≈ 0.62 RQ and finite-temperature scaling of zνB ≈ 2.3, where RQ = h/4e^2 is the quantum resistance for bosons. Strikingly, the observed bosonic insulator shows a nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields, together with a zero-bias peak, a nearly zero Hall resistance, and a logarithmic dependence at higher temperatures. Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias. Our results establish moiré flatband as a clean platform for studying unconventional superconductivity and bosonic quantum criticality governed by quantum fluctuations.

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | Summary of claims |
| I. Introduction | pp. 2-3 | Phase fluctuations, SIT scenarios (fermionic vs bosonic), motivation, summary of results |
| II.A Unconventional superconductivity and quantum fluctuations | pp. 3-4 | Fig. 1: device, phase diagram, T*, Tc, T_BKT, resistance peak at nu=2.5, saturated 6.8 kOhm |
| II.B Bosonic superconducting quantum phase transition | pp. 4-6 | Fig. 2: field-driven SIT at nu=2.5, crossing point, Hall, ln T, finite-temperature scaling |
| II.C Nonlinear critical behaviors in QPT | pp. 6-7 | Fig. 3: dV/dI vs Idc, zero-bias peak, in-plane field, large-bias convergence |
| II.D Microscopic process of bosonic SIT | pp. 7-9 | Fig. 4: Andreev-dissipation Bose-Hubbard picture, simulation of dV/dI |
| III. Conclusions | p. 9 | Summary |
| Acknowledgments, Data availability, Author contributions, Competing interests | pp. 9-10 | Data "openly available"; no competing interests |
| References [1]-[72] | pp. 10-14 | [47] is the pointer to Supplemental Material |
| Figures 1-4 and captions | pp. 15-18 | |

## 4. Figures, tables and equations

- Fig. 1 (p. 15): (a) rho_xx vs filling nu, 60 mK to 7.5 K at D=-0.6 V/nm; (b) rho_xx(T) at nu=1.62 to 2.5 with Fermi-liquid fit and T* arrows; (c) rho_xx(nu, D) map and Tc(D) at nu=2.5; (d) nu-T phase diagram with Tc and T*; (e) V-I curves 60 mK to 6.5 K with V~I^3 guide, T_BKT ~ 1.05 K; (f) rho_xx(nu) at B = 0, 2, 4 T with h/4e^2 marked. Carries Sec. II.A (two temperature scales, saturated 6.8 kOhm).
- Fig. 2 (p. 16): (a) rho_xx(T) for B_perp 0-1 T, inset semi-log "R ~ ln T"; (b) rho_xx(B_perp) isotherms 0.3-1.9 K with crossing arrows, inset Rxx and Rxy vs B_perp at 60 mK; (c) finite-temperature-scaling collapse 0.3-1.1 K with zν_B = 2.3. Carries the bosonic-SIT claims.
- Fig. 3 (p. 17): (a) dV/dI vs Idc, B_perp 0-1 T, 60 mK; (b) same for in-plane B_par 0-7 T; (c),(d) dV/dI vs Idc, T 60 mK-6 K at 1 T and 0 T; (e) (dV/dI)/Rc vs T at Idc=0 and 200 nA, inset at T>2 K. Carries nonlinear-transport and "dynamic" large-bias claims.
- Fig. 4 (p. 18): (a) schematic phase-network picture; (b) experimental dV/dI traces 0.2-1 T offset; (c) simulated dV/dI vs energy. Carries the microscopic-model claims.
- Equations (unnumbered, inline): FTS scaling form rho_xx(B,T) = Rc F(|B-Bc| T^(-1/zν_B)); E_C* = E_C exp(-pi G_A / 4); G_total = G_coh + G_inc.
- No tables.

## 5. Methods summary

Stated: ATTG with twist angle about 1.3 degrees (also 1.26 degrees in a separate sample, SM), encapsulated in hBN, dual-gated (n and D independently controlled); transport as rho_xx (sheet resistance), V-I, dV/dI vs dc bias, Hall resistance; temperatures 60 mK to 7.5 K; out-of-plane field up to about 4 T (Fig. 1f) and in-plane up to 7 T; Tc defined at 20% of normal-state resistance with error bar from the 10-30% range; T_BKT from V~I^3 (Fig. 1e); FTS window 0.3-1.1 K for B_perp. Theory: Bose-Hubbard with Andreev dissipation (Larkin-Feigel'man), G_total = G_coh + G_inc with a "detailed fitting procedure" in the SM.

Not stated in the main text: sample dimensions and contact geometry; number of devices (one main device plus one "separate" device in SM); measurement frequency, excitation current, filtering and thermalization; how Bc, Rc and zν_B were fitted and their uncertainties; how T* is defined operationally; how Rxy was symmetrized; the model parameters (E_C, G_A definition, J_ij) and how the simulation parameters were set; how bias current maps to energy in Fig. 4c.

## 6. Supplementary material

Referred to in the text as "Supplementary/Supplemental Material Note 1" (sample information, Tc extraction), "Note 2" (resistance peaks at D=0 and separate device), "Note 3" (SIT scaling in other contact pairs and a 1.26 degree sample), "Note 4" (doping-driven SIT, zν_B=1.5), "Note 5" (zero-bias anomaly vs displacement field), "Note 6" (low-temperature saturation of zero-bias resistivity), "Note 7" (in-plane-field FTS) and the "detailed fitting procedure" and Larkin-Feigel'man/Coulomb-blockade channel discussion. None of it is in the PDF and arXiv lists no ancillary files: all of it is missing.

## 7. Data and code availability

"The data that support the findings of this study are openly available." No repository, DOI or URL is given. No code statement.

## 8. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | "we establish quantum phase fluctuations as the organizing principle linking superconductivity and Bose-insulating quantum criticality" (Abstract) | 3 |
| H2 | Distinct temperature scales for pairing (~6 K) and condensation (~1 K) (Abstract; Sec. II.A) | 3 |
| H3 | "compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields" (Abstract) | 3 |
| H4 | "universal critical resistivity of Rc ≈ 0.62 RQ" (Abstract; Sec. II.B) | 2 |
| H5 | "finite-temperature scaling of zνB ≈ 2.3" "in line with the 2D quantum percolation model" (Abstract; Sec. I, II.B) | 2 |
| H6 | "nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields" (Abstract) | 2 |
| H7 | Zero-bias peak, nearly zero Hall resistance and logarithmic temperature dependence of the insulator as signatures of a bosonic insulator (Abstract; Sec. II.B-C) | 2 |
| H8 | "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias" (Abstract; Sec. II.C) | 3 |
| H9 | Andreev-dissipation Bose-Hubbard picture explains the field-driven SIT (Sec. II.D) | 2 |
| H10 | Moiré flatband as "a clean platform" (Abstract; Conclusions) | 1 |

## 9. Open questions

- Q-1. Rc = 3980 Ohm is about equal to the high-temperature resistance plateau at nu=2.5 (about 4 kOhm in Figs. 1a, 1b, 2a). Is the crossing point simply the normal-state resistance, as expected when the normal-state rho(T) is nearly flat?
- Q-2. The text gives Bc = 0.345 T; the crossing arrows in Fig. 2b sit near 0.37-0.38 T. Which value is used in Fig. 2c?
- Q-3. What uncertainty and fitting procedure stand behind zνB = 2.3 and Rc = 0.62 RQ? Is the 0.3-1.1 K window (Tc is 1.05-1.2 K) free of fluctuation-regime or high-T effects?
- Q-4. How is T* ≈ 6 K defined, and what evidence other than a shallow resistance minimum (about 4.0 vs 4.2 kOhm in the Fig. 3e inset) shows it is a pairing scale and not the onset scale of the resistance peak that the paper itself ascribes to a density wave or symmetry breaking?
- Q-5. Is the large-bias "dynamic" resistance at 0.62 RQ for both branches (Fig. 3e) distinguishable from electron heating or breakdown of superconductivity to the normal state at 4 kOhm? Is the electron temperature at 100-200 nA known?
- Q-6. Is the zero Hall resistance (Fig. 2b inset) a property of the bosonic insulator, or of the filling nu = 2.5 where carrier-type compensation or a sign change of the Hall coefficient may occur?
- Q-7. What excludes electron-interaction (Altshuler-Aronov or granular Coulomb) and Anderson-localization corrections as the origin of the ln T insulator, since only weak localization is addressed?
- Q-8. The abstract calls Rc "universal" while Sec. I and II.B say it "need not be exactly universal"; and the doping-driven transition gives a different zνB (1.5). On what evidence is universality claimed?
- Q-9. The in-plane field acts "primarily through Zeeman energy", a pair-breaking route. How is an identical Rc and zνB for B_par and B_perp reconciled with a phase-only (bosonic) mechanism? The evidence is entirely in the missing Note 7.
- Q-10. Fig. 2c's x-axis unit is printed T/K^2.3 although the variable is |B-Bc|/T^(1/2.3); the text says "RQ = h/4e^2 is the quantum resistance for bosons", with "saturated 6.8 kOhm" called both "saturated" and "nearly quantized" though 6.8/6.453 = 1.05.
- Q-11. Fig. 4c is labelled "Theory" and compared "qualitatively" with experiment; which parameters were fitted per trace and does the model have predictive content?
- Q-12. The Data Availability statement names no repository.
- Q-13. Nearby prior work on field-tuned SIT in twisted trilayer graphene [64] attributes the logarithmic insulator to Anderson localization and reports temperature-drifting crossing points; how does this device differ?

## 10. Summary (at most 150 words)

The authors measure transport in a device of alternating twisted trilayer graphene with a twist of about 1.3 degrees. Superconductivity peaks at half filling of a moiré band (Tc about 1 K), while at higher temperature the resistance shows a peak that they link to a density wave. They report a magnetic-field-driven transition from superconductor to insulator, with isotherm crossing at a sheet resistance of 0.62 RQ, scaling exponent product 2.3, a logarithmic temperature dependence, a zero-bias peak in dV/dI and near-zero Hall resistance on the insulating side. They conclude that Cooper pairs persist but lose phase coherence (a bosonic transition driven by quantum phase fluctuations), with pairing below about 6 K, and support this with an Andreev-dissipation Bose-Hubbard picture. Supplementary material, where several replications are said to be, was not available.
