# Phase 0: Extraction

Paper read in full from `paper.pdf` (14 pages: main text pp. 1–8, references pp. 8–10, Supplemental Material pp. 11–14, bundled in the same PDF) with `pdftotext -layout`; Figs. 1–6 were viewed as images rendered at 300 dpi and cropped. Page numbers below are PDF pages.

## 1. Bibliographic header

- Title: Field-induced shift and broadening of the superconducting transition in strained epitaxial V/Pd bilayers
- Authors as printed: Sven Backlund, Daniel Primetzhofer, Gunnar K. Pálsson, Vassilios Kapaklis (Department of Physics and Astronomy, Uppsala University)
- Preprint server: arXiv, cond-mat.mtrl-sci; identifier arXiv:2612.17190; version reviewed v1 (submitted 10 Dec 2026). Publicly available.
- Listing comments: "10 pages, 6 figures, 4 pages supplemental material" (the PDF has 14 pages in all: 10 pages up to the end of the reference list plus 4 pages of supplement, as the listing says; corrected in Phase 7).
- Landing page (https://arxiv.org/abs/2612.17190v1, opened in this run): no correction, expression of concern, retraction or withdrawal notice; no ancillary files listed; DOI "pending registration".
- No published version was found; none is cited.

## 2. Abstract (verbatim; the listing's abstract is the same as the paper's, apart from line breaks)

"Vanadium films are candidates for superconducting electrodes in Josephson junctions, where any finite resistance of the electrodes causes dissipation. We measure the resistive transition of two Pd-capped epitaxial V films on MgO(001), 122 and 90 Å thick, in a perpendicular magnetic field. The two films have nearly the same extrapolated resistive upper critical field but exhibit a different response. In the thicker film, the field mainly shifts the transition to lower temperatures, and after correction for this shift the low-resistance parts of the curves approximately coincide. In the thinner film, the field also broadens the low-resistance tail, which is approximately Arrhenius, consistent with thermally activated vortex motion. This film has a higher sheet resistance and a lower transition temperature Tc, and hence a softer vortex lattice. If the uncapped V had the bulk Tc, the proximity effect of the Pd cap would account for the Tc of the thicker film. The thinner film has an additional suppression of Tc, together with an out-of-plane expansion of its V lattice beyond the elastic prediction."

## 3. Figures, tables and equations

**Fig. 1 (p. 2).** (a) Schematic MgO(001)/V/Pd, in-plane compression a_s = a_MgO/√2 (−1.6%). (b) Out-of-plane lattice parameter c and Tc versus V thickness (Table I); coherent-elastic line, bulk-V lines, Eq. (7) curve with d_Pd = 4.8 nm, bulk Tc0 and η = 0.32 fitted to the 122 Å film; arrows for films with no transition above 1.9 K. Read from the 300 dpi crop: c(49 Å) ≈ 3.137, c(75 Å) ≈ 3.20, c(122 Å) ≈ 3.08 Å, consistent with Table I; Tc points at 122 Å ≈ 3.2 K and 90 Å ≈ 2.1 K. (c) Schematic of vortices on a local-Tc map. (d) Schematic R/Rn versus T* = T + μ0H/S: top, common shift; bottom, extra low-R broadening.

**Table I (p. 2).** Films measured in transport (d_V, d_Pd in Å from XRR; c in Å from V(002); Δc/a_V; RRR; Tc). Values as printed:

| d_V | d_Pd | c | Δc/a_V (%) | RRR | Tc (K) |
|---|---|---|---|---|---|
| 49(1) | 49(1) | 3.137 | 3.63 | 2.3 | < 1.9 |
| 58(1) | 50(1) | 3.089 | 2.05 | 4.6 | < 1.9 |
| 75(1) | 51(1) | 3.202 | 5.78 | 2.0 | < 1.9 |
| 90(1) | 47(1) | 3.099 | 2.38 | 3.2 | 2.125(1) |
| 122(1) | 48(1) | 3.080 | 1.75 | 5.8 | 3.189(3) |

No uncertainty is given for c. Tc is the temperature-axis intercept of a linear fit to H50(T). Tc changes by up to 0.02 K with fit window or WHH form (caption; S3).

**Table II (p. 3).** 122 Å / 90 Å: S = 0.206(1) / 0.313(3) T/K; S from 10% and 90% criteria 0.20–0.24 / 0.26–0.35 T/K; ξ(0) = 22.41(4) / 22.23(9) nm; μ0H50(0) linear 0.655(2) / 0.666(5) T; WHH 0.489(4) / 0.470(4) T; D = 5.34(2) / 3.50(3) cm²/s; R□ = 3.10 / 9.98 Ω (edge row); diagonal row 2.5 / 7.0 Ω.

**Eq. (1)** μ0Hc2⊥ = Φ0/(2πξ²) = S(Tc − T). **Eq. (2)** D = 4k_B/(πeS). **Eq. (3)** R(T,H)/Rn = F(T*), T* = T + μ0H/S. **Eq. (4)** R = R0 exp[−U0(H)/k_BT]. **Eq. (5)** R_shift(T,H) = R(T + μ0(H − H_ref)/S, H_ref). **Eq. (6)** σ_AL = e²/(16ħε), ε = ln(T/Tc). **Eq. (7)** ln(Tc0/Tc) = η (N_Pd d_Pd / N_V d_V) ln(1.13 θ_D/Tc0), θ_D = 380 K. Supplement: Eq. (S1) geometric factor, (S2) WHH, (S3) U0 = U* ln(H0/H), (S4) c = a_V − (2C12/C11)(a_MgO/√2 − a_V).

**Fig. 2 (p. 4).** H_x(T), x = 1…99%, for both films, with linear and WHH fits to H50; (c) H50/(S Tc) versus t. Read from the crop: 122 Å, H50(1.9 K) ≈ 0.265 T, H99(1.9 K) ≈ 0.45 T, H90(1.9 K) ≈ 0.31 T (each ±0.005 T); H99/H50 ≈ 1.7 and H90/H50 ≈ 1.17 at 1.9 K. 90 Å, H50(1.9 K) ≈ 0.071 T, H1(1.9 K) ≈ 0.037 T, H99(1.9 K) ≈ 0.133 T (±0.002 T). Fig. 2c: the 122 Å points lie on the line 1 − t down to t ≈ 0.6.

**Fig. 3 (p. 4).** (a,b) R/Rn versus T* for all R(H) scans; dotted line is the 3 mΩ floor (R/Rn ≈ 2×10⁻³ for 122 Å, ≈ 6×10⁻⁴ for 90 Å). (c) Widths in T* of lower (1%–50%) and upper (50%–90%) halves versus H50. Text and figure agree: 122 Å lower half ≈ 83–97 mK, 81 mK at 0.27 T (read ±5 mK); upper half 29 → 223 mK; 90 Å lower half 27 → 109 mK over μ0H50 = 0.01–0.07 T; upper half 33 → 59 mK.

**Fig. 4 (p. 5).** (a) R versus 1/T at 10–40 mT, 90 Å, with Arrhenius fits and R_shift curves. (b) U0/k_B versus H with fit U* ln(H0/H) and shift-only values. Read from the crop (±5 K): 319 K (5 mT), 236 (10), 196 (15), 179 (20), 165 (25), 157 (30), 150 (35), 145 (40), 140 (45 mT); shift-only (H_ref = 10 mT): 236 → ≈ 214 K at 45 mT. Text: measured −41% and shift-only −9% between 10 and 45 mT; at 45 mT measured 17%–50% below shift-only for H_ref = 5–20 mT. S5: U*/k_B = 78 K, μ0H0 = 0.23 T.

**Fig. 5 (p. 6).** Zero-field transition of the 90 Å film at 0.01, 0.1, 1 mA, and V(I) at three temperatures. a = 1.98 (2.125 K, from the 0.1 and 1 mA points only), 1.16 (2.150 K), 1.03 (2.175 K). Midpoint shifts by ≈ 25 mK between 0.01 and 1 mA (read from 5a, ±5 mK; S5 states 10–12 mK per decade).

**Fig. 6 (p. 6).** (a) Excess conductance Δσ□ versus ε against the 2D AL line. Read: 122 Å, Δσ ≈ 2.4×10⁻² S at ε ≈ 0.035 against σ_AL ≈ 4.3×10⁻⁴ S (ratio ≈ 55); 90 Å, Δσ ≈ 3.6×10⁻³ S at ε ≈ 0.035 (ratio ≈ 8) and ≈ 1×10⁻³ S at ε ≈ 0.1 (ratio ≈ 7). (b) H99 and H50 lines; the linear fit of H99 above Tc extrapolates to 3.66 K (122 Å) and 2.36 K (90 Å) (text).

**Supplement (pp. 12–14), values the claims rest on.** S1: F = 2.385 (122 Å) and 2.194 (90 Å) with image contacts, 4.196 and 3.092 for an infinite sheet; diagonal rows give R□ 18% and 30% lower; K = 0.23–0.29 A/m at 1 mA (90 Å). S2: R_Pd ≥ 15.7 Ω (49 Å film), ρ_Pd ≥ 7.7 µΩ cm; R_V is 1–1.25 (122 Å) and 1–2.8 (90 Å) times R□. S3: H50 fits; Tc standard error 3 and 1 mK; WHH 7.5% below the line at t = 0.6; RMS 2.4–3.6 times larger. S4: widths of the 122 Å lower half 81–97 mK (linear interpolation) and 65–83 mK (ln R interpolation), slopes 18 ± 20 and 70 ± 9 mK/T; g = 0.009 ± 0.010 and 0.045 ± 0.006 T/K². S5: ε0d/k_B ≈ 3.8×10³ K (90 Å, T = 0), 2.65 ε0d(0)/k_B ≈ 1.0×10⁴ K, ε0d/16π ≈ 200 K, 70–200 K with R_V; a_0 and hop energies 23 K (5 mT) and 8 K (45 mT); U0 changes ≤ 3% with window end; the log form "is not established by these data alone". S6: onset 0.35–0.72 K and 0.08–0.28 K above Tc. S7: d* = 13.3 nm (1.09 d_V) and 6.3 nm (0.70 d_V); with diagonal rows 16.2 and 9.0 nm. S8: c = 3.078 Å, volumes −1.5% and −0.9%, hydrostatic estimate ≈ 0.1 K, inverse-thickness law d0 = 50 and 55 Å, Tc = 2.4 K for the 90 Å film.

## 4. Methods (as stated)

- Substrates MgO(001), annealed 1000 °C UHV; V dc-sputtered in 5 mTorr Ar at 538 °C, 0.08 Å/s; Pd cap deposited at room temperature (p. 2). Thicknesses from XRR fits (GenX); c from V(002) position; both quoted from the series of Ref. [1] (a 2025 master's thesis).
- Five films measured in transport; only d_V = 122 and 90 Å superconduct above 1.9 K (p. 2). One film of each thickness; no repeat films or repeat cooldowns are mentioned.
- Quantum Design PPMS DynaCool, four-probe ac, 1 mA, 33.6 Hz, field perpendicular; unpatterned 10 × 10 mm² films; collinear Al-wire row bonded to the Pd cap (p. 2; S1). All data shown use the row parallel to a substrate edge.
- Field scans at fixed T: 90 Å grid 1.90–2.40 K in 20 mK steps, 0–0.2 T in 5 mT steps; 122 Å grid 1.9–4.0 K in 0.1 K steps, 0–0.6 T in 10 mT steps (pp. 2–3).
- Rn = median of the three highest-field points of each scan; H_x defined at R = (x/100)Rn; H50 used as Hc2⊥ estimate (p. 3).
- Tc and S from linear fit of H50 at temperatures where R(H=0) < 0.01 Rn (p. 3; S3).
- Arrhenius fit: ln R versus 1/T at fixed field for 10⁻³ < R/Rn < 0.2 and R > 3 mΩ, 3–6 temperatures per field, 0.7–1.9 decades (p. 5).
- Shift-only reference by Eq. (5) at H_ref = 10 mT, interpolated linearly in ln R between grid temperatures (p. 5; S5).
- Aslamazov–Larkin and BKT estimates from R□ (p. 6; S6). Effective thickness d* from R□ and D (S7).
- AI use disclosure (p. 8): an AI model "as a tool for the development of the analysis code and the data analysis, including the fits, interpolations, and figures, and for the revision of the text"; the authors state they checked fitted parameters, figures, equations and references.

**Left unstated:** uncertainty on c and on the XRR thicknesses beyond ±1 Å; the in-plane lattice parameter (not measured; S8); the XRD and XRR data themselves (in Ref. [1]); number of independent films or cooldowns per thickness; temperature calibration and thermometry accuracy of the PPMS at 1.9–2.4 K and temperature stability during field sweeps (only "stabilized" is stated); field-sweep rate and magnet remanence/offset at fields of 5–10 mT; Pd cap resistivity for the measured films (taken from the 49 Å film as a bound); the noise level behind the "3 mΩ resolution floor"; the interpolation rule in the main-text widths; the nuclear-reaction-analysis detection limit and which film was analysed; the sample list in Ref. [1] from which "a 73 Å film" is drawn.

**Sample lists as given in each section.** Abstract: two films (122, 90 Å). Introduction (p. 1): "the two films of the series that are superconducting above 1.9 K, with V thicknesses of 122 and 90 Å". Methods/Table I: five films (49, 58, 75, 90, 122 Å). Results: two films. Discussion (pp. 7–8): five films (122, 90, 75, 58, 49 Å) in the Tc and RRR discussion; NRA on "a 73 Å film" (not in Table I; the closest entry is 75(1) Å). Fig. 1b: the five films plus two open circles (≈ 200 and ≈ 500 Å) from Ref. [1] for which no Table I entry or Tc is given. Transport figures show data for 122 and 90 Å only.

## 5. Supplementary material

The Supplemental Material (S1–S8, pp. 12–14) is bundled in the arXiv PDF and was read. The main text cites it as "[29] See Supplemental Material at [URL will be inserted by publisher]". Not supplied: the content of Ref. [1] (thesis; XRD/XRR data, NRA result, the thickness series including the 200/500 Å open circles), which several statements rest on. The arXiv listing shows no ancillary files. A search for the thesis returned no record I could open (DiVA host not reachable from this environment).

## 6. Data and code availability

"The data and analysis code that support the findings of this article are available from the contact author upon reasonable request." (p. 8). No repository.

## 7. Headline claims

1. The two films have nearly the same extrapolated resistive upper critical field (and ξ(0) ≈ 22 nm) (Abstract; Table II). Tier 2.
2. In the 122 Å film the field mainly shifts the transition; after the shift the low-resistance parts approximately coincide (Abstract; Fig. 3a,c). Tier 2.
3. In the 90 Å film the field also broadens the low-resistance tail (Abstract; Fig. 3b,c). Tier 2.
4. The 90 Å tail is approximately Arrhenius, consistent with thermally activated vortex motion (Abstract; Fig. 4). Tier 2.
5. The 90 Å film has a higher sheet resistance, lower Tc and hence a softer vortex lattice (Abstract; Sec. III C, S5). Tier 2.
6. If uncapped V had the bulk Tc, the Pd proximity effect would account for the 122 Å Tc (Abstract; Sec. IV, Eq. 7). Tier 2.
7. The 90 Å film has an additional suppression of Tc (Abstract; Sec. IV). Tier 2.
8. The 90 Å film's V lattice expands out of plane beyond the elastic prediction (Abstract; Table I). Tier 2.
9. For thin V electrodes the onset of dissipation cannot be inferred from the critical field alone (Conclusions). Tier 2.

## 8. Open questions

- Q-1 (p. 2, Table I): No uncertainty is given for c, yet the 90 Å excess over the elastic value is 0.021 Å; what is the uncertainty of c, and of the in-plane state?
- Q-2 (p. 7): The text says films of similar thickness differ in c by up to 0.055 Å; is the 0.021 Å excess of the 90 Å film then outside the series scatter?
- Q-3 (p. 7): NRA found no hydrogen "in a 73 Å film of this series"; which film is this (Table I lists 75 Å), what is the detection limit, and were the two measured films analysed?
- Q-4 (pp. 4–5, S4): The 122 Å grid is 0.1 K and 10 mT (≈ 50 mK in T*), comparable to its lower-half width; does the contrast with the 90 Å film (20 mK, 5 mT grid) survive equal sampling?
- Q-5 (p. 5, Fig. 4a): Does an Arrhenius form discriminate from ln R linear in T over the fitted windows (ΔT/T ≈ 3–7%)?
- Q-6 (p. 5, S5): The current at 1 mA gives hop energies of 8–23 K at T ≈ 2 K; is Eq. (4), which requires small drive, applicable, and does the broadening persist at low current?
- Q-7 (S4): With the local slope allowed to vary with local Tc, how large is the contribution to the 90 Å tail broadening, and how does it change the shift-only baseline?
- Q-8 (p. 7, Eq. 7, S8): The "additional suppression" is measured against a constant-η baseline, while the text states that η should rise as d_V falls; what does the data say once η(d_V) is allowed?
- Q-9 (p. 7): η values depend on the assumed Tc0 of uncapped V; no uncapped or differently capped V film is measured. Is Tc0 = 5.4 K reachable for 12 nm strained films?
- Q-10 (S1): R□ differs by 18–30% between the two contact rows; what limits the geometric factors, and does the nonlinear response at 1 mA change them?
- Q-11 (S7): d* for the 90 Å film is 0.70 d_V (1.00 d_V with the diagonal row), below d_V; does this indicate a limit of the single-layer dirty-limit relation for the bilayer?
- Q-12 (p. 5): the fixed-field R(T) is built from field scans at fixed T on a 20 mK grid; is any interpolation in H or T used, and does it affect U0?
- Q-13 (p. 8): Data and code "upon reasonable request": is there a repository for the field-scan data and the analysis code?
- Q-14 (p. 2, p. 11): Reference [29] gives a placeholder URL for the Supplemental Material; the supplement is in the arXiv PDF.
- Q-15 (p. 1, p. 11): Ref. [1] is the only source for the c(d_V) series, XRR thicknesses and NRA; is it publicly available?
