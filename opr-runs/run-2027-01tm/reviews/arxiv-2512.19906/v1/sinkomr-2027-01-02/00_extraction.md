# Phase 0: extraction

## 1. Bibliographic header

- Title: Topological character of the antiferromagnetic EuMg2Bi2
- Authors as printed: Mazharul Islam Mondal, Issam Mahraj, Milo Sprague, Sabin Regmi, Xiaxin Ding, Firoza Kabir, Himanshu Sheokand, Krzysztof Gofryk, Dariusz Kaczorowski, Andrzej Ptok, Madhab Neupane
- Server and identifier: arXiv:2512.19906v1 [cond-mat.mtrl-sci], submitted 22 Dec 2025 (dated 24 Dec 2025 in the PDF). Publicly available.
- Notices: the arXiv abstract page, fetched 2027-01-02, shows only v1 and no withdrawal or correction notice and no ancillary files. No journal reference is listed.

## 2. Abstract (verbatim from the PDF)

"Antiferromagnetic EuM2 Pn2 compounds, where M is a metal element and Pn is a pnictogen element, have been recognized as candidates for realizing a topologically nontrivial electronic structure. In this paper, we focus on EuMg2 Bi2, whose topological nature still remains unclear. We present a comprehensive study based on several experimental and theoretical techniques. Magnetic susceptibility, electrical resistivity, and specific heat capacity measurements confirm the existence of an antiferromagnetic ordering. The electronic band structure was investigated by high-resolution angle-resolved photoemission spectroscopy (ARPES), supported by ab initio calculations. ARPES measurement reveals that the electronic structure of this system is dominated by linearly dispersive hole-like bands near the Fermi level. Theoretical analyses of the electronic band structure indicates that EuMg2 Bi2 is a strong topological insulator, which should be reflected in the presence of a metallic surface state. We also theoretically examine the magnetic-field-induced anomalous Hall conductivity, confirming previously reported observations."

The arXiv listing abstract is the same apart from TeX markup.

## 3. Figures, tables, equations

Page numbers are PDF pages.

- Fig. 1 (p. 3): structure, Brillouin zone, phonon dispersion and DOS. No imaginary modes; gap from about 3 to 5 THz.
- Table I (p. 2): Gamma-point optical phonons; 2.234 THz Eu and 6.259 THz Eg are listed with activity "–".
- Fig. 2 (p. 3): optical mode eigenvectors.
- Eq. 1 (p. 4): Gamma_acoustic = A2u + Eu; Gamma_optic = 2A1g + 2A2u + 2Eu + 2Eg.
- Fig. 3a (p. 4): Cp against T. Legend "H = 8 T" and "H = 0 T"; caption says 9 T. Zero-field peak Cp = 6.3 ± 0.3 J/(mol K) at 6.6 ± 0.2 K; about 8.4 J/(mol K) at 14 K (read from 350 dpi crop). Inset chi at 0.5 T: 0.385 ± 0.01 emu/mol at 6.7 K, 0.19 ± 0.01 at 14 K; at 9 T: 0.133 ± 0.01 at 2 K.
- Fig. 3b (p. 4): in-plane resistivity 94.8 ± 0.5 uOhm cm at 2 K, 95.5 at 7 K, 148 ± 2 at 300 K; monotonic above TN.
- Fig. 4a (p. 4): core levels. Mg 2p near -51 eV, Bi 5d near -26 and -23 eV, a broad feature near -35 eV labelled "Eu 5s", Eu 4f peak at -0.85 ± 0.3 eV.
- Fig. 4b (p. 4): bands with SOC, f in core (blue) and valence (pink); pink f-derived flat bands between about -1.5 and -2.1 eV; bands nearly touch at Gamma at E = 0.
- Fig. 5 (p. 5): experimental (60 eV, 10 K) and calculated constant-energy maps. Experimental Fermi ring radius about 0.12 1/Å; calculated map at E_F is a point.
- Fig. 6 (p. 6): ARPES cuts at 60, 64, 68, 76 eV; calculated spectral function (g); schematic (h). Dashed guide lines drawn by hand on c, f, g.
- Fig. 7 (p. 6): orbital-projected bands, panels labelled "w/ SOC" (gap about 0.32 eV) and "w/o SOC" (gap about 13 meV in inset, Bi p weight at the conduction-band bottom).
- Fig. 8 (p. 7): Wannier charge centres on six planes. Panel (b) shows more than 20 separate tracks.
- Eq. 2 (p. 8): AHC as a Berry-curvature integral.
- Fig. 9 (p. 8): calculated surface spectral function; Dirac-like branches from about -12 meV.
- Fig. 10 (p. 8): calculated AHC against energy for fields 0 to 4 T. The 0 T curve is zero near E_F and rises to about +14 1/(Ohm cm) near +0.85 eV. At 4 T: about 65 at E_F, a peak of about 145 near -0.08 eV.
- Fig. S1 (p. 12): bands without (a) and with (b) SOC. (a) gap about 0.3 eV; (b) bands nearly touch.
- Fig. S2 (p. 12): bands with moments along a and c: nearly identical.
- Fig. S3 (p. 13): (100)-surface ARPES at 84 and 98 eV. Overlaid box spans ±0.40 1/Å along k_x (labelled K) and about ±0.63 along k_y (labelled A). Features repeat every about 0.8 1/Å along k_x.
- Fig. S4 (p. 14): LH and LV spectra along "A-Gamma-A" at 84 eV; LV strongly suppressed.
- Fig. S5 (p. 14): circular-polarization spectra at 98 eV; repeated Gamma points at 0 and ±0.8 1/Å along k_x in panels labelled K-Gamma-K.

## 4. Methods

- Samples: "Single crystals of EuMg2 Bi2 were grown using the Sn flux method" (p. 2). No batch, number of crystals, or sample identifiers are given anywhere.
- XRD: Kuma KM4 four-circle diffractometer (p. 2); results section says "powder x-ray diffraction" (p. 3). EDX is named; no result is shown.
- Transport, heat capacity, susceptibility: Quantum Design PPMS, 9 T. No field direction for Cp or chi.
- ARPES: SSRL 5-2, DA30L, about 10 K, energy resolution better than 20 meV, angle better than 0.2 degrees, pressure better than 1e-11 Torr. No spot size, polarization geometry or inner potential.
- DFT: VASP, PAW, PBE, DFT+U (U = 5 eV, J = 0.75 eV), 350 eV cutoff, 12x12x4 k-grid for relaxation; Wannier tight-binding models with f in core (26 bands) and in valence (66 bands); surface Green's function (WannierTools); phonons by Parlinski-Li-Kawazoe, 3x3x2 supercell.
- Not stated: which model and magnetic configuration Figs. 8, 9 and 10 use; moment direction in Fig. 8; surface termination; size of the Zeeman-like on-site term for each field; k-mesh for AHC; uncertainties on any measured or derived value.

## 5. Supplementary material

The PDF contains the Supplemental Material (Figs. S1 to S5, Secs. S1 to S3). Nothing referred to is missing. Ref. 52 still reads "[URL will be inserted by publisher]".

## 6. Data and code availability

No statement.

## 7. Headline claims

| Claim (location) | Tier |
|---|---|
| AF order at TN = 6.7 K confirmed by chi, rho, Cp (abstract) | 1 |
| Linearly dispersive hole-like bands near E_F (abstract, summary) | 1 |
| ARPES observations reproduced by theory (summary) | 2 |
| Experimental E_F shifted about 0.1 eV from theory (p. 7, summary) | 2 |
| EuMg2Bi2 is a strong topological insulator (title, abstract, Sec. V, summary) | 2 |
| Metallic surface states on any surface (abstract, summary) | 2 |
| Field-induced AHC confirming previous observations (abstract) | 2 |
| AHC can be associated with field-induced band spin splitting (summary) | 2 |

## 8. Open questions

- Q-1: Does the chi at 9 T agree with the stated 7 uB saturation? (p. 4, 5)
- Q-2: Is the Cp magnitude consistent with S = 7/2 magnetic entropy? (p. 4)
- Q-3: Was the high-field Cp taken at 8 T or 9 T? (p. 4)
- Q-4: Why does the resistivity differ from other reports, including Ref. 21? (p. 4)
- Q-5: Are the Fig. 7 SOC labels the right way round, given Fig. S1? (p. 6, 12)
- Q-6: Are the A and K labels in Figs. S3 to S5 interchanged? (p. 13, 14)
- Q-7: Which structure and magnetic state give Fig. 8, and is Z2 defined for it? (p. 7)
- Q-8: Does a hybrid functional keep the band inversion? (p. 7)
- Q-9: Why is the AHC not zero at all energies at 0 T? (p. 8)
- Q-10: What splitting was put in for 4 T? (p. 8)
- Q-11: Does Ref. 42 contain an AHC calculation? (p. 8)
- Q-12: Does the Bi p SOC of 165 meV agree with the atomic value? (p. 7)
- Q-13: Does LV suppression mean odd or even orbitals? (p. 14)
- Q-14: Lattice parameters: powder or single-crystal XRD, and new or from literature? (p. 2, 3)

No text addressed to a reviewer or an AI system was found.
