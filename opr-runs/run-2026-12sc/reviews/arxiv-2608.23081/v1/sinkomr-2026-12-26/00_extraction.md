# Phase 0: Extraction

## 1. Bibliographic header

- Title: Interplay of Magnetic Order, Structural Stability, and Orbital Ordering in BaFe2X3 (X = S and Se)
- Authors: Kunihiko Yamauchi, Takuya Aoyama, Kenya Ohgushi
- Venue: arXiv cond-mat.str-el preprint; listing comment "10 pages, 8 figures, submitted to Physical Review B"
- Identifier and version: arXiv:2608.23081v1, submitted 24 Aug 2026; publicly available
- Notices: the abstract page showed no correction or withdrawal notice (https://arxiv.org/abs/2608.23081v1). No ancillary files listed.
- Scope check: experimental batch. The paper states "we performed resistivity measurements" and shows them (Fig. 2), so it is reviewed. Most of the paper is DFT; the resistivity has no methods description.

## 2. Abstract (verbatim)

"BaFe2X3 (X= S and Se) are quasi-one-dimensional Mott insulators with a ladder structure that exhibit Stripe- and Block-type antiferromagnetic order, respectively. The ladder arrangement of Fe atoms and strong electron correlations give rise to rich magnetic and orbital phenomena, including pressure-induced superconductivity and orbital-selective electronic states. Both compounds also show resistivity anomalies above the Neel temperature, suggesting that orbital degrees of freedom play an important role in their electronic properties. To clarify the interplay among magnetic order, structural stability, orbital ordering, and transport properties, we performed resistivity measurements and first-principles calculations for BaFe2S3 and BaFe2Se3, systematically comparing candidate magnetic and crystal structures. We find that the magnetic configuration strongly influences the stable crystal structure, orbital ordering, and transport anisotropy, providing a microscopic understanding of the contrasting electronic properties of the two compounds."

(The listing and PDF abstracts agree.)

## 3. Figures, tables, equations

- Fig. 1 (p. 2): crystal structures; schematic orbital-order patterns for Cmcm and Pmn21.
- Fig. 2 (p. 2): resistivity vs T, log scale. Read from a 300 dpi crop: rho(300 K) about 0.17 Ohm cm (S) and 9 Ohm cm (Se), reading uncertainty about 10%; rho(200 K) about 0.8 (S) and 900 (Se); rho(400 K) about 0.05 (S) and 0.25 (Se). Markers: TN about 113 K (S) and 253 K (Se); T* about 223 K (S) and 409 K (Se), each +/- 4 K. Text: T* about 200 K, TN = 120 K (S), TN about 250 K (Se) (p. 1). BaFe2Se3 data end near 437 K and 0.1 Ohm cm.
- Fig. 3 (p. 3): Neel, Stripe, Block-A, Block-B spin patterns.
- Table I (p. 4): relative energy (meV/f.u.), gap (eV), space group. U=0: S Neel 13.3/0.16/Pnma, Stripe 0/0.13/Pnma, Block-A 162.6/0.33/Pmc21, Block-B 140.0/0.42/Pc; Se Neel 60.3/0.09/Pnma, Stripe 71.7/0.03/Cmcm, Block-A 14.5/0.37/Pm, Block-B 0/0.47/P21. U=3: S Neel 59.9/1.13/Pnma, Stripe 12.2/1.26/P21/c, Block-A 19.8/1.19/Pmc21, Block-B 0/1.25/Pc; Se Neel 38.9/1.22/Pnma, Stripe 77.5/1.07/P21/c, Block-A 33.2/1.07/Pmc21, Block-B 0/1.23/Pc.
- Fig. 4 (p. 4): bands, BaFe2Se3: Cmcm Neel, Pnma Neel (red/blue splitting on R-Gamma), P21/c Stripe and Pc Block-B (no splitting visible; Block-B bands nearly flat).
- Fig. 5 (p. 5): partial charge density, 0.5 eV below VBM. (b) lobe tilt alternates rung by rung. (c) all Fe sites show the same four-lobed cross. (d) lobes differ somewhat between sites; torus on Se inside the spin block.
- Fig. 6 (p. 6): constant-energy surfaces at Ev - 0.02 eV; (a),(b) small closed pockets; (c) open sheets; (d) several pockets.
- Table II (p. 6): sigma/tau (10^19 /Ohm m s), x = leg. Cmcm Neel Ev-0.1: 4.11, 2.39, 1.71. Pnma Neel: 2.16, 1.28, 1.09. Stripe Ev-0.1: 5.61, 0.25, 0.30; Ev-0.2: 7.06, 0.29, 0.29. Block-B Ev-0.1: 1.28, 0.45, 0.96; Ev-0.2: 1.70, 0.32, 0.49. Block-B Ec+0.2: 0.62, 0.38, 1.51; Stripe Ec+0.2: 0.87, 0.79, 1.08.
- Eq. (1) (p. 6): constant-relaxation-time conductivity.
- Fig. 7 (p. 8): group-subgroup relations. Table III (p. 8): d_short, d_long, rung (A), tilt (deg): Block-A 2.57-2.58, 2.89-2.91, 2.70, 0.0; Block-B 2.62-2.64, 2.86-2.88, 2.87-2.88, 2.3-2.7; Neel 2.80, 2.80, 2.98, 2.80-2.85; Stripe 2.82-2.83, 2.86-2.87, 2.90, 2.8-3.0.
- Table IV (p. 8): BaFe2Se3 (U not restated): from Pm: Block-A 48.2/1.05/Pmc21, Block-B 37.8/1.06/Pmn21; from Pmn21: Block-A 33.2/1.07/Pmc21, Block-B 0/1.23/Pc.
- Fig. 8 (p. 9): experimental Pm and Pmn21 structures and relaxed densities; panels (b),(e) labelled "Pmn21 Block-A".
- Eqs. (A1)-(A3), (C1) (pp. 7, 9): symmetry operations.

## 4. Methods

VASP, PAW, PBE; DFT+U (Dudarev) U = 3 eV, J = 0, and U = 0; no spin-orbit coupling; collinear. Stage 1: Cmcm, Pnma, Pmn21 starting structures under Neel order (pp. 2-3). Stage 2: Pmn21 start for four magnetic orders. spglib symprec = 0.03. BoltzTraP2, constant relaxation time, 300 K. k-meshes: relaxation 4x2x2 (Neel, Stripe), 2x2x2 (Block); SCF 8x4x4, 8x3x3, 4x4x4. Spins are "denoted as Fe and Co in the structural files" (Fig. 3).

Samples: the text gives no sample list for the resistivity; Fig. 2 shows one curve each for BaFe2S3 and BaFe2Se3. Calculations: both compounds for energies (Table I); BaFe2Se3 only for bands, orbitals and transport.

Unstated: resistivity samples, growth, contacts, current direction, instrument; plane-wave cutoff, force convergence, PAW sets, smearing; relaxed lattice constants and coordinates; magnetic moments; whether up and down Fe were merged for the symmetry analysis; U used for Stage 1, Table III and Table IV.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Both compounds show resistivity anomalies above TN (Abstract) - tier 1.
2. This suggests an important role of orbital degrees of freedom (Abstract) - tier 1.
3. Magnetic configuration strongly influences crystal structure (Abstract) - tier 2.
4. ... orbital ordering (Abstract) - tier 2.
5. ... transport anisotropy (Abstract) - tier 2.
6. This provides a microscopic understanding of the contrasting electronic properties (Abstract) - tier 2.
7. Results reproduce the observed Stripe (S) and Block-B (Se) tendencies (Summary) - tier 2.
8. Block-B in BaFe2Se3 comes with a Pc structure (Summary) - tier 2.
9. Block-B has a different antiferroic orbital ordering (Summary) - tier 2.
10. Block-B has lower leg hole conductivity than Stripe (Summary) - tier 2.
11. This explains the higher resistivity of BaFe2Se3 (Summary, Sec. IV) - tier 2.

## 8. Open questions

- Q-1: Are the Fig. 2 data new, and how were they measured? (p. 2)
- Q-2: Why is U = 3 eV the default when U = 0 gives both observed magnetic ground states? (Table I)
- Q-3: Is there any BaFe2S3 transport calculation behind the S-Se contrast? (pp. 5-7)
- Q-4: Do Fig. 5(c),(d) show antiferroic 3x2-r2/3z2-r2 order? (p. 5)
- Q-5: Does Table III support a staggered distortion only in Stripe and Block-B, when Neel has a similar tilt? (p. 8)
- Q-6: How do 1.1-1.3 eV gaps compare with measured gaps? (Table I)
- Q-7: Is Eq. (A2) a closed group? (p. 7)
- Q-8: Is the block doubling along the leg consistent with a "1x1x2 supercell" when a is the leg? (p. 3)
- Q-9: In Stage 1, how can the S structure from Pmn21 lie 12.7 meV below Pnma when Table I lists the Neel result as Pnma? (pp. 3-4)
- Q-10: Is the spglib reference [25] correct?
- Q-11: Do the space groups depend on treating up and down Fe as Fe and Co? (Fig. 3 caption)
