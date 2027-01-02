# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Magnetically tunable symmetry-enforced nodal lines producing huge anomalous Hall conductivity in altermagnetic α-MnTe
- **Authors (as printed):** Mathews Benny, Xujia Gong, Amar Fakhredine, Raphaël Salazar, Ashutosh S. Wadge, Juraj Krempaský, Gunther Springholz, Sarath Sasi, Mahdi Hajloui, Martin Heinrich, Dawid Wutke, Rafal Kurleto, Natalia Olszowska, Sahar Izadi Vishkayi, Asiyeh Shokri, Ján Minár, Carmine Ortix, Jeroen van den Brink, Jakub Schusser, Carmine Autieri
- **Server / identifier:** arXiv:2608.02416 [cond-mat.mtrl-sci]
- **Version reviewed:** v2, 6 August 2026 (v1: 3 August 2026). 9 pages.
- **Public:** yes.
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2608.02416v2) shows no withdrawal, correction or journal reference.
- **Scope check:** the paper reports new ARPES measurements (Fig. 5) besides calculations, so it is in scope for this batch.

## 2. Abstract (verbatim, from the PDF)

"Altermagnetic α-MnTe exhibits huge anomalous Hall conductivity (AHC) up to room-temperature with weak ferromagnetism arising from spin and orbital polarizations. We clarify the origin of the large value of the AHC by identifying two sets of distinct symmetry-enforced nodal lines in the valence bands, located at kz = 0 and kz = π/c, protected by mirror symmetry Mz and glide symmetry Gz = {Mz | 0, 0, c/2}, respectively. Both nodal lines are energy-dependent with an approximate C6 symmetry, which is reduced to an exact C2 symmetry due to the presence of the Néel vector. The highest valence band exhibits a Mexican-hat dispersion, whereas the second-highest valence band exhibits an inverted Mexican-hat dispersion, with nodal lines at the crossing between them. Within first-principles accuracy, we demonstrate that these nodal lines give rise to the large AHC observed experimentally and exhibit a strong interplay with the weak ferromagnetism. We further show that even a small spin canting strongly modifies the nodal lines and the AHC, making them both magnetically tunable. By disentangling the altermagnetic and ferromagnetic contributions to the AHC, the altermagnetic contribution dominates at small canting angles, while the ferromagnetic contribution becomes sizeable for larger values. Using linear dichroism in angle-resolved photoemission spectroscopy, we show a signature of the nodal line at the border of the Brillouin zone."

The arXiv listing abstract differs only in wording: "together with weak ferromagnetism", "in the valence bands with Mn character", "crossing between the two bands".

## 3. Figures, equations

- **Fig. 1 (p. 2):** 3D valence-band surfaces at kz = π/c, U = 4 eV. The zero of E − EF is at the top of the valence band (top of the peak at A). (a) −4 to 0 eV; (b) −1.8 to −1.4 eV.
- **Fig. 2 (p. 3):** nodal-line points at kz = π/c. (a),(b) θ = 0: six loops; energies −1.50 to −1.72 eV (colour bar). Read from (b), ±0.01 Å⁻¹: the two loops on the kx axis span |kx| ≈ 0.29–0.36 Å⁻¹, |ky| ≤ 0.05; the four others are centred near |kx| ≈ 0.16, |ky| ≈ 0.29 Å⁻¹. BZ corner H at ≈1.02 Å⁻¹. (c) θ = 10°: only the two loops on the kx axis.
- **Fig. 3 (p. 3):** σxy against energy (−0.54 to +0.04 eV) for θ = 0, 0.001, 0.01, 0.1, 1°. Read ±50 Ω⁻¹cm⁻¹: θ = 0 minimum ≈ −2350 at ≈ −0.21 eV; θ = 0.001° minimum ≈ −2600 at ≈ −0.22 eV; at −0.1 eV: ≈ −1470 (0°), ≈ −1350 (0.001°), ≈ −700 (0.01°), ≈ −140 (0.1°), ≈ −30 (1°).
- **Fig. 4 (p. 4):** (a),(c) spin structures; (b) σ^AM and σ^FM at E = −0.1 eV against θ (0, then log scale 1e-4 to 90°). Read ±30 Ω⁻¹cm⁻¹: σ^AM ≈ −1680 (0°), −1440 (1e-4°, 1e-3°), ≈ 0 (≥1e-2°). σ^FM ≈ 0, +10, +125, −650, −150, −30 (0, 1e-4, 1e-3, 1e-2, 1e-1, 1°), between −10 and −200 above. Dashed line "NL1" at θ ≈ 20°.
- **Eq. (1) (p. 3):** σ^AM = [σ(N,M) + σ(N,−M)]/2, σ^FM = [σ(N,M) − σ(N,−M)]/2.
- **Fig. 5 (p. 5):** (a) geometry: p-polarised ("LH") light at 44°, slit along A–H; (b) energy–momentum cuts at ky = 0, 0.25, 0.4 Å⁻¹ with dotted guide parabolas; (c)–(e) "linear dichroism" constant-energy maps at EB = −2.5, −2.25, −2.0 (±0.02) eV over ±0.5 Å⁻¹; (d) has six dotted grey triangles overlaid. Measured from a 600 dpi render of (d), ±0.01 Å⁻¹: the two side triangles of the overlay span |kx| ≈ 0.13–0.21 Å⁻¹ and are centred at ky ≈ +0.035; the other four are centred at |kx| ≈ 0.08, ky ≈ +0.17 and −0.10 Å⁻¹.
- The three maps (embedded images) are antisymmetric under kx → −kx to within rendering precision (pixel correlation −0.998 to −0.999 between a map and its mirror image).
- The smooth background is red for kx < 0 and blue for kx > 0, and much larger than any structure inside |kx| < 0.2 Å⁻¹.

## 4. Methods

- DFT (code, functional, k-mesh, lattice constants not stated in the main text); U = 4 eV (Fig. 1 caption); Wannierization and a "nonmagnetic Hamiltonian" with tunable moments, canting and SOC [73, 74], described in the Supplementary Materials (p. 2).
- Spin model: S_Mn1 = (0, +S cos θ, S sin θ), S_Mn2 = (0, −S cos θ, S sin θ); Néel vector along y (p. 2).
- AHC from Berry curvature (formula, k-mesh, broadening and temperature not stated).
- ARPES: hν = 94.5 eV (stated to correspond to the A point), surface-sensitive, multidomain samples with no preferential Néel orientation (p. 4); NSRC Solaris, proposal 252163 (p. 6). Samples: "α-MnTe" only; no sample identifiers, growth, thickness, surface preparation, temperature, resolution or number of samples in the main text.
- Sample lists: abstract "α-MnTe"; results "multidomain samples"; conclusion "α-MnTe".
- LD definition: "as defined in the Supplementary Materials" (p. 4).
- EF of the ARPES data: revised using "an additional surface-derived state"; details in the Supplementary Materials (p. 4).

**Left unstated:** everything listed as not stated above; the calculated binding energy used for comparison with the −2.25 eV cut; how kz was determined; the origin of the dotted overlay in Fig. 5d.

## 5. Supplementary material

The paper refers to "Supplementary Materials" for: band structures at other U (p. 2), the Wannier/magnetic Hamiltonian method (p. 2), cases where σ^FM exceeds σ^AM (p. 4), the LD definition (p. 4), and the EF calibration (p. 4). None was supplied. The PDF is 9 pages with no supplement, and the arXiv abstract page lists no ancillary files. No published version was found on that page (no journal reference or publisher DOI). The code is cited as a GitHub repository [74] without a URL.

## 6. Data and code availability

No data-availability statement; code is referred to as "SOC Code V1, GitHub repository (2025)" [74], with no URL.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Two sets of distinct symmetry-enforced nodal lines at kz = 0 and π/c, protected by Mz and by glide Gz | Abstract, Conclusions | 2 |
| H2 | Mexican-hat and inverted Mexican-hat dispersions with nodal lines at their crossing | Abstract | 2 |
| H3 | The nodal lines give rise to the large AHC observed experimentally | Abstract, Conclusions | 3 |
| H4 | Small canting strongly modifies nodal lines and AHC (magnetically tunable) | Abstract, Conclusions | 2 |
| H5 | Altermagnetic contribution dominates at small canting, ferromagnetic sizeable at larger | Abstract, Conclusions | 2 |
| H6 | LD-ARPES shows a signature of / experimentally observes the nodal line | Abstract, Conclusions | 3 |

## 8. Open questions

- Q-1. NL1 lies 1.5–1.7 eV below the valence-band top, and the AHC is evaluated 0.1 eV below it. Through what mechanism do crossings between two bands that are both occupied contribute to σxy at that energy? (pp. 2–4)
- Q-2. The text puts the NL1 AHC peak "at 1.6 eV below the top valence band" and another at 0.9 eV, but Fig. 3 ends at −0.54 eV and peaks near −0.21 eV. (p. 3)
- Q-3. σ^AM vanishes between 10⁻³° and 10⁻²°, while NL1 persists to 10–20°. How is the collapse due to NL1 gapping out? (pp. 3–4)
- Q-4. Is {Mz|0,0,c/2} a glide, and is a pure Mz a separate element of P63/mmc? (pp. 1–2, 5)
- Q-5. Are the nodal lines symmetry-enforced, given that NL2 appears only for θ ≥ 1.5° and NL1 vanishes by 20°? (p. 3)
- Q-6. The Fig. 5d overlay sits at about half the radius of the calculated NL1 of Fig. 2, and off-centre in ky. Which is correct? (pp. 3, 5)
- Q-7. Is the reported sign reversal at the overlay above the noise? (p. 5)
- Q-8. With one polarisation, how is "linear dichroism" defined, and is the left–right antisymmetry imposed by the definition? (pp. 4–5)
- Q-9. How does EB = −2.25 eV correspond to the calculated −1.5 to −1.7 eV? (pp. 4–5)
- Q-10. How does a calculated σxy of order 10³ Ω⁻¹cm⁻¹ compare with the measured AHC of MnTe? (pp. 1, 3)
- Q-11. Fig. 3 (θ = 0, −0.1 eV: ≈ −1470) and Fig. 4b (θ = 0: ≈ −1680) give different values of the same quantity. (pp. 3–4)
- Q-12. Is the stated canting range "θ = 0.0001–0.03" in degrees or radians, and does it follow from refs. [49–51]? (p. 2)
- Q-13. The type-II/type-III assignment has no dispersion cut behind it. (p. 3)
- Q-14. "Confirmed by our analysis of the Berry curvature": no Berry-curvature figure is shown. (p. 3)
- Q-15. Refs. [74] (no URL) and [75] ("In manuscript (2027)") cannot be checked. (pp. 8–9)

No text addressed to a reviewer or AI system was found in the text extraction or on the rendered pages looked at.
