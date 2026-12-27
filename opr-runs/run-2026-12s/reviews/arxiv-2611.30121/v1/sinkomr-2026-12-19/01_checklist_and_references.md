# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) polarised-light and reflection birefringence microscopy; (2) optical second-harmonic-generation (SHG) polarimetry and imaging; (3) manual needle indentation / scanning of the crystal surface; (4) DFT enthalpy calculations under stress; (5) interpretation of the optical contrast as polar/ferroelastic domains. Single-crystal XRD, resistivity and SEM are mentioned but their data are not shown in the main text. Ad hoc items were written for techniques (2), (3), (4), (5) and for the spatial resolution of (1). There are no user concerns (standard review, automated run).

### Core items

| # | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability (p. 8); all figures |
| P-2 | Is the analysis described well enough to repeat (birefringence angle maps, SHG fits, DFT inputs)? | C-AVAILABILITY 2 | Methods; Figs. 2c, 4; Table 1 |
| P-3 | Does each reported quantity carry an uncertainty (Δφ ≈ 60°, wedge size, ΔH, resistivity, SHG angles)? | C-UNCERTAINTY 1 | Figs. 2c, 4c; Table 1; p. 4 |
| P-4 | Are uncertainties carried into derived quantities (stress from strain, "several GPa", polarisation axes)? | C-UNCERTAINTY 2 | p. 6; Table 1 |
| P-5 | Is calibration described (birefringence system, SHG polariser angles, force)? | C-UNCERTAINTY 3 | Methods p. 8; Figs. 2c, 4 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there (non-CDW or non-polar crystal, T above CDW, unindented region, needle without load)? | C-CONTROLS 1 | Figs. 3–5 |
| P-7 | For each headline interpretation (domain reconfiguration; flexoelectric/ferroelastic mechanism), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | Figs. 3–6 |
| P-8 | Is each processing step for the birefringence angle maps and SHG maps described and the unprocessed data shown? | C-PROCESSING 1, 2 | Figs. 1d, 2b, 4, 5 |
| P-9 | Do the features survive reasonable processing choices (colour scale wrapping, smoothing, line-cut position)? | C-PROCESSING 3 | Fig. 4 |
| P-10 | For each tier-3 claim ("establish … domain engineering"), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract; Conclusions |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Figs. 2, 4, S8 |
| P-12 | Does each conclusion in the abstract and conclusions trace to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 7 |
| P-13 | Does any value lie beyond established limits? (ρ at 300 K; contact stress vs. damage stress; φ rotation vs. 90°) | C-EVIDENCE 4 | Fig. 1b; Fig. 4c; p. 6 |
| P-14 | Are the same samples and values given everywhere (resistivity, a/b conventions, which crystals appear in which figure)? | C-CONSISTENCY 1 | Abstract; pp. 2–6; Figs. 1–5 |
| P-15 | Can quoted numbers be recomputed (ΔH changes, "several GPa", wedge dimensions)? | C-CONSISTENCY 2 | Table 1; p. 6; p. 4 |
| P-16 | Do the figures show what the text says (axes, scale bars, labels, colour scale conventions)? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-17 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3c vs 4a; Fig. 5 |
| P-18 | For each result, is the number of independent samples/sites stated and the unit of replication named? | C-STATISTICS 1 | Figs. 3–5; "29 wedge-shaped regions" |
| P-19 | Are the choices that affect the result (which sites are shown as examples, tip selection, exclusion of regions) disclosed? | C-STATISTICS 3 | pp. 3–5; Supp. S3 |
| P-20 | Is the scatter in the data what the measurement allows (SHG polar plots, line cuts)? | C-STATISTICS 4 | Figs. 2c, 4c |

Dropped as not applicable: C-CONTROLS 2 (randomisation and blinding; a qualitative materials demonstration) and C-STATISTICS 2 (effect sizes versus significance thresholds; no significance tests are used).

### Ad hoc items (technique-specific)

Each names a benchmark; those with no external benchmark are marked as unverified judgement.

| # | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-21 | Is the polar axis in each domain obtained from a full SHG polarisation analysis (both input and analyser angles, symmetry-allowed tensor fit), and is it stated that SHG intensity gives the axis but not the sign of P? | SHG polarimetry | Fiebig, Pavlov & Pisarev, JOSA B 22, 96 (2005) [B1]; Denev et al., J. Am. Ceram. Soc. 94, 2699 (2011) [B2] | Fig. 2c; p. 3 |
| P-22 | Are surface, bulk and non-polar (e.g. quadrupole or strain-induced) SHG sources distinguished, and is SHG shown at the indented regions with spatial resolution adequate for 0.5–1 µm features? | SHG imaging | [B1], [B2] | Fig. 2b (pixel ≈ 3–4 µm); Supp. S8 |
| P-23 | Are tip load or displacement, contact geometry and tip condition recorded, and is the resulting contact stress estimated and compared with the stress at which the material deforms plastically or cracks? | Indentation | Oliver & Pharr, J. Mater. Res. 7, 1564 (1992) [B4] (sets the standard of load–displacement recording); contact-stress estimate otherwise unverified judgement | pp. 3–4; Fig. 3a,b |
| P-24 | Is the strain gradient (not only the strain) quantified or modelled, and compared with the flexoelectric coupling needed? | Flexoelectric mechanism | Zubko, Catalan & Tagantsev, Annu. Rev. Mater. Res. 43, 387 (2013) [B3] | p. 6; Supp. S12 |
| P-25 | Are the DFT strain energies computed for both domain variants and for the physical strain imposed by the tip, with convergence checks and a stated accuracy of meV-level energy differences? | DFT | Lejaeghere et al., Science 351, aad3000 (2016) [B5] | Table 1; Methods p. 8 |
| P-26 | Is the spatial resolution of the birefringence map stated and the interpretation of features near that width adjusted accordingly? | Birefringence microscopy | unverified judgement (no external benchmark) | Fig. 4c (feature FWHM ≈ 0.4–0.5 µm) |
| P-27 | Is irreversible damage (cracks, dislocations, lattice bending, delamination, surface oxidation) distinguished from domain reconfiguration by an independent probe (AFM, SEM at the wedge, XRD or TEM)? | Interpretation | unverified judgement (no external benchmark) | pp. 3–4; Supp. S6 |

## Part B: Reference triage

Method of the record check: I took the 58 entries of the reference list from the PDF and looked each up in Crossref by its text (title, authors, venue, year). For those with a record found I then ran `scripts/verify_citations.py` on 38 DOIs (the paper's references at issue, plus the benchmarks above and a few related works), which reported 38 matches (first author, year and title). No reference in the paper carries a DOI or arXiv identifier, so the identifiers are those of the records found, not of the paper's text. Notices were read from the Crossref record field `updated-by`.

### Records for the references the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [38] Takahashi et al., PRX Energy 4, 033009 (2025) | Source of the resistivity and carrier-density numbers (p. 2) and of the structural basis (XRD polar CDW; starting structure for DFT, Methods p. 8) | pp. 2, 8 | matches (doi:10.1103/9bvh-3r6w; preprint arXiv:2508.16017) | none found | high |
| [46] Straquadine, Ikeda & Fisher, PRX 12, 021046 (2022) | Sole outside support for the "ferroelastic-like" mechanism: uniaxial stress realigns CDW in rare-earth tritellurides | p. 6 | matches | none found | high |
| [6] Park et al., Nat. Nanotechnol. 13, 366 (2018) | Basis of the flexoelectric-bias mechanism and the "trailing field"; precedent for tip-driven domain selection | pp. 1, 6, 7 | matches | none found | high |
| [47] Lun et al., Adv. Mater. 35, 2302320 (2023) | Flexoelectric domain manipulation under ultralow tip force; cited for the strain-gradient scenario | p. 6 | matches | none found | high |
| [25] Zabalo & Stengel, PRL 126, 127601 (2021) | Theory support for strain-gradient switching in a polar metal | p. 2 | matches (arXiv:2007.11857) | none found | high (supports the claim that the question is open and the mechanism plausible in conductors) |
| [26] Peng et al., Nat. Phys. 20, 450 (2024) | Experimental flexoelectric polarising of a metal (SrRuO3) | p. 2 | matches | none found | medium |
| [27] Lun et al., Nat. Mater. (2026) | Twistronics polarisation vortices in a metal | p. 2 | matches the Crossref record (doi:10.1038/s41563-026-02755-8); the paper gives no volume or pages | none found | medium |
| [39] Wu et al., Phys. Rev. Mater. 3, 024002 (2019) | EuTe4 CDW structure and crystal growth method | pp. 2, 8 | matches | none found | medium |
| [41] Lv et al., Nat. Mater. 25, 420 (2025) and [42] Oh et al., Nat. Commun. (2026) | Moiré CDW structure of EuTe4 | p. 2 | [41] matches (volume 25, online 2025); [42] matches but lacks an article number in the paper (record: Nat. Commun. 17, 10893) | none found | medium |
| [15] Liu et al., Nat. Commun. 15, 4556 (2024); [16] Ming et al., Sci. Adv. 8, eabq1232 (2022) | Tip-driven switching in CuInP2S6 | pp. 1–2, 6 | match | none found | medium |
| [17] Chang et al., Science 353, 274 (2016); [45] Shi et al., Nat. Commun. 14, 7168 (2023) | 90° in-plane polar domain topology in 2D ferroelectrics | p. 3 | match | none found | medium |
| [43] Matsubara et al., Science 348, 1112 (2015); [44] Kondo et al., Commun. Mater. 2, 49 (2021); [49] Jiang et al., PRB 112, 235313 (2025) | SHG sensitivity to inversion breaking; SHG in polar metals; SHG set-up | pp. 3, 8 | match | none found | medium (ref. 49 is a superconducting-diode paper cited for the SHG set-up: low importance) |
| [9] Lu et al., Science 336, 59 (2012); [13] Lu et al., Nat. Commun. 10, 3951 (2019); [14] Li et al., Nano Lett. 21, 445 (2021); [48] Wang et al., Acta Mater. 193, 151 (2020) | Mechanical switching in ferroelectrics (background for the mechanism) | pp. 1, 6 | match ([14] online year 2020, issue year 2021) | none found | low |
| [50]–[58] | DFT method, VASP, PAW, PBE, VESTA, Eu f-state placement [57] | p. 8 | match | none found | low |

### Background references (low priority)

[1]–[5], [7]–[8], [10]–[12], [18]–[24], [28]–[37], [40]. The record of each exists as cited, except: [7] (Kogan, Sov. Phys. Solid State 5, 2069 (1964)) has no Crossref record (a Soviet translation journal, no DOI), record not checked; [5] (Setter et al., J. Appl. Phys. 100, 051606 (2006)): the record is found and a Publisher's Note (doi:10.1063/1.2393042) is attached to it; [23] (Di Sante et al., Adv. Mater. 25, 509 (2013)): a Correction record (doi:10.1002/adma.201302797) exists; [2] (Martin & Rappe, Nat. Rev. Mater. 2, 16087): the paper gives 2017, Crossref online 2016 (issue 2017: no real discrepancy). The notices on [5] and [23] were not opened: both references are background.

### Incomplete or placeholder citations

- [27] has no volume, pages or article number ("Nat. Mater. (2026)"); [42] has pages "1–9 (2026)" and no article number; [41] gives "Nat. Mater. 25, 420–426 (2025)", where volume 25 and year 2025 are inconsistent with each other but match the Crossref online-first record.
- Supplementary figures S1–S12, Note 4 and Videos 1–2 are cited in the main text but not in the reference list (as expected).
- No reference in the list is missing from the text and no "[ref]" placeholder was found.

### Relevant work the paper does not cite

- Liu et al., "Room-temperature non-volatile optical manipulation of polar order in a charge density wave", Nat. Commun. 15, 8937 (2024), doi:10.1038/s41467-024-53323-0 [X1]. The paper's own reference [38] cites this work for EuTe4; it reports optical, non-volatile switching of the polar state in EuTe4 at room temperature, with changes in SHG and resistance. A reader would expect it in the introduction's account of control of polar order in conducting materials, and it bears on the statement that this control "remains experimentally challenging" (abstract).
- Venturini et al., "Room-temperature memristive switching between charge density wave states", arXiv:2412.13094 [X2], cited in the paper's reference [38]: electrical non-volatile switching between CDW states in EuTe4. It concerns resistance states rather than polar domains.

### Reading list for Phase 4 (high priority)

[38], [46], [6], [47], [25]; plus [26] and [15] (medium; read as the sources of the intro and mechanism statements; both abstracts were reachable) and the uncited [X1].
