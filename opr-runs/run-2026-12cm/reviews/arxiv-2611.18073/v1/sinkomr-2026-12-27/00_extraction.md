# Phase 0: Extraction

## 1. Bibliographic header

- Title: Vestiges of magnon fractionalization in the quasi-two-dimensional quantum magnet rouaite Cu2(NO3)(OH)3 with alternating ferro- and antiferromagnetic S=1/2 chains
- Authors: Darren C. Peets, Satoshi Nishimoto, Denys Y. Kononenko, Oleg Janson, Aswathi Mannathanath Chakkingal, Anton A. Kulbakov, Kaushick K. Parui, Harald O. Jeschke, Ellen Häußler, James P. Tellam, J. Ross Stewart, Dmytro S. Inosov
- Server: arXiv:2611.18073v1 (13 Nov 2026), cond-mat.str-el; 14 pages, main text plus Supplemental Material. Public.
- Notices: the arXiv abstract page (fetched this run) shows only v1, no withdrawal or correction notice.

## 2. Abstract (verbatim, line breaks joined)

Ferro- and antiferromagnetic quantum spin chains host qualitatively distinct elementary excitations — magnons (S = 1, bosonic quasiparticles) and spinons (S = 21 , fractionalized quasiparticles), respectively. Weakly coupled networks of both chain types therefore provide an ideal platform for exploring spinon-magnon coupling and the hybridization of sharp magnon modes with spinon continua. Here we investigate the spin-excitation spectrum of the frustrated quantum magnet rouaite, Cu2 (NO3 )(OH)3 — a model realization of weakly coupled ferro- and antiferromagnetic Cu2+ spin- 21 chains. The frustrated interchain interactions, while weaker than the dominant intrachain exchange, are sufficient to stabilize a long-range-ordered state that is not reproduced by classical calculations. Neutron spectroscopy reveals a spectrum of well-defined spin waves associated with both types of chains, with clear signatures of hybridization but no observable spinon continuum. Certain magnon branches resulting from this hybridization exhibit substantial broadening near the zone center. We attribute this to vestiges of spinon fractionalization persisting partway through the dimensional crossover from isolated quantum spin chains to a 2D network of frustrated spins.

## 3. Figures, tables, equations

- Fig. 1 (p.1-2): magnetic structure, neutron diffraction/NMR vs DMRG; exchange paths.
- Table I (p.2): DFT+U (U=9.5 eV) couplings in K: J1a -26.7(1), J1b 23.1(1), J1d 0.9(1), J1c -1.8(1), J1f 12.6(1), J1e 21.5(1), Jnnn 20.0(4), Jx -0.8(1).
- Fig. 2 (p.3): INS. (b) elastic cuts 1.5/6 K; (c) (1/2 K 0), Ei=20 meV, dispersive band to about 11 ± 0.5 meV; (d) Ei=6 meV, low-mode maxima about 3.1 ± 0.1 meV; broad intensity near 4 meV at odd K; (e) (H00), Ei=2.82 meV, modes from about 0.2 to 1.3 meV; (f) (H 1/2 0), flat at 3.1 meV; (g,h) constant-energy maps.
- Fig. 3 (p.3): (a) (1K0): 4-meV feature joins FM branch (even K) and dips to the lower mode (odd K); (b) (H10): broad feature about 3.4-4.4 meV (half maximum, read from colour scale at H=1, ± 0.2 meV).
- Fig. 4 (p.5): (a,b) moment 0.70 to 0.58 muB and canting angles vs U = 7-10 eV; (c,d) DDMRG S(Q,w), eta = 0.05 J1b "≃ 0.22 meV" and 0.0125 J1b "≃ 0.054 meV"; (c) highest traced points about 12.0 ± 0.2 meV, broad intensity about 5-7 meV.
- Fig. S1 (p.8): L dispersion of the gap, 1.5/4.8/6.0 K.
- Fig. S2 (p.9): K cuts with wide H integration; arrows and dotted extrapolation of a weak branch to 1.8 meV.
- Fig. S3: Raman data reproduced from Ref. [7]. Fig. S4: (H00), (H10) at Ei=6 meV. Fig. S5: (HK0) map 3.6-4.2 meV.
- Fig. S6, Table S1 (H positions), Table S2 (Cu sites), Table S3 (48 configurations, classical and GGA+U energies), Fig. S7 (couplings from powder structure vs U), Fig. S8 (DDMRG, 9x4, lambda = 0.5, 1.0, 1.5; energy scale adjusted to 11 meV).
- Eqs. S1-S6: structure-factor definitions; lambda scaling.
- Values in text: T_N = 7.24 K, T1 = 4.7 K (p.2) / 4.8 K (S1); a-direction bandwidth 1.3 meV; gap 0.2 meV; m_calc 0.60 vs m_exp 0.47 muB; theta_calc (38, 36) deg vs 22 deg; broad calc feature ~6 meV vs ~4 meV measured.

## 4. Methods

- Samples (all places): deuterated single crystals Cu2(NO3)(OD)3, co-aligned mosaic of total mass 1.7 g (p.2); S4 says the samples measured for structure were not fully deuterated. All INS figures use this mosaic. Twin fraction about 9%.
- INS: LET, ISIS; orange cryostat, base 1.5 K; c* vertical; rep-rate multiplication Ei = 20, 6.0, 2.82 meV; Ei = 1.3 meV for 4.8 and 6.0 K (S1). L integrated over full range.
- DFT+U: FPLO 22, GGA, U=9.5 eV (7-10 for order), Jd=1 eV, 48 configurations, bootstrapped least squares.
- DMRG: 17x8 open cluster, up to 2400 states; ED 6x4 with pinning fields; DDMRG 17x4, 4x20 (9x4 for Fig. S8), chi_dyn = 600, discarded weight ~1e-4.
- Unstated: energy and momentum resolution; H, K and energy integration widths of the cuts; counting time; background subtraction; intensity normalization; any linewidth fit; how the bootstrapping was done; analysis code.

## 5. Supplementary material

Supplemental Material (S1-S7) is part of the PDF. No separate ancillary files listed. Nothing referred to is missing.

## 6. Data and code availability

"The data that support the findings of this article are openly available [26]" (ISIS DOI 10.5286/ISIS.E.RB2320001-1); no code statement.

## 7. Headline claims

1. Interchain couplings, weaker than intrachain, stabilize long-range order (abstract; tier 2).
2. Rouaite is a model realization of weakly coupled FM and AFM chains (abstract; tier 1).
3. Well-defined spin waves of both chain types with hybridization (abstract; tier 2).
4. No spinon continuum in the conventional sense (abstract, conclusion; tier 2).
5. Substantial broadening of hybridized branches near the zone center (abstract, conclusion; tier 2).
6. The broadening is a vestige of spinon fractionalization (title, abstract, conclusion; tier 2).
7. The broad peak distinguishes rouaite from a classical spin system (conclusion; tier 2).
8. The isotropic Heisenberg model captures order and dynamics (p.5; tier 2).

## 8. Open questions

- Q-1 (p.2, S5): Do the Table I couplings reproduce the classical energies of Table S3, as its caption says?
- Q-2 (p.5): Is eta = 0.05 J1b = 0.22 meV compatible with J1b = 23.1 K (1.99 meV)?
- Q-3 (p.5, S7): Was the calculated energy scale rescaled to the data?
- Q-4 (p.3): Is "interchain an order of magnitude weaker" compatible with Table I?
- Q-5 (p.3-4): What is the resolution at 4 meV, and the integration widths?
- Q-6 (p.5): Could two-magnon decay or overlapping modes give the broad feature?
- Q-7 (p.4): Where is the classical energy minimization that fails?
- Q-8 (p.4, S1): Is the 1.8 meV branch observed or extrapolated?
- Q-9 (p.4): Are calculated spectra for other U shown?
- Q-10 (title, abstract): "magnon fractionalization" or "spinon fractionalization"?
- Q-11 (p.2, p.3, p.5): What does Jnnn/J1b of about 0.87 do to the "AFM chain" spinon picture?
