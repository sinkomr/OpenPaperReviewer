# Phase 1: Checklist and reference triage

## Part A: Checklist

**Technique and claim cards: no technique cards installed (ablation).** Only the seven core cards are used. No card items were dropped: all seven apply to this paper (it reports measured and derived quantities, processed waveforms and several interpretations). No user concerns were given (standard review, intake stated in the request), so there are no `user` items.

**Techniques in the paper (all count as techniques with no card):** time-domain THz emission spectroscopy with electro-optic sampling in a magneto-cryostat (10-300 K, up to 7 T, polarization-resolved, sample azimuth scans); UHV magnetron sputtering of epitaxial films; inductively coupled plasma spectroscopy (composition); room-temperature theta-2theta X-ray diffraction; field-odd/field-even decomposition of waveforms.

### Core-card items (P-1 to P-23)

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where, in what form? | availability 1 | all figures; Data availability statement |
| P-2 | Is the analysis described precisely enough to repeat (peak amplitude, decomposition, fits)? | availability 2 | Fig. 2c,d; Fig. 3; Fig. 4b; Eodd/Eeven definitions |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it? | uncertainty 1 | 0.4 T, 34%, 24%, 16%, 190 K, 0.8 ps, phase difference about 90 degrees |
| P-4 | Are uncertainties carried through to derived quantities (ratios, retention)? | uncertainty 2 | remanence ratio; retention fractions |
| P-5 | Is the calibration of each instrument and reference described (field, temperature, fluence, THz detection)? | uncertainty 3 | setup paragraph; all amplitudes in a.u. |
| P-6 | Is there a control in which the effect should be absent, and is it shown absent? | controls 1 | bare MgO (Fig. 1c); pump polarization (Fig. 1e); no cap-only or nonmagnetic-film control |
| P-7 | Were expectation-protecting steps used (ordering, blinding, fixed analysis)? | controls 2 | sweep order, angle order, temperature order |
| P-8 | Is every ordinary alternative to each headline interpretation tested by measurement and not only argued against? | controls 3 | ANE vs demagnetization vs ordinary Nernst vs transverse thermoelectric vs photon drag; octupole vs locked net moment |
| P-9 | Is every processing step described (decomposition, peak definition, FFT, fits)? | processing 1 | Figs. 1d, 2, 3, 4 |
| P-10 | Is unprocessed data shown or available next to the processed version for the key results? | processing 2 | raw Ey(B) vs Eodd; raw waveforms behind Fig. 3 and Fig. 4b |
| P-11 | Do the features survive reasonable changes to processing choices (time sample for "peak amplitude")? | processing 3 | Fig. 3b minima; Fig. 4b kink |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | evidence 1 | B-11, B-13, D-08, F-03 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | evidence 2 | all headline claims rest on THz emission alone |
| P-14 | Does each abstract and conclusion statement trace to a result, stated no more strongly? | evidence 3 | abstract; Summary paragraph |
| P-15 | Does any value lie beyond an established limit or far beyond others' values, and is that accounted for? | evidence 4 | coercive field 0.4 T film vs under 0.05 T crystals [28]; 300 K retention |
| P-16 | Does each quantity have the same value wherever it appears? | consistency 1 | 34%; 24%/16%; 190 K; phase difference; sign of the 0 T signal |
| P-17 | Can quoted derived numbers be recomputed from the figures? | consistency 2 | retention; remanence; XRD angles; kink |
| P-18 | Does each figure show what the text says, with axes and units that allow checking? | consistency 3 | Fig. 2c,d; Fig. 3a,b; Fig. 4b |
| P-19 | Where panels are presented as separate measurements, do they show different data? | consistency 4 | Fig. 1c, 1e, 1f (7 T traces); Fig. 2c vs Fig. 1c (0 T) |
| P-20 | Is the number of independent samples stated, with the unit of replication? | statistics 1 | films, cooldowns, repeats |
| P-21 | Are conclusions based on effect sizes with uncertainties? | statistics 2 | "nearly identical", "invariant", "almost linearly" |
| P-22 | Are analysis choices (which data are shown, stopping rules) disclosed? | statistics 3 | choice of representative waveforms; single film |
| P-23 | Does the scatter fit the measurement (neither too large nor too small)? | statistics 4 | Fig. 2c,d, 3, 4b markers vs fitted curves |

### Ad hoc items (from the field's standard practice)

Benchmarks are outside sources that go through Phase 7 verification like any other citation. Citation ids are in `citations.json`.

| Item | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Was the pump direction reversed at fixed detection, the test that separates a bulk anomalous Nernst current from demagnetization and from the anomalous Hall effect in a thick single film? | THz emission | [35] (C-003) | Fig. 1f; B-13 |
| P-25 | Is the emission linear in pump fluence, or does it saturate, and is the working fluence in the linear range? | THz emission | [32] (C-005) | 0.25 mJ/cm2; B-13, E-02 |
| P-26 | Is there a thickness series that shows the expected absorption/thermal-gradient scaling for the claimed mechanism? | THz emission | [35] (C-003), [32] (C-005) | B-10, B-13 |
| P-27 | Is a crystal-locked, field-independent transverse thermoelectric (off-diagonal Seebeck) background separated from the field-odd signal at every azimuth, not only at two orientations? | THz emission | [41] (C-009) | Fig. 3a,b; C-10, D-02 |
| P-28 | Does the temperature dependence of the emission follow from independent quantities (conductivity, Nernst/Hall coefficient, absorbed energy, electron temperature gradient)? | THz emission | [32] (C-005), [9] (C-001) | Fig. 4; E-05, E-06 |
| P-29 | Are the magnetic state and the anomalous Hall/Nernst response of the same film measured independently (M(H) for easy and hard directions, DC AHE/ANE, T-dependence) to identify what the 0.4 T loop and the 7 T state are? | magnetometry and DC transport | [28] (C-007), [9] (C-001) | C-03, C-06, A-11, D-09 |
| P-30 | For an epitaxial film used in azimuth scans: are the in-plane epitaxial relation, rocking curve and tilted-grain fraction shown (phi scan, reciprocal-space map)? | X-ray diffraction | [29] (C-021, abstract only). Unverified judgement: the benchmark was reached at abstract level only. | A-06, A-09, C-10 |

## Part B: Reference triage

**Record check.** All 44 reference records were looked up (Crossref for 42 DOIs; the arXiv API for [32] and [43]) with the method's `verify_citations.py`. Every record matched on first author and year (44 of 44 `matches`). The paper's list gives no titles, so titles could not be compared; the script compares first author and year (venue, volume and page were not compared by the script, but each record's journal was read from its printed output and none looked out of place). No placeholder or missing-entry citation was found. Notices: Crossref lists one erratum record related to [11] (Phys. Rev. B 100, 169907, 31 Oct 2019, title: "Erratum: Large anomalous Nernst and spin Nernst effects in the noncollinear antiferromagnets Mn3X (X = Sn, Ge, Ga) [Phys. Rev. B 96, 224415 (2017)]"); its content was not read, and no claim in this review leans on a number or statement from [11]. No other notice, correction or retraction was found on any record.

References that carry the argument (priority high or medium) are triaged in the table. All others are listed after it as background.

| # | Reference (short) | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|---|
| [3] | Suzuki et al., PRB 95, 094406 (2017) | Theoretical basis (cluster octupole, ANE) | Intro p. 1; p. 2 "[3, 9, 11]" | matches | none found | high |
| [9] | Ikhlas et al., Nat. Phys. 13, 1085 (2017) | Basis of the method; one of several supports (zero-field ANE, field switching via tiny moment) | p. 2; p. 3 (x2); p. 4 | matches | none found | high |
| [27] | Liu et al., Sci. Rep. 7, 515 (2017) | Source of a number (T_N); one of several supports (tiny net moment; distortion) | Intro p. 1; p. 2; p. 4 | matches | none found | high |
| [28] | Song et al., Adv. Funct. Mater. 34, 2316588 (2024) | Source of numbers (net moment, switching); one of several supports (retained octupolar order) | Intro p. 1; p. 2; p. 3; p. 4 | matches | none found | high |
| [29] | Raju et al., Phys. Rev. Mater. 8, 014204 (2024) | One of several supports (epitaxial orientation; retained order) | Intro p. 1; p. 2 | matches | none found | high |
| [32] | Wang et al., arXiv:2603.21924 (2026) | Comparison or benchmark (heavy-metal photo-Nernst); window background; setup | p. 2 (x1); p. 4 | matches | none found (preprint) | high |
| [35] | Feng et al., Nano Lett. 23, 8171 (2023) | Basis of a method (thick/thin film gradient, flipping logic) | p. 2 (x2); p. 4 | matches | none found | high |
| [37] | Matsuda et al., PRL 130, 126302 (2023) | Source of a number (optical penetration depth) | p. 2 | matches | none found | high |
| [40] | Li et al., Nat. Commun. 14, 1642 (2023) | Sole outside support for the hard-axis canting/chirality interpretation | p. 3 (x3) | matches | none found | high |
| [41] | Yordanov et al., Adv. Mater. 35, 2305622 (2023) | Basis of the explanation of Eeven | p. 3 | matches | none found | high |
| [43] | Song et al., arXiv:2604.00482 (2026) | One of several supports (distortion/kink; low-T structure) | p. 3; p. 4 | matches | none found (preprint) | high |
| [6] | Liu and Balents, PRL 119, 087202 (2017) | Theoretical basis (in-plane octupole, canting) | Intro p. 1; p. 3 | matches | none found | medium |
| [22] | Zhou et al., APL 115, 182402 (2019) | Prior work; comparison | Intro p. 1 (x3) | matches | none found | medium |
| [23] | Song et al., Adv. Opt. Mater. 13, 2500210 (2025) | Prior work (Mn3Ga/Pt bilayers) | Intro p. 1 | matches | none found | medium |
| [24] | Hamara et al., Commun. Phys. 6, 320 (2023) | Alternative mechanism (photon drag) ruled out | Intro p. 1; p. 2 | matches | none found | medium |
| [25] | Sung et al., APL 112, 132406 (2018) | Source of a number (helical phase, Mn3Sn) | Intro p. 1 | matches | none found | medium |
| [26] | Kren and Kadar, Solid State Commun. 8, 1653 (1970) | Source of a number (T_N) | Intro p. 1 | matches | none found | medium (record only, not read) |
| [36] | Zhang et al., Appl. Phys. Rev. 10, 021417 (2023) | One of several supports (thin-film gradient) | p. 2 | matches | none found | medium |
| [38] | Beaurepaire et al., APL 84, 3465 (2004) | Sole outside support (with [39]) for "demagnetization is negligible" | p. 2; p. 4 | matches | none found | medium |
| [39] | Lan et al., Chin. Phys. Lett. 41, 044203 (2024) | Sole outside support (with [38]) for the same | p. 2 | matches | none found | medium |
| [42] | Niida et al., JPSJ 52, 1512 (1983) | One of several supports (distortion) | p. 3; p. 4 | matches | none found | medium |
| [10] | Li et al., PRL 119, 056601 (2017) | One of several supports (ANE in Mn3Sn) | Intro p. 1; p. 4 | matches | none found | medium |
| [17], [34] | Kampfrath 2013; Seifert 2016 | Basis for bilayer flipping logic | p. 2; p. 4 | matches | none found | medium (not read) |

**Background, low priority** (records match, no notice): [1], [2], [4], [5], [7], [8], [12]-[16], [18]-[21], [30], [31], [33], [44]. Of these, [11] (Guo and Wang, PRB 96, 224415) carries the erratum record noted above; [31] (surface chemistry of MgO) is cited for the capping layer (claim A-07) and [30] for a device motivation. None has a mismatching or missing record.

**Incomplete or placeholder citations in the text.** None found. Two references are 2026 arXiv preprints ([32], [43]) cited without version number; versions read in this run are recorded in `citations.json`.

**Relevant work not cited.** None named with confidence. In a limited search (four keyword searches in OpenAlex for THz emission from single-layer noncollinear antiferromagnets and anomalous-Nernst THz emission from antiferromagnets) no prior report of anomalous-Nernst THz emission from a standalone noncollinear antiferromagnet was found; this supports, but does not prove, the novelty statement (claim F-01).
