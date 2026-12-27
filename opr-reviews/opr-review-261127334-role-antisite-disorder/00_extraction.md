# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Role of antisite disorder in dictating the Ising anisotropy and ferromagnetic ground state of NdGaSi
- **Authors and affiliations (as printed):** Anyesh Saraswati (1), Sourav Kanthal (1), Subhajit Nandy (2), Jhuma Sannigrahi (3), Matthias Gutmann (4), Nitesh Kumar (1, corresponding). (1) S. N. Bose National Centre for Basic Sciences, Kolkata, India; (2) Deutsches Elektronen-Synchrotron DESY, Hamburg, Germany; (3) School of Physical Sciences, Indian Institute of Technology Goa, India; (4) ISIS Neutron and Muon Source, Rutherford Appleton Laboratory, Didcot, UK.
- **Venue:** arXiv preprint, cond-mat.str-el.
- **Identifier:** arXiv:2611.27334
- **Version reviewed:** v1, dated 20 Nov 2026 (15 pages, 7 figures, 6 tables).
- **Public:** yes (arXiv).
- **Landing page check:** https://arxiv.org/abs/2611.27334v1 opened on 2026-12-12. Only v1 exists; comments field "15 pages, 7 figures"; no ancillary files; no withdrawal notice. No correction, expression of concern or retraction found.

## 2. Abstract (verbatim)

"Single-ion anisotropy and exchange interactions together set the magnetic ground state of rare-earth intermetallics, yet the role of chemical disorder on the ligand sublattice remains little explored. Here, we show that Ga/Si antisite disorder in NdGaSi stabilises the centrosymmetric I41/amd structure and raises the Nd3+ site symmetry to D2d, which forbids all m = ±2 Stevens operators in the crystalline electric field (CEF) Hamiltonian. Magnetization, specific heat, single-crystal neutron diffraction, and x-ray absorption spectroscopy establish the disordered structure and a collinear ferromagnetic order below TC ≈ 11 K with Ising anisotropy along c. A CEF analysis that fits the susceptibilities along both axes and the magnetic specific heat simultaneously yields a ground-state doublet that is ∼ 97% pure, in contrast to the strongly mixed ground state of the Al/Si-ordered NdAlSi (C2v site symmetry of Nd3+). We argue that this ground-state purity makes the ordered moment rigid against the modulation due to frustrated exchange, selecting a k = 0 ferromagnet in NdGaSi instead of the incommensurate ferrimagnet of NdAlSi. Antisite disorder, thus, acts as a handle on CEF ground-state purity and can, thereby, select between fundamentally different magnetic ground states."

(Sentences numbered Abs-1 to Abs-6 in the order above.)

## 3. Structure

| Section | Location | Contents |
|---|---|---|
| I. Introduction | pp. 1–2 | RAlX/RGaX background; NdGaSi FM vs NdAlSi INC FIM; outline of claims (D2d, EXAFS, SCND, 97% \|±7/2⟩ GS, rigidity argument). |
| II. Experimental methods | pp. 2–3 | Flux growth (crystals from earlier work [46]); LaGaSi and NdAlSi growth; XRD (Rigaku), EDS; SCND on SXD (ISIS), Jana2020; Nd L3 XAS at PETRA III P64, Athena/Artemis, FEFF6; VSM/PPMS magnetization; relaxation specific heat; custom Python CEF code (written with assistance of an AI model, "verified by the authors"). |
| III.A Magnetic and structural properties | p. 3 | M(B) at 2 K for NdGaSi and NdAlSi; FOMT at 7.9 T for B∥a; crystal structures and Nd point symmetries (D2d vs C2v). |
| III.B Single-crystal neutron diffraction | pp. 4–6 | (hk0) maps at 5 and 300 K; (0 -2 0) intensity vs T; disordered vs ordered nuclear model at 300 K (details in SI); representational analysis (Table I); I41/am'd' refinement (Table II, Fig. 2c,d). |
| III.C X-ray absorption spectroscopy | pp. 6–7 | XANES edge position; EXAFS k- and R-space; fits (Table III): bond-length spread 0.22 Å (NdAlSi) vs 0.045 Å (NdGaSi), larger Debye–Waller factors in NdGaSi. |
| IV.A CEF analysis | pp. 7–9 | Stevens formalism; D2d Hamiltonian with B6m fixed to 0; susceptibility (Eq. 2–3), Schottky (Eq. 4), Wang formula for starting B20 (Eq. 5); simultaneous fit; Table IV parameters; Table V levels/eigenvectors; M(B) at 15 K check (Eq. 6–7); second sample (SI). |
| IV.B Discussion | pp. 10–12 | Comparison with NdAlSi C2v parameters (Table VI, from [50]); perturbative admixture argument (Eq. 9, Fig. 6); moments and g-ratios; 4f charge density (Eq. 10, Fig. 7); rigidity argument for FM vs INC; DMI argument. |
| V. Conclusion | p. 12 | Summary of claims; generalisation to other rare-earth families. |
| References | pp. 13–15 | 91 references. |

## 4. Figures, tables, equations

- **Fig. 1a:** M(B) at 2 K, NdGaSi and NdAlSi, B∥c and B∥a. Supports easy-axis/saturation (2.9 µB) and FOMT at 7.9 T claims.
- **Fig. 1b:** unit cells I41md (NdAlSi) and I41/amd (NdGaSi). Illustration.
- **Fig. 1c:** Nd coordination with D2d and C2v symmetry elements. Illustration of site-symmetry claim.
- **Table I:** 14 magnetic space groups from representational analysis for k = 0, with allowed moment components. Supports choice of I41/am'd'.
- **Table II:** 5 K magnetic refinement: ma = mb = 0, mc = 3.031 µB (no uncertainty), GoF 6.27, Rall 8.93, wRall 22.51, Rmag 13.42.
- **Fig. 2a:** SCND (hk0) intensity maps at 5 and 300 K. Supports k = 0 / no satellites.
- **Fig. 2b:** integrated intensity of (0 -2 0) vs T (4–16 K), arbitrary units. Supports onset at TC.
- **Fig. 2c:** Fcalc vs Fobs at 5 K, arbitrary units, all reflections. Refinement quality.
- **Fig. 2d:** schematic of collinear FM structure.
- **Fig. 3a:** Nd L3 XANES with first-derivative inset (edge ≈ 6.211 keV both compounds).
- **Fig. 3b,c:** EXAFS k²χ(k) and |χ(R)|. NdAlSi stronger oscillations and first-shell peak.
- **Fig. 3d:** R-space fits with individual paths and local-environment schematics.
- **Table III:** EXAFS fit parameters (R, N fixed, σ²) for five paths in each compound.
- **Fig. 4a:** Cp(T) of NdGaSi and LaGaSi to ~280 K.
- **Fig. 4b:** (χ − χ0)⁻¹ vs T for B∥a and B∥c (B = 0.02 T, FC), with "CEF fit" lines. Central to CEF fit.
- **Fig. 4c:** Cm(T) with Schottky fit (Eq. 4); inset Sm(T) reaching R ln 2 and R ln 10.
- **Fig. 4d:** M(B) at 15 K, B∥c and B∥a, with CEF calculation (Eq. 6–7). "Independent validation".
- **Fig. 4e:** level scheme 0, 16.16, 32.96, 63.24, 83.9 K.
- **Table IV:** B20 = −0.775 K, B40 = 0.015 K, B44 = 0.058 K, λc = 1.539 mol/emu, λab = 1.113 mol/emu. No uncertainties; χ0 values not given.
- **Table V:** eigenvalues and eigenvectors (GS −0.987|−7/2⟩ + 0.163|1/2⟩ − 0.037|9/2⟩ and partner).
- **Fig. 5:** schematic: allowed/forbidden terms; pie charts 97.4%/2.6% (NdGaSi) vs 76/15.5/4.7/3.6% (NdAlSi).
- **Fig. 6:** coupling V vs gap Δ for |M⟩ states to GS in both compounds.
- **Table VI:** NdGaSi vs NdAlSi CEF parameters (NdAlSi from [50]).
- **Fig. 7:** 4f charge density of the GS doublet for both compounds; ac and ab cross sections.
- **Eq. 1:** general Stevens Hamiltonian. **Eq. (unnumbered) H_CEF^D2d.** **Eq. 2:** single-ion susceptibility (Curie + Van Vleck). **Eq. 3:** molecular-field correction with χ0. **Eq. 4:** Schottky heat capacity. **Eq. 5:** θa − θc = (3/10)B20(2J−1)(2J+3) (starting B20 = −0.72 K). **Eq. 6–7:** magnetization with mean field. **Eq. 8:** C2v Hamiltonian. **Eq. 9:** first-order admixture amplitude V/Δ. **Eq. 10:** 4f angular charge density.

## 5. Methods summary

- **Samples:** NdGaSi single crystals by Ga self-flux, from earlier work [46]; LaGaSi by Ga flux [40]; NdAlSi by Al flux [20]. Number of crystals used per measurement not stated except: one SCND crystal (3×3×3 mm³, ~150 mg); CEF fit repeated on "Sample 2" (results in SI only). Composition by EDS stated as performed; results not given in main text. Crystal masses and orientation accuracy for magnetization not stated.
- **XRD:** Rigaku SmartLab, Cu Kα, single crystal and powdered crystals; Jana2020. Results referred to [36, 46]; not shown here.
- **SCND:** SXD, ISIS, TOF Laue; 5–300 K; multiple orientations; SXD2001 reduction; I > 3σ(I); Jana2020; isotropic Becker–Coppens extinction. Number of reflections, number of refined parameters, and uncertainty on the moment not stated. 300 K comparison of ordered vs disordered model in SI only.
- **XAS:** PETRA III P64, transmission, room temperature, pellets (9 mm, 1 mm thick); Si(111); Athena/Artemis; FEFF6 paths from XRD structures; k range 2–10 Å⁻¹; coordination numbers fixed. R-fitting range, S0², ΔE0, R-factor, number of independent points and number of variables not stated. No Nd valence reference standard mentioned.
- **Magnetization:** PPMS VSM; χ(T) FC at 0.02 T; M(B) at 2 K and 15 K to 9 T. Demagnetisation correction not mentioned.
- **Specific heat:** PPMS relaxation; LaGaSi used as phonon reference without stated mass/Debye scaling.
- **CEF fit:** custom Python; simultaneous fit of χc(T), χa(T) (Eq. 3) and Cm(T) (Eq. 4) above TC; B60 and B64 fixed at zero; free parameters B20, B40, B44, λc, λab, χ0 (per axis or common not stated). Fit temperature range, weights, cost function, uncertainties and goodness of fit not stated. Uniqueness argument "as detailed in [58]" (SI).
- **Statistics:** no uncertainties on any CEF parameter, on mc, on TC, or on the M(B) saturation value.

## 6. Supplementary material

Not supplied; arXiv lists no ancillary files. Items the main text refers to that are missing:
- SI: χ(T) anomaly / Fig. S2(a) (susceptibility along both axes, anisotropy).
- SI: 300 K neutron refinement comparing disordered (I41/amd) and ordered (I41md) models.
- SI: details excluding parameter sets that fit one observable but not the other ("as detailed in [58]").
- SI: Sample 2 CEF fit.
- SI Sec. S6: derivation of the charge-density expression.

## 7. Data and code availability

No data or code availability statement. The CEF code is described as custom Python (Jupyter) written "with the assistance of Claude Opus 5.5 (Anthropic)" and "verified by the authors"; it is not released.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Ga/Si antisite disorder stabilises centrosymmetric I41/amd (Nd at D2d) | Abstract; Sec. III.A–C | 2 |
| H2 | D2d forbids all m = ±2 Stevens operators | Abstract; Sec. III.A, IV | 1 |
| H3 | Collinear FM order below TC ≈ 11 K, k = 0, moments along c | Abstract; Sec. III.B | 2 |
| H4 | Ising anisotropy along c | Abstract; Sec. III.A, IV.B | 1 |
| H5 | EXAFS resolves distinct Nd–Al and Nd–Si distances in NdAlSi but a single narrow Ga/Si distribution in NdGaSi | Intro; Sec. III.C | 2 |
| H6 | Simultaneous CEF fit of χa, χc and Cm yields a GS doublet ~97% pure \|±7/2⟩ | Abstract; Sec. IV.A–B | 2 |
| H7 | NdAlSi GS strongly mixed (≈76% \|±9/2⟩), contrast due to C2v vs D2d | Abstract; Sec. IV.B | 2 |
| H8 | GS purity makes the moment rigid against modulation, selecting a k = 0 FM over INC FIM | Abstract; Sec. IV.B; Conclusion | 3 |
| H9 | Antisite disorder acts as a handle on CEF GS purity and can select between magnetic ground states (generality) | Abstract; Conclusion | 3 |

## 9. Open questions

- Q-1: The SCND ordered moment (3.031 µB, Table II) and the M(B) saturation (2.9 µB, Fig. 1a) both exceed the moment of the fitted GS doublet (mc ≈ 2.46 µB, Sec. IV.B). Can the fitted CEF scheme account for the measured moment? The paper attributes the gap to "the point-charge model", but the fit does not use a point-charge model.
- Q-2: Do the parameters in Table IV reproduce the anisotropy shown in Fig. 4b at high temperature (≈ 50% difference in (χ−χ0)⁻¹ at 300 K), given that all CEF levels lie below ≈ 84 K?
- Q-3: No uncertainty is given on any CEF parameter, on mc, or on the EXAFS fit quality; what are they?
- Q-4: Were χ0 values common or axis-specific, and what were they? What temperature range and weighting were used in the fit?
- Q-5: How sensitive is the GS composition to fixing B60 = B64 = 0? Would a fit with sixth-order terms free give a different GS (e.g. \|±9/2⟩-dominant)?
- Q-6: Ga/Si disorder is random at each Nd site: each Nd sees a lower-than-D2d local environment (Ga and Si are not isoelectronic). Is the average D2d symmetry the right description of the single-ion CEF, or should a distribution of local CEFs with m = ±2 terms be expected?
- Q-7: The EXAFS model for NdGaSi uses four independent Ga/Si paths with N = 4,4,2,2, but the I41/amd model has only two Nd–(8e) distances (8 + 4). Ga/Si1 (3.208 ± 0.005 Å) and Ga/Si2 (3.163 ± 0.007 Å) differ by ~5σ. Is the fit consistent with D2d? What were the R range, number of independent points and variables?
- Q-8: Is the XANES "Nd3+" assignment referenced to a standard, or only a comparison between two samples?
- Q-9: How was the LaGaSi phonon reference scaled (mass/Debye temperature)? Fig. 4a shows LaGaSi above NdGaSi at ~100–250 K.
- Q-10: Fig. 4d shows the CEF calculation below the B∥c data at high field at 15 K; is that "good agreement"?
- Q-11: The SCND uniqueness: were AFM k = 0 models (e.g. Γ2−) and canted models quantitatively compared (R values)? GoF = 6.27 and wRall = 22.51 are high.
- Q-12: The causal step "purity → rigidity → k = 0 FM" is argued, not computed; could different exchange (band structure, lattice constants, Nd–Nd distance) alone explain FM vs INC FIM?
- Q-13: The NdAlSi comparison uses CEF parameters from INS on polycrystals [50]; the NdGaSi parameters come from bulk fits without spectroscopy. Are the two schemes comparable in reliability?
- Q-14: The methods state the CEF code was written with AI assistance and "verified by the authors". This is a disclosure, not an instruction to a reviewer; no text addressed to a reviewer or AI system was found.

## 10. Summary

The paper compares NdGaSi, where Ga and Si randomly share one crystallographic site, with NdAlSi, where Al and Si are ordered. It reports that the disorder gives NdGaSi a centrosymmetric structure with a more symmetric (D2d) Nd site, supported by neutron diffraction and EXAFS. Neutron diffraction, magnetization and specific heat show ferromagnetic order below about 11 K with moments along c. A crystal-field model fitted to susceptibility and specific heat gives a ground state that is about 97% |±7/2⟩, much purer than NdAlSi's. The authors argue this purity makes the Nd moment rigid, which favours simple ferromagnetism over the incommensurate ferrimagnetism of NdAlSi, and propose antisite disorder as a way to select magnetic ground states.
