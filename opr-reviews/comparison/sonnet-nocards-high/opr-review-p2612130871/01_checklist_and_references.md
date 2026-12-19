# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards selected:** all seven core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS; paths `references/checklists/core/<name>.md`). Technique and claim cards: no technique cards installed (ablation). No user concerns (standard review).

**Techniques used in the paper (all without a card):** time-domain THz emission spectroscopy with electro-optic sampling in a magneto-cryostat (transmission, polarizer-resolved); UHV magnetron-sputtered epitaxial film growth on MgO(110); room-temperature theta-2theta X-ray diffraction; ICP composition analysis; field-odd/even waveform decomposition; azimuthal rotation scans; temperature scans 10-300 K; symmetry-based mechanism identification (anomalous Nernst effect).

**Core card items dropped as not applying:** C-CONTROLS item 2 (randomization or blinding of allocation; no subjects or allocation in a physical measurement series; analysis choices are covered by P-22). Nothing else dropped.

### Items from the core cards

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-4 available, and is the place and form stated? | C-AVAILABILITY 1 | Data availability statement; all figures |
| P-2 | Is the analysis (decomposition, peak extraction, sinusoidal fits, reference curves) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2, 3, 4b |
| P-3 | Does each headline quantity (coercive field about 0.4 T, remanence about 34%, 24%/16% retention, 190 K kink, 90 degree phase difference, 0.8 ps delay) carry an uncertainty with a stated method? | C-UNCERTAINTY 1 | Figs. 2c, 3a, 4b |
| P-4 | Are uncertainties carried into derived quantities (ratios, retained fractions) and into the composition x = 0.14? | C-UNCERTAINTY 2 | Remanence ratio; Fig. 4b fractions; growth paragraph |
| P-5 | Is the calibration of each instrument described (THz detection response and amplitude scale, temperature at the film under pumping, field, rotation angle zero, fluence, composition by ICP)? | C-UNCERTAINTY 3 | Methods; all figures (arbitrary units) |
| P-6 | Is there a comparison where the claimed effect should be absent, shown absent (bare substrate, nonmagnetic film, capped-only stack, another film)? | C-CONTROLS 1 | Fig. 1c bare MgO; all mechanism claims |
| P-7 | For each headline interpretation (ANE, octupole rather than net magnetization, spin canting, kink origin), is each ordinary alternative tested by a measurement and not only argued? | C-CONTROLS 3 | Sec. "Mechanism", Figs. 2-4 |
| P-8 | Is each step from raw waveform to plotted number described (peak definition and time of the peak, time zero, averaging, filtering, FFT window, fitting)? | C-PROCESSING 1 | Figs. 1d, 2, 3, 4 |
| P-9 | Are raw (unprocessed) waveforms shown for the key results, for both field directions, alongside the odd/even decomposition? | C-PROCESSING 2 | Fig. 2 |
| P-10 | Do the features survive changes in processing choices (peak at fixed time vs peak-to-peak vs spectral amplitude)? | C-PROCESSING 3 | Figs. 2c, d, 3, 4b |
| P-11 | For tier-3 claims (octupole rather than net magnetization; contact-free readout of octupole states), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H2, H6, H8 |
| P-12 | Does more than one independent kind of measurement support each headline claim (for example dc magnetometry, dc Hall/Nernst, structural data on the same film)? | C-EVIDENCE 2 | All headline claims |
| P-13 | Does each conclusion in the abstract and summary trace to a specific result in the body, no more strongly stated? | C-EVIDENCE 3 | Abstract, Summary |
| P-14 | Does any quoted value lie beyond established limits or far beyond others' values (coercive field, retained fraction, composition vs stability range)? | C-EVIDENCE 4 | Growth paragraph; Fig. 2c; Fig. 4b |
| P-15 | Is each quantity given the same value wherever it appears (peak amplitudes in Figs. 1c, 1e inset, 2c, 4b; remanence; coercive field; 300 K fractions)? | C-CONSISTENCY 1 | Figs. 1, 2, 4; text |
| P-16 | Can derived numbers be recomputed from the plotted values? | C-CONSISTENCY 2 | 34%, 24%, 16%, 0.8 ps, 90 degrees |
| P-17 | Does each figure show what the text says it shows, with labelled axes and units? | C-CONSISTENCY 3 | All figures (arbitrary units; no error bars; "cos 2phi" curves) |
| P-18 | Are separate measurements shown as different data (for example repeated or reused traces between Fig. 1c, 1e, 1f, 2a, 4a)? | C-CONSISTENCY 4 | Figs. 1-2, 4a |
| P-19 | Is the number of independent samples, and what counts as one, stated? | C-STATISTICS 1 | Whole paper |
| P-20 | Are conclusions based on effect sizes with uncertainties, with the fits and reference curves reported? | C-STATISTICS 2 | Figs. 3, 4b |
| P-21 | Are choices that affect the result disclosed (which waveform peak, which representative data are shown, ranges, exclusions, angular sampling)? | C-STATISTICS 3 | Figs. 2, 3, 4 |
| P-22 | Is the scatter in the data what the measurement should give (Fig. 3 scatter, hysteresis loop smoothness, temperature curves)? | C-STATISTICS 4 | Figs. 2c, 3, 4b |

### Ad hoc items for techniques with no card (benchmark sources go through Phase 7)

THz emission spectroscopy and identification of an anomalous Nernst mechanism (technique matters to H1, H2, H4, H6):

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-23 | Is the emission shown to scale with pump fluence as a thermally driven emitter would (linear, then saturating)? Benchmark: Wang et al., arXiv:2603.21924, Fig. 2d. | ad hoc | H1; Methods (single fluence) |
| P-24 | Is a bulk (rather than interface) origin tested by thickness dependence, and is the pump direction reversed as well as the sample flipped? Benchmark: Feng et al., Nano Lett. 23, 8171 (2023) (doi:10.1021/acs.nanolett.3c02320). | ad hoc | H1; Fig. 1f |
| P-25 | Is the sign and size of the emission checked against the dc anomalous Nernst/Hall coefficient of the same material or film? Benchmark: Wang et al., arXiv:2603.21924, Fig. 3, Supplementary Fig. S6 (not opened), and Zhang et al., Appl. Phys. Rev. 10, 021417 (2023) (doi:10.1063/5.0139197). | ad hoc | H1, H4 |
| P-26 | Is the contribution of magnetic-dipole radiation from the weak net moment estimated and separated, and the field-linear (ordinary Nernst or field-induced moment) contribution estimated? Benchmark: Zhou et al., Appl. Phys. Lett. 115, 182402 (2019) (doi:10.1063/1.5121384) and Wang et al., arXiv:2603.21924. | ad hoc | H2, H4 |
| P-27 | Is the claimed mechanism supported by a quantitative estimate of the expected emitted field from the measured Nernst coefficient and an estimated temperature gradient? Benchmark: Feng et al., Nano Lett. 23, 8171 (2023) (Supplementary temperature-gradient analysis, not opened). Marked as unverified judgement where the benchmark was not read. | ad hoc | H1 |

Epitaxial film characterization (technique matters to every claim that assigns the signal to octupole order):

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-28 | Are the film's magnetic state and anomalous transport characterized (magnetometry, dc AHE/ANE, in-plane epitaxial relation, domain state) as for other Mn3Ga films? Benchmark: Raju et al., Phys. Rev. Mater. 8, 014204 (2024) (doi:10.1103/physrevmaterials.8.014204). | ad hoc | Growth paragraph; H2-H4, H8 |
| P-29 | Is the film composition within the stability range of the hexagonal phase reported in the cited bulk work, with an uncertainty? Benchmark: Song et al., arXiv:2604.00482 (hexagonal range about 70 to 73.6 at% Mn). | ad hoc | Growth paragraph; kink claim |

Azimuthal symmetry analysis (technique matters to H2, H8, H9):

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-30 | Is the angular dependence compared with a quantitative symmetry model that uses the crystal's actual allowed directions and the film geometry, with the same parameters for both channels? Benchmark: Hamara et al., Commun. Phys. 6, 320 (2023) (doi:10.1038/s42005-023-01440-5), who combine symmetry analysis with sample orientation on epitaxial Mn3Sn. | ad hoc | Fig. 3 |

## Part B: Reference triage

**Record check.** All 44 references with an identifier were looked up with `scripts/verify_citations.py` (DOIs found by Crossref bibliographic search from the printed author, venue, volume and page; the paper's list has no titles, so titles come from the records found): 44 of 44 records match the printed first author, year and venue/volume/page (summary line "44 matches"). The two arXiv references (32, 43) match their arXiv records (titles: "Efficient photo-Nernst terahertz emission in single heavy-metal films"; "Composition-controlled magnetoelastic instability and transport evolution in kagome antiferromagnet Mn3-xGa"). The script reported no correction or retraction notice on any of them. The Crossref search additionally returned an erratum record for ref. 11 (doi:10.1103/physrevb.100.169907, "Erratum: Large anomalous Nernst and spin Nernst effects in the noncollinear antiferromagnets Mn3X"); it was not opened, and ref. 11 is background only.

### References that carry an argument

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Suzuki 2017 | theoretical basis (cluster octupole; ANE) | Intro; Mechanism | matches | none found | medium |
| [6] Liu & Balents 2017 | theoretical basis (easy-plane anisotropy; canting) | Hard-axis paragraph | matches | none found | medium |
| [9] Ikhlas 2017 | one of several supports (octupole ANE; Zeeman switching; flip picture) | Mechanism; Fig. 2; Fig. 3 | matches | none found | medium |
| [10] Li 2017, [11] Guo 2017 | one of several supports (ANE in Mn3X) | Intro; Mechanism; Azimuth | matches | none found (erratum record noted for [11]) | medium |
| [17] Kampfrath 2013, [34] Seifert 2016 | comparison (ISHE inversion on flipping; emitter symmetry) | Fig. 1f text; Azimuth | matches | none found | medium |
| [22] Zhou 2019 | comparison; basis of the novelty statement and of the demagnetization alternative | Intro | matches | none found | high |
| [23] Song 2025 | comparison (bilayer Mn3Ga/Pt THz work) | Intro | matches | none found | medium |
| [24] Hamara 2023 | comparison; photon-drag alternative; novelty | Intro; Fig. 1e text | matches | none found | high |
| [25] Sung 2018 | one of several supports (Mn3Sn helical phase) | Intro | matches | none found | low |
| [26] Kren 1970, [27] Liu 2017 | source of numbers (TN about 470 K); small net moment | Intro; Mechanism | matches | none found | medium |
| [28] Song 2024 | one of several supports (octupolar order at low T; weak moment; Zeeman switching) | Intro; Fig. 2 | matches | none found | high |
| [29] Raju 2024 | basis of method (out-of-plane kagome films; XRD assignment) | Intro; Growth | matches | none found | high |
| [30] Higo 2022 | background (perpendicular octupole component) | Intro | matches | none found | low |
| [31] Newberg 2011 | basis of method (cap prevents MgO moisture damage) | Growth | matches | none found | medium |
| [32] Wang 2026 (arXiv) | basis of method; comparison (Lorentz photo-Nernst, window background, temperature) | Fig. 1c text; Fig. 4 text | matches | none found | high |
| [33] Pettine 2023 | one of several supports (photogalvanic exclusion) | Fig. 1 text | matches | none found | low |
| [35] Feng 2023 | sole/main support for the thermal-gradient and flipping logic | Fig. 1f text | matches | none found | high |
| [36] Zhang 2023 | one of several supports (thin-film gradient; ANE in single films) | Fig. 1f text; Azimuth | matches | none found | medium |
| [37] Matsuda 2023 | source of a number (penetration depth) | Fig. 1f text | matches | none found | high |
| [38] Beaurepaire 2004, [39] Lan 2024 | one of several supports (demagnetization radiation negligible) | Mechanism | matches | none found | medium |
| [40] Li 2023 | theoretical basis (canting-induced chirality; hard-axis claim) | Hard-axis paragraph | matches | none found | high |
| [41] Yordanov 2023 | one of several supports (off-diagonal Seebeck for Eeven) | Field-even paragraph | matches | none found | medium |
| [42] Niida 1983, [43] Song 2026 (arXiv) | one of several supports (magnetoelastic distortion; kink at 190 K) | Field-even paragraph; Temperature | matches | none found | high |
| [44] Rouzegar 2022 | one of several supports (emission perpendicular to M) | Azimuth | matches | none found | low |

**Background, low priority, record matches and no notice:** [1] [2] [4] [5] [7] [8] [12] [13] [14] [15] [16] [18] [19] [20] [21]. None has a mismatch, a missing record or a notice.

### Incomplete or placeholder citations

None found: every in-text number has an entry; no "[ref]" placeholders. Refs. 32 and 43 are preprints by the paper's own author groups, given with arXiv numbers only (no titles in the reference list, as in the paper's style).

### Relevant work the paper does not cite (specific sources)

- N. Awari et al., "Narrow-band tunable terahertz emission from ferrimagnetic Mn3-xGa thin films", Appl. Phys. Lett. 109, 032403 (2016), doi:10.1063/1.4958855 (record and abstract opened via Crossref). THz emission from Mn3-xGa films (a different, ferrimagnetic phase); a reader of a Mn3Ga THz-emission paper would expect it to be mentioned, in particular for the point that Mn-Ga films of other phases emit THz by coherent spin precession.
- R. Mandal et al., "Topologically influenced terahertz emission in Co2MnGa with a large anomalous Hall effect", NPG Asia Mater. 16, 30 (2024), doi:10.1038/s41427-024-00545-9 (abstract opened via OpenAlex). Single-layer THz emission from a Weyl magnet with a large AHE; relevant to the claim that single-layer topological magnets emit through anomalous transport.
