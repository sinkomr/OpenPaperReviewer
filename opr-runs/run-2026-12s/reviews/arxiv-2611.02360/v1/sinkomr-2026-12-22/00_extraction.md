# Phase 0: Extraction

## 1. Bibliographic header

- Title: Fermi surface and field-induced Lifshitz transition in the antiferromagnet NbMnP exhibiting an anomalous Hall effect
- Authors as printed: Taichi Terashima, Yuya Hattori, David Graf, Yuki Arai, Hitoshi Sugawara, Hisashi Kotegawa, Ibuki Terada, Michi-To Suzuki
- Server: arXiv:2611.02360v1 [cond-mat.mtrl-sci], 2 Nov 2026 (header "ver1.2", dated November 3, 2026). Public. 6 pages + 7 pages of Supplemental Material in one PDF.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2611.02360v1).

## 2. Abstract (verbatim)

"We performed Shubnikov–de Haas (SdH) oscillation measurements on the Q = 0 antiferromagnet NbMnP, which exhibits a large anomalous Hall effect. The SdH frequencies observed in the low-field region up to 17.5 T are well described by first-principles band-structure calculations based on the B3g + B2u noncollinear magnetic structure determined by neutron diffraction. The effective masses are enhanced by approximately a factor of two relative to the calculated band masses. High-field measurements up to 41.5 T reveal a Lifshitz transition accompanied by a pronounced evolution of the SdH frequency spectrum. These results confirm that first-principles calculations provide a reliable tool for the development of functional antiferromagnetic materials, while also demonstrating that field-induced changes in the Fermi surface itself need to be taken into account in understanding their high-field magnetotransport properties."

The listing abstract is the same (TeX form).

## 3. Figures and tables

- Fig. 1 (p. 3): (a) magnetoresistance, sample A to 17.5 T (≲0.1 K), B 15-41.5 T (≈0.4 K); B∥a reaches Δρ/ρ(0) ≈ 3.1 ± 0.1 and B∥c ≈ 2.7 ± 0.1 at 41.5 T. (b) ρosc/ρbg, B∥a, sample B. (c) FFT: low-field labelled α, γ, δ, ε, ζ (≈ 92, 400, 437, 500, 573 T); high-field peaks also near 250, 750, 850 T.
- Fig. 2 (p. 3): FFT spectra of sample B, φ = -60° to 140°, both field ranges.
- Fig. 3 (p. 4): (a) frequencies vs φ, samples B and R, 7-17.5 T, marker size = amplitude; bands α-ζ shaded. (b) same with calculated branches, bands 59-63, dense below 1400 T. (c) calculated Fermi surfaces.
- Fig. 4 (p. 4): (a) ρosc/ρbg at φ = 50°, sample B, 1/B 0.024-0.110 T^-1; inset FFT for 41.5-14.9, 21.9-11.3, 14.9-9.09 T. (b) spectrogram, stated window Δ(1/B) = 0.0859 T^-1, centres ≈ 0.035-0.099; features γ(ε), δ, χ, ψ (≈ 700-750 T). (c) ρ and dρ/dB; smoothed derivative peaks near 23 ± 2 T. Vector graphics.
- Table I (p. 3): experimental F, m* (α 92 T 0.69(5); γ 402 1.36(5); δ 437 1.51(6); ε 499 1.28(6); ζ 573 1.43(5)); calculated: α/60 126 T 0.79; γ/61 364 0.72; δ/59 414 0.83 and 63 440 0.42; ε/59 530 0.75; ζ 59/60 590-611 0.75-0.76. "averages obtained from three samples, A, O, and R".
- Fig. S1 magnetic structure (a 0.83(7), c 0.88(5) µB). Fig. S2 bands. Fig. S3 sample R oscillations, FFT, angle dependence. Fig. S4 LK fits, sample R, B∥a, 0.1-1.7 K. Vector graphics.
- Numbered equations: none.

## 4. Methods

- Samples: Ga-flux crystals, needles along b (p. 2). "Two samples, denoted as B and R, were measured at both NIMS and NHMFL. The residual resistivity ratios (RRRs) of samples B and R were 65 and 61" ; "several other samples were measured at NIMS" (p. 2). Fig. 1 also uses sample A (RRR = 72); Table I uses A, O, R. Abstract and conclusion list no samples. Figures show A (1a), B (1, 2, 3, 4), R (3, S3, S4).
- Transport: four-probe, I∥b, spot-welded contacts. 7-17.5 T dilution refrigerator (NIMS); 15-41.5 T 3He (NHMFL); lower fields at few orientations.
- Calculations: Quantum ESPRESSO, PBE, SOC, PAW; lattice at 9 K; positions relaxed; magnetic structure constrained to B3g+B2u; 50/400 Ry; Wannier90; Onsager.
- Masses: LK fit of amplitude vs T.
- Left unstated: background subtraction function; FFT window function; field range used in LK fits and the field value in the LK formula; error estimate for masses; STFT window shape and step; smoothing of dρ/dB; k-mesh; calculated moment; Fermi-level adjustments (none mentioned); φ of sample alignment uncertainty.

## 5. Supplementary material

Supplied in the same PDF (Figs. S1-S4). The main text "[URL]" in ref. [5] is a placeholder. Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Low-field SdH frequencies are well described by DFT with the B3g+B2u structure (abstract, p. 5). Tier 2.
2. Effective masses enhanced by about a factor of two (abstract, p. 2-3). Tier 2.
3. SdH spectrum evolves markedly at high field (abstract, p. 5). Tier 2.
4. A field-induced Lifshitz transition occurs (title, abstract, p. 4-5). Tier 3.
5. DFT is a reliable tool for developing functional antiferromagnets (abstract). Tier 2.
6. Field-induced Fermi-surface changes must be taken into account for high-field magnetotransport (abstract, p. 5). Tier 2.

## 8. Open questions

- Q-1: Is the STFT window 0.0859 T^-1 compatible with the 1/B span of Fig. 4(a)? (p. 4)
- Q-2: Can magnetic breakdown explain the loss of δ and the appearance of ψ? (p. 4-5)
- Q-3: Why does the abstract say masses are doubled when α is not enhanced? (p. 3)
- Q-4: What is sample O, and why does Table I omit sample B? (p. 3)
- Q-5: Is the frequency match with DFT better than chance, given the density of calculated branches? (p. 3-4)
- Q-6: Can the second harmonic of ε (998 T) account for features at 800-900 T? (p. 2)
- Q-7: Do the curves in Fig. S4 carry vertical offsets? (p. 11 of PDF)
- Q-8: Does ref. [8] support "nearly unchanged" AHC over 230-450? (p. 1)
- Q-9: Are all of refs. [21-24] heavy-fermion systems? (p. 5)
