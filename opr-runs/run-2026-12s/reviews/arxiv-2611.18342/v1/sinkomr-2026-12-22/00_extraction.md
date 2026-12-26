# Phase 0: extraction map

## 1. Bibliographic header

- Title: Symmetry induced spin splitting of topological surface states at equal carrier density
- Authors (as printed): Wouter Beugeling, Shyam Sundar Yadav, Maximilian Hofer, Valentin L. Müller, Moritz Siebert, Tobias Kießling, Ewelina M. Hankiewicz, Hartmut Buhmann, Laurens W. Molenkamp
- Server: arXiv, arXiv:2611.18342v1 [cond-mat.mes-hall], submitted 13 Nov 2026; publicly available. 16 pages including Supplementary Information.
- Notices: none on the abstract page https://arxiv.org/abs/2611.18342v1 (checked 2026-12-22). No ancillary files listed there.

## 2. Abstract (verbatim, from the PDF; the listing gives the same text)

Surface states are among the most striking consequences of band inversion in topological materials. In magnetotransport of three-dimensional topological insulators, the typical signature of surface state transport is a quantized Hall conductance with nontrivial sequences of integer filling factors, varying with the total carrier density. For two independent Dirac carriers, one expects Hall plateaus only at odd-integer filling factors. In this work, we report the observation of symmetry induced spin splitting in magnetotransport experiments on a dual-gate three-dimensional topological insulator device based on HgTe. In the topological surface state regime, we observe Hall plateaus at both odd and even integers when we gate the device symmetrically, i.e., with equal density at the top and bottom. This phenomenon originates in structural inversion symmetry, which remarkably induces a spin splitting and forces the eigenstates to be symmetric and antisymmetric linear combinations of the top and bottom surface states. This is in contrast with two-dimensional systems, where spin splitting is caused by absence of inversion symmetry. We interpret the experimental observations with a perturbative model using isoparity eigenstates, the conserved quantum number associated with structural inversion. The result demonstrates that the picture where the top and bottom states are treated as independent Dirac carriers is not valid when the carrier density is symmetric.

## 3. Figures, tables, equations

- Fig. 1, p.3: device schematic; (b) Rxx and (c) Rxy vs Vtg at Vbg = 3.0, 4.4, 5.6 V, B = 0.75 T, 150 mK.
- Fig. 2, p.4: (a) |grad_n sigma_xy| map in (Vtg, Vbg); P = (-0.185, 1.0) V, Q = (-0.012, 7.6) V. (b) Rxy along P-Q: clear plateaus near nu = 8, 10, 12, 14; weak shoulders near 9, 11, 13 (read from a 600 dpi crop; reference lines h/(nu e^2)). (c) Rxy on two parallel lines: flat plateaus, even only and odd only.
- Fig. 3, p.5: (a) k.p Landau levels n(B) at equal density, coloured by isoparity; (b),(c) envelope functions of a pair at B = 0.75 T, with sizeable weight across the whole 70 nm film (about 0.025 at z = 0 against a peak of about 0.065, read ± 0.01); (d)-(f) same with dV = 5 meV, states localise to one surface.
- Fig. 4, p.7: (a) k.p level energies vs dV with fits of Eq. (6); highlighted pair Ej = 7.38 meV, alpha_j = 0.38 meV, s = 0.35 (p.6). (b) isoparity vs dV; crossover 1.1 meV. (c) data in (u, n) with Eq. (9) curves; s = 0.47, nj = (2.15 ± 0.05)e11 cm^-2, alpha~_j = (0.10 ± 0.02)e11 cm^-2 (p.8).
- Eqs. (1)-(3), pp.2, 5: weighted gradient; R(mz); Q. Eqs. (4)-(8), p.6: perturbative two-level model. Eq. (9), p.8: density-space analogue. Eqs. (10)-(13), pp.11-12: symmetrisation error, coordinate transforms.
- Figs. S1-S6, pp.13-16: Hall bar image; Rxx, Rxy maps; sigma_xy map; |grad sigma_xy| at B = 1 T and 2 T; optimisation of P, Q (rms 0.342 to 0.094 e^2/h; Atg/Abg about 38); density fit n = a(Y - Y_CNP), a = (1.86 ± 0.03)e11 cm^-2, Y_CNP = -0.57 ± 0.02.

## 4. Methods

- Sample: one Hall bar. MBE 70 nm HgTe between 80 nm Hg0.3Cd0.7Te barriers on CdTe / Si-doped GaAs (bottom gate); 15 nm HfOx, Ti/Au top gate (p.11). Voltage probe spacing 540 um, width 180 um (p.2, p.11).
- Sample lists: abstract: "a dual-gate three-dimensional topological insulator device based on HgTe"; results: "a 70 nm thick HgTe layer grown by MBE ... eight-terminal Hall bar design" (p.2); conclusion: "our dual-gated device" (p.8). All data figures are from this device.
- Mobility about 600e3 cm^2/Vs (n-type), about 100e3 (p-type), from Drude fits (p.11).
- Measurement: lock-in at 37 Hz, dilution fridge, 150 mK; Vbg -10 to 10 V in 0.2 V steps, Vtg -0.8 to 0.2 V in 5 mV steps (p.11).
- Analysis: sigma_xy from Rxx, Rxy with r = 3; reflection-symmetry optimisation of P-Q; density calibration from nu = 7.5 to 15.5 transitions on P-Q (pp.11-12).
- Numerics: kdotpy 8-band, BIA and non-axial terms included, EP = 21.0 eV, offset -620 meV, linear V(z), no self-consistent Schrodinger-Poisson, broadening 0.75 meV x B/1T (p.12).
- Not stated: excitation current; number of devices or cool-downs; fit method and goodness of fit for Eq. (9); how transition positions and alpha~_j uncertainties were extracted; a measure of inter-surface overlap or its dependence on thickness.

## 5. Supplementary material

Supplied in the same PDF (sections A-D, Figs. S1-S6). Nothing referred to is missing.

## 6. Data and code availability

"The data that support the findings of this article are publicly available [27]." Ref. [27] gives no repository, DOI or URL (p.10).

## 7. Headline claims

1. Plateaus at odd and even nu under symmetric gating (abstract; Sec. II.B). Tier 2.
2. Structural inversion symmetry induces a spin splitting (abstract). Tier 3.
3. Eigenstates are symmetric and antisymmetric combinations of top and bottom states (abstract; Sec. III). Tier 2.
4. The perturbative isoparity model fits the experimental conductance map and establishes the picture (Sec. I; abstract). Tier 2.
5. Independent top and bottom Dirac carriers is not a valid picture at equal density (abstract). Tier 2.

## 8. Open questions

- Q-1: What matrix element splits two states that sit on opposite surfaces of a 70 nm film (pp.5-6)?
- Q-2: Are alpha~_j and nj at u = 0 independent of the model, or set by state counting and by the calibration (pp.8, 12)?
- Q-3: Does the crossover u = 0.23e11 cm^-2 measure isoparity mixing (p.8)?
- Q-4: Is BIA (about 1 meV, p.5) negligible against alpha = 0.38 meV (p.6)?
- Q-5: Could interactions contribute to the splitting at equal density?
- Q-6: Where are the data of Ref. [27] (p.10)?
- Q-7: How does the result relate to the odd-only sequence reported at symmetric gating in Ref. [8]?
- Q-8: Does "structural inversion asymmetry" on p.2 mean "symmetry"?
