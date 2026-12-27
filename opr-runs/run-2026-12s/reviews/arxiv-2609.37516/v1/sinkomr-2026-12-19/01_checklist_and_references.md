# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: XRD theta-2theta and pole figures (phase assignment); contact-mode AFM topography under tip bias; conductive AFM; PFM spectroscopy; cross-sectional HAADF-STEM, EDS and EELS (Mn L3/L2, lattice-parameter maps); P-E and PUND measurements on W/YHO/LSMO capacitors; PLD growth and post-deposition cooling. Ad hoc items are written for PFM, STEM-EELS, XRD phase assignment, biased AFM/c-AFM, and P-E loops, because the headline claims rest on them. No ad hoc items are written for PLD growth as such or for the optical imaging of electrodes.

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS (all seven apply). Dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding of allocation, a design feature of animal and clinical work; nothing in a single-film materials study allocates subjects). No user concerns (standard review, automated run).

### Core items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Is the data behind the main results available and where? | C-AVAILABILITY 1 | whole paper, p. 19 |
| P-2 | Is the analysis described well enough to repeat (roughness, c-maps, L3/L2, yields)? | C-AVAILABILITY 2 | Methods pp. 13-14; Figs. 2-5 |
| P-3 | Does each headline quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Figs. 2H, 3H, 4B, 5D-I; Pr in S3 |
| P-4 | Are uncertainties carried into derived quantities (height difference, SD of c, L3/L2)? | C-UNCERTAINTY 2 | Figs. 4B, 5; pp. 10 |
| P-5 | Are calibrations described (AFM height, c-AFM current, PFM amplitude, STEM pixel size, EELS)? | C-UNCERTAINTY 3 | Methods pp. 13-14 |
| P-6 | Is there a control comparison where the claimed effect should be absent (unbiased scan, bias-free tip contact, non-LSMO electrode)? | C-CONTROLS 1 | Figs. 2-4 |
| P-7 | Is every ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | Discussion pp. 11-12 |
| P-8 | Is each step of the processing described (roughness, flattening, EELS background, Gaussian fits, c fits)? | C-PROCESSING 1 | pp. 13-14 |
| P-9 | Are unprocessed data shown for the key results (raw spectra, raw loops, raw topography)? | C-PROCESSING 2 | Figs. 4-5 |
| P-10 | Do the features survive reasonable changes of processing parameters (EELS window, histogram bins)? | C-PROCESSING 3 | Fig. 5 |
| P-11 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Claims on OER, leakage transience, inhomogeneity |
| P-12 | Does more than one independent technique support each headline claim? | C-EVIDENCE 2 | Abstract |
| P-13 | Does each sentence of the abstract and conclusions trace to a result, at the same strength? | C-EVIDENCE 3 | Abstract; Conclusion p. 12 |
| P-14 | Is any quoted value beyond an established limit or best value (PFM amplitude, LSMO c, uplift size)? | C-EVIDENCE 4 | Figs. 4D, 5E-I, S6 |
| P-15 | Are the same samples and values stated identically everywhere? | C-CONSISTENCY 1 | pp. 3-5, 9-12; Figs. 1G, 5, 6F |
| P-16 | Can the quoted numbers be recomputed (yields, d-spacings, L3/L2, thickness change)? | C-CONSISTENCY 2 | pp. 3-5, 10; Figs. 1G, 5D, S6 |
| P-17 | Do figures show what the text says (axes, scale bars, labels)? | C-CONSISTENCY 3 | Figs. 2-5, S1, S3 |
| P-18 | Are separate measurements really separate data (Fig. 3H vs 3I, Fig. 1G vs 6F)? | C-CONSISTENCY 4 | Figs. 2H/3I, 1G/6F |
| P-19 | Is the number of independent units stated and adequate (films, capacitors, regions, lamellae)? | C-STATISTICS 1 | Figs. 1G, 2-6 |
| P-20 | Are effect sizes given with uncertainties and conclusions worded to match? | C-STATISTICS 2 | Figs. 3I, 5D-G, 6F |
| P-21 | Are selections of the examples shown, exclusions and comparisons disclosed? | C-STATISTICS 3 | Figs. 2-5 |
| P-22 | Is the scatter in the data what the measurement allows? | C-STATISTICS 4 | Figs. 2H, 3H, 4B, 5D |

### Ad hoc items

| Item | Question | Technique | Benchmark | Where |
|---|---|---|---|---|
| P-23 | Do the PFM loops separate ferroelectric switching from charge injection and electrostatic forces (on- and off-field loops, dependence on AC amplitude, a non-ferroelectric reference)? | PFM | Balke et al., ACS Nano 9, 6484 (2015) [abstract read, C-011] | Fig. 4C-D |
| P-24 | Is the magnitude of the PFM amplitude (pm per V of AC drive) plausible for a ~10 nm hafnia film? | PFM | unverified judgement (no magnitude benchmark opened) | Fig. 4D |
| P-25 | Is the Mn L3/L2 ratio tied to a valence or composition by a calibration, with thickness, dose and region selection stated? | STEM-EELS | Varela et al., Phys. Rev. B 79, 085117 (2009) [abstract read, ref. 37] | Fig. 5D, G; p. 10 |
| P-26 | Is the STEM lattice-parameter map calibrated against the XRD value, and are the widths of the histograms compared on equal footing (map size, bins, fit method)? | STEM c-maps | unverified judgement | Fig. 5E-I |
| P-27 | Do the diffraction data discriminate a rhombohedral cell from a Pca21 orthorhombic cell with a rhombohedral distortion (e.g. {200} and {110} spacings)? | XRD, pole figures | Yun et al., Nat. Mater. 21, 903 (2022) [arXiv preprint full text read, ref. 8] | Figs. 1A-C, S1 |
| P-28 | Are tip-induced effects (tip wear or change of contact on a roughened surface, ambient water, electrostatic force) separated from film changes, e.g. by repeat tips, bias-free scans, an electrode-covered region? | biased AFM / c-AFM | Balke et al. (2015) for charge injection and electrostatics; the rest is unverified judgement | Figs. 2-4 |
| P-29 | Are the P-E loops of the capacitors claimed ferroelectric free of a leakage contribution (PUND or equivalent), and is Pr consistent between figures? | P-E, PUND | Scott, J. Phys.: Condens. Matter 20, 021001 (2008) [abstract read, C-012] | Figs. S2, S3, S5 |

## Part B: Reference triage

Record check was run with `verify_citations.py` on all 33 references that have a DOI (or for which a DOI was found: ref. 25 prints only a URL, and the Science record at doi:10.1126/science.abf3789 matches its authors, year, title and venue). 32 matched on the first run; ref. 37 hit a rate limit (HTTP 429) and matched on a second look-up. Where the script's note said "title not found in the reference text", the paper's reference text was a shortened or differently formatted title (refs 4, 11, 26, 30, 33, 34); first author and year agreed and the titles were compared by hand: they match. Ref. 2 (IEEE IEDM 2013, no DOI printed) was not checked. Notice found: ref. 14 has a correction (doi:10.1038/s41578-022-00443-y); ref. 14 is background.

### References that a claim leans on

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 25 Nukala et al., Science 372 (2021) | Theoretical basis: LSMO/hafnia as a coupled redox system with oxygen exchange across the interface | p. 2 (intro, "operando microscopy"), p. 11 (Discussion, twice) | matches | none found | high |
| 34 Shao et al., Nano Lett. 24 (2024) | Theoretical basis: same sentence as ref. 25; "LSMO acts as a reservoir of oxygen vacancies" | pp. 2, 11 | matches | none found | high |
| 37 Varela et al., PRB 79 (2009) | Basis of the Mn L3/L2 method; every EELS number depends on it | p. 10 | matches | none found | high |
| 10 Wei et al., Nat. Mater. 17 (2018) | Basis of the rhombohedral assignment; one of three supports for "wake-up free" | pp. 4, 8 | matches | none found | high |
| 11 Nukala et al., Ferroelectrics 569 (2020) | Same as ref. 10 | pp. 4, 8 | matches (title by hand) | none found | high |
| 8 Yun et al., Nat. Mater. 21 (2022) | One of three supports for "wake-up free"; polar phases; Pr > 20 uC/cm2 | pp. 1, 2, 8 | matches | none found | high |
| 33 Zhang et al., Adv. Electron. Mater. 10 (2024) | One of the "recent operando" studies | p. 2 | matches (title by hand) | none found | medium |
| 35 Hong, Nat. Mater. 22 (2023) | One of the "recent operando" studies | p. 2 | matches | none found | medium |
| 36 He et al., PRB 104 (2021) | Support for "volume changes and lattice distortions ... surface morphological modifications" | p. 2 | matches | none found | medium |
| 3 Junquera and Ghosez, Nature 422 (2003) | Cited with refs 2, 4 for a statement about hafnia retaining ferroelectricity at a few nm; the work is on perovskites | p. 1 | matches | none found | medium (placement) |

### Background references (low priority)

Refs 1, 2, 4-7, 9, 12-24, 26-32: introduction and background (polymorphs, stabilization routes, wake-up and leakage in general). Records match for all that were checked. Ref. 2 not checked (no DOI). Ref. 14 carries a correction notice (not leaned on by any claim). Duplicates in the list: refs 1 and 7 are the same item; refs 16 and 32 are the same; refs 28 and 29 are the same.

### Incomplete or placeholder citations

None of the form "[ref]". Ref. 25 prints only "https://www.science.org" instead of a DOI. A citation numbered 7 repeats ref. 1. Ref. 3 sits in a sentence about hafnia although it concerns perovskites. The intro statement "operando microscopy studies ... 25,33-35" cites ref. 35, a News and Views item.

### Relevant work not cited

- Balke, Maksymovych, Jesse et al., ACS Nano 9, 6484 (2015): PFM loops on nonferroelectric materials can look ferroelectric through charge injection and electrostatic forces; relevant because the ferroelectric evidence for the "biased region" is a tip-based PFM loop (Fig. 4D).
- Scott, J. Phys.: Condens. Matter 20, 021001 (2008): closed charge-voltage loops from leaky samples are mistaken for ferroelectric hysteresis; relevant to the rounded loops in Figs. S2, S5.

## Reading list for Phase 4 (fixed here, extended after Phase 2)

Refs 25, 34, 37, 10, 11, 8 (high), 36, 33, 35, 3 (medium, short notes), and the two non-cited benchmark sources above.
