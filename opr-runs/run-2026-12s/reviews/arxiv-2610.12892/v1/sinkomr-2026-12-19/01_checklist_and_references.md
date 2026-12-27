# Phase 1: Checklist and reference triage

Standard review; no user concerns. Reference numbers [n] are the paper's own numbering.

## Part A: Checklist

### From the core cards (all seven apply; none dropped)

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and located? | C-AVAILABILITY 1 | Data availability statement (p. 12) |
| P-2 | Is the analysis described well enough to repeat (DFT inputs, I_CPGE extraction)? | C-AVAILABILITY 2 | Methods pp. 11-12; Figs. 1-3 |
| P-3 | Does each reported quantity carry a stated uncertainty and its origin? | C-UNCERTAINTY 1 | 100 meV, I_CPGE values, NV stand-off |
| P-4 | Are uncertainties carried into derived quantities (I_CPGE, directions, peak positions)? | C-UNCERTAINTY 2 | Fig. 2e, 3d; "match exactly" (p. 4) |
| P-5 | Is the calibration of each instrument described (NV, lock-in, field strength in the film)? | C-UNCERTAINTY 3 | Methods p. 12; Fig. 3 field values |
| P-6 | Is there a control in which the effect should be absent, and is it shown absent? | C-CONTROLS 1 | CPGE vs cycloid; Fig. 2-3 |
| P-7 | Were randomization, blinding or a fixed analysis used? | C-CONTROLS 2 | I_CPGE extraction; domain choice |
| P-8 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | pp. 4-5; polar-lattice CPGE, contacts, leakage |
| P-9 | Is each processing step between raw photocurrent/SNVM data and the figure described? | C-PROCESSING 1 | Figs. 2d,e, 3c,d; SNVM maps |
| P-10 | Is raw data shown beside processed data for the key results? | C-PROCESSING 2 | I_total vs I_CPGE; SNVM raw signal |
| P-11 | Do the features survive reasonable processing changes? | C-PROCESSING 3 | I_CPGE definition, offset D |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Headline claims 1, 2, 4, 6, 8, 9 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | p-wave claim rests on CPGE + DFT |
| P-14 | Does each conclusion in abstract/summary correspond to a specific result? | C-EVIDENCE 3 | Abstract; summary p. 5 |
| P-15 | Is any value beyond an established limit or best value, and is it discussed? | C-EVIDENCE 4 | 100 meV splitting from ≈ 2° neighbour rotation |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | Abstract, text, captions, Fig. 2b vs 3a |
| P-17 | Can quoted numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | q → wavelength; I_CPGE from I_total |
| P-18 | Does each figure show what the text says, with units and scale? | C-CONSISTENCY 3 | Fig. 1e vs "100 meV"; Fig. 2e; Fig. 3d |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2b/3a SNVM; 2d/2e; 3c |
| P-20 | Independent units behind each result, named? | C-STATISTICS 1 | one film, one device? |
| P-21 | Effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | I_CPGE sign reversal |
| P-22 | Analysis choices (which data, representative examples) disclosed? | C-STATISTICS 3 | domains/devices chosen for Figs. 2-3 |
| P-23 | Scatter consistent with stated uncertainties? | C-STATISTICS 4 | Fig. 2e I_linear; Fig. 3d points off the curve |

### Ad hoc items (techniques the headline depends on)

Techniques the paper uses: DFT with the generalized Bloch theorem for spirals; scanning NV magnetometry; piezoresponse force microscopy; circular photogalvanic / photocurrent measurements; electrical poling of a ferroelectric film. I wrote items for DFT, SNVM, CPGE and ferroelectric switching. PFM (used only to show the 71° stripe domains) got none.

| Item | Question | Source | Where |
|---|---|---|---|
| P-24 | Is the helicity-dependent part extracted by a stated fit that separates circular, linear and background terms (e.g. C sin 2φ + L1 sin 4φ + L2 cos 4φ + D), with parameter uncertainties? Benchmark: Ganichev & Prettl, J. Phys.: Condens. Matter 15, R935 (2003) (record verified; content not opened: unverified judgement). The same fit is used by ref. [8] (C-001, opened). | ad hoc | Figs. 2d, 3c |
| P-25 | Is a helicity-dependent photocurrent that reverses with P shown to need the magnetic order, e.g. by its absence in a film without a cycloid or above T_N, given that the polar lattice alone allows photovoltaic and gyrotropic responses that follow P? Benchmarks: Choi et al., Science 324, 63 (2009); Yang et al., Nat. Nanotechnol. 5, 143 (2010) (records verified; content not opened: unverified judgement). The NiI2 CPGE work [8] shows the helicity jump vanishes at the transition (C-001, opened). | ad hoc | pp. 4-5, Figs. 2-3 |
| P-26 | Does the CPGE current direction follow a symmetry derivation of the p-wave spin texture (odd along q), as in ref. [8], and is a competing lattice-symmetry prediction written down? Benchmark: C-001 (opened). | ad hoc | p. 4 |
| P-27 | Is the SNVM map quantitative: field units, noise, NV-to-sample distance against the 63-nm cycloid wavelength (the signal falls by ≈ e^(−2πd/λ) ≈ 1 % at d = 48 nm), and a stated way to extract wavelength and q? Benchmark: Gross et al., Nature 549, 252 (2017) (record verified; content not opened: unverified judgement). | ad hoc | Figs. 2b, 3a; Methods p. 12 |
| P-28 | Is the handedness of the cycloid measured, or assigned from P? Benchmark: Gross et al. 2017 (as P-27, unverified judgement). | ad hoc | pp. 3-5, Fig. 2b caption |
| P-29 | Are the DFT inputs that decide band positions and spin splitting stated (functional, Hubbard U on Fe, Fe moment, parent magnetic order, structure, q used), with a gap? Benchmark: Neaton et al., Phys. Rev. B 71, 014113 (2005) (record verified; content not opened: unverified judgement). | ad hoc | Methods p. 11; Fig. 1e |
| P-30 | Does the computed spin splitting scale with the noncollinearity as the theory cited for Eq. (1) says (∆ ∝ sin of the relative angle), and is it shown for the physical small q? Benchmark: C-003, ref. [39] (opened). | ad hoc | Eq. (1); Fig. 1c-f |
| P-31 | Is the cycloid wavelength used or observed consistent with the known ≈ 62-64 nm? Benchmarks: Lebeugle et al., Phys. Rev. Lett. 100, 227602 (2008) and Sando et al., Nat. Mater. 12, 641 (2013) (records verified; content not opened: unverified judgement). | ad hoc | p. 2 (q), Fig. 2b |
| P-32 | Is the ferroelectric switching documented where the claim is made: P–E or PFM before/after poling, coercive field, field in the film (electrode gap), leakage? Benchmark: Choi et al. 2009 (as P-25, unverified judgement). | ad hoc | Fig. 3; p. 4-5 |
| P-33 | Is the link from the DFT bands to the optical transition at 3.06 eV (405 nm) made: matrix elements or a calculated CPGE tensor, band gap? Benchmark: none beyond the logic of the argument (matter of logic). | ad hoc | pp. 2-5 |

## Part B: Reference triage

Record check done with `verify_citations.py` on the 14 references that have an arXiv id or DOI (results below) plus the Phase 4 reads. For references 1, 4-7, 11-22, 27, 30-32, 34-38, 40, 42 the record was not checked (no identifier given, or no match for the identifier I supplied).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Song et al., Electrical switching of a p-wave magnet, Nature 642, 64 (2025) | Comparison/benchmark and basis of the CPGE method; supports "previous p-wave magnets" statement | Abstract; p. 2 | matches the arXiv version (arXiv:2504.21086, titled "Electrical switching of an unconventional odd parity magnet"); the Nature record itself not looked up | none found | high |
| [2] Hellenes et al., p-wave magnets | Theoretical basis for C2⊥T constraint | p. 2-3 | matches arXiv:2309.01607 (arXiv year 2023, cited as 2024 = v3 date) | none found | high |
| [24] Elcoro et al., spin point group classification | Theoretical basis (same constraint) | p. 2-3 | matches arXiv:2606.19254 | none found | high |
| [39] Mitscherling et al., Microscopic origin of p-wave magnetism | Basis of Eq. (1) | p. 3 | matches arXiv:2603.09736 | none found | high |
| [25], [26], [27] Bhattacharjee 2014; Meisenheimer 2024; Pal 2026 | Support for "chirality tightly locked to P" | p. 4 | [25] matches (Crossref); [26] DOI not found with the one I tried (located in Phase 7: doi:10.1038/s41467-024-47232-5); [27] located in Phase 7 (doi:10.1002/adfm.77954) | none found for [25] | high (sole support for chirality–P link, headline 7) |
| [30] Huang et al., Nat. Mater. 23, 898 (2024) | Support for P reversal flipping chirality | p. 2 | not checked (no identifier given) | not checked | medium |
| [10] Priessnitz et al., Ferroelectric p-wave magnets | Cited in abstract for "route toward voltage-controlled spintronic devices" | Abstract | matches arXiv:2603.19107 | none found | medium |
| [9] Yamada et al., Gd3Ru4Al12 p-wave magnet | Comparison (ordering temperature) | Abstract/p. 1-2 | matches arXiv:2502.10386 (cited as Nature 646) | none found | medium |
| [28] Wang et al., Electric field switching of altermagnetic spin-splitting in multiferroic skyrmions | Cited among 25-29 for BFO electric-field control | p. 2 | matches arXiv:2601.06738 | none found | high (prior CPGE measurement on BFO; found relevant in Phase 3) |
| [29] Husain et al., is BiFeO3 an altermagnet? | same list | p. 2 | matches arXiv:2601.04578 | none found | low |
| [41], [42] Kurz 2004; Heide 2009 | Basis of generalized Bloch method | Methods | [41] matches (Crossref); [42] not checked | none found | medium |
| [40] FLEUR (Zenodo) | Code | Methods | not checked | not checked | low |
| [1], [3]-[7], [11]-[23], [31]-[38] | Background | Intro | [3] matches; [23] mismatch (see below); the rest not checked | none found | low |

Background references with a record problem: **[23]** is cited as "Jungwirth, T. et al. From superfluid 3He to altermagnets, arXiv preprint 2411.00717 (2025)", but arXiv:2411.00717 is titled "Altermagnetism: an unconventional spin-ordered phase of matter" (2024); this is the same work as ref. [22] (Newton). No arXiv record titled "From superfluid 3He to altermagnets" came up in a title search. [2]'s year differs from the arXiv first-version year (2023); this is a version-date convention, not an error.

### Incomplete or placeholder citations

None. Eq. (1) cites [39]; "[40]" (FLEUR) is a Zenodo citation without a DOI.

### Relevant work not cited that a reader would expect

- The BFO photovoltaic literature: a ferroelectric diode and photovoltaic effect in BiFeO3 that switches sign with polarization (Choi et al., Science 324, 63 (2009)) and above-bandgap photovoltage in BFO (Yang et al., Nat. Nanotechnol. 5, 143 (2010)). These records are verified; I did not open the papers, so they are used only as pointers to where the non-magnetic photocurrent baseline is documented (unverified judgement).
- The paper cites ref. [28] only in a list (25-29), without using its CPGE result on the BFO cycloid, which bears directly on Figs. 2-3 (found in Phase 3).
