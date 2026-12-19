# Phase 1: Checklist and reference triage

## Part A: Checklist

Technique and claim cards selected: no technique cards installed (ablation). The techniques used in the paper, all counting as techniques with no card, are: THz time-domain emission spectroscopy with electro-optic sampling in a magnet cryostat; magnetron-sputtered epitaxial film growth; theta-2theta X-ray diffraction; field-odd/field-even decomposition; azimuthal rotation scans. There are no user concerns (standard review).

Core cards used (all seven, files in `references/checklists/core/`): C-AVAILABILITY (availability.md), C-UNCERTAINTY (uncertainty.md), C-CONTROLS (controls.md), C-PROCESSING (processing.md), C-EVIDENCE (evidence.md), C-CONSISTENCY (consistency.md), C-STATISTICS (statistics.md).

Items dropped as not applicable: none. C-CONTROLS item 2 (randomization and blinding) is kept as a note only (P-8), since this is a physical-instrument study with no allocation of subjects; C-STATISTICS item 3 is limited to data selection and exclusion since there are no hypothesis tests.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | Data availability statement (p. 4) |
| P-2 | Is the analysis described well enough to repeat (decomposition, peak definition, fits)? | C-AVAILABILITY 2 | Figs. 2, 3; Eq. odd/even |
| P-3 | Does each headline quantity carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | 0.4 T, 34%, 24%, 16%, 190 K, 0.8 ps, 90 degree phase |
| P-4 | Are uncertainties carried through to derived quantities? | C-UNCERTAINTY 2 | Remanence ratio, retention at 300 K |
| P-5 | Is calibration described (THz detection, polarizer response, field, temperature, azimuth zero)? | C-UNCERTAINTY 3 | Setup paragraph; Figs. 1-4 (all a.u.) |
| P-6 | Is there a control in which the effect should be absent, and is it shown absent? | C-CONTROLS 1 | Bare MgO (Fig. 1c); nonmagnetic or thickness reference |
| P-7 | Is each ordinary alternative to each headline interpretation excluded by a measurement, not by argument? | C-CONTROLS 3 | ANE vs demagnetization dipole, ordinary Nernst, crystal-locked signal, octupole vs weak moment |
| P-8 | Were expectation-protecting steps taken or stated (blinding, ordering)? Note only. | C-CONTROLS 2 | Whole paper |
| P-9 | Is each processing step between raw waveform and plotted number described? | C-PROCESSING 1 | Odd/even split; peak amplitude; fits; temperature series |
| P-10 | Are unprocessed data shown alongside processed for key results? | C-PROCESSING 2 | Fig. 1c,e,f raw; Figs. 2-4 processed |
| P-11 | Do the features claimed survive changes of processing choices (peak time, which component)? | C-PROCESSING 3 | Figs. 2c,d, 3 |
| P-12 | Number of independent samples and the unit of replication? | C-STATISTICS 1 | One film; repeat scans |
| P-13 | Are effect sizes with uncertainties given, not only qualitative statements? | C-STATISTICS 2 | All |
| P-14 | Are choices of which data to show and exclusions disclosed? | C-STATISTICS 3 | Representative waveforms; temperature points; remanent-state protocol |
| P-15 | Is the scatter consistent with the measurement; are curves marked as fits or references? | C-STATISTICS 4 | Fig. 3 (fits, reference curves), Fig. 4b |
| P-16 | For tier-3 or exceptional claims, is the evidence proportionate? | C-EVIDENCE 1 | Octupole-not-magnetization claim |
| P-17 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Mechanism; octupole control |
| P-18 | Does each abstract and conclusion sentence match a specific result, no more strongly? | C-EVIDENCE 3 | Abstract; summary |
| P-19 | Is any value beyond established limits? | C-EVIDENCE 4 | No quantity compared with a limit; check 300 K retention, 34% remanence |
| P-20 | Does each quantity keep the same value across abstract, text and captions? | C-CONSISTENCY 1 | Remanence, retention, field and temperature values |
| P-21 | Can quoted numbers be recomputed from plotted values? | C-CONSISTENCY 2 | 34%, 24%, 16% |
| P-22 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 1-4 (all a.u.) |
| P-23 | Do separate panels show different data (no repeated traces)? | C-CONSISTENCY 4 | Figs. 1c/1f/2/4a |

### Ad hoc items (techniques with no card)

Benchmarks are references opened during this run (see Part B and Phase 4).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Is the thermal-gradient-driven (ANE) mechanism distinguished from demagnetization dipole emission by reversing the pump direction as well as flipping the sample? Benchmark: Feng et al., Nano Lett. 23, 8171 (2023) [35], which states that sample flipping alone is insufficient. | ad hoc | Fig. 1f; headline 1 |
| P-25 | Is the "bulk" thermal gradient shown by a thickness series, given a 30 nm film and an optical penetration depth of order 20 nm? Benchmark: [35] (thickness dependence; mechanisms dominate in different thickness ranges). | ad hoc | Film thickness; headline 1 |
| P-26 | Is the magnetic state of the actual film (net moment, transitions) characterized by magnetometry or transport at the measuring temperatures? Benchmark: Song et al., arXiv:2604.00482 [43] (composition-dependent low-temperature instability in Mn3-xGa). | ad hoc | 10 K data; x = 0.14 |
| P-27 | Is the in-plane epitaxial relation and single-variant growth shown, so that azimuthal angle is tied to crystal axes? Benchmark: Raju et al., Phys. Rev. Mater. 8, 014204 (2024) [29] (epitaxial Mn3Ga films with controlled orientation). Judged from the abstract only. | ad hoc | Fig. 1b; Fig. 3 |
| P-28 | Are the polarization response and extinction of the detection (wire-grid plus (110) ZnTe) calibrated so Ex and Ey amplitudes can be compared? No benchmark source could be named. | ad hoc (unverified judgement) | Fig. 3; "large Ex component" |

## Part B: Reference triage

Record check: all 44 references were looked up. The paper gives no titles; the bibliographic records were found through Crossref (journal, volume, page, first author, year), then `scripts/verify_citations.py` was run on the list of identifiers with the reference texts. All 44 return "matches" on first author and year. Because the paper gives no titles, the titles in the list were taken from the Crossref and arXiv records, so the title comparison is not independent; for five entries the script reported "title not found in the reference text" for this reason. No correction, expression of concern or retraction notice was reported on any record (OpenAlex also reports no retraction for the ones queried). The records of [32] and [43] are arXiv preprints by overlapping authors; both were opened in full.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [35] Feng et al., Nano Lett. 23, 8171 | basis of method (flip test, thick-film gradient) and benchmark | p. 2 (flip argument, gradient); p. 3 | matches | none | high |
| [43] Song et al., arXiv:2604.00482 | source for low-T magnetoelastic behaviour; kink assignment; crystal-locked signal | p. 3 (Eeven), p. 4 (kink) | matches | none (preprint, v2) | high |
| [32] Wang et al., arXiv:2603.21924 | source of window background and heavy-metal temperature comparison | p. 2, p. 4 | matches | none (preprint, v1) | high |
| [37] Matsuda et al., PRL 130, 126302 | source of a number (penetration depth) | p. 2 | matches | none | high |
| [27] Liu et al., Sci. Rep. 7, 515 | source of TN, tiny net moment, magnetoelastic kink | p. 1, 2, 4 | matches | none | high |
| [28] Song et al., Adv. Funct. Mater. 34, 2316588 | source of net-moment size, low-T order, octupole switching | p. 1, 2, 3 | matches | none | high |
| [38] Beaurepaire et al., APL 84, 3465; [39] Lan et al., CPL 41, 044203 | sole support for "magnetic-dipole radiation ... negligible" | p. 2 | matches | none | high |
| [9] Ikhlas et al., Nat. Phys. 13, 1085 | theoretical and experimental basis of octupole ANE and switching | p. 1, 2, 3 | matches | none | medium |
| [22] Zhou et al., APL 115, 182402; [24] Hamara et al., Commun. Phys. 6, 320 | prior-art characterization and comparison | p. 1, 2 | matches | none | medium |
| [40] Li et al., Nat. Commun. 14, 1642 | support for canting-induced field-linear Berry curvature | p. 3 | matches | none | medium |
| [41] Yordanov et al., Adv. Mater. 35, 2305622 | support for off-diagonal Seebeck explanation | p. 3 | matches | none | medium |
| [29] Raju et al., PRMaterials 8, 014204; [42] Niida et al., JPSJ 52, 1512 | epitaxial orientation; distortion | p. 1, 2, 4 | matches | none | medium |
| [3], [6], [11] | theoretical basis (octupole, Berry curvature, Nernst) | p. 1-2 | matches | none | medium |
| [25], [26] | background: Mn3Sn helical phase; TN of Mn3Ga | p. 1 | matches | none | low |
| [31] Newberg et al., Surf. Sci. 605, 89 | cap-layer rationale (topic is hydroxylation of MgO films, not W capping) | p. 2 | matches | none | low |

Background references on one line, all low priority, records match, no notices: [1], [2], [4], [5], [7], [8], [10], [12]-[21], [23], [30], [33], [34], [36], [44].

Incomplete or placeholder citations in the text: none found; all numbered citations have entries. Reference [10] is split across pages 4 and 5 of the PDF text but complete.

Relevant work not cited that a reader might expect: none could be named with confidence. A search of OpenAlex for THz emission from Mn3Sn, Mn3Ge and Mn3Ga films returned [23] and [24] (both cited by the paper; [22] is known from the paper's reference list) and no further specific source, so no uncited source is added.
