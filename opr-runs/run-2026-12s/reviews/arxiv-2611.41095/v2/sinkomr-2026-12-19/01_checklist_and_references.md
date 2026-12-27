# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (`C-AVAILABILITY`, `C-UNCERTAINTY`, `C-CONTROLS`, `C-PROCESSING`, `C-EVIDENCE`, `C-CONSISTENCY`, `C-STATISTICS`). There are no user concerns (standard review, automated run).

**Dropped core items.** `C-CONTROLS` item 2 (randomization and blinding): the paper characterizes individual emitters by spectroscopy and has no allocation or blinded assessment; the related risk of choosing examples is covered by P-20. `C-STATISTICS` item 2 (effect sizes against thresholds): the paper uses no significance test.

**Techniques the paper uses.** Confocal PL mapping with SEM co-localization; Hanbury Brown–Twiss (HBT) photon correlation; time-resolved PL (TCSPC) with monoexponential fits and a refractive-index scaling argument for radiative lifetime and quantum yield; low-temperature (~12 K) PL spectroscopy and time-traced spectra (spectral diffusion); excitation polarimetry; photostability statistics; SEM size statistics; nanoparticle preparation by reprecipitation. Ad hoc items were written for the first four, which carry the headline. Excitation polarimetry, photostability and size statistics carry no headline and got no ad hoc items.

### Core items

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results (spectra, decays, g(2), SEM histograms) available, with a stated location, or a reason why not? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (g(2) fits, decay fits, linewidth and resolution extraction, ZPL statistics) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2–4, S4 |
| P-3 | Does each headline quantity (ZPL 666 ± 3.7 nm, lifetimes, linewidths 1.5 and 0.7 meV, jitter ≈5 meV, QY) carry an uncertainty, and is it explained? | C-UNCERTAINTY 1 | pp. 3–6 |
| P-4 | Are uncertainties carried into derived quantities (radiative lifetime 2.89 ns, τR,PS 2.57 ns, "QY 82% to 99%")? | C-UNCERTAINTY 2 | p. 4 |
| P-5 | Are the calibrations described: spectral resolution (0.7 meV), wavelength scale, TCSPC time scale and IRF, sample temperature (12 K)? | C-UNCERTAINTY 3 | pp. 4–6 |
| P-6 | Is there a control in which the claimed effect is absent: undoped C78 NPs, bare substrate, PS-embedded GQDs measured under the same conditions? | C-CONTROLS 1 | pp. 3–6 |
| P-7 | Is each ordinary alternative to the headline interpretations (GQD on the surface vs inside; lifetime change from RI vs QY vs interface vs substrate optics; jitter from size vs charge environment vs power) tested by a measurement? | C-CONTROLS 3 | pp. 4–6 |
| P-8 | Is every step from raw data to plotted/quoted results described (g(2) normalization and background, decay fit window and background, linewidth reading, spectra smoothing)? | C-PROCESSING 1 | Figs. 2–4 |
| P-9 | For the headline results, are unprocessed data shown alongside processed ones? | C-PROCESSING 2 | Figs. 2–4 |
| P-10 | Do the quoted lifetimes and linewidths survive reasonable processing choices (fit window, offset, binning)? | C-PROCESSING 3 | Figs. 2b, 3b, 4d |
| P-11 | Is the evidence for each tier-2 headline claim in proportion (more than one example per condition, a comparison with the reference system)? | C-EVIDENCE 1 | abstract |
| P-12 | Does more than one independent kind of measurement support each headline claim (e.g. "single GQD inside the NP", "QY preserved", "size reduces jitter")? | C-EVIDENCE 2 | abstract, conclusion |
| P-13 | Does each sentence of the abstract and conclusion correspond to a result stated no more strongly than the result? | C-EVIDENCE 3 | abstract, p. 6–7 |
| P-14 | Does any quoted value lie beyond an established limit (g2(0) below 0, QY above 100%, linewidth below the instrument resolution)? | C-EVIDENCE 4 | pp. 3–6 |
| P-15 | Are the same samples and values stated consistently everywhere (concentrations 1/2 vs 0.1/0.2 mg/mL; 18 vs 17 lifetimes; "over 70" vs 67 spots; sizes 585, 600, 900 nm)? | C-CONSISTENCY 1 | main text, SI |
| P-16 | Can the quoted derived numbers be recomputed (2.89, 2.57, 82–99%, 80%, 60%, mean sizes)? | C-CONSISTENCY 2 | pp. 3–5, S4, S5, S8 |
| P-17 | Does each figure show what the text says (axes, units, labels; Fig. S3 caption; Fig. 4 panels)? | C-CONSISTENCY 3 | all figures |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2–4, S1, S7 |
| P-19 | Is the number of independent units (emitters, NPs, preparations) stated for each result? | C-STATISTICS 1 | whole paper |
| P-20 | Are the choices that affect results disclosed: how spots and "typical" examples were chosen, exclusions, selection of emitters for 12 K work? | C-STATISTICS 3 | pp. 3–6 |
| P-21 | Is scatter consistent with the measurement (lifetime SD 0.6 ns vs PS 0.1 ns; ZPL spread; noise in g(2))? | C-STATISTICS 4 | pp. 3–4 |

### Ad hoc items

| # | Question | Source | Applies to |
|---|---|---|---|
| P-22 | HBT: Is g(2) normalized to its long-delay plateau and corrected for background, and is the single-emitter criterion (g2(0) < 0.5) applied to the normalized value? | ad hoc; benchmark [C-001] (single-photon purity from g(2)(0), background spoils statistics) | Figs. 2a, 3a, S1, S4 |
| P-23 | HBT: Is single-emitter occupancy reported per nanoparticle (spots tied to SEM-imaged particles) and for all particles in a field, not only for bright spots chosen for g(2)? | ad hoc; unverified judgement (no source opened) | p. 3, S1, S4 |
| P-24 | TRPL: Is the decay fit window, IRF and background treatment stated, are uncertainties given, and are the NP and reference (solution, PS) lifetimes obtained by the same procedure? | ad hoc; unverified judgement (standard TCSPC practice, no source opened) | Figs. 2b, 3b, S4 |
| P-25 | Lifetime/QY: Is a quantum-yield statement for the NP supported by a measurement of QY or of the radiative lifetime in the NP, rather than inferred from the total lifetime alone? | ad hoc; unverified judgement (QY = τ/τR; logic) | pp. 4–5, conclusion |
| P-26 | Low-T spectroscopy: Are linewidths compared at equal integration time and with the instrumental resolution measured, and is the quoted "close to resolution" an upper bound on the true width? | ad hoc; benchmark [C-001] (spectral diffusion, Fourier-limited linewidths, matrix rigidity) | Fig. 4, p. 6 |
| P-27 | Spectral jitter: Is the attribution to nanoparticle size or surface proximity supported by a series with more than one emitter per condition and by a test of mechanism (e.g. power dependence, field response, size of the measured particle)? | ad hoc; unverified judgement | pp. 5–7 |

## Part B: Reference triage

Record check: the paper's reference list prints no DOI or arXiv identifiers. I found a DOI for each of the 20 entries by a Crossref title search and ran `verify_citations.py` on the 20 records: all 20 match on first author, year and title (for [13] the script could not compare the title, because the formula "Tm3+:LaF3" is marked up differently in the Crossref record; first author and year agree and the title is the same by eye). The script reported no correction or retraction on any of them. DOIs found this way are lookups of the paper's references; they are not independent evidence of what the references say.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Toninelli et al., Nat. Mater. 2021 | one of several supports (few PAHs show lifetime-limited lines); background for the field | p. 1 | matches | none found | medium |
| [2] Medina-Lopez et al., Nat. Commun. 2023 | source of numbers (QY >90%, lifetime 2–3 ns, dipole up to 16 D, >100 nm tunability, synthesis); basis for "dipole along the long axis" | p. 1, 3, 4 | matches | none found | high |
| [3] Levy-Falk et al., phys. status solidi b 2023 | one of several supports (stable single-photon emission in PS) | p. 1, 4 | matches | none found | low |
| [4] Zhao et al., Nat. Commun. 2018 | one of several supports (single photon emission in PS at room temperature) | p. 1 | matches | none found | low |
| [5] Kozankiewicz et al., J. Chem. Phys. 1994 | support (polymer matrices broaden ZPL) | p. 1 | matches | none found | medium |
| [6] Liu et al., J. Chem. Phys. 2022 | support (polymer matrices broaden ZPL; vibronic fingerprints) | p. 1 | matches | none found | medium |
| [7] Lombardi et al., Appl. Phys. Lett. 2021 | one of two supports (DBT in anthracene lifetime-limited) | p. 2 | matches | none found | medium |
| [8] Jelezko et al., J. Chem. Phys. 1997 | one of two supports (DBATT in naphthalene lifetime-limited) | p. 2 | matches | none found | medium |
| [9] Nicolet et al., ChemPhysChem 2007 | support (one DBT replaces three anthracenes) | p. 2 | matches | none found | low |
| [10] Orrit, Bernard, PRL 1990 | support (pentacene in terphenyl lifetime-limited) | p. 2 | matches | none found | medium |
| [11] Lavie et al., Helv. Chim. Acta 2023 | basis of the synthesis of the GQD/dendrimer | p. 3 | matches | none found | low |
| [12] Thorat, Dalvi, Chem. Eng. J. 2012 | basis of the reprecipitation method | p. 2 | matches | none found | low |
| [13] He et al., Luminescence 2010 | theoretical basis: τR(n) = τvac/n, used to derive τR,PS and the "QY 82% to 99%" | p. 4 | matches (first author, year) | none found | high |
| [14] Chen et al., Opt. Express 2015 | sole support for the surface-proximity mechanism of the lifetime increase | p. 5 | matches | none found | high |
| [15] Orrit et al., Chem. Phys. Lett. 1992 | one of two supports ("Stark effect is the main cause of jitter") | p. 5 | matches | none found | medium |
| [16] Reigue et al., Semicond. Sci. Technol. 2019 | one of two supports (same claim) | p. 5 | matches | none found | medium |
| [17] Noé et al., Nano Lett. 2018 | support (few meV spectral jumps of carbon nanotubes on SiO2 at 4.2 K) | p. 5 | matches | none found | medium |
| [18] Fu et al., Appl. Phys. Lett. 2010 | support (NV centres tens of nm from the surface jump tens of GHz) | p. 5 | matches | none found | medium |
| [19] Gmeiner et al., PCCP 2016 | main support for "jitter depends on host-crystal thickness" that motivates the size series | p. 5 | matches | none found | high |
| [20] Tamarat et al., J. Phys. Chem. A 2000 | comparison (DBATT linewidth falls by more than an order of magnitude from 11 K to 3 K) | p. 7 | matches | none found | medium |

**Incomplete or placeholder citations.** None as placeholders. Refs. [6] and [7] give no page or article number; several entries abbreviate authors with "others". Three sets of data in the text have no citation and no figure: the polystyrene reference values (ZPL 664 nm; lifetimes ≈2.3 ± 0.1 ns, range 2.1–2.55 ns), the solution lifetime (2.6 ns) and the solution QY (>90%). The sentence "high dipole moment (up to 16D)" is attributed to [2], which this review did not find in the main text of [2] (see `04_references/ref_02.md`).

**Relevant uncited work.** None named.

**Reading list for Phase 4** (fixed in Phase 2 below): [2], [13], [14], [19]; also [1], [17] and [18], which the review uses as benchmarks or whose statements the paper's jitter argument rests on.
