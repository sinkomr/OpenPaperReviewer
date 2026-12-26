# Phase 0: Extraction

Scope check: the paper reports new transport measurements on full-shell nanowire Josephson junctions, so it is in scope.

## Bibliographic header

- Title: Probing synthetic Caroli-de Gennes-Matricon states through critical current in full-shell nanowire Josephson junctions
- Authors as printed: Carlos Payá, Ángel Ibabe, Mario Gómez, Thomas Kanne, Jesper Nygård, Ramón Aguado, Pablo San-Jose, Eduardo J. H. Lee, Elsa Prada
- Server: arXiv (cond-mat.mes-hall), arXiv:2607.18371v2, 30 Nov 2026; 13 pages (main text, appendices, supplement). Public.
- Published version listed on arXiv: Phys. Rev. B 114, L260508 (2026), doi:10.1103/8vql-tyn3. The published version was not read; this review is of arXiv v2 ("Final version").
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2607.18371v2); the Crossref record for the DOI lists no update or correction.

## Abstract (verbatim)

"Full-shell hybrid nanowires consisting of a semiconductor core fully enveloped by a superconducting shell have emerged as a platform to study Caroli-de Gennes-Matricon (CdGM) analogs. These subgap states can be considered a synthetic version of CdGM states in Abrikosov vortices. Unlike conventional CdGM states, these analogs exhibit a level spacing comparable to the superconducting gap, making them readily observable via tunneling spectroscopy techniques. The spectral density of CdGM analogs follows a characteristic skewed pattern as a function of applied axial magnetic field, an effect that is superimposed on the Little-Parks oscillations of the shell's gap induced by fluxoid quantization. Here, we provide experimental evidence for CdGM analogs through a distinctive skewness fingerprint in the critical current and zero-bias resistance of overdamped Josephson junctions based on full-shell nanowires."

## Figures, tables, equations

- Fig. 1 (p. 2): device micrograph and model schematic.
- Fig. 2a (p. 3): dV/dI(B, I) at VG = 80 V, T = 250 mK, ±800 nA. Fig. 2b: zero-bias dV/dI(B, T). Lobe centres drawn at 0.161 and 0.321 T (R_LP = 64 nm). 1L zero-bias minimum at 0.25 K near 0.19 ± 0.005 T (read from 2b).
- Fig. 3a,b (p. 4): calculated LDOS of each lead. Fig. 3c: dV/dI zoom ±120 nA with IcAH (dots) and Icth (line); Icth near B = 0 reads 116 ± 3 nA; IcAH maximum 34 ± 2 nA near 0.195 T in 1L, about 12 ± 2 nA near 0.295 T in 2L. Fig. 3d: R0/RN, data minimum about 0.26 ± 0.02 near 0.195 T; data about 0.87 and theory about 0.63 near 0.13 T.
- Eq. (1) (p. 4): R0/RN = I0^-2(Φ0 Ic / 2π kB Te).
- Eqs. (2)-(4) (p. 5): Dyson equation, LDOS, Josephson current.
- Table S1 (SM p. 2): d = 8 nm; R_LP 64 / 63.5 nm; ξd 55 / 92 nm; θ 8° / 5° (L / R).
- Fig. S2: gate dependence and Rs = 5490 Ω from MAR. Fig. S3: Joule spectroscopy.
- Fig. S4 (Device B), S5 (Device C), S6 (Device D, four-terminal): R0(B) and dV/dI maps.
- Fig. S7 (SM p. 5): VG = 20, 25, 35 V with theory rescaled by 0.4, 0.4, 0.5; <RN> about 1.6, 1.4, 1.2 kΩ against 0.7 kΩ at 80 V.
- Fig. S8 (SM p. 6): fitted (Ic(0) = 144 nA) against depleted-core (90 pA) calculation, normalized.

## Methods (as stated)

- Samples: InAs nanowire with about 8 nm epitaxial Al shell, about 200 nm etched junction, Ti/Al contacts, side gate (Appendix A). One main device (Device A); Appendix A says the main features "have been reproduced in three additional full-shell nanowire Josephson devices"; SM S-II says "A total of four devices showed qualitatively similar behavior" and shows B, C, D.
- Sample lists elsewhere: abstract names no count; conclusion says "consistently observed in overdamped Josephson junctions".
- Measurement: 3He system, 250 mK base; two-terminal lock-in; AC excitation "2.5-5 nA" (App. B); Device D 10 nA (Fig. S6 caption); Rs = 5490 Ω subtracted (5350 Ω for C; none for D).
- Ic extraction: Eq. (1) on R0/RN, RN averaged over the region above the resistance peak; Te fitted to the 1L peak, 460 mK.
- Model: two semi-infinite full-shell wires, tubular core, m* = 0.023 me, no spin-orbit; five free parameters stated (μ = 20 meV, Γ_NS = 2.5 Δ0, TN = 0.24, Rav = 47.5 nm, g = 53).
- Left unstated: smoothing or filtering of any data; current-offset handling; how the theory parameters were fitted and their uncertainties; magnet sweep direction; uncertainty on Ic, Te, Rs.

## Supplementary material

Supplied (inside the arXiv PDF). No item referred to in the text is missing.

## Data and code availability

"Data supporting the findings of this article and data used to analyze it are openly available in Ref. [40]" (a Zenodo deposit). The deposit was located and downloaded: doi:10.5281/zenodo.24135623, version "2611_PRB" [C-007]. It holds code, saved calculations and raw lock-in data for the main device and for gate-voltage runs.

## Headline claims

1. Experimental evidence for CdGM analogs through a skewness fingerprint in Ic and R0 (abstract). Tier 2.
2. Ic is distinctly skewed within each n ≠ 0 lobe (p. 1, p. 2). Tier 2.
3. R0/RN is similarly skewed (p. 1). Tier 2.
4. Good agreement between model and both experimental features with one parameter set (p. 1, p. 4). Tier 2.
5. The skewness is a consequence of CdGM analogs in the semiconductor core (p. 1, conclusion). Tier 2.

## Open questions

- Q-1: Is the calculated Icth plotted in Fig. 3 the direct output of the model? Fig. 3c reads about 116 nA at B = 0, Fig. S8 states 144 nA for the same calculation (p. 4, SM p. 6).
- Q-2: Does the AH curve at the extracted Ic and Te reproduce the measured dV/dI(I), and where does it put the peak? (p. 4)
- Q-3: Are Figs. 2 and 3c processed (smoothed, offset-corrected)? (p. 3, p. 4)
- Q-4: Is Fig. 3c a zoom of the data in Fig. 2a? (p. 3)
- Q-5: Are lobe edges hysteretic with sweep direction? (p. 2)
- Q-6: Table S1 gives θ = 8° and 5° and R_LP 64 and 63.5 nm; the main text and footnote 37 give one value. (p. 3, SM p. 2)
- Q-7: Does the deposit contain Devices B, C and D? (p. 5)
- Q-8: Does the 2L leftward skew persist at other gate voltages? (p. 4, Fig. S7)
