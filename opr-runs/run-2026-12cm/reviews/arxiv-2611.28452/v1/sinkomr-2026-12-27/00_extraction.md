# Phase 0: Extraction

## 1. Bibliographic header

- Title: A Covalent Bonding Network Using p-block Elements to Stabilize Lithium-Rich Cathode Materials
- Authors as printed: Amelia Zhao, Edward Mu, Jessica Luu, John Vinson, Brian Moritz, Eder G. Lomeli, Thomas P. Devereaux
- Identifier: arXiv:2611.28452v1 [cond-mat.mtrl-sci], 21 Nov 2026 (PDF dated 24 Nov 2026). Public.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2611.28452v1), read in this run. No ancillary files in the source package.

## 2. Abstract (verbatim)

"Li-rich battery cathodes (LixMyOz, where x > y) have sparked significant attention for their high energy densities, but their practical application is currently limited by structural instabilities associated with high-valent redox. Recent work has demonstrated reversible high-potential (de)lithiation with low voltage hysteresis in Li4FeSbO6 (LFSO), but the stabilization mechanism for this unique charging behavior is not fully understood, limiting our ability to apply insights from LFSO to more earth-abundant cathodes. In this paper, we present a covalent Sb-O bonding network in LFSO which is facilitated by the p-block orbital character of Sb. Using ab initio computational modeling, we identify this bonding state and indicate its contributions to crystal stability; we also identify a signature for this bonding network using theoretical and experimental element-specific X-ray spectroscopy. Substituting Sb with other p-block elements preserves this stabilizing bond, pointing to a family of new cathode chemistries beyond LFSO. This work establishes a design principle for development of sustainable energy-dense batteries: p-block elements like Sb possess specific orbital-mediated oxygen bonding which contributes to stability of high-valent layered oxide cathodes."

The listing abstract matches.

## 3. Figures and tables

- Fig. 1 (p. 2): schematic of the Sb 5s / O 2p a1g molecular-orbital diagram and structure.
- Fig. 2 (p. 3): spin-resolved pDOS and −pCOHP for (a) pristine LFSO, (b) charged LFSO, (c) LFVO. Split-off state at E−EF = −8.45 ± 0.2 eV (a), −7.8 ± 0.2 eV (b). Fe-derived empty peaks in (a) near +1.85 and +3.4 eV; Sb-O antibonding from about +4.9 eV. In (c) V-O −pCOHP is positive (bonding) between about −6.5 and −2 eV; empty V-O antibonding states above EF.
- Fig. 3 (p. 5): O K RIXS, theory and experiment [20], at 529.8 (Fe-O), 531.2 (Fe-O), 532.4 eV (Sb-O). Energy transfers read ±0.2 eV. Theory: main peak / high-loss feature = 3.3/10.2, 4.85/11.85, 5.95/11.9. Experiment: 3.55/about 10.4, 4.85/about 11.5, 6.1/about 12.1 (broad, weak).
- Fig. 4 (p. 6): (a) pDOS of the deep state for M = Ge (−8.0), As (−9.75), Sn (−7.1), Sb (−8.45), Pb (−7.9), Bi (−9.6 eV), ±0.2 eV; (b) simulated RIXS against emission energy, arrowed feature at 520.6, 518.8, 521.3, 520.0, 519.8, 518.8 eV (±0.2).
- Fig. S1 (p. 11): structures of pristine and charged LFSO.
- Fig. S2 (p. 12): Fe K XANES and EXAFS, pristine and charged (4.3 V). Edge shift visible. First-shell peak in |χ(R)| moves from about 1.56 to 1.47 Å (±0.03).
- Fig. S3 (p. 12): Sb K XANES and EXAFS. No visible edge shift. First-shell peak about 1.42 Å in both; second-shell peak moves from about 2.6 to 2.45 Å and grows.
- Fig. S4 (p. 13): O K XAS theory and experiment [20]; theory peaks near 530.0, 531.4, 532.7 eV (pristine).
- Fig. S5 (p. 14): pDOS and pCOHP for Ge, As, Sn, Sb, Pb, Bi.
- Fig. S6 (p. 15): simulated XAS; Pb has two arrows, the others three.
- Fig. S7 (p. 16): simulated RIXS per element and incident energy; Pb has two curves. High-loss narrow features visible for the two lower-energy curves; in the third (red) curve of Ge and Sn none is visible, for As, Sb, Bi it is very small.
- Fig. S8 (p. 17): hull energy against electronegativity and electron affinity.
- Table S1 (p. 17): mean bond length (Å) / mean iCOHP (eV per bond). LFSO pristine Sb-O 1.988/−5.423, Fe-O 2.029/−1.743, O-O 2.861/−0.076; charged 1.986/−5.436, 1.843/−3.089, 2.748/−0.084. M-O: As 1.853/−6.205; Bi 2.112/−4.453; Ge 1.916/−5.606; Sn 2.069/−4.777; Pb 2.172/−4.171. No LFVO entry.
- Table S2 (p. 18): Bader charges; ΔSb +0.089, ΔFe +0.088, ΔO +0.268, ΔLi +0.010; LFVO ΔV +0.048, ΔFe +0.061, ΔO +0.279.
- Table S3 (p. 18), meV/atom above hull: LFSO −22.164; As 43.508; Bi 41.790; Si 59.715; Ge 3.750; Sn 4.671; Pb 68.189; Li3CaFeSnO6 47.208; V 64.491. Charged LFSO (40) and charged LFVO (81) are given in the text only (p. 3).
- No numbered equations.

## 4. Methods (p. 10-11)

- VASP 6.4.3, PAW, SCAN, spin-polarized, 520 eV cutoff; k-grids 6×4×6 (lithiated), 4×6×6 (delithiated); forces to 0.01 eV/Å; AFM high-spin Fe. No +U stated.
- Convex hull: all stable Materials Project entries re-relaxed with SCAN to 0.02 eV/Å.
- ORCA 6.1.1, SCAN, def2-TZVP, for orbital visualization; the cluster used is not described.
- LOBSTER 5.1.1, pbeVASPFit2015 basis, pairs 0.5-3.0 Å; spilling below 1.27 %.
- OCEAN 3.2.0 BSE for XAS and RIXS, Quantum ESPRESSO wavefunctions, 118 Ry, SCAN; rigid energy shifts from experiment.
- Structures: pristine and delithiated LFSO from experiment and earlier calculations [20]; others by substitution (Mg in the TM-layer Li site for tetravalent M).
- Samples. Abstract: LFSO and "other p-block elements". Results: LFSO, LFVO, As, Bi, Ge, Sn, Pb (and Si, CaSn in Table S3). Conclusion: "similar crystals which contain this bond". Measured samples: LFSO pristine and charged to 4.3 V only.
- Unstated: everything about the EXAFS measurements (sample synthesis, electrode preparation, charge capacity and Li content at 4.3 V, detection mode, number of scans, energy calibration, k-range, window, any fit); source and conditions of the experimental RIXS beyond the citation; Gaussian broadenings of pDOS and core-hole lifetime broadening in OCEAN; hull composition spaces (number given only for LFSO/LFVO).

## 5. Supplementary material

Supplied in the same PDF (methods, Figs. S1-S8, Tables S1-S3). Nothing referred to is missing.

## 6. Data and code availability

"Data is available from the authors upon reasonable request." No code statement.

## 7. Headline claims

1. A covalent Sb-O bonding network exists in LFSO, facilitated by Sb's p-block character (abstract) - tier 1.
2. The bonding network contributes to crystal stability (abstract, Sec. II.B) - tier 2.
3. It contributes to LFSO's high-voltage reversibility (conclusion) - tier 2.
4. Its spectroscopic signature is identified in theory and experiment (abstract) - tier 2.
5. The high-loss RIXS feature is de-excitation from the Sb-O state (Sec. II.C) - tier 2.
6. Substituting Sb with other p-block elements preserves the bond, pointing to new cathodes (abstract) - tier 2.
7. Design principle: p-block oxygen bonding contributes to stability of high-valent layered oxide cathodes (abstract) - tier 3.

## 8. Open questions

- Q-1: Does the mean O-O distance over all pairs rule out a short O-O pair? What is the minimum O-O distance? (p. 4)
- Q-2: What is the V-O iCOHP? It is not tabulated (Table S1).
- Q-3: How is the statement that no V-O covalent state exists to be squared with the V-O bonding weight in Fig. 2c? (p. 3)
- Q-4: All Sb-replaced cathodes are said to lie within about 50 meV/atom and below LFVO, but Table S3 lists Pb at 68 and Si at 60 (p. 6, p. 18).
- Q-5: Where are the EXAFS methods and fits? (p. 4, p. 12)
- Q-6: Why does the 532.4 eV RIXS feature sit at the same loss as the 531.2 eV one? (Fig. 3)
- Q-7: Ref. [7], on Li4FeSbO6, is cited only for general instability; what does it report for this compound? (p. 1)
- Q-8: Can ref. [29] (1980) support an LFSO phase transition on delithiation? (p. 2)
- Q-9: Charged-LFSO and charged-LFVO hull energies are not in Table S3 (p. 3).
- Q-10: The stated 7-10 eV offset from the emission line (p. 5): does Fig. S7 show it?
