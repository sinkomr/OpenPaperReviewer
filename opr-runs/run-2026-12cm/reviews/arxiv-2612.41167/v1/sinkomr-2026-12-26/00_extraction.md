# Extraction

## 1. Bibliographic header
- Title: Nanoscale imaging of the domain wall strain tensor in a uniaxial ferroelectric
- Authors as printed: Edoardo M. Zatterin, Stéphane Labat, Dong Jik Kim, Catherine Dubourdieu, Olivier Thomas, Tobias U. Schülli, Thomas W. Cornelius
- Server: arXiv:2612.41167v1, dated 24 Dec 2026; publicly available (CC BY-NC-ND 4.0).
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2612.41167v1). No published version known.

## 2. Abstract (verbatim; arXiv listing matches apart from typography)
"LiNbO3 is a uniaxial ferroelectric of technological importance, particularly in photonics. Domains and domain walls play a key role in its functionality. The strain field in ferroelectric domains and in the vicinity of ferroelectric domain walls in a periodically poled congruent LiNbO3 crystal was imaged by high-resolution scanning X-ray diffraction microscopy measuring three non-collinear Bragg reflections. The obtained spatially resolved strain tensor components and rotation tensor components visualize the deformation of the lattice of few 10-5 and few 10-5 radians, respectively, in a range of about 250 nm in the vicinity of the domain walls. The inhomogeneous strain fields likely originate from the accumulation of defects and defect clusters and the internal domain wall structure, which induce local charging and thus an internal electric field of the order of 3.3 kV/mm."

## 3. Figures, tables, equations
- Fig. 1 (p. 5): (a–c) scattering geometry for (0 0 12), (-2 4 12), (3 0 12); in (b) the walls are drawn horizontal, i.e. the sample is turned 90° and the scattering plane crosses the walls. (d) 80 × 80 µm² 4D maps. (e) 5D intensity maps (scale bar 2 µm): walls sharp in (0 0 12); broad intensity ramps, less sharp walls in (-2 4 12).
- Eqs. (1)–(3) (p. 8): c* = Q(0012)/12; b* = (Q(-2412) − Q(0012) + 2a*)/4; a* = (Q(3012) − Q(0012))/3.
- Fig. 2 (p. 10): (a) six strain maps; (b) profiles. Read from the 724 px raster, ±0.1×10⁻⁵: εzz ≈ +0.1 to +0.4 (left matrix), peak +2.2 (domain), +0.4 to −0.4 (right matrix); εxx ≈ +0.4 to +1.1 in the domain, −0.3 (left), up to +2 near the right wall; spikes +3.0 (left wall), −1.5 and +2.0 (right wall); εyy ≈ −1.2 to −1.7 (domain), −0.4 to +0.5 (left), +0.4 (right); εxy (red) from about −0.3 just inside the left wall to −1.4 near the right wall; εxz (blue) +0.3 (left matrix) to −0.9 to −1.0 (right of domain), −0.4 (right matrix), spike +1.7 at right wall; εyz (green) between about −0.35 and +0.35. Profile x axis spans about 9 µm; grey wall bands about 0.4 µm wide.
- Fig. 3 (p. 11): rotation maps and profiles, axis "10⁻³ deg". ωzx falls steadily from +1.1 (x = 0) to −1.3 (x ≈ 9 µm), with about the same slope (≈ −0.3×10⁻³ deg/µm) in left matrix, domain and right matrix; ωxy +0.25 (left), −0.6 to −0.9 (domain), −0.2 (right), dip −1.7 at right wall; ωyz ≈ +0.2 to +0.4.
- Fig. 4 (p. 14): εzz from (3 0 12) 4D maps before and after the 5D scans; (c) profiles. At the scanned region (read ±0.3×10⁻⁵): domain 3.5 → 5.0, adjacent matrix 0.5–0.7 → 2.5–2.8; elsewhere unchanged.
- Text values: εzz ~2, εxx ~1, εyy ~−2 (×10⁻⁵); εxz 0.5 → −0.5; |εyz| < 0.25; εxy ~−1; ωxy, ωyz "about -0.8 x 10-5 and 0.4 x 10-5" (no unit) (pp. 9–11). Eint = 3.3 kV/mm from εzz and d33 = 6 pm/V (p. 12). DW strained region ~250 nm (p. 12).

## 4. Methods
- Sample: one commercial z-cut periodically poled congruent LiNbO3 crystal, 3×3×0.5 mm³, pitch and domain size "both equal to 5 µm" (p. 3). One written domain and its two walls are analysed.
- ESRF ID01, 9 keV, Si(111), ΔE/E = 10⁻⁴; FZP 300 µm, 60 nm outer zone; spot 51 × 58 nm² FWHM; ~10¹⁰ ph/s; Maxipix 55 µm pixels at 1.2 m (p. 4).
- 4D maps: 80×80 µm², 700 nm step, 0.01 s. 5D maps: 4×12 µm², 70 nm step, 0.03 s, 45 incidence angles over ±0.15°, three reflections in sequence (pp. 6–7); about 11 h of irradiation in total (p. 13).
- Incidence angle: η = 36.7° for (0 0 12); "~90 °" for the other two (p. 6).
- Analysis: interpolation to Q space; Gaussian fit of 1D projections; Q fields aligned using wall diffuse scattering (Fig. S4); "corrected so as to ensure that on average ... the hexagonal symmetry holds"; reference basis = matrix average; polar decomposition (pp. 7–9). Resolution ΔQ = 0.01, 0.01, 8.4×10⁻³ Å⁻¹; precision "of the order of 10−5" (p. 9).
- Samples listed: abstract, methods, results and conclusion all refer to the same single crystal; all data are from it.
- Unstated: order and timing of the three 5D scans; size of the angular-error corrections; registration shifts and their uncertainty; fit uncertainties; acquisition times of the Fig. 4 maps relative to irradiation; d33 source value's sign convention and clamping.

## 5. Supplementary material
None supplied; none as arXiv ancillary files. Referred to: Fig. S1 (ptychography), S2, S3 (average patterns), S4 (alignment), FEM simulations.

## 6. Data and code availability
No statement; analysis packages id01-sxdm and XSOCS are cited.

## 7. Headline claims
1. Strain and rotation tensors imaged in domains and at walls with three reflections (abstract, conclusion) — tier 2.
2. 65 nm spatial resolution (introduction, conclusion; not in the abstract, so treated as non-headline in the registry) — tier 2.
3. Lattice deformation of few 10⁻⁵ (rad) within ~250 nm of walls (abstract, conclusion) — tier 2.
4. Domain-interior strain εzz ~2×10⁻⁵ etc. (p. 9) — tier 2.
5. Inhomogeneous strain likely from defects and internal wall structure (abstract) — tier 3.
6. Internal field 3.3 kV/mm (abstract) — tier 2.
7. Defects segregating at walls produce that field, origin of the complex strain (conclusion) — tier 3.

## 8. Open questions
- Q-1: Is a (-2 4 12) map at ~95° incidence free of beam projection across the walls? (p. 6)
- Q-2: Can 65 nm resolution be reached with a 70 nm step? (pp. 3, 7)
- Q-3: Fig. 3 axes are 10⁻³ deg but the text quotes 10⁻⁵ values without unit: which? (p. 11)
- Q-4: Can εyy differ between domain and matrix for a stripe hundreds of µm long? (p. 9)
- Q-5: Do three maps taken over ~11 h under irradiation describe one strain state? (p. 13)
- Q-6: Why does ωzx ramp equally in matrix and domain? (Fig. 3)
- Q-7: Should Δε between domains be d33·E or 2·d33·E? (p. 12)
- Q-8: Which measurement ties the field or defects to the walls? (abstract, p. 15)
- Q-9: No uncertainties on any strain, rotation or field value.
- Q-10: References [24] and [39] are the same paper, as are [14] and [44].
