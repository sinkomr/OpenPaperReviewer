# 01 Checklist and reference triage

Written in the main agent (no sub-agent): the paper is short and the card set small.

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose `applies_when` matches:
- `references/checklists/physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): flux and vapour-transport growth; claims about representative crystals.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): SC-XRD lattice parameters and refinements.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): HAADF-STEM and SAED lattice parameters.
- `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` (T-ANALYTICAL-EM): EDX listed as the compositional analysis.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistivity, MR, Hall, carrier density.
- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID χ(T), M(B).
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): comparison of one crystal per growth method; a second Sb-flux crystal.

Techniques used with no card: focused-ion-beam device fabrication for transport (partly covered by T-ELECTRON-MICROSCOPY item 1 and T-TRANSPORT item 2); Laue orientation (no claim rests on shown data). No ad hoc items were written: no headline claim rests on these alone.

Not selected: CL-EXOTIC-GROUND-STATES (the paper claims no new ground state; altermagnetism is taken from the literature), T-COMPOSITION-ANALYSIS (no ICP/EPMA etc.), T-QUANTUM-TRANSPORT, T-CRYOGENICS-THERMOMETRY (no claim rests on temperatures below 4 K beyond the 1.8 K base point), T-MODEL-FITTING (only a single-band slope is used; covered by T-TRANSPORT item 4).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the figures and tables available, and is it said where? | C-AVAILABILITY 1 | All figures; no statement |
| P-2 | Is the analysis (symmetrization, R_H extraction, RRR) described well enough to redo? | C-AVAILABILITY 2 | Methods, Eq. 1, Table III |
| P-3 | Does each quantity have the same value wherever it appears (RRR, MR, temperatures, field directions, adjectives such as "slightly")? | C-CONSISTENCY 1 | Abstract, Intro, Table I, Fig. 4, text |
| P-4 | Can the derived numbers (lattice-parameter spreads, RRR, n_H) be recomputed from what is given? | C-CONSISTENCY 2 | III.A, Table I, Fig. 4, Table III |
| P-5 | Does each figure show what the text says (Hall polarity at all temperatures, nonlinearity ranking, "weak" M(B) deviation, missing curves)? | C-CONSISTENCY 3 | Figs. 3, 5, 6 |
| P-6 | Where panels are said to be separate samples, are they distinct data? | C-CONSISTENCY 4 | Figs. 3–6 (checked visually) |
| P-7 | Is there a comparison in which the growth-method effect should be absent, e.g. several crystals from the same method? | C-CONTROLS 1 | III.C, Fig. 7 |
| P-8 | Are ordinary alternatives to "stronger carrier scattering" and "growth-dependent anisotropy" (geometric error, FIB damage, inclusions, misorientation) tested by measurement? | C-CONTROLS 3 | III.C |
| P-9 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-10 | Does each conclusion in the abstract and conclusion match a result, stated no more strongly ("establish the reproducibility")? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-11 | Is each processing step from raw data to plotted result described (symmetrization, field-sweep segments, background subtraction in magnetometry, STEM filtering)? | C-PROCESSING 1 | Methods |
| P-12 | Do features survive reasonable processing choices (e.g. R_H fit window at 300 K)? | C-PROCESSING 3 | Table III |
| P-13 | Is the number of independent samples per growth method stated, and what counts as one? | C-STATISTICS 1 | All comparisons |
| P-14 | Are the between-method differences given with sizes and uncertainties, not only described? | C-STATISTICS 2 | RRR, MR, n_H |
| P-15 | Are the choices of which crystal to show as representative disclosed? | C-STATISTICS 3 | "most samples exhibit behavior similar" |
| P-16 | Does each reported quantity carry an uncertainty, including geometric factors propagated into ρ and n_H? | C-UNCERTAINTY 1, 2 | Figs. 4–6, Table III |
| P-17 | Are growth conditions fully reported (crucible material, Bi-flux profile and decanting temperature, CVT crystal size)? | T-CRYSTAL-GROWTH 1 | Methods |
| P-18 | Were competing phases (CrSb2, Cr-rich phases, Bi, Sb inclusions) checked for in the product? | T-CRYSTAL-GROWTH 3, 4 | Methods, III.B |
| P-19 | Was the composition of the grown crystals measured, including Bi or I uptake? | T-CRYSTAL-GROWTH 5; T-ANALYTICAL-EM 3 | EDX (not shown) |
| P-20 | Is each measured specimen shown to be a single grain, correctly oriented? | T-CRYSTAL-GROWTH 7 | Laue (not shown), transport bars |
| P-21 | Is it stated which crystal and batch each figure used, and were structural checks on the same crystals as transport? | T-CRYSTAL-GROWTH 8 | All |
| P-22 | Are the small lattice-parameter differences reliable: same temperature, calibrated cell, uncertainties beyond refinement e.s.d.s? | T-XRD 4 | III.A, Table I |
| P-23 | Is the structural refinement shown to be plausible beyond R indices (occupancies refined? displacement parameters sensible)? | T-XRD 6 | Tables I, II, IV–XI |
| P-24 | Is phase purity or absence of second phases claimed, and with what detection limit? | T-XRD 2 | III.A |
| P-25 | Are FIB lamella preparation effects and STEM processing addressed for the lattice parameters and images? | T-ELECTRON-MICROSCOPY 1, 3 | III.A, Fig. 2 |
| P-26 | Is the SAED calibration and the area contributing to each pattern stated; are "additional diffraction features" explained? | T-ELECTRON-MICROSCOPY 4 | Fig. 2(d, f, h) |
| P-27 | Is the terminal configuration stated and are contacts ohmic? | T-TRANSPORT 1 | Methods |
| P-28 | How were dimensions measured and does the bar geometry satisfy ρ = R A/l, including the FIB device and the CVT ρzz bar? | T-TRANSPORT 2 | Methods, Fig. 4, Fig. 8 |
| P-29 | How were Hall offsets removed, and is the raw transverse signal shown? | T-TRANSPORT 3 | Eq. 1, Fig. 6 |
| P-30 | Is the single-carrier model for n_H justified at 300 K and its limits stated? | T-TRANSPORT 4 | Table III |
| P-31 | Is current flow uniform, and is the result independent of contact pairs (relevant to anisotropy comparisons)? | T-TRANSPORT 5 | Fig. 4 |
| P-32 | Is the 2 mA excitation shown not to heat the FIB microdevice? | T-TRANSPORT 6 | Bi-flux device |
| P-33 | Are sample mass, orientation and moment-to-χ conversion stated? | T-MAGNETOMETRY 1, 5 | Fig. 3 |
| P-34 | Are holder and varnish backgrounds compared with the small sample signals (~10^-4 µB/F.U.)? | T-MAGNETOMETRY 2, 4 | Fig. 3 |
| P-35 | Was magnetic contamination (impurity phase, flux residue, razor-blade cleaning) excluded as the source of the Bi-flux low-T contribution? | T-MAGNETOMETRY 3 | III.B |
| P-36 | How many crystals per method were made and measured, and is the shown one typical or best? | T-REPRODUCIBILITY 1 | III.C, Fig. 7 |
| P-37 | Are replicate results from independent growth runs? | T-REPRODUCIBILITY 2 | Whole paper |
| P-38 | Is the spread between samples related to measured properties (composition, lattice parameter, defects) of the same crystals? | T-REPRODUCIBILITY 3 | III.A vs III.C |
| P-39 | When comparing MR and Hall with other laboratories [28–31], are differences compared with inter-lab spread and stated conditions? | T-REPRODUCIBILITY 6 | III.C |

Dropped items: C-CONTROLS 2 (blinding is not standard for this kind of materials characterization and nothing depends on it); C-PROCESSING 2 (raw data: covered in P-1); C-STATISTICS 4 (no repeated measurements to compare); C-UNCERTAINTY 3 (instrument calibration: standard commercial PPMS/MPMS, no claim near its limits); C-EVIDENCE 1 and 4 (no tier-3 claim, no value beyond established limits); T-CRYSTAL-GROWTH 2, 6 (no solid-state reaction; homogeneity not claimed beyond what P-19 covers); T-XRD 1, 3, 5, 7, 8 (single-crystal data; no powder phase analysis, size, phase fractions or films); T-ELECTRON-MICROSCOPY 2, 5, 6 (no claim on dose-sensitive features, statistics of particles, or SEM morphology dimensions); T-ANALYTICAL-EM 1, 2, 4–8 (no EDX data shown to assess); T-MAGNETOMETRY 6, 7 (no absolute-χ or fitted quantity claim); T-REPRODUCIBILITY 4, 5, 7 (growth details covered by P-17; no ageing claim; no round robin).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 36 references (DOIs found by Crossref bibliographic search in this run where the paper gave none). Result: 34 matches, 1 mismatch (ref 22, a Crossref record with author "Anonymous" at doi:10.1103/213x-lynx; a second Crossref record, doi:10.1103/physrevb.111.174451, has authors Zhang, Ni, Chen, Cao and matches), 1 not found (ref 16). Refs 32 (software) and 38 (1946 monograph) not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Rai et al., Adv. Sci. 12, 2502226 (2025) | Main outside support and comparison for the direction-dependent Hall polarity and its goniopolar interpretation | III.C p. 9 (twice) | matches (doi:10.1002/advs.202502226) | none found | high |
| [28] Bai et al., APL 126 (2025) | Comparison for MR magnitude; "characteristic antiferromagnetic response" of χ | III.B p. 5; III.C p. 7 | matches (doi:10.1063/5.0240434) | none found | high |
| [29] Urata et al., arXiv:2403.19233 | Comparison for MR magnitude; basis of "multicarrier conduction previously established" | III.C p. 7 | matches | none | high |
| [30] Peng et al., PRB 111, 144402 (2025) | Comparison: "magnetotransport behavior analyzed theoretically" | III.C p. 7–8 | matches | Crossref lists a "correction" update whose DOI is the article's own DOI; no separate notice found | medium |
| [20] Li et al., PRB 112, L100401 (2025) | Prior Bi- and Sn-flux growth; needle crystals | Intro p. 1 | matches (doi:10.1103/7f46-nhcg) | none found | medium |
| [37] Yuan et al., Dalton Trans. 49, 17605 (2020) | Neutron moment direction along c; relevant to thermal expansion of c (Q-1) | III.B p. 5 | matches (doi:10.1039/d0dt03277h) | none found | medium |
| [35] Snow, Phys. Rev. 85, 365 (1952) | TN ~700 K from neutron diffraction | III.B | matches | none | low |
| [36] Takei et al., Phys. Rev. 129, 2008 (1963) | TN ~700 K | III.B | matches | none | low |
| [18] Regus et al., J. Solid State Chem. 196, 100 (2012) | Cited for TN ~700 K | Intro p. 1 | matches | none | low (a thin-film crystallization study; whether it reports TN is not checked) |
| [38] Haraldsen et al., 1946 monograph | TN ~700 K | III.C p. 7 | not checked (no identifier) | — | low |
| [25], [26], [27] | Prior Sb-flux and CVT growth routes | Intro | match | none | low |
| [33], [34] | SC-XRD software methods | Methods | match ([33] title missing in the paper's reference) | none | low |

Background, low priority, all others ([1]–[15], [17], [19], [21]–[24], [32]): records match except [16], whose printed DOI "10.1038/s41567-024 02409-y" (read as 10.1038/s41567-024-02409-y) is not in the Crossref registry, and a Crossref title search for its title found no matching Nature Physics record; [22], whose first Crossref record has a placeholder author while a second record matches; [4] carries a correction (doi:10.1038/s41928-022-00907-7); [13] carries a Crossref "correction" entry pointing to its own DOI.

### Incomplete citations

- [33]: the title is replaced by the journal name ("Journal of applied crystallography"); the Crossref record title is "Comparison of silver and molybdenum microfocus X-ray sources for single-crystal structure determination".
- [34] is SHELXT (structure solution); the refinement software (usually SHELXL) is not cited.
- [16]: identifier malformed and unresolvable.
- [21], [28]: volume given without page or article number.
- "Figure 8" and "Fig. 7 of the Appendix" are present; no "[ref]" placeholders.

### Relevant work not cited

None named. The paper cites the main recent CrSb transport works the review relies on ([28]–[31]); no specific uncited source was identified that a reader would expect for the comparison.
