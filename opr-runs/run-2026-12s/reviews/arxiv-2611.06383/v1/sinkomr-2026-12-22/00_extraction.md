# Phase 0: Extraction

## Bibliographic header

- Title: Complex Martensitic Microstructures in Ti76Nb22Al2
- Authors as printed: John M. Ball; Francesco Della Porta; Tomonari Inamura
- Server and identifier: arXiv:2611.06383v1 [cond-mat.mtrl-sci], 4 Nov 2026; 50 pages; publicly available
- Notices: none on the arXiv abstract page (only v1; no withdrawal or comment beyond "50 pages"). No ancillary files listed.

## Abstract (verbatim, p. 1-2)

"We analyze the unusual microstructure resulting from the cubic to orthorhombic phase transformation in the shape-memory alloy Ti76Nb22Al2. This microstructure seems to represent an approximate experimental realization of a deformation having a finite number of incompatible deformation gradients, which has been known to exist only as a theoretical possibility. Because the middle eigenvalue γ of the transformation strain is very close to 1, the phase transformation in this alloy takes place via the nucleation of exact austenite-martensite interfaces rather than, as is usual for other alloys, by classical austenite-martensite interfaces separating the austenite from a finely-twinned laminate of martensite. According to the moving mask approximation [18] this leads to the question as to whether it is possible for a microstructure to be formed from the set H consisting of the twelve matrices Vi on the martensitic energy wells which are rank-one connected to the identity, even though these matrices are mutually incompatible, that is rank (Vi − Vk) = 2 for i ≠ k. We show that under the assumptions that γ = 1 and that the transformation is volume preserving, such a microstructure (described by a gradient Young measure supported in H) is possible with underlying macroscopic deformation that does not deform the grain boundary. This result is a consequence of H forming a degenerate T12 configuration in the sense of Kirchheim [28]. In fact there are such microstructures supported on just 8 of the 12 matrices in H. However there is no deformation satisfying the same boundary condition whose gradient belongs to H almost everywhere. An additional prediction, confirmed experimentally, is that the macroscopic deformation gradient equals the identity everywhere. We also provide an analysis of the approximate compatibility of the Vi. Although they are mutually incompatible, they are nearly compatible, with some pairs being much more nearly compatible than others, these pairs corresponding to interfaces that are more frequently observed."

The arXiv listing's abstract agrees in the sentences compared.

## Figures, tables, key equations

- Fig. 1 (p. 3): SEM-EBSD inverse pole figure map; one prior-austenite grain and neighbours; 30 µm bar.
- Fig. 2 (p. 8): (a) image-quality map of a grain boundary, 25 µm bar; (b) variant-1 plates and {111} pole figure with trace of n1.
- Fig. 3 (p. 10): variant map of the central grain, 12 colours (variant 10 is black, same as the background).
- Fig. 4 (p. 11): 12 x 12 matrix of junction counts and a pie chart. Total 5253; classes 36 % (θ = 0.55°), 38 % (0.47°), 11 % (2.88°), 15 % (> 3.2°).
- Fig. 5 (p. 12): D = |Σ ρi Vi − 1| against radius r (1 to about 63 µm) for ten centres; D(r ≈ 1 µm) ≈ 0.013 to 0.029 (± 0.001, read from the plot); whole grain D = 0.004556.
- Table 1 (p. 20): matrices A(j) for αβ = 1.
- Table 2 (p. 25): rotation angles θ1, θ2 and δk = |cof(V1 − Vk)|; minimum angles 0.47° to 3.22° (k = 2: 3.34°).
- Table 3 (p. 46): lattice parameter ratios α, β, γ at 403, 393, 383, 373, 363 K: α = 0.9699, 0.9705, 0.9700, 0.9727, 0.9711; β = 1.0305, 1.0300, 1.0313, 1.0338, 1.0343; γ = 1.0003, 1.0001, 1.0012, 1.0025, 1.0030; "accurate to ±0.003".
- Values in the text (p. 14): at Ms = 408 K, α = 0.9712, β = 1.0296, γ = 1.0003; at θc (value not given) α = 0.9745, β = 1.0272, γ = 1.0002.
- Lemma 3.3, 3.4; Prop. 3.1, 3.2, 5.2, 5.4, 5.5; Cor. 5.8; Thm. 5.7, 5.9.

## Methods (Appendix p. 45-46; Sec. 2)

- Sample: nominal 76Ti-22Nb-2Al (mol%), arc-melted (six re-melts, mass change < 0.04 wt%), homogenised 1273 K 7.2 ks, quenched; cold-rolled 90 %; solution treated 1173 K 1.8 ks, quenched.
- Ms 408 K, Mf 314 K, As 375 K, Af 460 K (no method given).
- XRD: θ-2θ, Cu Kα, temperature stage, Cu internal standard, 403 to 363 K; least-squares lattice parameters.
- FE-SEM (Hitachi SU-5000) with EBSD (TSL OIM); variants identified with OIM software against calculated orientations of the 12 variants from a reconstructed parent orientation; EBSD at about 300 K.
- Area fractions by counting pixels by colour in Fig. 3; blank pixels ignored (p. 13 footnote).
- Samples per place: abstract, introduction, results and conclusion all concern Ti76Nb22Al2; the microstructure data are from one prior-austenite grain (and one grain-boundary region in its lower left corner).
- Unstated: EBSD step size, indexing rate, accelerating voltage, confidence-index or clean-up processing; definition and detection algorithm of a "junction"; tolerance for variant assignment; area fractions of the variants; number of grains or specimens; how Ms etc. were measured; θc; data for the plate-length distribution.

## Supplementary material

None supplied; the main text refers to none. References marked "In preparation": [5], [8].

## Data and code availability

No data or code availability statement. The AI disclosure says Fig. 5 computations were aided by ChatGPT and Table 2 by MATLAB.

## Headline claims

1. The microstructure is an approximate experimental realization of a deformation with finitely many incompatible gradients (abstract, Sec. 1). Tier 3.
2. γ ≈ 1, so the transformation proceeds by exact austenite-martensite interfaces (abstract). Tier 2.
3. The 12 variants are mutually incompatible (abstract, Prop. 3.1). Tier 1.
4. With γ = 1 and volume preservation, a gradient Young measure on H exists with undeformed grain boundary (abstract, Prop. 5.4, Sec. 6.2). Tier 2.
5. Such measures can be supported on 8 of the 12 matrices (abstract, Prop. 5.5). Tier 2.
6. No exact deformation with Dy in H meets the boundary condition (abstract, Cor. 5.8). Tier 2.
7. The macroscopic deformation gradient equals the identity everywhere, confirmed experimentally (abstract, Fig. 5). Tier 2.
8. Nearly compatible pairs form the more frequent interfaces (abstract, Fig. 4, Table 2). Tier 2.

## Open questions

- Q-1 (p. 14, 45, 46): Do the lattice parameters at 408 K follow from a linear extrapolation of Table 3?
- Q-2 (p. 14, 46): Does "|λ2 − 1| < 4×10^−4" survive a stated accuracy of ±0.003?
- Q-3 (p. 12): How large would D be for area fractions assigned to the wrong variants?
- Q-4 (p. 13): Can "gradients not exactly equal to Vi" affect a D computed from the Vi?
- Q-5 (p. 45): Where are the data for the plate-length power law?
- Q-6 (p. 11): [8] is an in-preparation paper; is it the intended "previous study"?
- Q-7 (p. 11): Figure 4 caption percentages against the table counts?
- Q-8 (p. 43): What is θc?
- Q-9 (p. 12): The text calls the plot "Figure 4" but it is Fig. 5.
- Q-10 (p. 9): How nearly parallel to the surface normal are n2 and n6?
- No text addressed to a reviewer or AI system was found.
