# Phase 1: Checklist and reference triage

## Part A: Checklist

The paper is an STM/STS study. Techniques it uses: (1) low-temperature STM topography and Fourier analysis (moiré); (2) dI/dV spectroscopy and spectroscopic imaging of gaps and vortices, with peak fitting and Dynes fitting; (3) quasiparticle-interference (QPI) analysis by FFT; (4) a BdG/Majorana spatial-profile model fitted to the zero-bias peak; (5) ARPES on FeTe (only mentioned; the data are in supplementary figures that were not supplied). Ad hoc items were written for (2), the headline technique (vortex-core spectroscopy as evidence for MZMs), for (4) and for (5). No items for (1) or (3): they do not carry a headline claim by themselves.

No user concerns (standard review; the intake question was not asked because the run was automated).

### Core cards (applies to every empirical paper)

| Item | Question (short) | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 19 |
| P-2 | Is the analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Fits and analysis, pp. 4-6, 19 |
| P-3 | Does each reported quantity have an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | Gap values p. 4; levels p. 5; xi in Fig. 3H-I |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | Level ratios; xi_1; level spacing |
| P-5 | Is the calibration (energy resolution, temperature, tip) described? | C-UNCERTAINTY 3 | "0.37 meV at 0.4 K", p. 5 |
| P-6 | Is there a control comparison in which the effect should be absent? | C-CONTROLS 1 | Bare FeTe (S3D), vortex-free spectra, non-core positions |
| P-7 | Were steps taken against expectation bias (choice of vortex, spectra, fit windows)? | C-CONTROLS 2 | Choice of "a defect-free region", vortices shown |
| P-8 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | MZM versus trivial states; layer assignment |
| P-9 | Is each processing step (fitting, normalisation, smoothing) described? | C-PROCESSING 1 | Figs. 1I, 2G, 3F-I |
| P-10 | Is unprocessed data shown or available beside the processed? | C-PROCESSING 2 | Fig. 3 |
| P-11 | Do the features survive reasonable changes in processing? | C-PROCESSING 3 | Peak fitting of L-2 to L2 |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | MZM claim, p. 5-6 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | ZBCP; topology of FeTe |
| P-14 | Does each concluding statement trace to a result stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 7-8 |
| P-15 | Is any value beyond an established limit, and is that discussed? | C-EVIDENCE 4 | ZBCP height against 2e^2/h; levels |
| P-16 | Are samples and values the same in abstract, text, captions and conclusion? | C-CONSISTENCY 1 | Level energies (text vs Fig. 3G); FWHM; "stoichiometric" vs "Fe1+yTe" |
| P-17 | Can quoted derived numbers be recomputed? | C-CONSISTENCY 2 | Level spacing; k_F, E_F; flux counts |
| P-18 | Do the figures show what the text says? | C-CONSISTENCY 3 | Fig. 2I, 3A, 3G, 4B-D |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2A against Fig. 3A against Fig. 4B |
| P-20 | Is the number of independent samples (vortices, islands) stated, with the unit of replication? | C-STATISTICS 1 | "all measured vortices", p. abstract |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Level quantization; xi isotropy |
| P-22 | Are analysis choices (which vortex, which spectra, exclusions) disclosed? | C-STATISTICS 3 | Whole paper |
| P-23 | Does the scatter fit the stated measurement? | C-STATISTICS 4 | Figs. 1I, 3F-I |

Core-card items dropped as not applicable: none. (P-7 on randomisation and blinding applies only in the sense of how vortices and spectra were chosen, and is kept in that sense.)

### Ad hoc items

Each names a benchmark; sources marked [C-nnn] are opened in this run and listed in Appendix B of the synthesis.

| Item | Question | Technique | Benchmark | Where in the paper |
|---|---|---|---|---|
| P-24 | Is the zero-bias peak shown to be robust with tunnel coupling (conductance plateau near 2e^2/h), temperature and field, and its absolute conductance given? | vortex-core STS | Zhu et al. [C-006]; Kong et al. [C-001], which lists "spatial profile, tunneling barrier dependence, magnetic field dependence and temperature evolution" as the evidence for MZM in the same material class | Fig. 2I, 3; no tunnel-barrier, B or T series shown |
| P-25 | Is the sequence of subgap levels shown, with uncertainties, to be integer (0:1:2:3) rather than half-odd-integer, in several vortices, and does the level spacing agree with Delta^2/E_F computed from independent gap and E_F? | vortex-core STS | Kong et al. [C-001]; Chen et al. [C-008] | Fig. 3G, p. 5 |
| P-26 | In how many vortices (and islands) were spectra taken, and in what fraction is the ZBCP seen? A claim about "all vortices" needs the count. | vortex-core STS | Machida et al. [C-002] (fraction of vortices with a zero-energy state falls with field); Kong et al. [C-001] (seven vortices counted) | abstract; Fig. 4B-D |
| P-27 | Is the layer origin of each bound-state branch shown by a measurement (for example depth or bias dependence, or both seen in the same spectrum), rather than inferred from symmetry and decay length? | vortex-core STS | Unverified judgement: no source opened that sets a standard for assigning layer origin | pp. 5-6, Fig. 4A |
| P-28 | Are parameters used in the BdG fit and the MZM profile (Delta, E_F, k_F) tied to independent measurements, with the same Delta as the measured gap edge? | model fit | Li et al. [C-009] for the ARPES values of Bi2Te3 films; Chen et al. [C-008] for Delta^2/E_F | p. 5; Fig. 3H-I |
| P-29 | Is the topological character of the FeTe layer under Bi2Te3 shown on the heterostructure itself (ARPES or equivalent), and not only on Te-annealed FeTe films? | ARPES / topology | Yan et al. [C-003] (stoichiometry control by Te annealing; interstitial Fe) | p. 6, Figs. S6-S7 (not supplied) |
| P-30 | Is a periodic gap modulation shown to follow the moiré cell by more than one line cut and more than one location, with a control for set-point and tip effects? | moiré spectroscopy | Unverified judgement: no source opened | Fig. 1H-I |

## Part B: Reference triage

61 references. All 61 records were looked up in Crossref (matching reference text with DOIs found by a bibliographic query, and compared by `verify_citations.py`): 61 matched on first author, year and (where the reference gives one) title. Where the first query returned a wrong or related record (refs 10 and 28), the correct record was found by a filtered query and confirmed by the script.

Notices on records:
- Ref 51 (Kong et al., Nat. Phys. 15, 1181): Author Correction, doi:10.1038/s41567-020-0870-4 (13 Mar 2020). Not read; the paper uses ref 51 for the half-odd versus integer level argument and the correction notice's content is unchecked.
- Ref 10 (Phong, Walet, Guinea, PRB 96, 060505): an Erratum, doi:10.1103/j1qm-zs27 (Crossref, issued Dec 2026), found when the first query matched it. Background citation only (a list of p-wave candidates); no claim leans on it.
- No retraction or expression of concern found on any record.

Other reference-list problems: refs 14 and 49 are the same paper (Xu et al., PRL 114, 017001); ref 54 (Zhao et al., J. Phys. Condens. Matter 34, 325801) is listed but no citation number 54 appears in the text.

### References that arguments lean on

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 51 Kong 2019 | one of two supports for "integer quantized CdGM states ... consistent with a topologically non trivial zero mode" | p. 5 (50, 51); p. 6 (51) | matches | author correction (2020) | high |
| 50 Chen 2018 (NC) | second support for the same statement | p. 5 (50, 51) | matches | none | high |
| 49 = 14 Xu 2015 | comparison for the dispersive CdGM states "such as Bi2Te3/NbSe2" | p. 5 (49); intro (14) | matches | none | high (basis of the dispersive-branch interpretation; also on what 1-3QL Bi2Te3 does) |
| 56 Yan 2026 | source of FeTe superconductivity induced by Te-rich conditions; theoretical basis of the origin argument | p. 6 (55, 56) | matches | none | high |
| 48 Li 2010 | source of k_F, E_F "consistent with previous ARPES" | p. 5 (48) | matches | none | high (key number) |
| 55 Xu 2026 (ACS Nano) | same as 56, second support | p. 6 | matches | none | medium |
| 33 Yi 2023 | interfacial superconductivity of TI/FeTe; also cited for charge transfer and SOC | p. 3 (31-33); p. 6 (33, 57, 58) | matches | none | medium |
| 57 Shao 2019 | cited for "charge transfer effect and enhanced SOC" in Bi2Te3/FeTe | p. 6 (33, 57, 58) | matches | none | medium (sole support offered for part of a sentence) |
| 25 Machida 2019 | "non-uniform spatial distributions of MZMs" in Fe(Te,Se) | p. 2 (24, 25) | matches | none | medium |
| 42 Chen 2023 PRB | "star-shaped vortices ... attributed to anisotropic Fermi surface ... together with vortex-vortex interactions" | p. 4 (42) | matches | none | medium |
| 47 Chen 2018 SA; 43 Sessi 2013 | QPI of Bi2Te3 / twofold symmetry | p. 4-5 | match | none | medium |
| 34 Caroli 1964; 35 Hayashi 1998 | cited for "spectroscopic signatures are consistent with Majorana zero modes" | p. 3 | match | none | medium (the sentence asks them to support MZMs) |
| 52 Kopnin 2013; 53 Stolyarov 2018 | "multilayer stacking vortices behavior" | p. 6 | match | none | medium |
| 36, 37 | "peak-dip-hump ... superconducting proximity effect" | p. 4 | match | none | medium |
| 59 Li 2021 | "promote or reshape the emergent interfacial superconductivity" (with 38-40) | p. 6 | matches | none | medium |
| 6, 27, 28 | dense vortices make fusion hard | p. 3 | match | none | low |
| 60, 61 | braiding schemes | p. 8 | match | none | low |

Background, low priority (records match, no notices): 1-5, 7-13, 15-24, 26, 29-32, 38-41, 44-46, 54, 58 (and 10 with an erratum, see above).

### Incomplete or placeholder citations

- Ref 54 is never cited in the text. The sentence "a Dirac-like surface states has been detected by our ARPES measurements and another group" (p. 6) has no citation number; it is probably meant to cite 54.
- Refs 14 and 49 duplicate.
- Several statements carry no citation although they rest on literature: "In the single quintuple limit, strong inter-surface quantum tunneling induces a hybridization gap" (p. 6); the Fermi-surface and star-shape attribution relies on 42, 43 only.
- Figure labels "Fig. S8" are used for two different things (QPI of pristine Bi2Te3, and spectra "near the vortex edge (Fig. S8A)").

### Relevant uncited work

- Zhu et al., Science 367, 189 (2020), "Nearly quantized conductance plateau of vortex zero mode in an iron-based superconductor" (arXiv:1904.06124) [C-006]. A reader would expect it because it is the standard test of a ZBCP as an MZM (conductance plateau against tunnel coupling), and it is from the same material class as the paper's refs 16, 17, 50, 51.
- Machida et al. is cited (ref 25) but its result that only a fraction of vortices carry the zero-energy state, and that the fraction falls with field, is not discussed, although the paper claims MZMs in all measured vortices.

## Reading list for Phase 4 (fixed at the end of Phase 2)

See `02_claims_registry.md`.
