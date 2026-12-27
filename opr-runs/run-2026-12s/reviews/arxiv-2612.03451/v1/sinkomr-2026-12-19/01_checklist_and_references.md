# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (ids in brackets), no user concerns (standard review, no `user` items), and `ad hoc` items for the techniques that carry the headline. Core items that plainly do not apply are listed at the end.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | p. 10 data statement |
| P-2 | Is the analysis described precisely enough to repeat (FWHM, lattice parameter, Ea, Ms, ρ)? | C-AVAILABILITY 2 | pp. 3-4, 7-10, SI |
| P-3 | Does each reported quantity (cOOP, FWHM, V, Ms, Hc, ρ, Ea, S, PF) carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Figs. 3-8, Table S2 |
| P-4 | Are uncertainties carried into derived quantities (V, c/a, hSPH, S, PF, Ea averages)? | C-UNCERTAINTY 2 | pp. 5-6, 9-10, SI pp. 8-10 |
| P-5 | Is the calibration of each instrument described (XRD zero and reference, SQUID moment and normalization, resistance apparatus, temperature)? | C-UNCERTAINTY 3 | p. 3 |
| P-6 | Is there a control comparison in which the effect should be absent? | C-CONTROLS 1 | Whole paper; LCO_poly, LCO_0 |
| P-7 | For each headline interpretation (oxygen content, mosaicity as cause), is every ordinary alternative excluded by a measurement? | C-CONTROLS 3 | pp. 5, 7-10 |
| P-8 | Is every step between raw data and plotted or quoted value described (XPS normalization, FWHM fitting, Ea averaging, Ms normalization)? | C-PROCESSING 1 | pp. 6-10, SI |
| P-9 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | p. 10 data statement |
| P-10 | Do the features a claim rests on survive reasonable changes to the processing (fit range, Ea with or without a point, FWHM definition)? | C-PROCESSING 3 | Figs. 3c, 7b, S7 |
| P-11 | For each tier-2 or higher claim, is the evidence as strong as a careful paper would show? | C-EVIDENCE 1 | Headline claims H1-H8 |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Abstract; pp. 5-10 |
| P-13 | Does each conclusion in the abstract and conclusions correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 10 |
| P-14 | Does any value lie beyond an established limit or best reported value (Ms 1.1 µB/u.c., S up to 1.4 mV/K, c, ρ at instrument limit)? | C-EVIDENCE 4 | Figs. 6-8, p. 3 |
| P-15 | Are the same samples and values named and numerically identical in the abstract, text, tables, captions, SI and listing; do all measured samples carry data? | C-CONSISTENCY 1 | Throughout |
| P-16 | Can the quoted statistics and derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | Table S2, Fig. 8, text pp. 5-10 |
| P-17 | Do the figures show what the text says, with readable axes and error bars? | C-CONSISTENCY 3 | Figs. 3-8 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3c, 6, 7 |
| P-19 | Is the number of independent samples stated for each result, and is it adequate for the comparisons made? | C-STATISTICS 1 | One film per condition |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | pp. 5-10 |
| P-21 | Are analysis choices (which data to show, fit ranges, excluded points) fixed in advance or disclosed? | C-STATISTICS 3 | Figs. 7b, S7 |
| P-22 | Does the scatter fit the measurement, with calculated curves marked as such? | C-STATISTICS 4 | Figs. 6, 7, 8 |

### Ad hoc items

Techniques used: MBE growth with RF plasma, RHEED, AFM, XRR/XRD (θ-2θ, ω rocking curves, RSM), XPS, SQUID magnetometry of films, two-terminal high-resistance DC transport with pressed contacts, small-polaron analysis and Heikes estimate of the Seebeck coefficient. Ad hoc items were written for four of them: rocking curves and lattice parameters, XPS stoichiometry, thin-film SQUID magnetometry, and the thermoelectric estimate. None for growth, RHEED or AFM, which carry no headline.

Benchmark sources were not opened in this run beyond their bibliographic records (see Appendix B of the synthesis), so each of these items is **unverified judgement**.

| Item | Question | Technique | Benchmark |
|---|---|---|---|
| P-23 | Is the rocking-curve width a reliable measure of the coherence difference claimed: how was FWHM defined (fit function, baseline), is a 0.03° difference larger than its uncertainty and instrument and substrate widths, and does the width map to a defect density that could matter? | Rocking curves | Moram and Vickers, Rep. Prog. Phys. 72, 036502 (2009) [C-012] |
| P-24 | Does the lattice parameter fix the oxygen content: is the reference (bulk, relaxed, strained) stated, and is the c-axis expansion shown to be due to oxygen and not to cation off-stoichiometry or relaxation? | XRD lattice parameters | Huang et al., Adv. Electron. Mater. 9, 2201245 (2023) [C-002]; Moram and Vickers [C-012] |
| P-25 | Is the La/Co ratio of each film known to the precision that LCO ferromagnetism requires (percent level), by a quantitative cation method? | XPS, RBS, ICP-MS | Shard, J. Vac. Sci. Technol. A 38, 041201 (2020) [C-016]; Huang et al. [C-002] |
| P-26 | Is Ms per unit cell tied to a stated film thickness and area, with the substrate and holder background subtracted, and is the moment compared with other films at the same field and temperature? | SQUID of thin films | Sawicki et al., Semicond. Sci. Technol. 26, 064006 (2011) [C-013] |
| P-27 | Is the contact resistance excluded in a two-terminal pressed-contact measurement (geometry, I-V, comparison with four-probe or different electrode spacing), and is the value away from the instrument limit? | Transport | Standard practice (JCGM-type uncertainty budget, P-3); no single benchmark |
| P-28 | Is a thermopower or hole density estimated from ρ alone independent of ρ, are the degeneracy factors correct for Co3+/Co4+, and does the mobility transfer between materials? | Heikes and SPH | Chaikin and Beni, Phys. Rev. B 13, 647 (1976) [C-014]; Koshibae et al., Phys. Rev. B 62, 6869 (2000) [C-015] |

### Core items dropped

C-CONTROLS 2 (randomization, blinding, pre-registration) is not applicable to deterministic thin-film growth and characterization of a handful of films.

## Part B: Reference triage

Records were looked up in Crossref (metadata, no full text) on 2026-12-19; none of the records carries a correction, expression of concern or retraction in the metadata returned. "Role" follows the Phase 1 list.

### Prioritized references

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 1 Russell et al., Chem. Mater. 38, 2904 (2026) | Comparison: Ms 1.1 µB/u.c. "under identical strain conditions" | p. 7 | matches (title: "Understanding the Effects of Tensile Strain on the Structure and Magnetism of Stoichiometric LaCoO3 Films"; 38, 2904-2912, 2026) | high (sole support for the Ms comparison, headline quantity) |
| 18 Maignan, Flahaut, Hébert, Eur. Phys. J. B 39, 145 (2004) | Source of numbers (ρ 8.14 Ω·cm, S 637 µV/K) and sole benchmark of the Heikes procedure | pp. 2, 10, SI p. 10 | matches ("Sign change of the thermoelectric power in LaCoO3") | high |
| 32 Wang et al., Inorg. Chem. 49, 3216 (2010) | Source of the mobility 0.026 cm2 V-1 s-1; basis of the bandwidth argument | pp. 9, 10, SI p. 10 | matches ("Correlation between the Structural Distortions and Thermoelectric Characteristics in La1-xAxCoO3 (A = Ca and Sr)") | high |
| 36 Viskadourakis et al., J. Appl. Phys. 125, 055102 (2019) | Source of PF ≈ 1 µW cm-1 K-2 for ~8 at.% Sr films | p. 10 | matches ("Thermoelectric properties of strained, lightly-doped La1-xSrxCoO3 thin films") | medium (comparison number; no headline depends on it, but H6's "much higher PF achievable") |
| 14 Li et al., Adv. Funct. Mater. 34, 2406037 (2024) | Basis for dismissing surface ferromagnetism ("volume property") | pp. 2, 8 | matches ("On the Emergence of Ferromagnetism in LaCoO3 Ultrathin Films") | high (the only support for excluding an alternative to the magnetic interpretation) |
| 12 Huang et al., Adv. Electron. Mater. 9, 2201245 (2023) | Cited for tensile strain as prerequisite | p. 2 | matches ("Manipulation of the Ferromagnetism in LaCoO3 Thin Films Through Cation-Stoichiometric Engineering") | high (its content bears on H1 and on the oxygen-vacancy reading; the paper cites it for another point) |
| 17 Meng et al., Proc. Natl. Acad. Sci. 115, 2873 (2018) | Support: FM strongest near stoichiometry | p. 2 | matches ("Strain-induced high-temperature perovskite ferromagnetic insulator") | medium |
| 20 Xu et al., SSRN 2026 preprint | Basis of the resistivity apparatus | p. 3 | mismatch (order: cited "B. Xu, S. Pailhès, R. Debord, …"; record lists Pailhès, Buqin [Xu], Debord, …; title "High Resistivity measurements in [Cu(x-SPhCO2H)]n …", SSRN, not peer reviewed) | medium (basis of the method) |
| 15 Biškup et al., Phys. Rev. Lett. 112, 087202 (2014); 16 Mehta et al., Phys. Rev. B 91, 144418 (2015) | One of several supports (vacancy-related structures enhance FM) | p. 2 | match (15: "Insulating Ferromagnetic LaCoO3−δ Films: A Phase Induced by Ordering of Oxygen Vacancies"; 16 matches) | medium |
| 10 Fuchs et al., Phys. Rev. B 77, 014434 (2008); 28 Sterbinsky et al., Phys. Rev. B 85, 020403 (2012) | Basis of Tc ≈ 85 K and of the Ms comparison with literature | pp. 2, 7 | match | medium |
| 8 Señarís-Rodríguez and Goodenough (1995) | Bulk S and ρ; compensation by vacancies; magnetic moment suppression | pp. 2, 7, 9 | matches ("LaCoO3 Revisited") | medium |
| 19 Biswas et al., ACS Mater. Au 4, 308 (2024) | Contrast: polycrystalline system obscures role of oxygen | p. 2 | matches (title "Resistive Avalanches in La1-xSrxCoO3-δ (x = 0, 0.3) Thin Films and …") | low |

### Background references (low priority, records checked)

Refs 3, 4, 6, 7, 11, 13, 21-27, 31, 33, 35 have a matching record (13 Yan et al., Phys. Rev. B 70, 014402; 21-25 concern SrTiO3, (La,Sr)CoO3 and SrCoO3-type films, not LaCoO3; 31 is titled "The spin-orbit-phonon coupling and crystalline elasticity of LaCoO3 perovskite" and is cited for an Arrhenius description of transport; 33 Liu et al., Rep. Prog. Phys. 89, 028003). Refs 2, 5, 9 match on a DOI check (Liu et al. J. Appl. Phys. 120, 154103; ref 5 is titled "Realization of Fully High-Spin State and Strong Ferromagnetism in LaCoO3 Monolayer"). Ref 29 matches a PRB 65, 220407 record (English, Wu, Leighton; "Thermally excited spin-disorder contribution to the resistivity of LaCoO3"), found by DOI guess. Not found by search and not checked: refs 30 and 34 (the nearest Crossref hits did not match the volume or pages). None of the records found carries a notice.

### Incomplete or placeholder citations

None in the main text. In the SI, references are cited by number and all appear in the SI list. Typesetting: exponents and multiplication signs are missing in the text extraction on pp. 2 and 8 (Q-16).

### Uncited relevant work

None added beyond those the review opened (see Phase 4): Fumega and Pardo, arXiv:1704.03240 (c = 3.767 Å for films described as containing oxygen vacancies, from Mehta et al.); Feng et al., arXiv:1906.03825 (ferromagnetic regions occupy about half of a tensile-strained LaCoO3 film).
