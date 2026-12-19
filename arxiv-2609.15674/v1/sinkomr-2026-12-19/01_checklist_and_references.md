# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: electrically detected (photoconductive) D0X spectroscopy with a tunable laser; lock-in phase detection; strain-model fitting (Pikus–Bir + valley repopulation); Fourier-domain band-stop filtering of a spectrum; ion implantation into thin SOI. Ad hoc items were written for four of them (spectroscopic assignment and controls, strain-model parameters, filtering, and the electrical-detection conditions). No user concerns (standard review, automated run).

Core-card items dropped as not applicable: C-STATISTICS 1 (sample size and unit of replication) is kept only as "number of devices"; C-CONTROLS 2 (randomisation and blinding) does not apply to a spectroscopy paper and is dropped.

### Core cards

- P-1 [C-AVAILABILITY 1] Are the spectra behind Figs. 2–4 available and is a location stated? Applies: whole paper.
- P-2 [C-AVAILABILITY 2] Is the fitting code or the fit procedure described precisely enough to repeat (weights, bounds, fit variable)? Applies: pp. 3–5, S1–S5.
- P-3 [C-UNCERTAINTY 1] Does each headline quantity (shifts, linewidths, strain components) carry an uncertainty? Applies: pp. 2–5, SI.
- P-4 [C-UNCERTAINTY 2] Are uncertainties carried from the fit and the assumed deformation potentials into the strain values? Applies: pp. 4–5, SI p. 7.
- P-5 [C-UNCERTAINTY 3] Is the wavelength/energy axis calibration described (wavemeter, accuracy, reference)? Applies: Figs. 2–4.
- P-6 [C-CONTROLS 1] Is there a control (undoped or non-implanted SOI, laser off, off-resonance) in which the resonance should be absent? Applies: B-02, B-03, G-01.
- P-7 [C-CONTROLS 3] Is each alternative to the strain explanation of shifts and broadening (damage, impurities, doping, heating, power) tested by measurement? Applies: pp. 3–5 (E-01, E-03).
- P-8 [C-PROCESSING 1] Is each processing step (filtering, baseline subtraction, normalisation, which lock-in channel) described? Applies: pp. 2, 8, Figs. 2, 4, S1.
- P-9 [C-PROCESSING 2] Are raw and processed spectra shown side by side for the key result? Applies: Fig. S1 (B only).
- P-10 [C-PROCESSING 3] Do the linewidth and shift survive different processing choices (filter bands, fit weights)? Applies: B, C.
- P-11 [C-EVIDENCE 3] Is each conclusion in the abstract and the final section traceable to a result and stated no more strongly? Applies: abstract, p. 5.
- P-12 [C-EVIDENCE 2] Does more than one independent measurement support the assignment of the B and C features to P D0X? Applies: B-03.
- P-13 [C-CONSISTENCY 1] Are values and sample descriptions the same in abstract, text, Table I, figures and SI? Applies: whole paper (shift of A, "comparable" donor numbers, "several meV").
- P-14 [C-CONSISTENCY 2] Can the quoted derived numbers be recomputed (donors per area, FP thickness, strain-to-shift)? Applies: pp. 2, 3, 7, 8.
- P-15 [C-CONSISTENCY 3] Do the figures show what the text says (axes, normalisation, legends)? Applies: Figs. 2–4.
- P-16 [C-CONSISTENCY 4] Are the panels of Figs. 2 and 4 independent data (B in Fig. 2b and Fig. 4a)? Applies: Figs. 2b, 4.
- P-17 [C-STATISTICS 1] How many devices and repeat sweeps lie behind each sample's spectra? Applies: all.
- P-18 [C-STATISTICS 3] How were the examples shown chosen, and which fit variants were tried (shear free or zero, weights)? Applies: Figs. 3, 4.
- P-19 [C-STATISTICS 4] Does the scatter in the plotted data match the measurement noise (including the apparent smoothness of Fig. 3c vs 3d)? Applies: Figs. 3, 4.
- P-20 [C-EVIDENCE 4] Are any quoted values beyond established limits (linewidths, shifts, deformation potentials)? Applies: SI p. 7 (Ξu = 17.41 eV), Fig. 2.

### Ad hoc items

- P-21 [ad hoc; benchmark: Lo et al. 2015 (C-001) and Vogl et al. 2026 (C-003)] Is the resonance tied to P D0X by the standard fingerprints (donor-species dependence or doping series, resolved Zeeman/strain splitting pattern, polarisation) and by a no-donor control? Applies: B-02, B-03, G-01.
- P-22 [ad hoc; benchmark: Loippo et al. 2023 (C-002)] Were the electrical-detection conditions that affect signal and linewidth reported and varied: laser power, above-gap illumination, bias/lock-in settings, power dependence? Applies: Methods p. 2.
- P-23 [ad hoc; benchmark: Vogl et al. 2026 (C-003)] Are the deformation-potential combination used and its sign convention consistent with the hydrostatic coefficient Ξd + Ξu/3 − a reported in the cited work, and is the zero of energy (28Si line vs natural Si) consistent with the sample's isotopic composition? Applies: D-02, D-03.
- P-24 [ad hoc; benchmark: JCGM 100:2008 (C-008, not opened; unverified judgement)] Is the effect of a Fourier-domain notch on the line shape and fitted width of a feature quantified, and the width compared with the notch band? Applies: F-01, D-04, E-01.

## Part B: Reference triage

Record checks were done with `verify_citations.py` (Crossref/arXiv records) for the references with an identifier. The paper gives no DOIs; identifiers were found by title search. Refs [1]–[6], [8]–[11], [15], [18]–[20], [26], [28] are background or not used by any finding and were not looked up (marked "not checked").

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] Lo et al., Nat. Mater. 14, 490 (2015) | source of numbers (deformation potentials a−Ξd, b, d); basis of the method ("same theoretical model"); comparison | pp. 2, 3, SI p. 7 | matches (arXiv:1411.1324 record: title and authors agree; journal volume not checked) | none found | high |
| [13] Loippo et al., Phys. Rev. Mater. 7, 016202 (2023) | comparison/benchmark (bulk linewidths and electrode strain); basis of empirical weights | pp. 1–3 | matches (doi:10.1103/PhysRevMaterials.7.016202) | none found | high |
| [17] Vogl et al., Phys. Rev. B 113, 075203 (2026) | source of a number (Ξu = 17.41 eV); comparison (linewidths in 28Si); benchmark for strain characterisation | pp. 1, 3, SI p. 7 | matches in part: Crossref has "Strained donor-bound excitons in 28Si", Phys. Rev. B, 2026, doi:10.1103/g6yl-q9bl; volume/article number not checked | none found | high |
| [7] Yang et al., PRL 97, 227401 (2006) | source of a number (1078.26 nm 28Si line; 150 neV linewidth); background | p. 1, Fig. 3 caption | matches (doi:10.1103/PhysRevLett.97.227401) | none found | medium |
| [14] Conti et al., arXiv:2408.17382 | comparison (strain from electrodes; novelty context) | pp. 1, 3 | matches (arXiv record) | none found | medium |
| [16] Mansir et al., PRL 120, 167701 (2018) | one of two supports for "comprehensively characterized for P, As, and Sb donors under controlled uniaxial stress" | p. 1 | matches (doi:10.1103/PhysRevLett.120.167701) | none found | medium |
| [24] Iida et al., Solid-State Electron. 43, 1117 (1999) | support for the thermal-mismatch strain explanation | p. 3 | not checked (no identifier in the paper; a guessed DOI was not found) | not checked | medium |
| [25] Sumikura et al., Opt. Express 19, 25255 (2011) | support for implantation damage as a cause of shifts | p. 3 | matches (doi:10.1364/OE.19.025255) | none found | medium |
| [22] Safonov et al., PRB 54, 4409 (1996) | support for CZ broadening | p. 2 | matches (doi:10.1103/PhysRevB.54.4409) | none found | low |
| [28] Kaminskii et al., Zh. Eksp. Teor. Fiz. 79, 422 (1980) | source of hole g-factors | SI p. 7 | not checked (no identifier) | not checked | low |
| [27] Karasyuk et al., PRB 45, 11736 (1992) | basis of valley-strain Hamiltonian | SI p. 7 | matches (doi:10.1103/PhysRevB.45.11736) | none found | low |
| [21] Lyyra et al., arXiv:2503.18764 | background | p. 1 | matches (arXiv record) | none found | low |

Background, low priority (one line): [1]–[6], [8]–[11], [15], [18]–[20], [26]; none flagged. Not checked (no identifier or not needed): [1]–[6], [8]–[11], [15], [18]–[20], [26].

Priority notes: [12], [13] and [17] are high because the deformation potentials, the empirical line weights and the bulk linewidth benchmark all come from them, and because the strain values (D-02, D-03) and the linewidth comparison (C-01, C-02) lean on them.

Incomplete or placeholder citations: Ref. [23] is a placeholder ("[URL will be inserted by publisher]"); the supplementary information is nevertheless appended to the PDF. Ref. [22] is cited for the statement that CZ silicon has "higher impurity concentration than float-zone silicon" although its title concerns carbon-doped silicon. Refs [24], [28] carry no identifier.

Relevant work not cited: none that I can name and open with confidence. A search of arXiv and Crossref for electrically detected D0X in SOI found no earlier experimental report; the cited Ref. 25 reports photoluminescence of implanted P in thin silicon layers (not electrical).
