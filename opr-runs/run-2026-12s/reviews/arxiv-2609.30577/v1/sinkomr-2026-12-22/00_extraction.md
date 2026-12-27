# Phase 0: Extraction

## 1. Bibliographic header

- Title: Dual Topological Channels in a Programmable Mechanical Metamaterial
- Authors as printed: Soroush Soltani, Jihong Ma
- Venue: arXiv preprint, cond-mat.mtrl-sci
- Identifier and version: arXiv:2609.30577v1, submitted 24 Sep 2026
- Public: yes. Abstract page checked: no correction, withdrawal or retraction notice; no ancillary files.
- Length: 50 pages (main text, Supplementary Text S1–S9, Figs. S1–S16, Table S1).

## 2. Abstract (verbatim; the listing matches)

"Topological mechanical metamaterials generally derive their robustness from one of two distinct mechanisms: kinematic topology, which localizes zero-frequency floppy modes through geometric compatibility, or band topology, which localizes finite-frequency waves through topological bandgaps. Because these mechanisms arise from fundamentally different physical principles, mechanical systems are typically engineered to exploit either static or dynamic topological functionality, but not both simultaneously. Here we demonstrate that a single mechanical metamaterial can host two independent topological channels governing static and dynamic response within the same architecture. Using a generalized rotor-chain lattice with two coupled rotational degrees of freedom per unit cell, we realize the coexistence of a topological polarization mode and a finite-frequency topological band mode. We show that the two channels are governed by distinct invariants and can be programmed independently through geometry, angular asymmetry, and stiffness dimerization. Remarkably, despite being governed by distinct topological invariants and controlling different physical responses, the two channels undergo topological transitions at a common symmetry-controlled critical geometry. Experimental measurements using scanning laser Doppler vibrometry confirm simultaneous localization of a boundary floppy mode and a finite-frequency domain-wall state in the same structure. These results establish dual topological channels as a general design principle for multifunctional mechanical metamaterials and demonstrate how static deformation and dynamic wave transport can be programmed independently within a single architecture."

## 3. Figures, tables, equations

- Fig. 1 (p. 5): unit cell; det(C^a) loops at θ = −π/3, 0, π/3.
- Eqs. 1–4 (pp. 6, 9): winding n, Pauli decomposition, projected winding w.
- Fig. 2 (p. 8): δθ = ±0.3 chains. Panel G, θ = π/3: lower band ≈ 88–127 rad/s, upper ≈ 161–184 rad/s (±3). Panel H: domain-boundary state DB1 ≈ 140 ± 5 rad/s. Panels I (DB shapes), J (zero modes); the caption lists a panel K that does not exist.
- Fig. 3 (p. 11): ratio map; w boundaries at θ = 0, ±π/7; panel B ratio ≈ 2.2 ± 0.3 at δθ = 0.3, θ = π/3.
- Table 1 (p. 14): which parameter controls which invariant.
- Figs. 4, 5 (pp. 12, 13): axial and rotational stiffness dimerization.
- Fig. 6 (p. 24): experiment. A–C setup; D spectra at nodes 1 and 21 with dispersion (node 1 strongest near 99 ± 2 rad/s; node 21 strongest at 160 rad/s, with further peaks near 153, 167–171 rad/s; read from a 350 dpi crop); E 2D-DFT with theory lines; F profile at 160.1 rad/s only, 39 nodes, maxima at node 1 and node 21.
- Eqs. 1–45 (supplement pp. 25–36): compatibility, stiffness (Eqs. 9–15), winding derivations S2–S7, phase diagnostic S8.
- Table S1: bars 6.10, 4.40, 7.00, 3.75 cm long; widths 1.57, 1.15, 1.80, 1.00 cm; thickness 3.18 mm.
- Fig. S8: finite-frequency gap versus δθ and θ. Fig. S15: polarization ratio |A/B| versus θ, crossing 1 also near |θ| ≈ 0.45π. Fig. S16: θ_u = −θ_l family, static gap closed.

## 4. Methods

- Sample: one 19-unit-cell chain (text), 39 nodes (Fig. 6F), θ = π/3, δθ = 0.3, one domain boundary (p. 14, p. 18). Abstract: "the same structure". Results: "a 19-unit-cell rotor chain with a geometric domain boundary". Methods: "The 19-unit-cell specimen". Only this specimen carries data (Fig. 6).
- UHMWPE bars (E = 750 MPa), steel binding-barrel screws, localized lubrication; effective nodal mass 40 g.
- Excitation: electrodynamic shaker, 20–50 Hz burst chirp, burst 70 % of a 4 s window. "Free–free suspension".
- Detection: scanning laser Doppler vibrometer on reflective markers; 2D-DFT.
- Floppy mode: manual displacement, handheld camera, qualitative.
- Analysis: diagonalization of Bloch and supercell stiffness matrices.
- Unstated: r_u, r_l, r_h; axial stiffness k^b used for every computed frequency; any rotational stiffness in the experimental model; damping; number of averages or repeats; how RMSE was computed; which chain end was soft; number of nodes scanned per frequency; raw data.

## 5. Supplementary material

Supplied with the PDF: Text S1–S9, Figs. S1–S16, Table S1. Referred to but not available: Supplementary Video S1 (not in the arXiv files; no published version found on the listing), "Supplementary Text S10" (p. 15; no S10 exists), "Appendix F" (supplement p. 3; none exists).

## 6. Data and code availability

The headings "Data, code and materials availability", "Funding", "Author contributions" and "Competing interests" are empty.

## 7. Headline claims

1. Coexistence of two topological channels in one architecture (abstract) — tier 2.
2. Independent programming of static and dynamic response (abstract) — tier 2.
3. Common symmetry-controlled critical geometry (abstract, §2.3) — tier 3.
4. n depends only on the average geometry (§2.2) — tier 2.
5. Invariant-preserving transition shared "restoration of inversion symmetry" (§2.3) — tier 3.
6. SLDV confirms both floppy and domain-wall localization (abstract) — tier 2.
7. Measured localization is evidence of the predicted topological domain-boundary state (§2.6) — tier 2.
8. Manual test shows boundary floppy mode (§2.6) — tier 2.

## 8. Open questions

- Q-1: Do the data lie inside the stated 20–50 Hz (126–314 rad/s) drive band? (p. 18, Fig. 6D,E)
- Q-2: Is 160.1 rad/s the predicted domain-boundary state, given Fig. 2H shows it near 140 rad/s? (pp. 8, 24)
- Q-3: Where are the in-band spatial profiles the text describes? (p. 15)
- Q-4: What axial stiffness gives the computed frequencies, and was it fitted? (pp. 15, 18)
- Q-5: Are the critical geometries shared when asymmetry is introduced additively? (pp. 9–10, supplement S3, S7)
- Q-6: Does n depend on δθ near |θ| ≈ π/2? (Fig. S15)
- Q-7: Is w set by the sign of θ·δθ for all θ? (p. 7, Fig. 3A)
- Q-8: Is the σz term of S5 independent of q? (Eq. 34)
- Q-9: Are Eqs. 9 and 14g consistent with Eqs. 7 and 12? (supplement pp. 3, 5)
- Q-10: Was the floppy mode measured by SLDV? (abstract, p. 18)
- Q-11: No text addressed to a reviewer or AI system was found.
