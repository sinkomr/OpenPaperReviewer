# Phase 1: Checklist and reference triage

## Part A: Checklist

**Techniques the paper uses:** magnetron-sputtered thin films (no parameters given); SEM cross-section and EDS mapping; ZEM-3 (Seebeck coefficient and electrical resistivity, DC methods); TDTR (thermal conductivity); ZT from the three measured quantities; comparison with literature "bulk" curves from [32]. Ad hoc items were written for three of them: TDTR on thin films, ZEM-3 on thin films, and the construction of ZT from separate measurements. Not written for: SEM/EDS (used for thickness and a qualitative composition check; covered by core items), sputter deposition (no parameters to check).

Items are tagged with the card they come from. No user concerns (standard review, automated run). Items numbered P-1 onward.

### Core cards

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the analysis described in enough detail to be repeated (TDTR model and fitting, ZT calculation, any digitising of [32])? | C-AVAILABILITY 2 | Sec. 2, Figs. 6–8 |
| P-3 | Does each reported quantity (S, σ, κ, PF, ZT, thickness) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Figs. 1, 3–8 |
| P-4 | Are uncertainties carried through to PF and ZT? | C-UNCERTAINTY 2 | Figs. 5, 8; p. 13 |
| P-5 | Is the calibration of ZEM-3 and TDTR described (references, standards, validation sample)? | C-UNCERTAINTY 3 | Sec. 2 |
| P-6 | Is there a comparison in which the claimed effect should be absent (a bulk or thick reference made and measured the same way), and is it shown to be absent there? | C-CONTROLS 1 | H-1, H-2, H-3 |
| P-7 | Were steps taken to stop expectations shaping the data (ordering, blinding, fixed analysis)? | C-CONTROLS 2 | Whole paper |
| P-8 | For each headline interpretation (quantum confinement, energy filtering, phonon boundary scattering), is every ordinary alternative tested by a measurement, not only argued against in the text? | C-CONTROLS 3 | Sec. 3, abstract |
| P-9 | Is each step between raw data and plotted value described well enough to repeat (TDTR fitting; ZEM-3 corrections; how "He et al." curves were obtained)? | C-PROCESSING 1 | Figs. 3–8 |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Fig. 6 (TDTR raw data shown); ZEM-3 raw not shown |
| P-11 | Do the features a claim rests on (ZT peaks, S dip of the 199 nm film, PF recovery at 500 K) survive reasonable changes to processing? | C-PROCESSING 3 | Figs. 3, 5, 8 |
| P-12 | Tier 3 claims: is the evidence strong enough to exclude ordinary explanations? (H-5 mechanism.) | C-EVIDENCE 1 | H-5 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H-1, H-5 |
| P-14 | Does each conclusion in the abstract and the final section correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract, Sec. 4 |
| P-15 | Does any quoted or plotted value lie beyond an established limit or far beyond the best values reported by others? | C-EVIDENCE 4 | ZT ≈ 1.0 at 550 K; κ of 82 nm film |
| P-16 | Are the same samples and values stated identically everywhere (e.g., "800 nm" vs "813 nm"; comparator described as "undoped")? | C-CONSISTENCY 1 | Throughout |
| P-17 | Can the derived numbers be recomputed from the values given (PF, ZT, "1.5-fold")? | C-CONSISTENCY 2 | Figs. 5, 7, 8; p. 13 |
| P-18 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 3–8 vs text |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 6 panels, Figs. 3–5 |
| P-20 | Is the number of independent samples stated, with what counts as one sample? | C-STATISTICS 1 | All data |
| P-21 | Are conclusions based on effect sizes with uncertainties, and not on visual differences? | C-STATISTICS 2 | Figs. 3–8 |
| P-22 | Are analysis choices (which comparator, which temperatures, which features to emphasise) disclosed? | C-STATISTICS 3 | p. 6, 13 |
| P-23 | Is the spread in the data what the stated measurement should give? | C-STATISTICS 4 | Figs. 3, 5, 8 |

No core items were dropped.

### Ad hoc items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | TDTR on a ~80–800 nm film on a substrate under a metal transducer: are film κ, film heat capacity and the interface conductances (transducer/film, film/substrate) separately determined, with sensitivities stated, and is a thickness-dependent apparent κ separated from interface resistance? | ad hoc; benchmark: Mohan et al., Nat. Rev. Methods Primers 5, 55 (2025) (paper's own ref [26]) and Cahill, Rev. Sci. Instrum. 75, 5119 (2004) | Sec. 2, Figs. 6, 7 |
| P-25 | TDTR measures a particular direction (cross-plane for the standard configuration); is the direction stated and the same as for S and σ? | ad hoc; benchmark: Cahill 2004 | Sec. 2; Eq. (1) use |
| P-26 | ZEM-3 on a film: substrate (insulating, thermal), film geometry, probe contact, ΔT and the in-plane measurement direction stated, and the substrate's contribution excluded? | ad hoc; benchmark: Borup et al., Energy Environ. Sci. 8, 423 (2015) | Sec. 2, Figs. 3, 4 |
| P-27 | ZT from three separately measured quantities: same sample, same direction, same temperature points and a combined uncertainty (Borup et al. review the measurement uncertainties and their combination)? | ad hoc; benchmark: Borup et al. 2015 | Fig. 8 |
| P-28 | Is the reference "bulk" curve a like-for-like comparator (same composition and doping, comparable carrier concentration, polycrystal vs crystal, same direction)? | ad hoc; benchmark: the source [32] itself (He et al., Science 365, 1418 (2019)) | All "bulk" comparisons |
| P-29 | Claimed quantum confinement: does the film thickness approach the carrier de Broglie wavelength or exciton Bohr radius, and does the trend with thickness have the sign confinement predicts? | ad hoc; benchmark: Hicks and Dresselhaus, Phys. Rev. B 47, 12727 (1993) | H-5 |

Ad hoc benchmark sources are verified in Phase 7. Borup et al. and Cahill are unverified judgements until then: only abstracts were opened in this run.

## Part B: Reference triage

The paper has 59 references. Record check: each was looked up on Crossref by a bibliographic query and then run through `verify_citations.py` with the identifier found (identifiers are not in the paper). Record check result: 55 `matches` and 3 `mismatch` (below) at first run, 1 not found ([1]); all other references match on first author, year and journal/volume/page. Years: [6] cited as 2023, record 2024 (online 2023 vs issue year); [7] cited as 2021, record 2022; [37] first-author form only (record "Peng Wen-Bo", same paper). [45]: record found for Zhang and Liu, npj Comput. Mater., 2024, article number 78, cited here as 10 47 (the paper cites page "47"); the title of the record is "High-throughput approach to explore cold metals…"; the match is of authors, journal, year and volume only. [1] (Choudhary et al., J. Inf. Syst. Eng. Manage. 10, 919 (2025)): no matching record found on Crossref; not checked further. Notice: [16] Biswas et al., Nature 489, 414 (2012) carries a correction (doi:10.1038/nature11645); it is cited as background for "low-dimensionality" in Sec. 1 and no claim rests on it. No retractions or expressions of concern found on any record.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [32] He et al., Science 365, 1418 (2019) | Source of every "bulk" curve in Figs. 3–8; comparison and benchmark for H-1, H-2, H-3, H-6, H-7 | p. 6, 8–10, 12–13 and all figures | matches (doi:10.1126/science.aax5123); title: "High thermoelectric performance in low-cost SnS0.91Se0.09 crystals" | none | high |
| [56] Li and Yang, Physica E 145, 115521 (2023) | Sole source of the mean-free-path distribution (10–300 nm; 70–80% below 200 nm; 50–150 nm peak) on which the κ(thickness) argument rests | p. 12 | matches; title: "Suppressed thermal conductivity of bilayer SnS: a comparative study among the monolayer, bilayer and bulk SnS" | none | high |
| [9] Zhu et al., Mater. Res. Lett. 12, 140 (2024) | Basis of the grain-boundary energy-filtering explanation of S(T) and of the experimental approach (SnTe films, same design) | p. 2, 8 | matches; title: "Thermoelectric performance of SnTe nano-films depending on thickness, doping concentration and temperature" | none | high |
| [52] Chen and Hao, J. Appl. Phys. 134, 045103 (2023) | Basis of the statement that boundary scattering in the polycrystalline films lowers κ | p. 11 | matches after targeted query (doi:10.1063/5.0158778): "In-plane lattice thermal conductivity predictions of thin films within columnar grains" | none | medium |
| [8] Tan et al., J. Mater. Chem. A 2, 17302 (2014) | Support for "inherently low thermal conductivity and high Seebeck coefficient of SnS" | p. 2 | matches | none | medium |
| [59] Yuan et al., J. Math. Chem. 62, 1209 (2024) | Support for internal (phonon–phonon, defect) scattering in the 616 and 813 nm films | p. 12 | matches (doi:10.1007/s10910-024-01588-7); title: "On the thermal properties of pure and defective Ψ-graphene nanotubes by molecular dynamics simulations" | none | medium |
| [10] Snyder and Toberer, Nat. Mater. 7, 105 (2008) | Definition of ZT | p. 2 | matches | none | low |
| [12] Zhao et al., Nature 508, 373 (2014) | SnSe background, "three-dimensional charge, two-dimensional phonon" | p. 2 | matches | none | low |
| [26] Mohan et al., Nat. Rev. Methods Primers 5, 55 (2025) | Supports TDTR as a method | p. 5 | matches | none | low (benchmark for P-24) |
| [20] Akaltun et al., AIP Conf. Proc. 1722, 220001 (2016) | Support for thickness dependence in thin films ("Effect of thickness on electrical properties of SILAR deposited SnS thin films") | p. 3 | matches | none | low |
| [31] Kaymura and Takeda, IOP Conf. Ser. Mater. Sci. Eng. 20, 012007 (2011) | Cited with [30] for "S positive implies p-type"; record is a paper on p-type YbB6 | p. 6 | matches (title "Thermoelectric and electrical properties of p-type YbB6") | none | low |
| [41] Ding et al., Mater. Today Commun. 37, 107449 (2023) | Basis for "thinner films contain more lattice defects… higher carrier concentrations" | p. 8 | matches; title begins "Effect of lattice defects on electronic structure and thermoelectric properties of two-…" (not read further) | none | medium |
| [42],[43] Xiao et al., Acc. Chem. Res. 47, 1287 (2014); Shakouri, Annu. Rev. Mater. Res. 41, 399 (2011) | Basis of "S negatively correlated with carrier concentration" (Eq. 4) | p. 8 | match | none | low |

Background references (low priority, record matches unless noted): [2], [3], [4], [5], [6], [7], [11], [13], [14], [15], [16] (correction notice, no claim leans on it), [17]–[19], [21]–[25], [27]–[30], [33]–[40], [44]–[51], [53]–[55], [57], [58]. [6] and [7]: year differs by one. [1]: no matching record found. [37]: first-author name form. [45]: article number differs (78 in record, 47 in the paper's text).

### Incomplete or placeholder citations

None. Every [n] in the text has a list entry. The paper gives no DOI or arXiv identifier for any reference.

### Relevant work not cited

- The "undoped bulk SnS" comparison would normally also cite measurements of polycrystalline bulk SnS and of other sputtered SnS thin films with measured κ and ZT, which exist in the literature; no specific source was opened in this run, so none is named here.
