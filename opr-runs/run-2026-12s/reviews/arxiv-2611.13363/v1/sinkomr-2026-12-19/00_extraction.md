# Phase 0: Extraction

Page numbers are the page numbers printed on the PDF pages (the file has 21 pages: main text pp. 1–14, Supplementary Information pp. 15–21). The paper file was `paper.pdf` from https://arxiv.org/pdf/2611.13363v1, converted with `pdftotext -layout`. Figures were viewed as the embedded images (extracted with `pdfimages`) and enlarged crops; values read off plots are given with the reading uncertainty the axis allows.

## 1. Bibliographic header

- Title: "Ultrafast Hole Transport and Electron Localization in Superatomic Re6Se8Cl2"
- Authors as printed: Jocelyn L. Mendes-Antaya, Ye-Jin Kim, Jonathan M. Michelsen, Jessica Yu, Shoushou He, Xavier Roy, Hanzhe Liu*, Scott K. Cushing* (*correspondence).
- Venue: arXiv preprint, cond-mat.mtrl-sci, arXiv:2611.13363v1, submitted 9 Nov 2026 (version reviewed: v1; the only version listed on 19 Dec 2026).
- Public: yes (arXiv, PDF free).
- Landing page (https://arxiv.org/abs/2611.13363v1, opened 2026-12-19): no correction, expression of concern or retraction notice; comments field "21 pages, 9 figures"; no ancillary files link; no journal reference or DOI of a published version listed.

## 2. Abstract (verbatim; the arXiv listing abstract is the same text)

"Van der Waals superatomic crystals represent an intriguing class of materials, exhibiting unique ultrafast electronic and structural responses arising from their hierarchical crystal structure. These materials bridge the properties of semiconductors, molecular solids, and nanocrystal arrays, hosting a range of many-body interactions that can be controlled with atomically precise structures. To establish the structure-function correlation, it is necessary to understand element-specific electronic states arising from complex superatomic unit cells. Here, we use transient XUV spectroscopy to individually probe the dynamics of photoexcited electrons and holes in Re6Se8Cl2 superatomic crystals. We simultaneously measure photodynamics at the Re O2 and Se M4,5 edges, enabling decomposition of excited-state dynamics into the contributions of electron, hole, band gap, and phonon dynamics occurring around Re and Se atoms. By correlating spectral features at the Re and Se edges, we infer the existence of flat conduction bands and identify hot hole transfer from Re to Se atoms. We observe phonon oscillations driven by hole-mediated displacive excitations. The measurements highlight that the photodynamics are dominated by charge transfer between metallic sites which drives phonon coupling in the nonequilibrium state. This work provides insights into the optoelectronic applications of superatomic crystals for future tuning of emergent material properties."

## 3. Figures, tables and equations

**Fig. 1 (p. 3).** Crystal structure (a), DFT PDOS (b), atom-projected DFT band structure (c) of Re6Se8Cl2.
- PBE band gap: "indirect band gap (Eg) of 1.2 eV" (text p. 4); VBM at Γ, CBM at T (text p. 4). Read off Fig. 1c: VBM ≈ −0.75 eV and CBM ≈ +0.4 eV relative to E_F (±0.05 eV) → gap ≈ 1.15 eV, consistent with the text.
- The text says the gap is "similar to measured and reported values" (p. 4, citing [5]). Reference [17] (opened in this run) gives an indirect gap of 1.6 eV for this material.
- Re 5p core level shown ≈ −43 eV and Se 3d ≈ −48 eV (Fig. 1b, ±1 eV).

**Excitation (text p. 4, SI Note 2 p. 16).** 3.1 eV (400 nm), ~9 mJ/cm², "excited carrier density of ~4.1 × 10^21 cm^-3" (cited SI ref. 6); p-polarised pump; probe at 10° grazing incidence (80° from normal), s-polarised XUV from HHG in argon, 40–60 eV, 1 kHz.

**Fig. 2 (p. 5).** Re O2 edge. (a) ΔOD map, 40–49 eV, delay −0.1 to ≈1.85 ps; features labelled VB (≈44.9 eV), BGR (≈46.5 eV), CB (≈47.8 eV). (b) Lineouts at 0.07 and 1.7 ps with BSE theory (dashed). (c) BSE hole-only and electron-only spectra for cutoffs 3.1/2.5/2.0/1.5 eV. (d) Kinetic trace averaged over ~44–45 eV with fit, τ = 0.8 ± 0.2 ps (printed). (e) Re-projected band structure with pump arrows.
- Text p. 6–7: "The spectral shift associated with hole thermalization in the VBs occurs on a timescale of 0.8 ± 0.2 ps, with an energy shift of ~0.4 eV (Fig. 2d)."
- Read from Fig. 2b (crop at 300 dpi equivalent, ±0.1 eV): experiment at 0.07 ps has peaks at ≈44.9 and ≈46.1 eV; at 1.7 ps one peak at ≈46.3 eV with a shoulder near 45 eV; negative dip at ≈48.0 eV. BSE (dashed) at 0.07 ps has a peak at ≈44.0 eV, a minimum at ≈44.9 eV and a peak at ≈45.9 eV; BSE at 1.7 ps has a peak at ≈45.9 eV.
- Cutoffs used (caption, p. 5): 0.07 ps: electrons 2.0 eV above VBM, holes 3.1 eV below CBM; 1.7 ps: electrons 2.0 eV, holes 1.5 eV. Text (p. 6): "This lineout was modeled with a state-blocking Ee and Eh of 2.0 eV" for 1.7 ps.
- Fig. 2d: ΔOD rises to ≈9 × 10^-4 within ≈0.15 ps and decays to a plateau of ≈2.7 × 10^-4 (fit), data scatter about ±1 × 10^-4; trace ends at ≈1.85 ps; fit function not stated.

**Fig. 3 (p. 7).** Se M4,5 edge. (a) ΔOD map, 55–62 eV, to ≈2.7 ps. (b) Lineouts at 0.07 and 2.3 ps with BSE (dashed). (c) BSE hole/electron cutoff series. (d) Kinetic traces. (e) Se-projected band structure.
- Fig. 3d printed time constants: hole 5/2 (56.5 eV) τ = 0.9 ± 0.2 ps (decay from ≈2.1 × 10^-4 to a plateau ≈1 × 10^-4); hole 3/2 (57.5 eV) τ = 0.7 ± 0.3 ps (rise from ≈0.2 × 10^-4 to ≈1 × 10^-4); electron 3/2 (59.3 eV) τ = 0.8 ± 0.4 ps (from ≈ −2.5 × 10^-4 to ≈ −1.3 × 10^-4). Reading uncertainty ≈ ±0.3 × 10^-4.
- Text p. 8: "two transient decreases in absorption are present at ~58.1 eV and ~59.3 eV"; "reduced absorption at ~58.1 eV disappears" at later delay. In Fig. 3b (0.07 ps) the curve has a local minimum near 57.9 eV and a local maximum near 58.3 eV (±0.1 eV); BSE (dashed) has no feature there.
- Cutoffs (p. 8): 0.07 ps: electrons 3.1 eV, holes 2.5 eV; 2.3 ps: electrons 3.1 eV, holes 1.5 eV. Text p. 9: BSE "requires 0.6 eV higher hole cutoff energies on Re sites than Se sites".
- Text p. 8: Se 3d spin–orbit spacing "~1 eV".
- Text p. 9: "a spectral crossing appears at the Se edge from ~57–58 eV (Fig. 3a), where the initial electron spectral weight (blue) after photoexcitation is transferred to holes (yellow) at later times."

**Fig. 4 (p. 10).** (a) Kinetic trace averaged over ~45.9–46.3 eV with a sine fit (dashed red); "oscillation period is measured to be 270 fs, which corresponds to 3.6 THz". (b) FFT with the highest peak marked 3.6 THz. (c) Schematic.
- Read from Fig. 4a (enlarged crop, axis 0 → 0.5 ps = 332 px, reading ±0.03 ps): sampling step ≈ 0.07 ps; data maxima at ≈0.21, 0.63, 1.19, 1.69 ps and minima at ≈0.35, 0.91–0.98, 1.54 ps; the plotted red fit (extrema located from the red pixels of the 300-dpi-equivalent image, ±0.02 ps) has maxima at ≈0.05, 0.59, 1.17, 1.73 ps and minima at ≈0.36, 0.88, 1.40 ps, i.e. a period of ≈0.55 ± 0.03 ps (≈1.8 THz), about twice the stated 270 fs. Trace spans −0.45 to ≈1.9 ps. Oscillation peak-to-peak ≈ 3 × 10^-4 on a step of ≈ 9 × 10^-4.
- Read from Fig. 4b: points spaced ≈0.5 THz apart; highest point at ≈3.5 THz; other peaks of comparable height at ≈1.5, 5.1 and 6.1 THz (about 0.5–0.9 of the highest by eye); no noise floor, window, zero-padding or error given.
- Text p. 10: "oscillation has a cosine character at t0 that suggests ... displacive excitation of coherent phonons (DECP) rather than impulsive stimulated Raman scattering (ISRS)"; "this coherent oscillation is only present in the positive absorption signal at the Re O2 edge, suggesting that DECP is hole-mediated"; mode "fall within the frequency range of 1.69–5.25 THz" (citing [18]).

**SI Fig. S1 (p. 16).** Photograph of a mm-size crystal.
**SI Fig. S2 (p. 17).** SVD at Re O2 edge. (a) Component 1 at 0.07, 0.35, 0.90, 1.5 ps: same spectral shape at every delay, amplitude falling (peak at ≈46.3 eV: ≈11, 9.8, 9, 6.8 × 10^-4; peak at ≈45.2 eV: ≈9.5, 8.4, 7.8, 5.8 × 10^-4; ratio ≈0.85 at all four, ±0.03). (b) Components 2+3 "weighted average" (weights not given), amplitude ≈ 5 × 10^-5, dispersive with + at ≈44.7 eV and − at ≈46.5 eV (the − peak: −8 × 10^-5 at 0.07 ps). (c) Reconstructed map.
**SI Fig. S3 (p. 18).** BSE vs measured static reflectivity at Re O2 (a) and Se M4,5 (b) edges. In (a) minima agree in position (≈44.9 eV) with theory deeper (0.872 vs 0.878); in (b) experiment has a broad flat minimum 54.5–56.5 eV with a maximum at ≈57.7 eV, theory has a single minimum at ≈55.2 eV and no maximum near 57.7 eV (readings ±0.1 eV).
**SI Eq. S1, S2 (p. 19).** Definitions of E_h and E_e; as printed the text says "Ee is defined as the energy separation between the CBM and the deepest depopulated valence state, while Ee is defined..." (first should be Eh); equations garbled in text extraction.
**SI Figs. S4, S5 (p. 20).** BSE hole, electron and combined series at Re (S4) and Se (S5) edges.

## 4. Methods

Stated in SI Notes 1–4 (pp. 16–19); the main text's "Methods" (p. 11) only points to the SI.
- Samples: "Re6Se8Cl2 crystals were synthesized via chemical vapor transport" from Re (330 mg), Se (190 mg), ReCl5 (200 mg); 1100 °C for 3 days, 1100–1030 °C gradient for 270 h; "~1–3 mm single crystals"; Fig. S1 shows one piece. Number of crystals measured, surface preparation (cleaving, orientation, vacuum, surface condition) not stated. Characterisation of the crystals (XRD, composition) not shown ("sample preparation and characterization" is promised on p. 11).
- Spectrometer (SI Note 2, p. 16): Ti:sapphire, 1 kHz, 35 fs, 13 mJ, 800 nm; ~3 mJ for few-cycle white light (<6 fs) for HHG in argon; Al filter 100 nm; ~10 mJ for pump path; 400 nm by BBO doubling; edge-pixel referencing for noise suppression.
- Spectral analysis (SI Note 3, p. 17): SVD of the Re O2 transient spectrum, three singular values "selected to minimize the total number of singular values"; component 1 → holes, 2 → electrons, 3 → BGR; 2 and 3 plotted as a weighted average.
- Theory (SI Note 4, pp. 18–19): Quantum ESPRESSO PBE, 16-atom cell "a = b = c = 6.67 Å", 300 Ry cutoff, 8×8×8 k-mesh, 250 bands; OCEAN BSE, 2×2×2 screening mesh, dielectric constant 21.8 at 293 K, 4.0 bohr screening radius, 0.7 scaling of Slater G, 0.25 eV broadening; excited-state modification populates conduction-band electrons and valence-band holes up to cutoff energies E_e, E_h ≤ 3.1 eV; "does not account for carrier density".
- Sample lists: a single material (Re6Se8Cl2 single crystals) throughout abstract, methods, results and conclusion; no sample identifiers or counts are given anywhere. All figures show data for one unspecified sample/spot.

Left unstated:
- Number of crystals, spots, scans, averaged delay scans; orientation; surface preparation and any degradation check at 9 mJ/cm² and 1 kHz.
- Instrument response function, time-zero determination and its uncertainty, time step (≈0.07 ps by reading Fig. 4a), temporal chirp of the XUV continuum.
- Pump angle of incidence, reflectivity, absorbed fluence; how 4.1 × 10^21 cm^-3 was obtained.
- Fit functions and what "±" means for τ values (Figs. 2d, 3d); fit ranges and weighting; the spectral averaging windows' justification.
- How ΔOD (a reflectivity quantity at 80° incidence) is related to the BSE "differential absorption" curves (normalisation, offsets, any Kramers–Kronig/Fresnel conversion); the vertical scaling and offsets of the theory curves in Figs. 2b and 3b.
- SVD details: singular values, selection criterion, time-dependent weights, weights used for the "weighted average".
- Criterion for choosing the best-agreeing cutoff energy; any quality-of-fit measure; why electron cutoff is held fixed at 2.0 eV (Re) and 3.1 eV (Se).
- FFT details for Fig. 4b (window, zero padding, detrending, how the slow electronic response was removed).
- Pump fluence dependence, pump polarisation dependence, temperature (measurement temperature not stated).
- Raw (unprocessed) data and the data-processing path from raw to ΔOD, other than "edge-pixel referencing".

## 5. Supplementary material

Supplied: Supplementary Information with the paper (pp. 15–21: Notes 1–4, Figs. S1–S5, references). The main text points to "Supplementary Note S4", "S4.B", "Figure S3" and "Supplementary Note S3"; all are present. No other supplementary item is referred to that is missing. No ancillary files on the arXiv listing.

## 6. Data and code availability

No data- or code-availability statement in the paper.

## 7. Headline claims

1. "we infer the existence of flat conduction bands" (abstract; p. 9, 11) – tier 2.
2. "identify hot hole transfer from Re to Se atoms" (abstract; p. 9) – tier 2.
3. "We observe phonon oscillations driven by hole-mediated displacive excitations" (abstract; p. 10) – tier 2.
4. "The measurements highlight that the photodynamics are dominated by charge transfer between metallic sites which drives phonon coupling in the nonequilibrium state." (abstract) – tier 2.
5. "enabling decomposition of excited-state dynamics into the contributions of electron, hole, band gap, and phonon dynamics occurring around Re and Se atoms" (abstract; SVD, BSE) – tier 2.
6. "The spectral shift associated with hole thermalization in the VBs occurs on a timescale of 0.8 ± 0.2 ps, with an energy shift of ~0.4 eV" (p. 7) – tier 1–2 (quantity).
7. "a 3.1 eV (400 nm) excitation pulse generates electron-hole pairs ... excited carrier density of ~4.1 × 10^21 cm^-3" (p. 4) – tier 1.
8. "electron thermalization is minimal in the flat CBs" / "electrons experience very little relative thermalization in energy compared to holes" (p. 11) – tier 2.
9. Title: "Ultrafast Hole Transport and Electron Localization" – tier 2 (interpretation).

## 8. Open questions

- Q-1. Fig. 4a: the plotted fit and data maxima/minima are spaced ≈0.5–0.6 ps, not 0.27 ps; which period was fitted, and what is the fitted frequency with uncertainty? (p. 10)
- Q-2. Fig. 4b: the 3.5 THz peak is not clearly above peaks at 1.5, 5.1 and 6.1 THz; what is the noise floor, window and resolution (≈0.4–0.5 THz for a ≈2.3 ps trace)? (p. 10)
- Q-3. Time zero, instrument response and time step are not given; the phase "cosine character at t0" needs t0 to a fraction of a 270 fs period. What is the t0 uncertainty and phase uncertainty? (p. 10)
- Q-4. The 1.7 ps hole cutoff is 2.0 eV in the text (p. 6) and 1.5 eV in the Fig. 2 caption (p. 5); which was used? The colour code in Fig. 2b caption (orange = 1.5 eV) differs from Fig. 2c (orange = 2.0 eV, blue = 1.5 eV). (pp. 5–6)
- Q-5. Fig. 2d is cited for "an energy shift of ~0.4 eV" but shows an intensity decay of a spectral average; where is the peak position versus time? (p. 7)
- Q-6. SI Fig. S2a shows the same spectral shape at all delays (component 1 is rank one). How can component 1 be "best described by hole thermalization", which BSE (Fig. 2c) gives as a change of line shape? Where do the singular values, weights and variance explained appear? (pp. 6, 17)
- Q-7. The 46.5 eV feature is assigned to band-gap renormalization, but the BSE holes-only spectrum (state filling only, no BGR) already has a main peak at ≈46 eV (Fig. 2c, S4a); what separates BGR from hole state filling at 46.5 eV? In S2b the component-2/3 feature at 46.5 eV is negative while the BGR label in Fig. 2a is on a positive band. (pp. 5, 6, 17)
- Q-8. Fig. 3d gives a decay of the electron-3/2 (59.3 eV) signal by roughly half with τ = 0.8 ± 0.4 ps, while the text states that "electronic thermalization is not readily resolved" at the Se edge. (pp. 7–9)
- Q-9. The Se 3d3/2→VB "hole" feature (57.5 eV) rises while the 3d5/2→VB feature (56.5 eV) decays, although both should probe the same valence states split by the spin–orbit gap; could the rise at 57.5 eV be the decay of the neighbouring 58.1 eV electron bleach? (p. 9, Fig. 3d)
- Q-10. Excited carrier density of 4.1 × 10^21 cm^-3 is about one e–h pair per 16-atom cell (see Phase 3) while the BSE ignores carrier density; polaron saturation in [17] is at 0.45–1.8 × 10^18 cm^-3. What is the fluence dependence of the spectra? (pp. 4, 16, 19)
- Q-11. BSE at 0.07 ps has a peak at ≈44.0 eV and a minimum at ≈44.9 eV, where the experiment has a maximum (Fig. 2b); the Se ground-state calculation (Fig. S3b) does not reproduce the measured structure at ≈57.7 eV. How is "agrees well" quantified? (pp. 6, 18)
- Q-12. Electron cutoffs for best agreement differ between edges (2.0 eV at Re, 3.1 eV at Se); the text explains this by "different CBs" being probed; is there an independent test? (pp. 8–9, 19)
- Q-13. DFT gap 1.2 eV is "similar to measured and reported values" but [17] reports 1.6 eV; what does that do to the choice of pump-accessible cutoffs? (p. 4)
- Q-14. In the band structure (Fig. 1c) the topmost valence band and lowest conduction bands look comparably narrow (several 0.1 eV); where is the evidence that VBs are "much more dispersive" than CBs? (pp. 4, 11)
- Q-15. References [40] and [41] (polaron papers) appear in the reference list but are not cited in the text; the polaronic response of this material is not discussed. (p. 13)
- Q-16. In the Re 40–49 eV window, is a Re 4f (N6,7) contribution or other Re core-level edge present? (recollection of 5d-metal edge energies, not checked in this run) (pp. 3–5)
- Q-17. "Eh" and "Ee" are both defined as "Ee" in SI Note 4.B and "CMB" appears for CBM (pp. 6, 19); are Eqs. S1–S2 correct as printed?
- Q-18. No data, code or raw spectra are made available; no error bars on any kinetic trace (Figs. 2d, 3d, 4a).
- Q-19. Title claims "Hole Transport" and "Electron Localization"; no spatially resolved or localisation measurement is shown. (title)
- Q-20. The text says the Re CB signal at ≈47.8 eV "does not shift spectrally or experience a decrease in amplitude" (p. 5); in Fig. 2a this band varies strongly between delays (strong at ≈0.3 and ≈1.0 ps, weak at ≈0.7 and ≈1.5 ps). Is this the same coherent modulation?
