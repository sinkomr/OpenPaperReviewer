# Extraction

## 1. Bibliographic header

- **Title:** Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2
- **Authors (as printed):** Jocelyn L. Mendes-Antaya, Ye-Jin Kim, Jonathan M. Michelsen, Jessica Yu, Shoushou He, Xavier Roy, Hanzhe Liu, Scott K. Cushing
- **Server:** arXiv:2611.13363v1 (submitted 2026-11-09), https://arxiv.org/abs/2611.13363v1. 21 pages including Supplementary Information. Publicly available.
- **Notices:** abstract page opened in this run; v1 only, no withdrawal or correction notice, no ancillary files.

## 2. Abstract

"Van der Waals superatomic crystals represent an intriguing class of materials, exhibiting unique ultrafast electronic and structural responses arising from their hierarchical crystal structure. These materials bridge the properties of semiconductors, molecular solids, and nanocrystal arrays, hosting a range of many-body interactions that can be controlled with atomically precise structures. To establish the structure-function correlation, it is necessary to understand element-specific electronic states arising from complex superatomic unit cells. Here, we use transient XUV spectroscopy to individually probe the dynamics of photoexcited electrons and holes in Re6Se8Cl2 superatomic crystals. We simultaneously measure photodynamics at the Re O2 and Se M4,5 edges, enabling decomposition of excited-state dynamics into the contributions of electron, hole, band gap, and phonon dynamics occurring around Re and Se atoms. By correlating spectral features at the Re and Se edges, we infer the existence of flat conduction bands and identify hot hole transfer from Re to Se atoms. We observe phonon oscillations driven by hole-mediated displacive excitations. The measurements highlight that the photodynamics are dominated by charge transfer between metallic sites which drives phonon coupling in the nonequilibrium state. This work provides insights into the optoelectronic applications of superatomic crystals for future tuning of emergent material properties."

The arXiv listing's abstract is the same text (LaTeX formulae aside).

## 3. Figures, tables, equations

- **Fig. 1 (p.3):** a structure; b PDOS; c atom-projected bands (colour Se red, Re blue). Top of valence band at Γ is pale/reddish. Text (p.4): DFT indirect gap 1.2 eV, VBM at Γ, CBM at T.
- **Fig. 2 (p.5), Re O2:** a ΔOD(E,t), 40-49 eV, -0.1 to 1.9 ps, scale -5 to 13e-4; lines at ~44.9 (VB), 46.5 (BGR), 47.8 eV (CB). b experiment (solid) and BSE (dashed), 0.07 and 1.7 ps, offset normalized. At 0.07 ps experiment has a maximum near 45.0 eV where theory has a minimum (~44.8), and theory peaks near 44.0 eV (±0.1 eV). c BSE holes and electrons at four cutoffs. d trace "~44-45 eV", tau = 0.8 ± 0.2 ps. e Re-projected bands.
- **Fig. 3 (p.7), Se M4,5:** a ΔOD map, 55-62 eV, ±3e-4; b lineouts 0.07 and 2.3 ps with BSE; c BSE; d traces (read ±0.2e-4): 56.5 eV falls from ~2.1e-4 to ~1.0e-4 (tau 0.9±0.2 ps); 57.5 eV rises from ~0.3e-4 to ~1.0e-4 (0.7±0.3 ps); 59.3 eV goes from ~-2.4e-4 to ~-1.4e-4 (0.8±0.4 ps); e Se-projected bands.
- **Fig. 4 (p.9-10):** a trace at 45.9-46.3 eV with dashed sine; 70 fs steps; sine crests near 0.05, 0.60, 1.18, 1.72 ps (±0.03 ps). b FFT with peaks near 1.5, 3.6 (starred), 5.1, 6.1 THz. c schematic.
- **Fig. S1 (p.16):** crystal photograph.
- **Fig. S2 (p.17):** SVD component 1 (peaks ~45.2 and 46.3 eV; at 48.0 eV about -2.4e-4 at 0.07 ps and -1.5e-4 at 1.5 ps, ±0.2e-4; same shape at all delays), components 2+3 (~20 times smaller), reconstruction.
- **Fig. S3 (p.18):** ground-state reflectivity, BSE vs experiment, Re (a) and Se (b). In b the experiment has a maximum near 57.7 eV and falls to ~0.874 at 60 eV; theory stays ~0.892.
- **Figs. S4, S5 (p.19-20):** BSE with cutoffs E_h, E_e (1.5-3.1 eV).
- **Eqs. S1, S2 (p.19):** define cutoffs; the surrounding text defines "Ee" twice.

## 4. Methods (as stated)

- Samples: chemical vapour transport single crystals, ~1-3 mm (SI p.16). One "typical" crystal pictured; number of crystals measured not stated. Abstract, results and conclusion name one material, Re6Se8Cl2.
- Pump 400 nm, p-polarized, ~9 mJ/cm2, stated carrier density ~4.1e21 cm-3; 1 kHz laser; 35 fs, 800 nm source.
- Probe HHG in argon, 40-60 eV, 10 degrees grazing, Al filter, edge-pixel referencing.
- Analysis: SVD, three components; fits of kinetics (model not stated); FFT of one trace.
- DFT: Quantum ESPRESSO, PBE, a = b = c = 6.67 A, 16 atoms, 8x8x8 k-mesh. BSE: OCEAN, 2x2x2 screening mesh, epsilon 21.8, G scaling 0.7, 0.25 eV broadening.
- Unstated: number of scans, delay points and repeats; time zero and instrument response; energy calibration; uncertainty of spectra; fit functions; FFT window and baseline; pump spot, penetration depth, damage and heating checks; fluence dependence; sample temperature.

## 5. Supplementary material

Supplied within the PDF (Notes 1-4, Figs. S1-S5). No other item is referred to.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

A-05/F-01 (simultaneous element-resolved measurement and decomposition), B-07 (hole thermalization, little electron thermalization), D-01 (flat conduction bands), D-03 (hole transfer Re to Se), D-06 (charge transfer between metallic sites drives phonon coupling), E-01 (phonon oscillations), E-03 (cluster-twist assignment), E-05 (hole-mediated displacive excitation). Tier 2 each.

## 8. Open questions

- Q-1 (p.10): Does the Fig. 4a trace have a 270 fs period?
- Q-2 (p.5): Is there an energy shift, or only a change of relative amplitude, near 45-46 eV?
- Q-3 (p.8-9): Does the summed Se hole signal increase?
- Q-4 (p.9): Is the top of the valence band Re-rich or increasingly Se-rich? Both are said.
- Q-5 (p.6 and Fig. 2 caption): Is the late hole cutoff 2.0 or 1.5 eV?
- Q-6 (p.18): Does the BSE ground state agree at the Se edge?
- Q-7 (p.8): Does reference 36 concern Se 3d levels?
- Q-8 (p.16): How large is the pump-induced heating?
- Q-9 (p.3, 4): Re valence orbitals are written "6d".
- Q-10 (p.14): References 40 and 41 are listed but not cited.
- Q-11: No text addressed to a reviewer or AI system was found.
