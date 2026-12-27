# Phase 0: Extraction

## 1. Bibliographic header

- Title: Establishing the role of thickness in LaOBr; an alternative gate dielectric for vdW heterostructures
- Authors as printed: Isaac A. Lagaud, Justin Boddison-Chouinard, Antoine Labbé, Ayse M. Aygar, Alex Bogan, Li-Lin Tay, Takashi Taniguchi, Kenji Watanabe, Aljoscha Söll, Zdeněk Sofer, Adina Luican-Mayer, Louis Gaudreau
- Venue: arXiv preprint, cond-mat.mes-hall
- Identifier: arXiv:2610.14272v1, submitted 9 Oct 2026 (https://arxiv.org/abs/2610.14272v1); 9 pages
- Version reviewed: v1 (the only version)
- Publicly available: yes
- Notices: the arXiv abstract page (fetched 2026-12-19) shows no correction, withdrawal or comment, and lists no ancillary files.

## 2. Abstract (verbatim)

"In electronic devices, the quality of the dielectric material is determined by figures of merit such as the band gap, leakage onset field, breakdown field and the number of built-in defects, which can all limit device performance. An additional and important metric to consider is the strength of the dielectric constant. Hexagonal boron nitride (hBN) is the benchmark gate dielectric for two-dimensional van der Waals heterostructures, owing to its wide bandgap, and atomically flat interface. At the same time, its dielectric constant (2–4) highlights the opportunity to explore alternative higher-permittivity van der Waals dielectrics that provide stronger electrostatic control. Previous work established lanthanum oxybromide (LaOBr), a layered dielectric with a predicted dielectric constant of 12.5, as a potential dielectric for van der Waals heterostructures. Using graphene field-effect devices with LaOBr, we show that the leakage-onset and breakdown fields decrease systematically with thickness. Dual-gate capacitance measurements combined with a dead-layer model reveal a bulk dielectric constant of εbulk = 12.2, in agreement with theory, while interfacial dead-layers cause the effective dielectric constant to vary from 6 to 11 across multiple thicknesses. Benchmarked against established gate dielectrics, LaOBr combines breakdown fields comparable to hBN with dielectric constants 2 to 3 times larger. By establishing the operating regime of devices with various thicknesses, we further confirm the advantage of LaOBr over hBN for high-capacitance gate-dielectric operation. These results validate LaOBr as a promising dielectric for integration into two-dimensional heterostructures, and establish thickness-dependent benchmarking as essential for evaluating emerging layered dielectric materials."

The arXiv listing abstract is the same text (checked).

## 3. Figures, tables and equations

**Fig. 1 (p. 3)**: LaOBr structure and Raman.
- 1a: VESTA drawing of the tetragonal structure (a model, not data).
- 1b/1c: optical and AFM image of one exfoliated flake; AFM colour scale 0–160 nm. Text: "The measured thickness spans from a few nanometers up to 160 nm".
- 1d: Raman spectrum; peaks marked at 128 (A1g1), 189 (A1g2), 330 (B1g), 428 cm-1 (Eg2). Read from the 300 dpi crop: only the 330 cm-1 peak (~110 a.u.) stands clearly above the noise (~10 a.u.); the other three markers sit at ~20 a.u. in noise. The flake thickness for 1d is not stated.
- 1e: Raman intensity map at 330 cm-1, same flake as 1b.
- 1f: B1g frequency (~329–331 cm-1, thickness 10–135 nm), FWHM (~4–7 cm-1, larger scatter ±1.5 below ~40 nm) and intensity (rises from ~5 a.u. at ~10 nm to ~60–125 a.u. at >90 nm) against thickness; inset: Lorentzian fit to a "15-nm-thick flake".

**Fig. 2 (p. 4)**: electrical characterization.
- 2a/2b: device schematic and micrograph (scale bar 10 µm; device area not stated).
- 2c: I_TG against V_TG for one device: below ~44 V the current is at the floor; it rises smoothly to ~25 nA at ~58 V and diverges at ~61 V (~310 nA reached). Inset: log(I/E) against sqrt(E), sqrt(E) 0–0.87 (V/nm)^1/2; purple "operating" region to ~0.68, green "leakage-onset" ~0.68–0.85, red "breakdown" beyond. In the purple region the trace falls with sqrt(E) from ~60 to ~0.1 nA nm/V and is noisy. The device thickness is not stated; V ≈ 61 V and sqrt(E) ≈ 0.87 imply t ≈ 61/0.757 ≈ 80 nm (consistent with an ~82 nm device).
- 2d: E_LC (top) and E_BD (bottom) against thickness, 18 devices, 11.1–82.7 nm. Text: E_LC 1.06 → 0.46 V/nm, E_BD 1.52 → 0.72 V/nm. Read from the plot (±0.03 V/nm): E_LC ≈ 1.06 (11 nm), 0.5–1.0 between 18 and 35 nm (e.g. 0.55 at ~26 nm, 1.0 at ~33 nm), 0.61 (44 nm), 0.46–0.62 (62–83 nm). E_BD ≈ 1.52 (11 nm), 1.45–1.05 (18–35 nm), 0.72 (44 nm), 0.72–0.95 (62–83 nm). No fit, no error bars; no devices between 44 and 62 nm.

**Fig. 3 (p. 5)**: dielectric constant.
- 3a: I_SD against V_TG at V_BG = 0, V_SD = 5 mV; Dirac minimum near V_TG ≈ −5 V.
- 3b: I_SD map in V_TG–V_BG (V_BG −20 to +20 V; V_TG −10 to +2 V); charge-neutrality line is diagonal. Which device is not stated.
- 3c: ε_eff against t, log axis 18–300 nm, 11 orange points with error bars, read from the 300 dpi crop (±0.1 in ε, ~±3 nm in t): (18, 6.0), (18, 6.7), (22, 5.9), (24, 7.5), (26, 7.4), (27, 6.7), (30, 6.4), (35, 7.6), (63, 8.8), (82, 9.4), (82, 10.6). Quoted error bars ~0.1–0.4. Blue curve: dead-layer fit, ~5.2 at 18 nm, ~10 at 100 nm, 11.3 at 300 nm; dashed line at 12.5. Text: "rising from 5.9 to 10.6"; abstract: "6 to 11".
- 3d: capacitance against t (18–83 nm) with experimental points (≈3.3 mF/m² at ~18 nm down to ≈1.1 at ~83 nm), parallel-plate curve with ε_bulk = 12.2 (≈5.4 mF/m² at 20 nm, my check), the blue dead-layer curve and the black flexoelectric fit (l = 4.5 nm, k = 0.35). The blue and black curves are nearly indistinguishable.
- 3e: calculated potential profile for a ~35 nm capacitor; no data.
- Eq. (1): C_SiO2/C_LaOBr = ε_SiO2 t_LaOBr / (ε_LaOBr t_SiO2), with t_SiO2 = 285 nm, ε_SiO2 = 3.9. Eq. (2): series capacitances. Eq. (3): t/ε_eff = t/ε_bulk + D. Eq. (4): flexoelectric dead-layer capacitance. The fitted D is never stated as a number.

**Fig. 4 (p. 7)**: benchmarking.
- 4a: E_BD (log axis 0.3–2 V/nm) against ε (log axis 2–30). SiO2 ε≈3.9, E_BD≈1.3–1.4; hBN (3 points) ε≈3.5, E_BD≈1.05, 1.2, 1.6; Al2O3 ε≈8.5, E_BD≈0.6, 0.9; HfO2 ε≈21, E_BD≈0.3, 0.4, 0.47; LaOBr 11 stars ε≈5.9–10.6, E_BD from ≈1.45 (ε≈6) to ≈0.72 (ε≈10.6), falling with increasing ε. The hBN points carry no thickness.
- 4b: ε×E_LC against thickness (log axis 2–100 nm). LaOBr: ≈4.1–7.6 V/nm at 18–82 nm (10 stars: ≈5.2, 5.7, 5.55, 5.95, 4.15, 5.2, 7.6, 5.45, 4.9, 4.7). hBN, "devices ... fabricated ... characterized following the same procedure": 17 triangles at 3.5–80 nm, ≈4.2 (4 nm), 3.3–2 (4–6 nm), ≈1.7 (21 nm), ≈1.2–1.7 (29–40 nm), ≈0.7–1.1 (43–76 nm); shaded band labelled "hBN (ε = 2.1–3.2)".

## 4. Methods (pp. 3, 7–8)

- Samples: LaOBr flakes exfoliated onto a substrate and transferred with PPC/PDMS onto graphene exfoliated on 285 nm SiO2/Si++; Ti(50 Å)/Pd(200 Å)/Au(1200 Å) contacts and top gate by e-beam lithography. 18 devices, 11–83 nm (text), 11.1–82.7 nm (Fig. 2 caption). LaOBr crystal source is not described in this paper (Ref. [15] is the growth paper).
- Raman: Horiba LabRAM HR, 457.12 nm, 1.6 mW, 100x/0.9 NA, 1800 g/mm, 2 s/10 scans; map step 0.7 µm.
- Electrical: 1.5 K, dry cryostat; Keysight B2911 SMUs; HP 3245A source for the top gate. Sweep rates, compliance current, device area and number of sweeps per device are not given.
- Thickness: AFM (instrument, tip, scan settings not given).
- Capacitance: Dirac-point slope in the V_TG–V_BG plane, Eq. (1).
- Fits: Eq. (3) (linear in t/ε_eff against t) and Eq. (4); weighting, software, fit uncertainties not given.
- hBN comparison devices: no method, number, flake source, thickness determination or temperature stated.

Left unstated that a reader would need: device area and geometry; criteria that define E_LC and E_BD (threshold current, sweep rate, compliance); how many of the 18 devices have ε_eff and why Figs. 3c, 3d, 4a, 4b show ~10–11; the origin of the ε_eff error bars; D and the uncertainty of ε_bulk; hBN device details and E_BD/E_LC values for the hBN devices; the literature source and thickness of the hBN points in Fig. 4a; mobility, hysteresis and doping data for the graphene channel; the LaOBr source crystal and its composition check.

Samples named in each place: abstract, text, Fig. 2 caption and Methods all say 18 devices (11–83 nm). The ε_eff and ε×E_LC figures show 11 and 10 points. Raman data are for flakes up to ~135 nm; the AFM flake in Fig. 1 spans to 160 nm. Device flakes and Raman flakes are not stated to be the same.

## 5. Supplementary material

None supplied; the paper cites none. No ancillary files on the arXiv page.

## 6. Data and code availability

No statement of data or code availability.

## 7. Headline claims

1. Leakage-onset and breakdown fields decrease with thickness (Abstract; Fig. 2d). Tier 2.
2. The effective dielectric constant varies from 6 to 11 with thickness (Abstract; Fig. 3c). Tier 2.
3. Interfacial dead layers cause the thickness dependence of ε_eff (Abstract; Fig. 3). Tier 2.
4. ε_bulk = 12.2, in agreement with theory (Abstract; Fig. 3c). Tier 2.
5. LaOBr combines breakdown fields comparable to hBN with dielectric constants 2 to 3 times larger (Abstract; Fig. 4a). Tier 2.
6. The advantage of LaOBr over hBN for high-capacitance gate operation is confirmed (Abstract; Fig. 4b). Tier 2.
7. LaOBr is validated as a promising dielectric for integration into 2D heterostructures (Abstract; Conclusion). Tier 2.

## 8. Open questions

- Q-1: How many of the 18 devices have an ε_eff value, and which? Figs. 3c/4a show 11 points and Fig. 4b 10 (pp. 5, 7).
- Q-2: What are D and the uncertainty of ε_bulk from the Eq. (3) fit, and how much does ε_bulk change if only t < 50 nm is fitted (p. 5)?
- Q-3: How are E_LC and E_BD defined numerically (threshold, sweep rate, compliance), and do they depend on device area (p. 4)?
- Q-4: Fig. 2c's "operating" region has log(I/E) falling with sqrt(E) at the noise floor. What defines its upper boundary (p. 4)?
- Q-5: Are the hBN devices of Fig. 4b described anywhere (fabrication, thickness, area, E_LC definition, temperature), and what are the hBN E_BD values of Fig. 4a (p. 7)?
- Q-6: Fig. 4b uses a literature band (ε = 2.1–3.2) for hBN but a measured ε_eff for LaOBr. Is this a like-for-like figure of merit (p. 7)?
- Q-7: Eq. (4) has t where the source model (Ref. [28]) has half the film thickness L; is l = 4.5 nm in the source's convention (p. 5)?
- Q-8: Text says Al2O3 has "ε ≈ 0.5", while Fig. 4a puts it near 8.5 (p. 6).
- Q-9: All electrical data were taken at 1.5 K; the hBN/oxide comparison data are presumably room-temperature. Is the temperature difference accounted for (pp. 7, 8)?
- Q-10: Ref. [5] and Ref. [8] are the same entry (p. 8). Ref. [15] measured ε ≈ 9 and E_BD ≈ 8 MV/cm; is that comparison in the paper (no)?
- Q-11: Is a statement of compatibility with vdW heterostructures supported by data beyond a graphene/LaOBr/evaporated-metal stack (p. 7)?
- Q-12: Fig. 1d flake thickness, and whether the three weak Raman peaks are above noise (p. 3).
