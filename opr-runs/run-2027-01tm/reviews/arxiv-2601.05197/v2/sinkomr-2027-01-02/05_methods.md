# Phase 5: Methods deep-dive

## Topic 1: kz assignment in SX-ARPES

**What the paper does.** Uses Eqs. A1, A2 with V0 = 11.3 and 12.9 eV fitted to α minima (p. 25). Figs. 7 and 9 are labelled with Γ planes. Figs. 8(a–g) use 350 eV for both samples.

**What standard practice requires.** Compare samples and calculations at the same reduced kz; allow for kz broadening [C-007].

**Assessment.** Gap. Periodicity analysis and V0 fits are well shown (Fig. 7). But 350 eV is near a Z plane for x = 0 (21.48 in units of 2π/c) and a Γ plane for x = 0.18 (20.96), so Figs. 8(a–g) are not like for like, and Fig. 8(a) is compared with kz = 0 DFT. Fig. 9(k,l) is matched. The c value used for x = 0 is not stated; the reviewer took 13.86 Å [C-005], which reproduces the Fig. 7 markers.

**Claims affected.** C-04, C-05, C-07, C-01.

**What would close it.** x = 0 data at a Γ-plane energy (333, 366 or 600 eV) in Fig. 8, and a statement of kz for each panel.

## Topic 2: Band-shift extraction and processing

**What the paper does.** EDC maxima (Fig. 8g,j); 2D curvature, kx symmetrization and overlay (Fig. 9k,l).

**What standard practice requires.** Fitted positions with uncertainties, on more than one band (reviewer's judgement, unverified).

**Assessment.** Gap: no uncertainty; shift values 0.15, 0.20 and 0.23 eV from three methods agree on the order of 0.2 eV. Curvature parameters are not given; raw intensity is shown for the x = 0.18 data (Fig. 9a,d).

**Claims affected.** C-01, C-05, C-06.

**What would close it.** MDC fits of δ and β at matched kz, with a shift and its uncertainty.

## Topic 3: Samples and confounds

**What the paper does.** EDX and XRD (p. 5); one composition of each; x = 0 reused from earlier work.

**What standard practice requires.** Number of crystals and cleaves; confounds separated (reviewer's judgement).

**Assessment.** Gap: numbers of crystals and cleaves not stated; x = 0.18 differs from x = 0 in Te content and low-temperature structure as well as Nb. The Te deficiency acts against a hole-doping shift. The average structure is centrosymmetric (P21/m), unlike the Td model used.

**Claims affected.** A-02, C-01.

**What would close it.** Sample counts; a 1T' calculation or a second Nb content.

## Topic 4: Calculations

**What the paper does.** PBE+SOC bulk (Td, kz = 0 contours), KKR-LSDA surface, rigid Fermi-level shift for Nb (pp. 5–7).

**What standard practice requires.** Functional and U choice tested against data [C-004].

**Assessment.** Sound for qualitative orbital and symmetry analysis; gap in that no U is used or discussed, and the "10×10×1" mesh for Fermi surface cuts looks too coarse for the plotted contours (possibly a misprint).

**Claims affected.** B-02, C-04.

**What would close it.** A DFT+U comparison at kz = 0 and π/c; the actual mesh.

## Topic 5: Alkali deposition and UV-ARPES

**What the paper does.** About 1 ML Rb at 60 K, He lamp (p. 5); Fig. 10.

**What standard practice requires.** Coverage series; light source and polarization stated consistently (reviewer's judgement).

**Assessment.** Direction of shift sound; gap: one coverage; "p-polarized" is not supported for a He lamp; caption temperature (≈50 K) differs from methods (60 K). Fig. 10(d) is labelled kx = −0.26 Å⁻¹ while the text and caption say ky.

**Claims affected.** E-01, E-03, E-04.

**What would close it.** Correct labels; a coverage series.

## Topic 6: Transport

**What the paper does.** Four-probe R(T), Hall and MR on one crystal of each composition (Fig. 11).

**What standard practice requires.** Resistivity from defined geometry for anisotropy (reviewer's judgement).

**Assessment.** Transition, Hall sign and MR are clearly plotted. The anisotropy numbers and the concluding statement disagree with the plot. The appendix also calls Fig. 11(b) "Fig. 1(b)", writes "x = 0 and 0.2", and gives Hall "resistivity" in mOhm.

**Claims affected.** F-01, F-02.

**What would close it.** Corrected ratios with contact geometry and dimensions.

## Topic 7: Availability

**What the paper does.** Cites a Zenodo archive [88] [C-008].

**What standard practice requires.** Data in a repository with an identifier.

**Assessment.** Sound, on an unverified record (C-008, metadata only): it lists one 404.7 MB archive. Its contents were not examined (download refused, HTTP 429).

**Claims affected.** none.

**What would close it.** Nothing further needed for availability.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | complies | Topic 7 |
| P-2 | Uncertainties on headline values | departs | C-01, Topic 2 |
| P-3 | kz, EF, V0 calibration described | not enough detail to tell | Topic 1 (EF referencing unstated) |
| P-4 | Like-for-like x = 0 comparison | departs | C-04, C-05 |
| P-5 | Confounds tested | departs | Topic 3 |
| P-6 | Processing described, raw shown | not enough detail to tell | Topic 2 |
| P-7 | Conclusions no stronger than results | departs | F-02, D-05 |
| P-8 | Independent lines for the shift | complies | C-01 |
| P-9 | Internal consistency of values | departs | A-02, D-02, E-04 |
| P-10 | Ratios recomputable from figures | departs | F-01 |
| P-11 | Number of crystals and cleaves | departs | Topic 3 |
| P-12 | Matched kz comparisons | departs | Topic 1; complies in Fig. 9(k,l) |
| P-13 | Shift on more than one band or point | complies | C-01, Topic 2 |
| P-14 | Light polarization consistent with source | departs | E-03 |
| P-15 | Anisotropy tied to geometry | departs | F-01, Topic 6 |
| P-16 | DFT approximation matches comparison | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
