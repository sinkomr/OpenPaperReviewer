# Phase 0: Extraction

Page numbers are the printed page numbers of the arXiv PDF (the author block is p. 1, the abstract and introduction start on p. 2). Values read off a figure were read from the panel cropped and rendered at 300 to 400 dpi.

## 1. Bibliographic header

- **Title:** Gradual Localization of Itinerant Cobalt 3d Electrons in the Pyrochlore Ferromagnetic Metal LuInCo4
- **Authors as printed:** Taiki Shiotani, Subaru Yoshimoto, Yoshikazu Tabata, Yusuke Nambu, Katsuki Kinjo, Kazuhiro Nawa, Taku J. Sato, Takeshi Waki, Hiroyuki Nakamura
- **Venue:** arXiv preprint, cond-mat.str-el, "16 pages, 5 figures"
- **Identifier:** arXiv:2610.08266v1 (submitted 6 Oct 2026; PDF dated 7 Oct 2026)
- **Version reviewed:** v1, the only version listed on the abstract page on 2026-12-18
- **Public:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.08266v1, opened 2026-12-18) shows no correction, withdrawal, retraction or expression of concern, no journal reference, no DOI other than the arXiv-issued one, and no ancillary files.

## 2. Abstract (verbatim)

"We investigated the microscopic magnetic state of the itinerant-electron ferromagnet LuInCo4 with a cobalt pyrochlore lattice by means of powder and single-crystal neutron diffraction measurements. The powder neutron diffraction profiles at zero field are well described by a simple q = 0 collinear ferromagnetic structure with an ordered Co moment of 0.9 µB. Single-crystal neutron diffraction experiments further suggest the absence of both antiferromagnetic order and long-period helical magnetic modulation. In addition, diffuse magnetic scattering was observed around q = 0, with its intensity distribution gradually broadened in reciprocal space upon cooling. Based on these observations, we propose a possible microscopic origin of the low-temperature metamagnetic transition in terms of a ferromagnetic instability enhanced by gradual localization of the itinerant Co–3d electrons. These results suggest that LuInCo4 provides a model system for investigating the interplay between electron localization and itinerant-electron ferromagnetism in cobalt-based metallic pyrochlore compounds."

The abstract on the arXiv listing matches the abstract in the paper (checked against the page's `citation_abstract` field; the only difference is that the listing writes "µB" as "uB" and "Co-3d" with a hyphen).

## 3. Figures, tables and equations

There are no numbered equations.

**Fig. 1 (p. 5).** (a) M(H) at T = 5 K, reproduced from the authors' earlier paper [22], with an inset of the crystal structure; (b) photograph of the single crystal used at GPTAS (4G), 1 cm scale bar, [111], [11-2], [1-10] directions marked. No values used.

**Fig. 2 (p. 6).** Powder neutron diffraction (HERMES, λ = 1.34177 Å).
- (a) Profiles at 3, 50, 200 and 400 K with Rietveld fits (I_calc), residuals, nuclear Bragg tick marks; a Lu2O3 impurity is marked (a peak near 2θ ≈ 22° and a marker near 26°); intensity in arbitrary units, no scale values on the axis except the label "200" next to the 400 K trace.
- (b) Zoom on (200), near 2θ ≈ 21.6°, and (311), near 2θ ≈ 36.5°, at 3, 50, 200, 400 K (200 shown for 3 K and 400 K only). The (200) peak stands about 3 to 4 times the point-to-point scatter of the local background at both 3 K and 400 K; the 3 K peak top is a little higher than the 400 K one, but the 400 K trace is noisier (read from the 300 dpi crop; no numerical axis). The (311) peak moves to higher angle on cooling by about 0.15° (3 K at about 36.5°, 400 K at about 36.35°, ±0.05°); the lattice parameters in Table I (Δa/a = 0.41% between 400 K and 3 K) predict a shift of 2·tan θ·Δa/a ≈ 0.15° at this angle, so the two agree.
- (c) μ_Co(T) against M_sat/4: μ_Co ≈ 0.88 at 3 K, 0.93 at 50 K, 0.77 at 200 K (error bars as in Table I); M_sat/4 ≈ 0.86 (3 K), 0.85 (50 K), 0.72 (200 K), 0.60 (250 K), 0.23 (300 K), reading uncertainty ±0.01; T_C line at about 306 K. Only three refined moments are shown.

**Table I (p. 7).** Refined parameters.

| T (K) | a (Å) | x | µ_Co (µB) | R_wp | χ² | R_Bragg | R_mag |
|---|---|---|---|---|---|---|---|
| 3 | 7.0111 | 0.6273 | 0.88(3) | 6.53 | 0.585 | 5.44 | 8.08 |
| 50 | 7.0119 | 0.6269 | 0.93(3) | 7.35 | 0.659 | 6.41 | 10.3 |
| 200 | 7.0229 | 0.6283 | 0.77(4) | 8.83 | 0.940 | 6.73 | 13.9 |
| 400 | 7.0399 | 0.6245 | – | 7.11 | 0.600 | 7.35 | – |

Text values (p. 7): μ_Co = 0.88(3) µB at 3 K; "similar to that obtained from DFT calculations (1.3 µB)"; "comparable to the saturation magnetization at T = 5 K (3.43 µB/f.u. [22])"; "the magnetic moment at the Lu site could not be detected".

**Fig. 3 (p. 8).** Single-crystal scans on GPTAS (4G), (hhl) scattering plane.
- (a), (f) scan geometry in the (hhl) plane.
- (b)-(e) survey scans along (hhh), (hh1), (11l), (h,h,3−2h): flat background of about 40 counts (±5, arbitrary units) with error bars of about ±6, apart from the (111) edge point (about 130 counts, at the end of the scan), a peak labelled "Al" near h = 0 in (e) and the "forbidden (003)" peak attributed to the Al cell. **The temperature of these four scans is not given in the caption or the text.**
- (g)-(j) (111) profiles along four lines at 3, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300 K, each fitted with one Gaussian; peak height about 6700 to 7400 at 3 K and about 3300 at 300 K (arbitrary units).

**Fig. 4 (p. 9).** Gaussian-fit parameters of the (111) peak against T, four scan directions.
- (a) δ*: (1,1,1+δ) +0.002 (3 K) to +0.003 (300 K); (1+δ,1+δ,1−2δ) −0.0007 to −0.0011; (1+δ,1+δ,1) −0.0018 to −0.0031; (1+δ,1+δ,1+δ) −0.0018 to −0.0049; reading ±0.0003.
- (b) I_111: about 6700 to 7400 at 3 K, about 3000 to 3500 at 300 K, rising monotonically on cooling, ±100.
- (c) FWHM in δ: (1+δ,1+δ,1+δ) 0.018; (1,1,1+δ) 0.013; (1+δ,1+δ,1) 0.010; (1+δ,1+δ,1−2δ) 0.004 (r.l.u. of the scan variable), flat in T within ±0.001 (reading). No error bars are visible (smaller than the markers or not drawn).

**Fig. 5 (p. 10).** Diffuse scattering, (hhl) plane, h = 0 to 2, l = 0 to 4.
- (a)-(d) intensity maps at 3, 50, 150, 200 K; colour scale 450 to 1000 (arbitrary units). The corner near (0,0,0), roughly h ≲ 0.4, l ≲ 0.4, is the lowest-intensity (violet) region in every map; the intensity then rises to a maximum near h ≈ 0.2 to 0.5, l ≈ 0.5 to 1 (yellow to red). At h ≈ 1.5 to 2, l ≈ 0 to 1 the 3 K map reads about 600 to 650 and the 200 K map about 500 (colour reading, ±50). Powder rings (Al, stainless steel) are visible.
- (e)-(g) difference maps I(T) − I(200 K) at 3, 50, 150 K; colour scale 0 to 400, so negative differences are not distinguishable from zero. Differences of about 100 to 250 over most of the map at 3 and 50 K, including the high-q corner; about 0 to 50 at 150 K; the low-q corner is at the bottom of the scale in all three; red specks along the Al ring positions.
- (h) I(h)/I(h = 0.3) along (h,h,2h), h = 0.3 to 1.9, at 3, 10, 20, 50, 80, 100, 120, 150, 200, 250, 300 K, no error bars. At h = 1.9 (reading ±0.02): 3 K 0.67, 20 K 0.70, 50 K 0.68, 100 K 0.60, 150 K 0.54, 200 K 0.52, 250 K 0.44, 300 K 0.41. No point at h = 1.4 or 1.6. A step at h = 1.5 is attributed to the Al cell in the caption.

## 4. Methods (as stated)

**Samples (p. 4).** Single crystals of LuInCo4 by self-flux growth, as in [22], modified "to obtain larger crystals": Lu ingots (99.9%), In shots (99.99%), Co flakes (99.9%); starting composition LuIn2Co2.5, arc-melted, ground, in a BN crucible sealed in a Mo tube; 1400 °C for 0.5 h, cooled to 1150 °C over 8 h, then 3 °C/h to 975 °C, then furnace cooling; octahedral or plate-like crystals with {111} faces; flux removed with dilute HCl. The powder was "prepared by crushing single crystals". The single crystal measured: "∼ 15 × 10 × 0.87 mm3", glued with varnish on an Al plate, (hhl) plane horizontal.

**Sample list as given in each section.**
- Abstract: "powder and single-crystal" LuInCo4.
- Methods (p. 4): one powder (crushed crystals), one large single crystal.
- Results: powder (Fig. 2, Table I) and one single crystal (Figs. 3 to 5).
- Conclusion: "powder neutron diffraction and single-crystal neutron scattering".
- The number of crystals in the powder, the masses, and whether the powder and the single crystal come from the same growth batch are not stated.

**Powder diffraction (p. 4).** HERMES, JRR-3 (JAEA); λ = 1.34177 Å; 2θ = 2.317 to 152.668°, 150 ³He detectors, 0.05° step; vanadium can with ⁴He exchange gas; T = 3 to 400 K (profiles at 3, 50, 200, 400 K are shown). Rietveld refinement with FullProf [26, 27]; collinear FM model assumed; moments along [001], [110], [111] give indistinguishable profiles.

**Single-crystal diffraction (p. 4 to 5).** GPTAS (4G) triple-axis spectrometer, JRR-3; collimation 40′-40′-40′-80′; λ_i = 2.3665 Å, calibrated with an Al2O3 standard; PG filter before the PG monochromator and analyzer; Al sample can with ⁴He exchange gas; closed-cycle refrigerator, 3 to 300 K. Zero magnetic field.

**Analysis steps as stated.** Single-Gaussian fits of the (111) profiles; difference maps I(T) − I(200 K); line scans along (h,h,2h) normalised to h = 0.3; "calculated instrumental resolution together with a modest sample mosaic spread" for the widths.

**Left unstated (not filled in here).**
1. The temperature (and cooling history, field state) of the survey scans in Fig. 3(b)-(e).
2. How the intensity maps of Fig. 5(a)-(d) were taken (grid, counting time per point, monitor normalisation), and whether an empty-can, background or absorption correction was made. The crystal is a plate 0.87 mm thick of a Lu-In-Co compound.
3. Error bars on Figs. 4 and 5(h), and the uncertainty on the difference maps.
4. The calculated resolution and the mosaic value used for the FWHM statement.
5. Mass fraction of the Lu2O3 impurity and whether it was refined; the Co magnetic form factor used in FullProf; the scale-factor treatment; the occupancies of Lu, In and Co (Lu/In or Co/In disorder); the meaning of the χ² values below 1 (0.585 to 0.940) and whether the quoted standard deviations are scaled by it.
6. Which DFT calculation gives 1.3 µB per Co and which "previous DFT calculations" place the Lu moment antiparallel (no citation is attached to either sentence; [22] is the likely source).
7. Data above T_C for the single crystal (the crystal was measured only up to 300 K, below T_C = 306 K); polarization analysis; any measurement in an applied field.

## 5. Supplementary material

None supplied. The main text refers to no supplementary item. No ancillary files are listed on the arXiv page. The paper has no published version at the time of the review that was found on the abstract page (no journal reference or DOI is listed).

## 6. Data and code availability

No statement of data or code availability.

## 7. Headline claims

1. "The powder neutron diffraction profiles at zero field are well described by a simple q = 0 collinear ferromagnetic structure" (Abstract; Sec. III A, Table I). Tier 1.
2. "The estimated magnetic moment of the Co site at T = 3 K is µCo = 0.88(3) µB" (Sec. III A; Abstract "0.9 µB"). Tier 1.
3. "Single-crystal neutron diffraction experiments further suggest the absence of both antiferromagnetic order and long-period helical magnetic modulation" (Abstract; Sec. III B, Figs. 3, 4); two parts judged separately. Tier 2.
4. "magnetic diffuse scattering was clearly observed" (Sec. IV; Abstract "diffuse magnetic scattering was observed"; Fig. 5). Tier 2.
5. "with its intensity distribution gradually broadened in reciprocal space upon cooling" (Abstract; Fig. 5). Tier 2.
6. "the observed temperature evolution suggests that the real-space distribution of the Co–3d electrons becomes extended at high temperatures and gradually localizes upon cooling" (Sec. III B; title). Tier 2: precedent in [36], but it is the title claim and needs a quantitative form-factor analysis.

The mechanism proposed for the metamagnetic transition (Abstract sentence 5, Sec. IV) and the significance claim (Abstract sentence 6) are labelled by the paper as "possible" and "suggest"; they are registered in Phase 2 but not counted as headline claims because the findings do not depend on them.

## 8. Open questions

- Q-1. What is the temperature of the survey scans in Fig. 3(b)-(e), and what upper limit on an antiferromagnetic or modulated moment does a flat background of about 40 counts set (p. 8)?
- Q-2. How large a helical pitch can the (111) widths exclude? The FWHM along the four scan lines (0.004 to 0.018 in the scan variable, about 0.010 to 0.031 r.l.u. of |Q|) is constant in T, but the resolution and mosaic values are not given and no purely nuclear reflection is shown as a width reference (pp. 8 to 10).
- Q-3. Is the diffuse signal magnetic? Unpolarized neutrons, no empty-can or background measurement, no data above T_C and a 200 K (ferromagnetic) reference are described (pp. 5, 10 to 11).
- Q-4. "Around q = 0": the maps and the (h,h,2h) scan start at h = 0.3 (|Q| ≈ 0.66 Å⁻¹), the region nearest the origin is the lowest-intensity part of the maps, and the text says the scattering is "broadly distributed throughout reciprocal space" (pp. 10 to 11).
- Q-5. Fig. 5(h) is normalised to a single point (h = 0.3). Would the curves change if low-q intensity itself depends on temperature (critical or q-dependent fluctuation scattering in a ferromagnet at 250 to 300 K, close to T_C = 306 K)?
- Q-6. The (h,h,2h) line crosses the Al(111) and Al(200) powder rings at h ≈ 1.22 and 1.41 (calculated, a_Al = 4.0495 Å); the caption attributes the step at h = 1.5 to Al and no point is plotted at h = 1.4 or 1.6 (p. 10).
- Q-7. The difference maps (Fig. 5 e-g) use a colour scale starting at 0, so negative differences are hidden; is the near-origin region at or below zero?
- Q-8. Fig. 5(h): most of the change in the curves occurs between 300 and 100 K (at h = 1.9, 0.41 to 0.60) and little below 100 K (0.60 to 0.68), whereas the anisotropy and the metamagnetic transition are discussed as below about 100 K (pp. 10, 12).
- Q-9. Is a fixed Co form factor in the Rietveld refinement consistent with a form factor that is said to change with T?
- Q-10. The same peak shift is called "spontaneous volume contraction" (p. 6) and "thermal contraction" (p. 9). Is there a non-magnetic lattice reference?
- Q-11. "similar to that obtained from DFT calculations (1.3 µB)" for a refined 0.88(3) µB, with no citation (p. 7).
- Q-12. Refinement χ² values of 0.585 to 0.940 (Table I) are below 1: are the quoted standard deviations of µ_Co scaled by them?
- Q-13. The collinear model is assumed; the exclusion of noncollinear q = 0 states rests on the (200) intensity at 3 K against 400 K. What intensity would the noncollinear models give for 0.9 µB (p. 7)?
- Q-14. No uncertainties are given on the Fig. 4 parameters or on Fig. 5(h).
- Q-15. The paper contains no text addressed to a reviewer or to an AI system.
