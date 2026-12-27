# Phase 0: extraction

## 1. Bibliographic header

- Title: Saddle Buckling of a Multicellular Alga Driven by Differential Growth
- Authors as printed: Zhao Wang, Sumit Kumar Birwa, Jane Y. Y. Chui, Kyriacos C. Leptos, Raymond E. Goldstein
- Server: arXiv (cond-mat.soft), arXiv:2611.27563, v1 (submitted 20 Nov 2026; paper dated 23 Nov 2026). Publicly available.
- Landing page https://arxiv.org/abs/2611.27563v1 : no withdrawal, correction or other notice; no ancillary files listed. The listing comment says videos are available on an author's website; they were not fetched.
- The paper reports new measurements (imaging of 6 + 6 colonies), so it is in scope for this batch.

## 2. Abstract (verbatim, from the PDF; the listing differs only in markup)

"During development of many simple multicellular organisms there is a complex interplay between cell growth and generation of an extracellular matrix that confers structure. We study this problem quantitatively using Gonium pectorale, a 16-cell alga that transforms from a flat to a buckled shape during growth without cell division or rearrangement. Cell-level measurements and 3D reconstructions show that the 12 peripheral cells grow faster than the central 4, producing hoop stress that selects the saddle mode, whose amplitude displays a continuous bifurcation with classical square root singularity. These results are consistent with a continuum model of differential growth within Föppl–von Kármán theory, which yields information on the mechanical properties of the ECM. Implications of this transformation in evolutionary transitions to multicellularity are discussed."

## 3. Figures, tables, equations

- Fig. 1 (p.1): life-cycle schematic.
- Fig. 2(a) (p.2): edge-on time-lapse, 0–29 h, one colony, bounding rectangle. Scale bar 10 µm.
- Fig. 2(b) (p.2): Q = q/C against ε for six colonies; Q = ε^1/2; β = 0.52 ± 0.05. Data extend from ε ≈ −0.5 to ≈ 0.93.
- Fig. 2(c) (p.2): gp, gc against ξ (six face-on records, mean ± SD), dashed line at mean Lc; inset Δg against ξ. At the dashed line (ξ ≈ 0.23–0.24): gp ≈ 0.20, gc ≈ 0.15, Δg ≈ 0.045 ± 0.005 (read from the 300 dpi panel). Inset reaches Δg ≈ 0.065 only at its right end, ξ ≈ 0.38. Text (p.2): "At the mean critical size Lc … ∆g = 0.065 ± 0.028".
- Fig. 3(a) (p.3): model prestress for λ = 1/2; centre 0.75, hoop −1.25 to −0.5.
- Fig. 3(b) (p.3): peripheral heights ζ/A against θ − θ0, six colonies, 30° bins, cos 2(θ − θ0).
- Fig. 3(c) (p.3): experimental q against ε (−0.06 to 0.12) and "onset-calibrated model" with a shaded band not defined in the caption. At ε ≈ 0.10: data 0.19 ± 0.07, model ≈ 0.16. At ε ≈ −0.006: data 0.04 ± 0.035, model 0.
- Fig. 4 (p.4): schematics; time-lapse of one colony dividing on a chamber floor, 0–4 h.
- Eq. (1) q = a − a0, ε = (L − Lc)/Lc. Eq. (2) g = sqrt(S/S*) − 1, ξ = (L − L*)/L*. Eq. (3) base stresses. Eqs. (4a,b) growth-modified FvK. Eq. (5) linear problem, η = Δg/2Γ. Eq. (6) amplitude equation. Eq. (7) q² ≃ Cg(Δg − Δgc), Cg ≃ 1.08. Eqs. (8)–(15) End Matter.
- Text values: Lc = (46.7 ± 8.9) µm (p.2); ηc(2) = 9.16, ηc(3) = 19.4, ηc(4) = 33.7 (p.3); P2 = (73 ± 9)% (p.3); Γc = (3.5 ± 1.5) × 10⁻³ (p.3); D/K below homogeneous benchmark H²/9 by ≃ 5.4; h = (0.42 ± 0.10)H (p.4). H is defined as the cell-body diameter; its value is not stated.
- Fig. S1: q against ε per colony with power-law fits; records reach ε ≈ −0.53 (colony 6). Fig. S2: gp, gc per colony against ξ. Fig. S3: cell heights against azimuth per colony (amplitudes about 2.5–8 µm). Fig. S4: Pm table (P2 = 79.6, 83.8, 64.2, 72.1, 78.1, 62.8 %). Fig. S5: ECM images, different colonies. Table S1: ηc(m), m = 0…10.

## 4. Methods as stated

- Strain CCAC 3275 B, Volvox medium, 22 °C, about 3800 lx, 14/10 h light/dark.
- Holding: micropipette, about 3 µm inner diameter, manual aspiration on one peripheral cell; mineral oil over the medium.
- Edge-on cohort: six colonies, 1-min intervals, Axiovert 200M, 40× LD Achroplan. Outline by intensity threshold; minimum-area rectangle; per-colony least-squares fit of q ∝ ε^β for ε > 0 (q = 0 below), record before division.
- Face-on cohort: a separate six colonies, Axio Observer Z1, 40× LD Plan-Neofluar, focal series about every 5 min, about 200 µm range, 2 µm steps; projected area of each cell in its sharpest plane.
- 3D: cell centre = lateral position in sharpest plane, height = that focal plane; plane fit to 16 cells; separate least-squares fit of each m to 12 peripheral cells.
- Division imaging: chamber floor, light-induced flagellar adhesion, 1-min intervals.
- Model: two-region disk, λ = 1/2, ν = 1/2, uniform K and D, free edge; Chebyshev collocation.
- Sample lists: "six colonies" (edge-on; Figs. 2b, 3c, S1); "separate set of 6 colonies" (face-on; Figs. 2c, S2); 3D analysis "6 colonies" from face-on series (Figs. 3b, S3, S4).
- Unstated: definition of L in the face-on cohort; value of L* and of H; sizes or times of the frames used for 3D reconstruction; correction of focal depth for refractive index; form of the fitted mismatch curves Δg_i(L) used for Fig. 3(c); what the band in Fig. 3(c) is; how colonies were selected and whether any were excluded; segmentation method for cell areas; number of colonies imaged for Fig. 4 and free-swimming observations.

## 5. Supplementary material

Supplied: supplemental text, Figs. S1–S5, Table S1, movie captions (in the arXiv PDF). Not obtained: Movies 1–3. The reference [23] URL is a placeholder (10.1103/XXX).

## 6. Data and code

"The data that support the findings of this article are openly available [29]" (Zenodo doi:10.5281/zenodo.24037401). The DOI did not resolve on 2026-12-27 (HTTP 404 from doi.org and Zenodo). No code is mentioned.

## 7. Headline claims

1. Flat-to-buckled transition without division or rearrangement (abstract). Tier 1.
2. Peripheral cells grow faster than central ones (abstract). Tier 2.
3. The mismatch gives hoop compression that selects the saddle (abstract, p.3). Tier 2.
4. Saddle identified by 3D reconstruction (abstract, p.3). Tier 2.
5. Continuous onset with square-root singularity (abstract, p.2). Tier 2.
6. Results consistent with the FvK model, including amplitude (abstract, p.4). Tier 2.
7. The model yields mechanical information on the ECM: Γc, h = 0.42 H (abstract, p.3–4). Tier 2.

## 8. Open questions

- Q-1 (p.2): Why is Δg at Lc quoted as 0.065 when Fig. 2(c) shows about 0.045 at the dashed line?
- Q-2 (p.2): Are strains referenced to the first planar state L0 (Theory) or to L* (Eq. 2, SM I C)?
- Q-3 (p.2): Does β = 0.52 hold near onset, or only as a fit over the whole record?
- Q-4 (p.3): Is the collapse in Fig. 2(b) independent of the exponent it is meant to show?
- Q-5 (p.3): How is L defined face-on, so that Lc from edge-on data can be applied?
- Q-6 (p.3): At what sizes were the 3D reconstructions made?
- Q-7 (p.3): Does the Γc uncertainty include the spread of Lc?
- Q-8 (SM I A): Where are the free-swimming saddle observations?
- Q-9 (p.5): Is the data repository accessible?
- Q-10 (p.3): What fit gives Δg_i(L), and what is the Fig. 3(c) band?

No text addressed to a reviewer or an AI system was found.
