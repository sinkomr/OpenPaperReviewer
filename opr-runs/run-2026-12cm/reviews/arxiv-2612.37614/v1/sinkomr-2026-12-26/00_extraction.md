# Phase 0: Extraction

## 1. Bibliographic header

- Title: Multimodal Autonomous Exploration of the Time-Temperature Parameter Space for Thin-Film Solid-State Metal Dealloying
- Authors as printed: Cheng-Chu Chung, Ruipeng Li, Siyu Wu, Honghu Zhang, Phillip M. Maffettone, Marcus M. Noack, Carly Zincone, Kim Kisslinger, Sheng Zhang, Fernando Camino, Ming Lu, Nikhil Tiwale, Bruce Ravel, Kevin G. Yager, Yu-chen Karen Chen-Wiegart
- Server: arXiv:2612.37614v1; 57 pages, 8 figures plus Supporting Information (S1–S3, Figs. S1–S8) in the same PDF. Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2612.37614v1) showed no withdrawal or correction notice and no ancillary files.

## 2. Abstract (verbatim)

"Thin-film solid-state metal dealloying (SSMD) produces nanostructures through selective diffusion, but the processing conditions that govern their formation remain difficult to identify experimentally. Here, a multimodal workflow was developed in which autonomous experiments with in-situ grazing-incidence small- and wide-angle X-ray scattering explored a time-temperature space, and the selected conditions triggered X-ray absorption near-edge structure spectroscopy and electron microscopy. In Sc/V-Mn/Sc, oxidation-driven phase separation formed V-rich nanoscale domains without Mn-Sc interdiffusion. In Cr/Cu-Ni/Cr, dealloying proceeded mainly through Ni diffusion into the Cr layers, forming an interconnected Ni(Cr) nanostructure. Autonomous mapping of Cr/Cu-Ni/Cr identified a morphological transition above 700 °C and further growth after 2000 seconds. Autonomous decision-making jointly driven by three X-ray signals across two synchrotron beamlines was also demonstrated. This approach enables efficient exploration of irreversible materials transformations and provides informative data for machine-learning-guided materials design."

## 3. Figures and tables

- Table 1 (p. 9): four runs. 1: GISAXS Rg, Sc/V-Mn/Sc; 2: GIWAXS peak position, Sc/V-Mn/Sc; 3: dual-signal, Cr/Cu-Ni/Cr; 4: tri-signal, Cr/Cu-Ni/Cr.
- Fig. 1: workflow schematic.
- Fig. 2 (p. 19): end-state scans after about 2 h. (b) Sc/V-Mn/Sc: peak resolved only above about 670 °C; d ≈ 8–15 nm (±1 nm reading); ξ ≈ 25 nm at one point at 670 °C, ≈ d above about 700 °C. (d) Cr/Cu-Ni/Cr: no resolved peak 465–490 °C; new peak with d ≈ 8 nm at 490 °C; d ≈ 25 nm near 690 °C; d ≈ 69 nm at 765–790 °C, ≈ 50 nm at 810 °C. (e) Sc/V-Mn/Sc GIWAXS: markers labelled β-Sc at q ≈ 2.28, 2.63, 3.72 Å⁻¹ (±0.02). (f) Cr/Cu-Ni/Cr GIWAXS: markers labelled Cr2O3 at 770 °C include q ≈ 3.46 Å⁻¹.
- Fig. 3 (p. 24): (b) Sc/V-Mn/Sc GP map of d, scale about 7–14 nm; (c) Cr/Cu-Ni/Cr map up to about 140 nm, sampled values about 70–120 nm above 700 °C, out-of-range triangles near 200 nm; (d) ∂d/∂t, band near 760 °C from t = 0, stronger near 780–800 °C after about 2000 s, colour scale ±1.2 nm/min.
- Fig. 4 (p. 26): (a) Sc/V-Mn/Sc fitted q; 2.93 Å⁻¹ contour at about 790 °C (t = 0) to 755 °C (6000 s); (b) intensity band 700–800 °C; (e, f) Cr/Cu-Ni/Cr fitted (200) q 3.46–3.53 Å⁻¹ and intensity, maximum above about 700 °C.
- Fig. 5 (p. 29): (a, c) Mn K-edge; (c) one 775 °C spectrum between pristine and MnO. (b, d) Ni K-edge; (d) 1800 s series, post-edge features shift to lower energy at the highest temperatures.
- Fig. 6 (p. 31): (a–f) SEM; (b, c) dark regions about 40–90 nm across (±10 nm, measured against the 200 nm bar); (e) 689 °C, interfacial features developed. (g) V/Mn/Sc EDS; Mn profile has a peak of about 0.35 (normalized) near 1010 nm depth, at the substrate side of the lower Sc layer. (h) Cu/Ni/Cr EDS at 689 °C.
- Fig. 7 (p. 34): (a) run-4 maps; d up to about 31 nm; (b) Cr white-line energy in steps of about 0.5 eV from 6009.2 to 6011.7 eV, height 1.05–1.12; (c) 50 % boundaries: XANES about 695 °C (t = 0) to 565 °C (6000 s), GIWAXS about 735–705 °C, GISAXS about 800–735 °C.
- Fig. 8: schematic of mechanisms.
- Figs. S1, S2 (pp. 50–51): reference patterns. S1: the card labelled β-Sc has lines at 2.285 and 2.64 Å⁻¹. S2: Cr2O3 has a line at 3.46 Å⁻¹.
- Figs. S3, S6: real-time GP models show horizontal stripes. S4: ∂d/∂T. S5: as-deposited GIWAXS. S7: ∂/∂T maps.
- Fig. S8 (p. 57): (b) run-4 d 12–30 nm; (d) Cr K-edge spectra, one labelled "7200 s, 805 °C".

## 4. Methods

- Substrate: 40 × 10 mm c-plane sapphire bonded with carbon paste to 45 × 10 mm Si (p. 5). DC sputtering, base 5e-6 torr, Ar 6e-3 torr. Sc (99.9 %) or Cr, then A-B = V-Mn or Cu-Ni (40/60 atomic), then C again; A-B 400 nm; Sc 225 nm each, "overall Mn to Sc atomic ratio of 2 to 1"; Cr 255 nm each, "overall 1 to 1 atomic ratio of Ni to Cr".
- Heating (p. 6): 980 nm laser photothermal annealer on the 5 mm Si head; base heater 100 °C; calibration with melting salts, "approximately 100 °C to 817 °C"; forming gas 2.92 % H2 in Ar, flowing.
- Ex-situ twins: 300, 600, 1200, 1800, 3600, 5400 s (p. 6, p. 8, p. 28; SI S3: 300–5400 s).
- Scattering (p. 7): CMS 11-BM, 17.0 keV, incidence 0.2°, GISAXS 6 m, GIWAXS 0.225 m, linecut 0.004–0.1 Å⁻¹.
- XANES (p. 8): BMM 6-BM, 4.5°, fluorescence, 2–4 scans.
- AE (pp. 9–12, SI): gpCAM; inputs (t, x); 5 random start points; Matérn 3/2 × periodic kernel; acquisition = posterior variance; stage 3 mm/s; about 70 points per run; 2 h budget.
- Post hoc (pp. 12–14, SI S2): model-free Kratky peak; refit of GIWAXS windows; error variances rescaled by a factor guided by leave-one-out, sometimes by inspection.
- Microscopy: FIB-SEM and STEM-EDS (p. 14).
- Unstated: uncertainty of the temperature calibration; number of films per condition; probe depth; XANES energy step and acquisition time; timing log of the tri-signal loop; atmosphere purity at the sample (oxygen level); EDS maps of pristine films and of oxygen.

## 5. Supplementary material

Sections S1–S3 and Figs. S1–S8 are in the PDF and were read. No item referred to is missing. SI S2 contains an unresolved cross-reference ("Error! Reference source not found.").

## 6. Data and code availability

No data or code availability statement was found.

## 7. Headline claims

H1 workflow (tier 1); H2 oxidation-driven V-rich domains (2); H3 no Mn-Sc interdiffusion (2); H4 Ni diffusion into Cr (2); H5 interconnected Ni(Cr) (2); H6 transition above 700 °C (2); H7 growth after 2000 s (2); H8 tri-signal decision-making (2); H9 efficient exploration (2). The 10 nm spacing appears only in the conclusion and is registered as a non-headline claim.

## 8. Open questions

- Q-1: Do the stated layer thicknesses give the stated Mn:Sc and Ni:Cr ratios? (p. 5)
- Q-2: Can a body-centred cubic phase give the reflections labelled β-Sc? (Fig. 2e, S1)
- Q-3: Is the 3.46–3.48 Å⁻¹ peak Cu (200) or Cr2O3 (024)? (Figs. 2f, 4e, 4f)
- Q-4: Why is d at most about 30 nm in run 4 and above 100 nm in run 3? (Figs. 3c, S8b)
- Q-5: Where does a 7200 s twin come from? (Fig. S8d)
- Q-6: Do SEM domain sizes agree with d ≈ 10 nm? (Fig. 6)
- Q-7: What is the Mn signal below the lower Sc layer? (Fig. 6g)
- Q-8: How deep does a 0.2° beam at 17 keV probe the Cr-terminated stack? (p. 7)
- Q-9: Did any measured value change which points were selected? (pp. 11–12)
- Q-10: Where is the oxygen measured, and by what route does it reach Mn through Sc? (pp. 35–36)
