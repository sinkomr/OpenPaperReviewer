# Phase 0: Extraction

Pages are PDF pages of arXiv v1 (page 1 = abstract and Fig. 1; page 7 = references). Values read off plots come from panels cropped and enlarged at 300–400 dpi.

## 1. Bibliographic header

- **Title:** Experimental realization of loss-induced quadrupole topology from a gapped trivial insulator in RLC circuits
- **Authors (as printed):** Wenxue He, Chen Wang, Fan Yang, Hechen Ren (Tianjin University, China)
- **Server:** arXiv, cond-mat.mes-hall; identifier arXiv:2611.02435; version reviewed v1, submitted 2 Nov 2026 (PDF dated 3 Nov 2026)
- **Public:** yes (arXiv). Listing page opened 2026-12-18: no comments, no journal reference, no correction, retraction or expression-of-concern notice found. The listing offers PDF, HTML and TeX source; it lists no ancillary files.
- **Source files:** the arXiv TeX source (`electric_qqi_v22.tex`, four figure PDFs, `.bbl`, `.bib`) contains the main text only. It contains no Supplemental Material and no text addressed to a reviewer or to an AI system.

## 2. Abstract (verbatim; the listing abstract is identical)

> Non-Hermitian topological transitions offer a route to controlling topology through dissipation, but their experimental signatures depend on how loss modifies the system's response. Here, we experimentally realize loss-induced quadrupole topology in a square-octagon RLC circuit whose ideal Hermitian limit is a gapped trivial insulator. Patterned grounding resistors introduce on-site loss while the conservative couplings remain fixed. Band spectra and biorthogonal nested Wilson loops identify a loss-driven topological transition accompanied by closure and reopening of the real line gap. Impedance spectroscopy and spatial maps reveal corner-localized responses consistent with the predicted quadrupole phase. Comparing two finite-loss configurations, we observe enhanced corner contrast at stronger patterned loss within the same predicted phase. These results connect dissipation-driven topology to observable boundary responses in RLC circuits.

## 3. Figures, tables and equations

**Eq. (1), p. 2.** Bloch Hamiltonian H(k) = H0(k) − iγ Pin; loss on sublattices b, c, f, g.
- Hermitian limit: λc = √2 (text, p. 2). Loss threshold γ̄c = 2√(λ²−2), so γ̄c ≃ 19.8 at λ = 10 (text, p. 2).

**Eq. (2), p. 2.** U†J(ωc)U = iωc C1 H/t1; grounding resistance R gives γ̄ = 1/(ωc R C1). Mapping holds at ωc only.

**Eq. (3), p. 2.** Zi(ω) = Σn ψnR(i)[ψnL(i)]*/jn(ω). Theory spectra include a uniform numerical conductance ηωcC1 with η = 10⁻³ ("not fitted to the measured linewidths").

**Eq. (4), p. 4.** P(ω) = Σi wi² with wi = |Zi|/Σj|Zj|, N = 128 nodes, 1/N ≤ P ≤ 1.

**Fig. 1, p. 1.** (a) Eight-site square-octagon unit cell (sites a–h; b, c, f, g carry −iγ; bonds t2, t1, −t1; π flux in the square). (b) Phase diagram q_xy versus λ ∈ [0, 12] and γ̄ (axis from 0 to 3000, log above 1).
- Dashed analytic boundary: about 19–20 at λ = 10, about 2.8 at λ = 2, about 24 at λ = 12 (these agree with 2√(λ²−2)).
- Simulated corner-response threshold (orange diamonds), read from the 300-dpi crop with ±5 % reading uncertainty on a log axis: λ = 4 → ≈ 4.1; λ = 5 → ≈ 7.2; λ = 6 → ≈ 9.7; λ = 8 → ≈ 17.5; λ = 10 → ≈ 31.
- Experimental markers: A (λ = 0.1, γ̄ = 0), filled; B (λ = 10, γ̄ = 0), open; C (λ = 10, γ̄ ≈ 1.5×10²), filled; D (λ = 10, γ̄ ≈ 2.3×10³), filled. No marker lies between γ̄ = 0 and γ̄ ≈ 150 at λ = 10.

**Fig. 2, p. 3.** LC circuit, 4×4 cells, λ = 0.1 (C1 = 100 nF, C2 = 10 nF, L1 = 200 nH), nominal fc ≃ 0.777 MHz. (a) photograph; (b) schematic with L1, L2, L3, C1, C2, optional R; (c) ln|Z| spectra, experiment/LTspice/theory, shading = "finite-circuit corner-mode window" (SM S5); (d)–(g) maps.
- Maps at f = 0.241, 0.552, 0.839, 0.272 MHz (ω/ωc = 0.311, 0.710, 1.080, 0.350): edge, edge, corner, bulk.
- Fig. 2(c): theory resonance at ω/ωc ≈ 1, ln Z ≈ 11 (LTspice) and ≈ 9 (theory, with η); measured peak at ω/ωc ≈ 1.08, ln Z ≈ 8 ± 0.2, broad. Shaded window ≈ 0.83–1.15.
- Fig. 2(f) colour scale 0–900 Ω; three corner nodes ≈ 800–900 Ω, bottom-left corner ≈ 150 Ω (± 50 Ω), all other nodes near 0.

**Fig. 3, p. 4.** RLC circuit, 4×4 cells, λ = 10 (C1 = 10 nF, C2 = 100 nF, L1 = 200 nH), mean R = 6.61 mΩ, fc = 1.027 MHz.
- (a)–(c) maps at 0.88, 0.96, 1.04 MHz (bulk, edge, corner), independent colour scales 0–30, 0–25, 0–60 Ω.
- Fig. 3(c): four corner nodes ≈ 58, 55, 52, 42 Ω (±6 Ω from colour scale); most other lossless nodes ≈ 5–20 Ω; one edge node ≈ 25 Ω.
- (d) ln Z spectra, 0.4 ≤ ω/ωc ≤ 1.6; measured curve broader than theory, three bumps near ω/ωc ≈ 0.88, 0.97, 1.05, ln Z ≈ 6.8 ± 0.2.
- (e) normalised P̃ = P/Pmax. Experiment: baseline ≈ 0.47 ± 0.02 far from resonance, peaks at ω/ωc ≈ 0.85 (≈ 0.86), ≈ 0.94 (≈ 0.90), ≈ 1.01 (≈ 0.98 ≈ maximum); readings ± 0.02. Simulation and theory: baseline ≈ 0.08 ± 0.01, one narrow peak at ω/ωc ≈ 1.00 of width ≈ 0.03.
- Theoretical corner-mode window 0.961 < ω/ωc < 1.038.

**Fig. 4, p. 5.** Four configurations, each with ln Z spectrum and a map at ω = ωc.
- (a) (λ, γ̄) = (0.1, 0): corner nodes ≈ 140 Ω (bottom left) and ≈ 110 Ω (other three), ± 10 Ω (colour scale 0–150), all other nodes ≈ 0; measured peak at ω/ωc ≈ 1.08.
- (b) (10, 0): all |Zi| ≤ 1.5 Ω, no corner concentration; theory curve has deep dip to ln Z ≈ −4 at ω/ωc = 1.
- (c) (10, ≈ 1.5×10²), R = 100 mΩ: scale 0–10 Ω; corner nodes ≈ 7–8.5 Ω (mean ≈ 7.8 ± 1); several interior nodes ≈ 9–10 Ω, i.e. at least as large as the corners; measured spectrum peak at ω/ωc ≈ 0.85, theory peak at 1.
- (d) (10, ≈ 2.3×10³), R = 6.61 mΩ: scale 0–60 Ω; corner nodes ≈ 55, 45, 42, 33 Ω (mean ≈ 44 ± 6); other lossless nodes ≈ 8–25 Ω.
- Text values (p. 5–6): corner / all-noncorner ratio 2.677 (c) and 7.671 (d); corner / noncorner-without-intentional-loss 1.452 (c) and 3.870 (d). Ratios of ratios: 7.671/2.677 = 2.87; 3.870/1.452 = 2.67.

**Text values for the disorder simulations (p. 5), data in SM Figs. S3, S4 (not supplied).** Hermitian realizations "retain pronounced corner concentration, including at W = 20 %"; loss-induced circuit (R = 10 mΩ, W = 10 %): corner/all-noncorner = 12.007; one realization per W.

## 4. Methods

**Samples (all on this list; all measured data are from these boards).**
1. LC board: 4×4 cells (128 nodes), λ = 0.1, C1 = 100 nF, C2 = 10 nF, L1 = 200 nH. Data: Fig. 2, Fig. 4(a).
2. RLC board: 4×4 cells, λ = 10, C1 = 10 nF, C2 = 100 nF, L1 = 200 nH. Characterised "without intentional resistive grounding" (Fig. 4(b), Hermitian trivial), then with grounding resistors on b, c, f, g: mean R = 6.61 mΩ (Figs. 3, 4(d)) and R = 100 mΩ (Fig. 4(c)). The text does not say whether (c) and (d) are the same board with resistors swapped or two boards. One board per configuration; no repeat boards.
3. Simulations only: LTspice (Rser = 10 mΩ per capacitor and inductor); circuit-Laplacian theory with η = 10⁻³; disorder simulations with C and L uniformly varied by ±W (single realization per W).

**Procedures (page).**
- Capacitors and inductors "within 4 % of nominal" by measurement (p. 3). L2 and L3 values are not given in the main text (the photograph, Fig. 2(a), shows parts marked "4R2" and "R20").
- Node-to-ground impedance of each of the 128 nodes measured in turn with a TH2826A LCR meter after open/short calibration (p. 3). Measurement and processing in SM S5; nonidealities in SM S6 (not supplied).
- Grounding resistances R: "measured mean resistance 6.61 mΩ" (p. 3); component-based loss estimates, "not direct loss measurements" (p. 4).
- Design frequencies ωc = [(2C1+C2)L1]^(−1/2): fc ≃ 0.777 MHz (LC), 1.027 MHz (RLC). Frequency scans use fc; markers use fref = 1.05 MHz for the RLC board (p. 4).
- Metrics: aggregate impedance Z(ω) = Σi|Zi|; P(ω) (Eq. 4); corner/noncorner ratio of mean |Zi|, corner threshold ratio ≥ 1.1 at ω = ωc (p. 5).
- Topological index: biorthogonal nested Wilson loops on the four-band subspace with Re ε < 0; computed (SM S2).

**What a reader would need that is not stated in the main text.** Uncertainty on any measured |Zi|, R, or ratio; number of repeats; resistor-to-resistor spread of R and how mΩ values were measured; L2, L3 values and boundary-node compensation; LCR drive level, frequency step and cable/fixture correction; the SM definition of the "corner-mode window" and of the threshold metric; the raw data (said to be on Code Ocean); where the Wilson-loop and gap-closing calculations are shown; which noncorner nodes enter the denominators.

## 5. Supplementary material

- Supplied: none. The PDF and the arXiv source hold the main text only.
- Referred to and not available: SM Secs. S1 (flux), S2 (Wilson-loop numerics), S3 (spectra, analytic phase boundary), S4 (circuit mapping), S5 (measurement and simulation procedures, corner-mode windows, threshold metric, P curves in Fig. S5), S6 (nonidealities, modal analysis, loss conventions, critical resistances), S7 (disorder), Figs. S3, S4, S5. The reference list says the SM URL "will be inserted by publisher".
- Search for the missing items: the arXiv listing and the TeX source (no SM, no ancillary files). No published version was found to exist (listing shows no journal reference). The Code Ocean capsule (see Sec. 6) could not be reached from this environment (the host is blocked by the network policy).

## 6. Data and code availability

"The raw data and the data-analysis code supporting the findings of this Letter are openly available in Code Ocean at https://doi.org/10.24433/CO.6211221.v1." (p. 6). Not opened in this run.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | "we experimentally realize loss-induced quadrupole topology in a square-octagon RLC circuit whose ideal Hermitian limit is a gapped trivial insulator" | Abstract; title | 2 (new result in an established framework; its evidence is indirect: impedance maps stand in for the bulk invariant) |
| H2 | Band spectra and biorthogonal nested Wilson loops identify a loss-driven topological transition with closure and reopening of the real line gap | Abstract; p. 2; Fig. 1(b) | 2 |
| H3 | Patterned grounding resistors introduce on-site loss while the conservative couplings remain fixed | Abstract; p. 2 | 1 |
| H4 | Impedance spectroscopy and spatial maps reveal corner-localized responses consistent with the predicted quadrupole phase | Abstract; Figs. 3, 4 | 2 |
| H5 | Enhanced corner contrast at stronger patterned loss within the same predicted phase | Abstract; Fig. 4(c,d), p. 5–6 | 2 |
| H6 | The results connect dissipation-driven topology to observable boundary responses in RLC circuits | Abstract; Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 1, 6): The experiment sits at γ̄ ≈ 1.5×10² and 2.3×10³, 7.6 and 116 times the threshold γ̄c ≃ 19.8, with the Hermitian point at 0. Is the transition itself, or any point between 0 and 150, measured?
- Q-2 (p. 3–4): No measurement of the bulk gap, of its closing and reopening, or of any topological invariant appears in the main text. The abstract places Wilson loops and gap closure next to the experimental results. Are they calculations only?
- Q-3 (p. 3): The measured Hermitian corner resonance (Fig. 2(c,f), Fig. 4(a)) is at ω/ωc ≈ 1.08, not 1; the measured amplitude is about e³ ≈ 20 times below the LTspice peak. Is the shift consistent with the 4 % tolerances?
- Q-4 (p. 3–4): R = 6.61 mΩ is below the 10 mΩ series resistance used for each component in LTspice. How was a mean of 6.61 mΩ measured, with what spread and uncertainty, and how large are trace and contact resistances?
- Q-5 (p. 4, 5): Fig. 3(e): the measured P̃ has a baseline of ≈ 0.47 against ≈ 0.08 in simulation and theory, and three comparable peaks. Does P̃ discriminate the corner response in the measurement?
- Q-6 (p. 5–6): The corner/noncorner ratios 2.677 and 7.671 include 64 grounded nodes whose |Zi| is at most R. Both ratios are about 1.8–2.0 times those that exclude them (1.452, 3.870). Which version defines the 1.1 threshold of Fig. 1(b)?
- Q-7 (p. 5): In Fig. 4(c), several interior nodes read as high as the corners. Is that map corner-dominated?
- Q-8 (p. 5–6): Is the contrast difference between 4(c) and 4(d) larger than board-to-board or repeat-to-repeat variation? No uncertainty is given for any ratio.
- Q-9 (p. 5): Disorder results rest on single realizations per W; "12.007" is quoted to five significant figures. How many realizations were tried, and how many were not selected?
- Q-10 (p. 4): Are the Fig. 3 maps at f = 1.04 MHz (ω/ωc = 1.013) chosen as the best corner frequency, while Fig. 4 maps are at ωc?
- Q-11 (p. 1): The y-axis of Fig. 1(b) is labelled γ/t1 with a 0 tick and a log scale above 1; are the markers' ordinates on the same scale as the diamonds?
- Q-12 (p. 6): The Code Ocean capsule holds the raw data; does it also hold the Wilson-loop code and the simulations?
