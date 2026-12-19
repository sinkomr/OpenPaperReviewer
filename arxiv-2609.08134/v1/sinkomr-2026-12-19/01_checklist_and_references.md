# Phase 1: Checklist and reference triage

Standard review: no user concerns, so no `user` items.

## Part A: Checklist

Techniques the paper uses: (1) Cu L3-edge RIXS on a single crystal with data processing (self-absorption correction, orbital normalisation, elastic/phonon fits); (2) the quantum Fisher information (QFI) as an entanglement witness through a dynamical-susceptibility sum rule; (3) exact diagonalisation (ED) of the RIXS cross section and DMRG of the spin structure factor for an extended Hubbard model; (4) XAS for the core-hole lifetime. Ad hoc items are written for (1), (2) and (3).

### Core-card items

Availability (C-AVAILABILITY)
- P-1. Are the data behind Figs. 3c and 4c available with an identifier, or is the claim "available on request" all there is? (card 1; Data availability statement p. 8)
- P-2. Is the analysis (projection, sum-rule integral, normalisation) described precisely enough to write again? (card 2; pp. 4-5, SM S2, S8)

Calibration and uncertainty (C-UNCERTAINTY)
- P-3. Does each headline quantity (nQFI at q ~ 0.5 at 35 K and 220 K) carry an uncertainty, and is its derivation stated? (card 1; Figs. 3c, 4c captions)
- P-4. Are uncertainties carried through from self-absorption, the orbital normalisation, the fits, Gamma, the theoretical projection and the global scale into nQFI? (card 2; pp. 4-6, SM S1-S2)
- P-5. Is the calibration (intensity scale, energy zero, angle-dependent efficiency) described with reference and procedure? (card 3; SM S2B)

Controls (C-CONTROLS)
- P-6. Is there a control in which the effect should be absent (a known uncorrelated or high-temperature reference, or a second material with known QFI)? (card 1; whole paper)
- P-7. Is the analysis fixed beforehand? Which choices (energy window, fit model, excluded four-spinon weight, Gamma) were made after seeing the data? (card 2; pp. 4-5, SM S2C)
- P-8. Is each alternative explanation of a large nQFI at q ~ 0.5 tested by a measurement (not only argued): theory-driven normalisation, residual phonon/elastic weight, Delta S = 0 leakage? (card 3; pp. 4-6)

Data processing (C-PROCESSING)
- P-9. Is each step from raw counts to nQFI described to be repeatable: background, self-absorption, orbital normalisation, subtraction, projection, scale? (card 1; SM S2, S3)
- P-10. Are raw and processed spectra shown side by side at the key momentum (|q| ~ 0.5)? (card 2; Fig. 3a, SM Fig. 3)
- P-11. Does nQFI at |q| ~ 0.5 survive reasonable changes of the processing choices (fit model, energy window, Gamma, normalisation method)? (card 3; Fig. 3c, Fig. A2)

Evidence in proportion (C-EVIDENCE)
- P-12. Is the evidence for the tier-3 claim (at least 7-partite) strong enough to exclude ordinary explanations? (card 1; Fig. 3c)
- P-13. Is the claim supported by more than one independent line of evidence (a second momentum, a second sample, a second technique)? (card 2; whole paper)
- P-14. Does every statement of the abstract and conclusions trace to a result at the same strength? (card 3; abstract, pp. 6-8)
- P-15. Is any value beyond an established limit or best earlier value acknowledged and accounted for (the nQFI of 6, the comparison to f_Q ~ 3 to 4 in neutron work)? (card 4; pp. 6-7)

Consistency (C-CONSISTENCY)
- P-16. Are samples, temperatures and values the same across abstract, text, figures, SM (the number of crystals, 35 K vs "kBT/J = 0.013", 220 K vs "0.08" and "0.076")? (card 1; pp. 6, 7, SM S9)
- P-17. Can the quoted numbers be recomputed (kBT/J values, the tanh factor, nQFI against sum rule)? (card 2; pp. 5-7, SM S9)
- P-18. Do the figures show what the text says (Fig. 3c vs Fig. 4c; +q vs -q; q = 0.5 point; Fig. A2 vs Fig. 2c)? (card 3; Figs. 3c, 4c, A2)
- P-19. Where panels are presented as separate measurements (Fig. 3a vs Fig. 4b vs SM Fig. 3/6; +q and -q), do they show different data? (card 4; Figs. 3, 4, SM Figs. 3, 6)

Statistics (C-STATISTICS)
- P-20. Is the number of independent samples/cleaves and the unit of replication stated? (card 1; Appendix B)
- P-21. Are conclusions based on effect sizes with uncertainties and not only on a threshold (nQFI > 6 as the criterion)? (card 2; pp. 5-6)
- P-22. Are analysis choices disclosed, including how the example spectra and the q set were chosen? (card 3; Fig. 3a, 4c)
- P-23. Is the scatter of the nQFI points compatible with the stated Poisson errors? (card 4; Figs. 3c, 4c)

Dropped core-card items: none, though P-6 and P-7 (randomisation and blinding) are not meaningful for a spectroscopy measurement in the strict sense and are applied only in the sense of "analysis fixed in advance".

### Ad hoc items

RIXS (technique 1). Benchmark: L. J. P. Ament, M. van Veenendaal, T. P. Devereaux, J. P. Hill, J. van den Brink, Resonant inelastic x-ray scattering studies of elementary excitations, Rev. Mod. Phys. 83, 705 (2011), doi:10.1103/RevModPhys.83.705 (ref. [50] of the paper).
- P-24 (ad hoc). Is the extraction of a spin structure factor from Cu L3 RIXS in a geometry where both spin-flip and spin-conserving processes contribute (pi-pi only) supported by the experiment or only by theory? (pp. 4-5)
- P-25 (ad hoc). Is the self-absorption correction and the absolute-intensity normalisation by a single-site d-d line a reliable intensity calibration over 0 < |q| < 0.5 (grazing incidence or emission at the large-|q| end)? (SM S2A, S2B, SM Fig. 2)

Quantum Fisher information witness (technique 2). Benchmark: P. Hauke, M. Heyl, L. Tagliacozzo, P. Zoller, Measuring multipartite entanglement through dynamic susceptibilities, Nat. Phys. 12, 778 (2016), doi:10.1038/nphys3700 (ref. [38]); A. Scheie et al., Phys. Rev. B 103, 224434 (2021), doi:10.1103/PhysRevB.103.224434 (ref. [40]).
- P-26 (ad hoc). Is the threshold f_Q > m for (m+1)-partite entanglement, with the generator normalisation (spectral width 1 for spin 1/2), applied correctly at q = Q_AF and with the integration over the full energy-loss range, including the negative-energy side at finite T? (Eqs. 2-4, SM S6)
- P-27 (ad hoc). Does the claimed depth rest on a measured quantity with an uncertainty, in the way the neutron-scattering protocol requires (absolute normalisation by the sum rule, error bar on the integral)? (pp. 4-6)

ED/DMRG theory (technique 3). Benchmark: C. Jia, K. Wohlfeld, Y. Wang, B. Moritz, T. P. Devereaux, Using RIXS to uncover elementary charge and spin excitations, Phys. Rev. X 6, 021020 (2016), doi:10.1103/PhysRevX.6.021020 (ref. [85]); L. J. P. Ament et al., Phys. Rev. Lett. 103, 117003 (2009), doi:10.1103/PhysRevLett.103.117003 (ref. [61]).
- P-28 (ad hoc). Is the projection factor N(q, Gamma) converged in cluster size and independent of the model parameters as claimed in SM S8, and valid for Gamma ~ 0.5 t_h? (Eq. 6, App. C, SM S8)
- P-29 (ad hoc). Is the Hubbard/EHM comparison curve independent of the projection used on the experimental data, so that agreement is a test and not a construction? (Fig. 3c, pp. 4-6)

## Part B: Reference triage

The paper has 127 references (main text) and 14 notes in the SM. Records were checked with `scripts/verify_citations.py` (Crossref/arXiv, identifiers given by this review) for the 25 references listed first below. All other references are background and have not been checked (marked not checked).

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [38] Hauke et al., Nat. Phys. 12, 778 (2016) | theoretical basis of the sum rule Eq. (4) | p. 1, 3; SM S6 | matches (doi:10.1038/nphys3700) | none | high |
| [36] Hyllus et al., PRA 85, 022321 (2012) | basis of the bound Eq. (3) and the f_Q > m criterion | p. 1, 3 | matches | none | high |
| [40] Scheie et al., PRB 103, 224434 (2021) | benchmark for KCuF3 "at least four-partite"; protocol; normalisation by sum rule | p. 1, 4, 6 | matches (arXiv:2102.08376) | **correction** on the record | high |
| [41] Laurell et al., PRL 127, 037201 (2021) | benchmark for Cs2CoCl4 "tripartite"; normalisation | p. 1, 4, 6 | matches (arXiv:2010.11164) | **correction** on the record | high |
| [98] Menon et al., PRB 107, 054422 (2023) | theory: log divergence of QFI at q = pi, T dependence | p. 5, 6 | matches (title contains MathML) | none | high |
| [85] Jia et al., PRX 6, 021020 (2016) | theoretical basis for direct and indirect RIXS channels; Delta S = 1 maps to S(q, omega) for short core-hole lifetime | p. 3, 4 | matches | none | high |
| [61] Ament et al., PRL 103, 117003 (2009) | direct RIXS ~ S(q, omega) in the ultrashort-lifetime limit | p. 4 | matches | none | medium |
| [88] Bisogni et al., PRL 112, 147401 (2014) | spin-conserving (Delta S = 0) channel and its timescale; used to justify SM S3B | p. 4; SM S3B | matches (title not compared by script) | none | high |
| [48] Ren et al., arXiv:2404.05850 | protocol for RIXS entanglement witnesses; arbitrary-q generalisation (SM S6C) | p. 2, 8; SM S6C | matches | none (preprint) | high |
| [45] Mazza et al., Nat. Phys. 22, 1064 (2026) / arXiv:2403.12779 | comparison value f_Q = 8.2 +/- 0.9 | p. 6 | arXiv record found (2403.12779v2, journal ref "Nature Physics 2026"); DOI not found by this review | none seen | high |
| [11] Bippus et al., PRB 112, L081110 (2025) | comparison: "at most bipartite entanglement" in 2D cuprates | p. 6 | found as 10.1103/xk42-b9cx, arXiv:2503.12463 (not compared by script) | none seen | medium |
| [84] Lorenzana, Seibold, Coldea, PRB 72, 224511 (2005) | total-moment sum rule S(S+1)/3 and missing weight | p. 3, 4 | matches | none | medium |
| [97] Caux, Hagemans, J. Stat. Mech. P12013 (2006) | four-spinon weight assignment | p. 5 | matches | none | medium |
| [73] Schlappa et al., Nat. Commun. 9, 5394 (2018) | J = 250 meV; four-spinon weight | p. 3, 5 | the DOI this review first tried returned not found; the record exists as 10.1038/s41467-018-07838-y (Crossref search, same title) | none seen | medium |
| [70] Schlappa et al., Nature 485, 82 (2012) | J ~ 250 meV; sample system | p. 2, 3 | matches | none | medium |
| [96] Wang et al., EDRIXS, CPC 243, 151 (2019) | tool for matrix elements; d(3z2-r2) standard candle | p. 4, 5; SM S2B, S3A | matches (doi:10.1016/j.cpc.2019.04.018) | none | medium |
| [43] Scheie et al., KYbSe2, Nat. Phys. 20, 74 (2024) | comparison "four-partite" | p. 6 | matches | none | medium |
| [99] Simeth, Laurell, Scheie, arXiv:2607.20424 | reasoning for the looser bound away from Q_AF | p. 6 | not checked (not looked up by this review) | none known | medium |
| [90] Scheie et al., PRR 6, 033183 (2024) | cited for the S(S+1)/3 normalisation | p. 4 | matches | none | low |
| [82], [83] Escher; Braunstein and Caves | definition of QFI | p. 3 | match | none | low |
| [81] Wohlfeld et al., PRB 88, 195138 (2013) | orbital sector not captured | p. 3, 5 | matches | none | low |
| [65] Kojima et al., PRL 78, 1787 (1997) | sample properties, weak interchain coupling | p. 2 | matches | none | low |
| [80] Nocera et al., PRB 94, 205145 (2016) | Heisenberg versus Hubbard behaviour (SM S5) | p. 3; SM S5 | matches | none | low |
| [79] Chen et al., Science 373, 1235 (2021) | V = -t_h from ARPES (doped chains) | p. 3 | matches | none | low |
| [60] Dean et al., Nat. Mater. 11, 850 (2012) | Gamma ~ 0.5 t_h at Cu L3, "comparable to other cuprates" | p. 9 | matches | none | low |
| [39] Mathew et al., PRR 2, 043329 (2020) | prior QFI in a spin chain | p. 1 | matches | none | low |

Background references (low priority): all other references, including [1]-[10], [12]-[35], [37], [42], [44], [46], [47], [49]-[59], [62]-[64], [66]-[69], [71], [72], [74]-[78], [86], [87], [89], [91]-[95], [100]-[127] and SM notes. Their records were not checked beyond the ones in the table, and none is known to mismatch. [62] Haverkort and [75] Li et al. were looked up in the first batch only as far as [62] (matches); [75] was not checked. [95] Wang et al., J. Synchrotron Rad. 27, 979 (2020), supplies the self-absorption correction and its record was not checked. [47] Shen et al. PRL 136, 116504 (2026) and [49] Liu et al. PRX 15, 011056 (2025) were not checked.

### Incomplete or placeholder citations

None found. The SM refers to ref. numbers by its own list ([1]-[14]), which is consistent. The main text cites "[76]" for the SM (a note, not a work).

### Relevant work not cited (named, with reason)

None named. (The paper cites [97], which this review reads in Phase 4 for the two- versus four-spinon share of the sum rule.)
