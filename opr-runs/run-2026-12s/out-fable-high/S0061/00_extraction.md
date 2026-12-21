# Phase 0: Extraction

Mode: standard review. The intake question was not asked: the run is automated (see `prompt.md`).

Material read: the PDF of arXiv:2610.06732v1 (12 pages) as text (`pdftotext -layout`) and as page images; every figure panel that a value below is read from was cropped from the PDF with `pdftoppm` at 400 to 500 dpi. The arXiv TeX source and the ancillary supplementary PDF (3 pages, Fig. S1) were also read. No text addressed to a reviewer or to an AI system was found in the PDF, the TeX source (including its comments) or the supplement.

## 1. Bibliographic header

- **Title:** Strong metamagnetic switching and anisotropic magnetotransport in the distorted kagome magnet Tb6Ti4Al43
- **Authors as printed:** Lipika, Sneh, Shobha Singh, Ralf Koban, Walter Schnelle, Rie Umetsu, Kaustuv Manna
- **Venue:** arXiv preprint, cond-mat.str-el. No journal reference or DOI on the listing.
- **Identifier:** arXiv:2610.06732
- **Version reviewed:** v1, submitted 5 Oct 2026 (the PDF is dated October 6, 2026). v1 is the only version listed.
- **Publicly available:** yes (https://arxiv.org/abs/2610.06732v1).
- **Notices:** the arXiv listing was opened on 2026-12-21. It shows no withdrawal, correction, comment or journal-reference line. No notice found.

## 2. Abstract

Verbatim from the PDF (p. 1):

> We report a comprehensive investigation of the magnetic, electrical, and thermodynamic properties of single-crystalline Tb6Ti4Al43, in which Tb atoms form a distorted kagome lattice embedded within a complex Ti–Al framework. Tb6Ti4Al43 exhibits pronounced magnetic anisotropy and antiferromagnetic ordering at ∼ 19 K. For magnetic field applied along the c-axis (H ∥ c), a strong metamagnetic switching is observed, accompanied by a clear asymmetric hysteresis at low temperatures, while for field applied along the ab plane, a spin-flop transition is observed. The effect of field-induced magnetic states is strongly reflected in magnetotransport measurements, giving rise to pronounced anomalies in magnetoresistance and an anomalous Hall contribution. A significant intrinsic contribution to the anomalous Hall conductivity is observed, highlighting the Berry curvature effects arising from the system's momentum-space topology. Our results highlight the interplay of spin, charge, and lattice degrees of freedom in Tb6Ti4Al43 and establish this distorted kagome antiferromagnet as a promising platform for field-tunable multifunctional behaviour, including electrically readable magnetic switching, spin manipulation, and magneto-mechanical functionalities.

The abstract on the arXiv listing differs only in notation: "single crystalline" for "single-crystalline", "at approximately 19 K" for "at ∼ 19 K", and "along the c-axis," without "(H ∥ c)". No difference of substance.

## 3. Figures, tables and equations

The paper has eight figures, seven numbered equations and no tables. The supplement has one figure.

**Fig. 1 (p. 2).** (a) Crystal structure drawing; (b) one Tb layer drawn as a distorted kagome net; (c) θ–2θ scan showing (h00), h = 2 to 8; (d) θ–2θ scan showing (00l), l = 2, 4, 6, 8, 10, 12; insets: photographs of the crystal on mm paper; (e) Laue pattern; (f) simulated Laue pattern with indexed spots.
- Text, p. 3: "a = b = 11.03 Å, and c = 17.7 Å", no uncertainty. Space group P6₃/mcm (No. 193), Ho6Mo4Al43 type, taken from [22, 26].
- Peak positions read from (c): about 18.5°, 28°, 37.5°, 47.5°, 58°, 69°, 80° (±0.5°); from (d): about 10°, 20°, 30°, 40.5°, 51.5°, 63° (±0.5°).
- No structure refinement, atomic coordinates or Tb–Tb distances are given.

**Fig. 2 (p. 3).** (a) M(T), ZFC and FCW, 500 Oe, H ∥ c, 2–300 K: peak M ≈ 3.6 ± 0.1 μB/f.u. at ≈ 19 K. (b) 1/χ and χ, 100–300 K, with Curie–Weiss fit: 1/χ ≈ 0.90 ± 0.03 at 100 K and ≈ 3.35 ± 0.03 emu⁻¹ Oe mol at 300 K; χ(100 K) ≈ 1.12 emu Oe⁻¹ mol⁻¹. (c) M(T), 2–50 K, 500 Oe: H ∥ c (right axis) peaks at ≈ 3.6 μB/f.u. and falls to ≈ 0 below ≈ 15 K; H ⊥ c (left axis) peaks at ≈ 0.235 μB/f.u. at ≈ 19 K, minimum ≈ 0.135 near 10 K, ≈ 0.165 at 2 K. (d) ρzz(T), H = 0, I ∥ c: ≈ 35 μΩ cm at 2 K, ≈ 102 μΩ cm at 300 K (ratio ≈ 2.9); kink marked T_N in inset near 19 K.
- Text, p. 3–4: "T N ) ∼ 19 K"; Curie–Weiss fit 100–300 K with χ = C/(T−θ) + χo gives "θ ∼ 29 K"; "µ²eff = 8 C"; "∼ 10.2 µB per Tb3+"; free-ion value "9.7 µB". C and χo are not given; no uncertainties.

**Fig. 3 (p. 4), Eqs. (1)–(4).** (a) Cp(T) 2–250 K, with the fit of Eq. (1) (fitted above 80 K): Cp(250 K) ≈ 1180 J mol⁻¹ K⁻¹ (dashed line); peak ≈ 590 J mol⁻¹ K⁻¹ near 19 K. (b) Cmag/T (left axis, J mol⁻¹ K⁻²; the caption calls it Cmag(T)) and Smag (right axis): Cmag/T peak ≈ 30 at ≈ 18.7 K, ≈ 3.3 just above the peak, ≈ 0 above ≈ 40 K. Smag ≈ 50 ± 1 J mol⁻¹ K⁻¹ at the peak (lower dashed line at ≈ 50), ≈ 56 just above it; Smag ≈ 84 ± 1 J mol⁻¹ K⁻¹ at 42–50 K (upper dashed line), slightly decreasing above ≈ 45 K.
- Eq. (1): C = γT + m C_Debye + (1 − m) C_Einstein; Eqs. (2), (3): Debye and Einstein functions; Eq. (4): Smag = ∫ Cmag/T′ dT′.
- Text, p. 4: "1200 J mol−1 K−1" at 250 K, "close to the 3N R"; fit "m = 0.82, θD = 484.2 K, θE = 124.7 K, and γ = 146 mJ mol−1 K−2", no uncertainties; "Smag reaches approximately 6Rln(3) at TN"; at 50 K the entropy "does not reach the expected value of 6Rln(13)".

**Fig. 4 (p. 5).** M(H). (a) 2 K, H ∥ c, sweep segments numbered 1–4: saturation ≈ 54 ± 1 μB/f.u.; virgin curve (1) rises from ≈ 1.05 T to ≈ 1.6 T; from saturation (2) M stays ≈ 54 down to H = 0, drops to ≈ 0 at ≈ −0.2 T, stays ≈ 0 to ≈ −0.85 T, reaches −54 at ≈ −1.3 T; (4) from −54, jump to ≈ 0 at ≈ +0.2 T, then rise from ≈ 0.8 T to ≈ 1.3 T. Reading uncertainty ±0.05 T. (b) 3 K and 5 K: narrower loops. (c) 7–25 K: no hysteresis; near-linear rise to ≈ 53 μB/f.u. by ≈ 0.7 T at 7–15 K. (d) H ⊥ c, 2–20 K, ±7 T: M ≈ 25–27 μB/f.u. at 7 T; at 2 K a step of ≈ 8–10 μB/f.u. at ≈ 5.5–6.5 T on the up sweep and ≈ 3 T on the down sweep; at 15 K at ≈ 3.5–4 T without hysteresis; 20 K curve nearly linear.

**Fig. 5 (p. 6).** (a) M(T), ZFC and FCW, H ∥ c, 0.1–2 T: peak values ≈ 7.2 (0.1 T, ≈ 19 K), ≈ 14.5 (0.2 T), ≈ 21.5 (0.3 T), ≈ 35.5 μB/f.u. (0.5 T, ≈ 16.7 K), each ±0.5; 0.5 T FCW plateau ≈ 12.5 below 10 K; 0.7 T: ZFC steps from ≈ 0 to ≈ 50 near 5 K. (b) Cp(T) at 0.1–2 T, H ∥ c: peak ≈ 510 J mol⁻¹ K⁻¹ at 0.1 T, moving down in temperature and height with field; none visible at 1 and 2 T.

**Fig. 6 (p. 7).** ac susceptibility (ac field 9 Oe; 93 Hz for (a)–(d)); the field direction is not stated. (a) 1000 Oe: χ′ peak ≈ 1.17 emu Oe⁻¹ mol⁻¹ at ≈ 19 K, ≈ 0.5 at 25 K; χ″ peak ≈ 0.16 at ≈ 18 K. (b) 3000 Oe: χ′ peak ≈ 0.93, χ″ peak ≈ 0.34 at ≈ 17.8 K. (c) 5000 Oe. (d) 7000 and 10000 Oe: feature at 3–5 K. (e), (f) 3000 Oe, legend 273, 93, 29, 13, 3, 1 Hz: χ′ peak from ≈ 1.62 (1 Hz) to ≈ 0.76 (273 Hz); χ″ peak from ≈ 0.49 (1 Hz) to ≈ 0.25 (273 Hz). (g) τ versus Tf, five points read as (17.51 K, 1.0 s), (17.57, 0.33), (17.64, 0.14), (17.72, 0.075), (17.76, 0.03), ±0.01 K; printed "Tg = 17.26 ± 0.01 K". (h) log f versus log(Tf/Tg − 1), five points with log f ≈ 0, 0.48, 0.85, 1.11, 1.46 (f ≈ 1, 3, 7, 13, 29 Hz); printed "τ0 = 4.82 x 10−9 s", "zν = 4.497".
- Text, p. 7: τ = τ0(Tf/Tg − 1)^(−zν), with "τ is inverse of the applied frequency (f )".

**Fig. 7 (p. 8).** ρzz(H) (I ∥ V ∥ H ∥ z): (a) 2 K: virgin state ≈ 34.6 μΩ cm at H ≈ 0, drop to ≈ 29.3 near 1.3 T, ≈ 33.0 at 9 T; later sweeps ≈ 29.0 at H = 0, small peaks to ≈ 29.6 near ∓0.6 T. (b) 3 K: virgin ≈ 34.6; later peaks ≈ 32.2. (c) 5 K: peaks ≈ 35.3. (d) 7–30 K. ρxx(H) (I ∥ V ∥ x, H ∥ z): (e) 2 K: virgin ≈ 33.8 at H ≈ 0; ≈ 32.6 after the transition; ≈ 35.3 at +9 T, ≈ 36.2 at −9 T; later peaks ≈ 38.6 near ∓0.5 T. (f) 3 K: virgin ≈ 37.1; peaks ≈ 38.5. (g) 5 K: peaks ≈ 38.5. (h) 7–30 K: at H = 0 ≈ 39 (7 K) to ≈ 45.3 (30 K); 25 K curve ≈ 38.1–38.6 between 4 and 9 T. Reading uncertainty ±0.1 μΩ cm.

**Fig. 8 (p. 9), Eqs. (5)–(7).** I ∥ x, V ∥ y, H ∥ z. (a), (b) as-measured ρyx(H) at 2 K, 3 K: ≈ −3.7 at −9 T, ≈ −8.6 μΩ cm at +9 T; at H = 0 the two remanent branches read ≈ −5.5 and ≈ −6.6 μΩ cm (±0.1). (c) antisymmetrized ρyx, 7–20 K: step of ≈ −0.62 μΩ cm by ≈ 0.8 T, then linear, ≈ −1.65 at 6 T. (d) σyx(H), 2–5 K, 2–6 T: ≈ 830 → ≈ 1520 S cm⁻¹. (e) σyx(H), 7–25 K. (f) 7 K ρyx with fit of ρyx = R0H + RsM; R0 and Rs not given. (g) "σAyx (saturation)" versus T: ≈ 497 (2 K), 493 (3 K), 488 (5 K), 445 (7 K), 473 (10 K), 358 (15 K), 282 (18 K), 222 (20 K), 65 S cm⁻¹ (25 K), ±5. (h) ρAyx/ρxx versus ρxx: seven distinguishable points, (34.40, −0.01305), (34.45, −0.0129), (34.53, −0.01275), (34.85, −0.01245), (35.62, −0.0108), (36.18, −0.0095), (38.03, −0.00565), ρxx in μΩ cm, ±0.0001; printed "A = −0.083 ± 0.001", "B = 2036.32 ± 40.59 S cm−1". (i) reconstructed contributions at 2, 3, 5, 7, 10, 15, 20, 25 K: "Skew scattering" ≈ +2410 → +2180; "Intrinsic" ≈ −2040; "Total" ≈ +380 (2 K) → ≈ +150 S cm⁻¹ (25 K), ±30.
- Eq. (5): antisymmetrization; in-text formula σyx = −ρyx/(ρ²yx + ρ²xx); Eq. (6): ρyx = R0μ0H + RsM; Eq. (7): ρAyx = Aρxx + Bρ²xx.
- Text, p. 10: AHC "reaches 500 S cm−1" at 2 K; quadratic term "≈ 2000 S cm−1"; side-jump estimate "∼ 3.5 S cm−1 for a ∼ 11 Å"; skew scattering "≈ 2500 S cm−1"; net "approximately 500 S cm−1".
- Which field ρxx and ρAyx in panel (h) were taken at, and how ρAyx was obtained, are not stated.

**Fig. S1 (supplement, p. 2).** (a) M(H) at 2 K, nominal H ⊥ c, crystal on a quartz holder with GE varnish: linear to ≈ 6 T, jump to ≈ 50 μB/f.u. at the point marked R, then a loop like Fig. 4(a). (b) Resistance versus field, nominal H ⊥ c: ≈ 0.6 (axis unit printed as μΩ), step down near 1.3 T, abrupt jump to a negative value near 7.8 T labelled "Contacts Broken".

## 4. Methods

As stated (p. 2 unless noted):

- **Growth.** Al self-flux; Tb (99.99 %), Ti powder (99.99 %), Al (99.99 %) "mixed in an optimized ratio of 40:3:1000"; 3 g total; alumina crucible in an evacuated quartz tube; 1000 °C at 100 °C/h, 24 h dwell, cooled to 750 °C at 2 °C/h, centrifuged. Crystals "silvery, with a hexagonal cross-section, and approximately 1-2 mm in size".
- **Composition.** EDS (Hitachi TM3000, 15 keV): "close to the stoichiometric ratio of 6:4:43 within the experimental uncertainty". No numbers.
- **Diffraction.** Laue (Proto); θ–2θ on a PANalytical Empyrean, Cu Kα, room temperature.
- **Magnetization.** 7 T Quantum Design MPMS-3, dc and ac; quartz holder for H ∥ c, brass holder for the hard axis, the crystal "firmly clamped between two small quartz rods" (p. 5). ac field 9 Oe, 93 Hz, on dc fields of 1000–10000 Oe; frequency series 1–273 Hz at 3000 Oe (p. 7).
- **Transport and specific heat.** Quantum Design PPMS; "standard linear four-probe geometry", Pt wire and silver paint. ρzz with I ∥ c; ρxx with I ∥ x; Hall with I ∥ x, V ∥ y, H ∥ z (p. 7–8). Fields to ±9 T.
- **Processing.** Curie–Weiss fit 100–300 K with χ0; Debye–Einstein fit above 80 K, extrapolated to all T and subtracted to give Cmag; Hall antisymmetrized (Eq. 5) for 7–25 K at all fields and for 2–5 K above 2 T only; raw ρyx shown at 2 and 3 K; ordinary part taken from "the linear fit of the high-field region of the σyx(H)"; scaling fit Eq. (7).

**Sample lists.** The paper names one compound, Tb6Ti4Al43, and never gives sample identifiers or counts. Abstract: "single-crystalline Tb6Ti4Al43". Methods: "Single crystals of Tb6Ti4Al43 were grown". Results: "the single crystal", "this crystal". Conclusion: "we have synthesized single crystals". The figures do not say which crystal each data set comes from, or whether magnetization, specific heat, ρzz, ρxx and Hall data come from the same crystal. Two crystal photographs appear in Fig. 1(c), (d).

**Left unstated** (a reader would need these):

- Number of crystals measured, and which crystal gave which data set; whether any result was reproduced on a second crystal.
- Sample dimensions, shapes and masses for magnetization, specific heat and each transport geometry; the demagnetizing factor; whether any demagnetization correction was applied.
- The field direction for the ac susceptibility and for the specific heat in zero field (Fig. 5(b) states H ∥ c).
- The thermal and field history before each isotherm (whether the sample was warmed above T_N and cooled in zero field before each "virgin" curve), sweep rates, and the remanent field of the magnets.
- EDS numbers; any structure refinement, atomic positions or Tb–Tb distances; uncertainties of the lattice parameters.
- Contact geometry and dimensions for ρzz on a 1–2 mm crystal; the geometric uncertainty of the resistivities; current used.
- Fit values C and χ0 (Curie–Weiss), R0 and Rs (Eq. 6); uncertainties of θ, μeff, γ, θD, θE, m, zν, τ0.
- How ρAyx in Fig. 8(h) was extracted and at which field ρxx was taken; why Fig. 8(h) shows fewer points than Fig. 8(g).
- Which frequencies enter Fig. 6(g), (h); how Tf was located; the temperature step.
- Whether the in-plane direction for H ⊥ c was a, a* or unspecified.

## 5. Supplementary material

Supplied (arXiv ancillary file `Supplementary_Material_Tb6Ti4AL43.pdf`, 3 pages): Section S1 and Fig. S1, crystal reorientation for H ⊥ c. The main text refers only to Fig. S1 [33]; nothing referred to is missing.

## 6. Data and code availability

The paper has no data-availability or code-availability statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Tb atoms form a distorted kagome lattice | Abstract; p. 3, Fig. 1(b) | 1 |
| H2 | Antiferromagnetic ordering at ∼19 K | Abstract; Figs. 2, 3 | 2 |
| H3 | Pronounced magnetic anisotropy, easy axis c | Abstract; Figs. 2(c), 4 | 2 |
| H4 | Strong metamagnetic switching for H ∥ c with asymmetric hysteresis at low T | Abstract; Fig. 4(a), (b) | 2 |
| H5 | A spin-flop transition for field in the ab plane | Abstract; Fig. 4(d) | 2 |
| H6 | Field-induced states give pronounced magnetoresistance anomalies | Abstract; Fig. 7 | 2 |
| H7 | An anomalous Hall contribution, 500 S cm⁻¹ | Abstract; p. 10, Fig. 8(g) | 2 |
| H8 | A significant intrinsic contribution to the anomalous Hall conductivity, showing Berry-curvature effects from momentum-space topology | Abstract; p. 10, Fig. 8(h), (i) | 3 |
| H9 | Interplay of spin, charge and lattice degrees of freedom | Abstract; Conclusion | 2 |
| H10 | A promising platform for electrically readable magnetic switching, spin manipulation and magneto-mechanical functionalities | Abstract; Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 2, 5–6): Were sample dimensions recorded and was a demagnetization correction applied? With M_s ≈ 54 μB/f.u., is the demagnetizing field comparable to the ≈ 1 T switching field and to the width of the transitions?
- Q-2 (Fig. 2(a), Fig. 5(a)): The peak magnetization at T_N is proportional to field from 0.05 T to 0.5 T (≈ 72 μB/f.u. per tesla). Is that slope set by the sample's demagnetizing factor?
- Q-3 (Fig. 6 versus Figs. 2, 5): χ′ac at 1000 Oe peaks at ≈ 1.2 emu Oe⁻¹ mol⁻¹, while dc M/H at 0.1 T is ≈ 40 emu Oe⁻¹ mol⁻¹ at the same temperature. Why do the scales differ by a factor of about 30?
- Q-4 (Fig. 6(e)–(h)): The legend lists 273, 93, 29, 13, 3, 1 Hz, but the five points fitted correspond to about 1, 3, 7, 13, 29 Hz. Which frequencies were fitted, and why were 93 and 273 Hz left out?
- Q-5 (Fig. 6(g), (h)): How well do five points spanning 0.25 K and 1.5 decades constrain Tg, zν and τ0? Is "± 0.01 K" on Tg realistic?
- Q-6 (p. 4, Fig. 3): The lattice specific heat is a Debye–Einstein fit above 80 K, with no non-magnetic reference compound. Does that fit absorb crystal-field (Schottky) contributions above 50 K, and does that affect the entropy argument?
- Q-7 (p. 4): Is γ = 146 mJ mol⁻¹ K⁻² from a fit above 80 K meaningful?
- Q-8 (p. 4): Smag(T_N) is read as ≈ 50 J mol⁻¹ K⁻¹; 6R ln 3 is 54.8. Is "approximately 6Rln(3)" within the uncertainty of the subtraction?
- Q-9 (Fig. 4(d), Fig. S1): Could the step for H ⊥ c be the c-axis metamagnetic transition seen through a misaligned field component, given that the crystal tends to rotate?
- Q-10 (Fig. 2(c)): Is a finite magnetization for H ⊥ c below T_N evidence of "uncompensated moments", or the ordinary transverse susceptibility of an antiferromagnet?
- Q-11 (Fig. 7(a), (e), (f)): The virgin ρxx at H ≈ 0 reads ≈ 33.8 μΩ cm at 2 K but ≈ 37.1 at 3 K, while later sweeps peak at ≈ 38.6 at both. Was the 2 K run started from a zero-field-cooled state?
- Q-12 (Fig. 7(a)): After saturation the M ≈ 0 plateau at 2 K has ρzz ≈ 29.6 μΩ cm, against ≈ 34.6 in the virgin state. Is the state reached from saturation the same as the zero-field-cooled antiferromagnetic state?
- Q-13 (Fig. 8(a), (b)): The as-measured ρyx has an offset of about −6 μΩ cm (≈ 18 % of ρxx). How much of the structure near the transitions is longitudinal pickup?
- Q-14 (Fig. 8(g) versus (h), (i)): Panel (g) gives 497 S cm⁻¹ at 2 K and 65 at 25 K; the values in panel (h) imply ≈ 380 and ≈ 150, as does the "Total" curve in (i). Why do they differ?
- Q-15 (Fig. 8(h)): The fit spans ρxx = 34.4–38.0 μΩ cm and temperatures 2–25 K, across T_N ≈ 19 K. Is Eq. (7) applicable when the magnetization changes over the range? How sensitive are A and B to the highest-temperature points?
- Q-16 (p. 10): A skew-scattering term of ≈ 2400 S cm⁻¹ at σxx ≈ 2.9 × 10⁴ S cm⁻¹ is a Hall angle of ≈ 8 %. Is that plausible for this conductivity?
- Q-17 (abstract, p. 10): What evidence is there for "momentum-space topology" or a "topological band structure", given that no band-structure calculation or spectroscopy is shown?
- Q-18 (abstract): Which measurement probes the "lattice" degree of freedom?
- Q-19 (p. 3): Lattice parameters are compared with Yb6Ta4Al43 [22]; were values for Tb6Ti4Al43 itself available in [22, 23]?
- Q-20 (p. 3, Fig. 1(b)): What are the Tb–Tb distances within and between layers? Is the nearest Tb neighbour in the kagome layer?
- Q-21 (references): The titles printed for [30] and [32] differ from the titles on their Crossref records; [42] carries a correction notice. Does any of this matter for how they are used?
- Q-22 (p. 2): What were the measured EDS compositions?
- Q-23 (p. 7): τ is defined as 1/f rather than 1/(2πf). Does this change τ0?
