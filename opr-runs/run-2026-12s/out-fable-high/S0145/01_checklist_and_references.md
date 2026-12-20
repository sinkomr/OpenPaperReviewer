# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. DC magnetron sputtering of the film stack on polyimide, flat or on curved molds.
2. Strain by bending on molds (Method 1) and by deposition on a curved mold followed by flattening (Method 2).
3. SEM, AFM and EDXS for morphology and composition.
4. Longitudinal MOKE microscopy: hysteresis loops and domain images under strain.
5. SQUID-VSM magnetometry: Ms, and "Ku" from a hard-axis saturation field.
6. Extraction of the magnetostriction coefficient from Ku against stress.
7. DFT+U (VASP, PBE) on ordered Co2FeAl and Al2CoFe cells under strain; phonons; projected DOS.
8. A two-sublattice Landau model, used as interpretation only.

Ad hoc items were written for techniques 2, 3, 5, 6 and 7, which carry the headline claims. None were written for MOKE loop measurement itself, for SEM/AFM or for the Landau model: the MOKE result is qualitative and covered by the core cards, and the paper states that the Landau model is not fitted to anything.

### Items

Core-card items (source: the card and its item number).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (Ms, Ku, λ, DFT inputs) described well enough to repeat, or is code available? | C-AVAILABILITY 2 | p. 3; SM S7, S8; DFT section |
| P-3 | Are the same samples, compositions, conditions and values given everywhere they appear? | C-CONSISTENCY 1 | abstract, pp. 1–6, SM |
| P-4 | Can derived numbers be recomputed from the values given (λ from Fig. 4c, Ku from Hs and Ms, total moments from Table I)? | C-CONSISTENCY 2 | Fig. 4, Table I, Fig. 5 |
| P-5 | Does each figure show what the text says, with axes, units and labels that allow a check? | C-CONSISTENCY 3 | Figs. 2–5, SM Figs. S8, S9 |
| P-6 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2, SM Figs. S6, S7, S8 |
| P-7 | Is there a comparison in which the claimed effect should be absent (a stoichiometric film, a non-magnetostrictive film, a repeated flat film)? | C-CONTROLS 1 | Fig. 4a |
| P-8 | Is every ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | Fig. 4a; DFT section |
| P-9 | Is each step from raw data to plotted value described (substrate subtraction, normalisation of MOKE intensity, choice of Hs)? | C-PROCESSING 1 | Figs. 2–4; SM S7, S8 |
| P-10 | Are unprocessed data shown for the headline result (M–H loops behind Fig. 4a)? | C-PROCESSING 2 | Fig. 4a; SM Fig. S8 |
| P-11 | Do the results survive reasonable changes of processing (the field range used for substrate subtraction and for Hs)? | C-PROCESSING 3 | Fig. 4 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H3, H6, H8, H9 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1 to H9 |
| P-14 | Does each conclusion in the abstract and summary match a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, p. 6 |
| P-15 | Does any value lie beyond an established limit or far from values reported by others, and is that addressed? | C-EVIDENCE 4 | Ms in Fig. 4a; Ku in Fig. 4b |
| P-16 | Is the number of independent samples behind each result stated? | C-STATISTICS 1 | Figs. 3, 4 |
| P-17 | Are the choices that affect the result disclosed (which loops are "representative", which strains are shown)? | C-STATISTICS 3 | Figs. 2–4 |
| P-18 | Is the scatter in the data what the measurement should give? | C-STATISTICS 4 | Figs. 3a, 4 |
| P-19 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Ms, Ku, λ, composition, strain |
| P-20 | Are uncertainties carried into derived quantities (Ku from Ms and Hs; λ from Ku and σ)? | C-UNCERTAINTY 2 | Fig. 4b, c |
| P-21 | Is calibration described (film thickness and area, SQUID moment, strain from radius)? | C-UNCERTAINTY 3 | p. 2; SM S1, S2 |

Dropped core-card items: C-CONTROLS 2 (randomisation and blinding) and C-STATISTICS 2 (effect sizes against significance thresholds). The paper applies no significance test, and the question of selection is carried by P-17.

Ad hoc items.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-22 | Is the SQUID moment of every sample obtained with the same geometry and orientation and with a stated substrate-background procedure, and is the size of geometry and background errors given? | ad hoc (SQUID magnetometry) | [C-006] | Fig. 4a; SM Fig. S8 |
| P-23 | Is the film volume behind Ms (area and thickness of each piece) measured for each sample, with its uncertainty? | ad hoc (SQUID magnetometry) | [C-006] | Fig. 4a |
| P-24 | Is the strain dependence measured on one film taken through different curvatures of both signs and the flat state, so that differences between films drop out? | ad hoc (bending strain) | [C-001] | Fig. 4a; SM Table S1 |
| P-25 | Is λ obtained from the strain-induced in-plane anisotropy field against applied stress, with Ms and elastic constants stated and the anisotropy of the unbent film separated out? | ad hoc (magnetostriction) | [C-001] | Fig. 4b, c; SM S8 |
| P-26 | Is the EDXS composition of a 25 nm film between a seed and a cap layer obtained with standards or thin-film corrections, with overlapping lines from the other layers handled and an uncertainty stated? | ad hoc (EDXS) | [C-008], abstract only | SM Fig. S5 |
| P-27 | Were different self-consistent magnetic solutions looked for at each strain and compared in total energy, so that the state reported is the lowest one found? | ad hoc (DFT+U) | [C-007], abstract only | Table I, Fig. 5b |
| P-28 | Is the sensitivity of the result to U shown, including U = 0? | ad hoc (DFT+U) | [C-007], abstract only | p. 2 |
| P-29 | Is the structural model matched to the measured composition and structure (Co:Fe ratio, chemical disorder), or is the sensitivity to them shown? | ad hoc (DFT model) | unverified judgement: no benchmark source was opened | DFT section; SM S3 |
| P-30 | Is the strain applied in the calculation of the same kind as in the experiment, and does the calculated range cover the experimental one? | ad hoc (DFT model) | unverified judgement: no benchmark source was opened | Table I, Fig. 5 |
| P-31 | Is thermodynamic stability judged against competing phases, and not only by the sign of the formation energy? | ad hoc (DFT stability) | unverified judgement: the review intended as benchmark could not be reached | p. 4; SM S3 |

Benchmark sources, all opened in this run except as marked:
- [C-001] M. Gueye et al., "Bending strain-tunable magnetic anisotropy in Co2FeAl Heusler thin film on Kapton", Appl. Phys. Lett. 105, 062409 (2014), read as arXiv:1408.0379 (full text). One 20 nm Co2FeAl film is glued in turn on blocks of different radii, measured compressively, in tension and flat; the residual anisotropy of the flat film is fitted; λ is obtained from the shift of the in-plane resonance field with applied stress.
- [C-006] M. Sawicki, W. Stefanowicz and A. Ney, "Sensitive SQUID magnetometry for studying nanomagnetism", Semicond. Sci. Technol. 26, 064006 (2011), read as arXiv:1101.4764 (full text). Sample size, shape and orientation change the SQUID response by several per cent, and background subtraction with a reference measured in one geometry adds an error of that size.
- [C-007] B. Meredig et al., "Method for locating low-energy solutions within DFT+U", Phys. Rev. B 82, 195128 (2010) (abstract only). DFT+U gives many self-consistent solutions of different energy, and the one reached depends on U, on the starting occupations and on the lattice geometry. The systems studied there are oxides, so its use for a metallic alloy is by analogy.
- [C-008] D. E. Newbury and N. W. M. Ritchie, "Is scanning electron microscopy/energy dispersive X-ray spectrometry (SEM/EDS) quantitative?", Scanning 35, 141 (2013) (abstract only). Standardless analysis is subject to much broader systematic errors than analysis with standards.

## Part B: Reference triage

Record checks were made with `verify_citations.py` against Crossref, using the DOIs in the bibliography file of the arXiv source bundle (the printed list gives a DOI only for [41]).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Ahmad, Srivastava, Das, J. Phys.: Condens. Matter 32, 415606 (2020) | One of three supports for the "conventional" strain response of Heusler magnetization, against which the result is called inverted | pp. 1 (twice) | matches | none found | high |
| [25] Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026) | Same | p. 1 (twice) | matches | none found | high |
| [26] Oh, Kim, Ha, npj Spintronics 4, 3 (2026) | Same | p. 1 (twice) | matches | none found | high |
| [47] Gueye et al., Appl. Phys. Lett. 105, 062409 (2014) | Comparison value for λ; source of E_f in the SM | p. 3; SM S2 | matches | none found | high |
| [48] Mahfouzi, Carman, Kioussis, Phys. Rev. B 102, 094401 (2020) | Comparison value for λ; source of E_f in the SM | p. 3; SM S2 | matches | none found | high |
| [27] "Supplemental material" | Evidence for many claims | throughout | not a bibliographic record; see `00_extraction.md`, section 5 | – | read in Phase 0 |
| [30] Tang et al., Appl. Phys. Lett. 105, 103504 (2014) | Basis of the magnetoelastic-energy expression and of the stress formula | p. 3; SM S2 | matches | none found | medium |
| [41] Cullity and Graham, Introduction to Magnetic Materials | Basis of the magnetoelastic-energy expression | p. 3; SM S5 | mismatch: year printed 2011, Crossref record 2008; no title, publisher or edition printed | none found | medium |
| [45] Hirohata et al., J. Magn. Magn. Mater. 509, 166711 (2020) | Background on p. 3; cited in the SM for Ku = µ0 Hs Ms/2 | p. 3; SM S7 | matches | none found | medium |
| [42–44], [46] | Support for "strain alters hybridization and so the moment" | p. 3 | [43] mismatch: printed "Adv. Electron. Mater. 31, 2007211 (2021)", record is Adv. Funct. Mater.; others match | none found | medium |
| [37–40] | Dudarev scheme; literature range for U | p. 2 | match | none found | medium |
| [32–36] | VASP and the functional | p. 2 | match; [36] is the PBEsol paper, cited for PBE | none found | medium |
| [21–23] | Inverse-Heusler Fe2CoAl as background to the model | p. 1 | match | none found | medium |
| [28–31] | Bending-strain method | p. 2 | match | none found | low |

Background, low priority: [1–20]. All records match except [9] (Zhao et al., ACS Nano 12, 7167 (2018)), for which Crossref returned no record under the DOI in the bibliography file, so it is not checked; and [19], printed with the year 2017 where the record gives volume 8 (2018), published online 2017. [14] is printed with garbled author names ("L. R.-W. Liu Yi-Wei, Zhan Qing-Feng").

Abstracts read for triage (OpenAlex, 2026-12-20): [25] is about the anomalous Nernst effect of Co/Pt multilayers; [26] is a review of strain effects in flexible spintronic sensors; [43] is about spin waves and damping in flexible Co2FeSi films; [30] is about Mr/Ms of amorphous CoFeB films under strain.

### Incomplete or placeholder citations

- [27] "Supplemental material" has no link or location.
- [41] has no title, publisher or edition in the printed list.
- The SM cites the PHONOPY papers and the works in its own text by BibTeX keys; these resolve in the bibliography file.

### Relevant work not cited

None named. The checks in later phases use the paper's own references [24–26], [47] and [48] and the two benchmark sources above.

### Reading list (provisional; fixed at the end of Phase 2)

[24], [25], [26], [47], [48].
