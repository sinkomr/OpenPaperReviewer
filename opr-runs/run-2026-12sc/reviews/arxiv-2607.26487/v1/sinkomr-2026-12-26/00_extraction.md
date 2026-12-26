# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Same-spin Andreev reflections in the quantum Hall regime: the role of loss
- **Authors as printed:** Chun-Chia Chen, Jordan T. McCourt, John Chiles, Lingfei Zhao, Kenji Watanabe, Takashi Taniguchi, François Amet, Antonio L. R. Manesco, Harold U. Baranger, Gleb Finkelstein
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier and version:** arXiv:2607.26487v1, dated July 30, 2026 on the paper (submitted 29 Jul 2026)
- **Public:** yes
- **Notices:** none found on https://arxiv.org/abs/2607.26487v1 (one version listed, comment "19 pages, 10 figures", no withdrawal or erratum, no ancillary files).

## 2. Abstract (verbatim; listing and paper agree)

"The interfaces of superconductors and topological materials hold promise for realizing exotic states and excitations. An important example is provided by the chiral Andreev edge states (CAES), which are formed at interfaces between quantum Hall (QH) states and superconductors (SC). CAES combine electron and hole amplitudes which are hybridized via Andreev reflections. This study explores the spin properties of the CAES through selective spin filtering of the QH edge channels. We find robust evidence of spin-flips accompanying the Andreev processes: electrons can be reflected from the superconductor as holes in the same spin channel. We demonstrate that the distribution of the reflection probabilities is exponential and then use random matrix theory to account for this observation. Finally, we observe Andreev reflections in the spin-polarized ν = 1 case, which is enabled by particle loss. Our findings shed light on the mechanism underlying Andreev reflections of spin-polarized chiral states. They also demonstrate the importance of considering non-Hermiticity when constructing topological superconductors in hybrid materials."

## 3. Figures, tables and equations

- **Fig. 1** (p. 2): device schematic; process schematic; Rd, Rd↑, Rd↓ vs VG at 2.0 T (c–e); bias–VG maps, ±5 nA (f–h). In c–e amplitudes reach about +1.6 and −1.5 kΩ (±0.1 kΩ reading).
- **Fig. 2** (p. 3): Rd↑, Rd↓ maps vs VG (2.6–3.6 V) and B (1.70–1.80 T); cuts; Peh histograms (spin-up peak count about 204 near +0.003, spin-down about 183 near −0.004).
- **Fig. 3** (p. 4): (a) log histograms of spin-up Peh at ν = 2 in 1.5–1.7, 1.9–2.1, 2.3–2.5 T with exponential fits; inset αh/αe = 0.44–0.49 (±0.03 reading) at five field ranges. (b) experimental 2D histogram (↑,↓). (c) simulated 2D histogram.
- **Fig. 4** (p. 6): (a) Rd↑ bias–VG map at 2 T, ν = 1 and 2; dashed line at about 10 nA. (b) experimental Peh↑ histograms, ν = 1 and 2, 1.5–1.7 T: electron side reaches 10⁻² near 0.06 (ν = 1) and near 0.09–0.10 (ν = 2). (c) simulation geometry. (d) simulated histograms.
- **Fig. S1–S2** (pp. 11–12): device and second, top-gated device used to test spin filtering at 3 T.
- **Fig. S3** (p. 12): log histograms at ν = 2 (a) and ν = 1 (b) for three field ranges. At 2.3–2.5 T the ν = 1 electron-side fit reaches 10⁻² near 0.016, the ν = 2 fit near 0.052 (±0.003).
- **Fig. S4** (p. 12): 2D histogram, outer product, ratio, histogram of ratio.
- **Fig. S5–S6** (pp. 14–15): measurement setups and Landauer–Büttiker consistency checks.
- **Eq. (1)** Peh = Rd/(h/νe² + Rd). **Eq. (2)** exponential P(|Sij|²), α ∝ 1/N. **Eq. (3)** exponential P(Pe), P(Ph). **Eq. (4)** two-sided exponential P(Peh). **Eq. (5)** (p. 5) independence ratio = 1.
- **Eqs. (S1)–(S6)** Landauer–Büttiker matrices and conversions. **(S7)–(S11)** S-matrix structure; (S10) element distribution; (S11) lossless ν = 1. **(S12)–(S15)** tight-binding model.

## 4. Methods

- Main sample: hBN-encapsulated graphene, graphite back gate under the outer regions, Si gate for the central region, MoRe contacts (Tc ≈ 8–9 K, Hc2 > 10 T); probed superconducting interface about 500 nm (p. 2).
- Second sample: top-gated device for spin-filter test at 3 T (pp. 11–13).
- Sample lists: abstract none; main text "we focus on the sample schematically shown in Figure 1a"; supplement adds one "second device". All main-text data are from the first; Fig. S2 from the second.
- Measurement: differential resistance Rd = dVd/dI; spin-down signal by subtracting the contact-D signal from contact F (p. 2).
- Fields: 2.0 T (Fig. 1), 1.7–1.8 T (Fig. 2), 1.5–2.5 T in ranges (Fig. 3a, S3), 2 T (Fig. 4a).
- Statistics: histograms of VG–B maps; exponential fits (fit window not stated).
- Simulation: Kwant, honeycomb lattice, s = 10, Δ = 5 meV, EZ = 3Δ/4, |m| = 3EZ, disorder δμ ∈ [−3t̃, 3t̃], W = 25 nm, 2000 disorder configurations (pp. 17–18).

Left unstated: measurement temperature; excitation amplitude and frequency; instrument noise floor; number of independent vortex configurations; fit windows and binning; fit uncertainties; spin-filter leakage; the spin–orbit strength α used in the simulation.

## 5. Supplementary material

Supplied inside the same PDF (pp. 10–19). Every item the main text refers to is present.

## 6. Data and code availability

"The data that support the findings of this article are openly available [43, 44]" (p. 7): Zenodo 10.5281/zenodo.21440265 (simulation code and data) and 10.5281/zenodo.21436565 (experimental data and MATLAB scripts). Both were opened in this review.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Holes appear in the same spin channel (spin flips) | abstract; p. 3 | 2 |
| Distribution of reflection probabilities is exponential | abstract; p. 4 | 2 |
| Random matrix theory accounts for it | abstract; p. 4 | 2 |
| Andreev reflection observed at ν = 1 | abstract; p. 5 | 2 |
| It is enabled by particle loss | abstract; p. 6 | 2 |
| Single spin-polarized channel carries both electrons and holes downstream | conclusion | 2 |
| ν = 1 and ν = 2 distributions nearly identical | p. 5; conclusion | 2 |
| Non-Hermiticity matters for hybrid topological superconductors | abstract | 2 |

## 8. Open questions

- Q-1: How pure is the spin filter, and does the F − D subtraction test purity or only linearity? (pp. 2, 12–13)
- Q-2: Do the ν = 1 and ν = 2 distributions agree in field ranges other than 1.5–1.7 T? (Fig. S3)
- Q-3: Is "both αh and αe grow with magnetic field" consistent with histograms that narrow? (p. 4)
- Q-4: How large is the spin-up/spin-down correlation as a number? (p. 5)
- Q-5: Are the αh/αe values stable to the estimator used, and what are their uncertainties? (Fig. 3a)
- Q-6: Is Eq. (S10), stated for complex unitary matrices, the right element distribution? (p. 17)
- Q-7: Is the P12 convention in the text the one used in Eq. (S2)? (p. 14)
- Q-8: Do the deposited simulation data reproduce Fig. 4d, with the parameters the supplement states? (pp. 6, 17–18)
- Q-9: Does the text's "white dashed line" match the yellow line of Fig. 4a? (p. 6)
- Q-10: At what temperature were the data taken? (not stated)
- Q-11: Has Andreev conversion at ν = 1, or an exponential conductance distribution under loss, been reported before? (pp. 4–7)

No text addressed to a reviewer or AI system was found.
