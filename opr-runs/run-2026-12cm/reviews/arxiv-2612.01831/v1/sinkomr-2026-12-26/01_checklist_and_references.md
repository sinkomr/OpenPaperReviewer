# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: nc-AFM Δf(z) height measurement, STS of an adlayer on a metal, field-emission resonance spectroscopy (FERS), DFT (LDOS, potential). Ad hoc items are written for all four. No user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and SI available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties with a stated meaning? | C-UNCERTAINTY | §2.1, 2.4 |
| P-3 | Are calibration and derived-quantity uncertainties carried through? | C-UNCERTAINTY | FERS, STS |
| P-4 | Is there a comparison in which each claimed effect should be absent (clean Pt, missing row)? | C-CONTROLS | Figs. 3–5 |
| P-5 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | §2.2–2.4 |
| P-6 | Are processing steps (normalization, filtering, peak choice) described and robust? | C-PROCESSING | Figs. 3–5 |
| P-7 | Does evidence scale with the tier of the claim, with independent methods? | C-EVIDENCE | §2.3 |
| P-8 | Do abstract and conclusion match results? | C-EVIDENCE | abstract, §3 |
| P-9 | Are values, captions and cross-references consistent? | C-CONSISTENCY | whole paper |
| P-10 | Can quoted numbers be recomputed from what is shown? | C-CONSISTENCY | Fig. 5 |
| P-11 | Is the number of spectra, tips and preparations behind each value stated? | C-STATISTICS | §4 |
| P-12 | Δf(z) height: is dependence on tip chemistry and atomic site considered? Benchmark: Schulz et al., ACS Nano 12, 5274 (2018), doi:10.1021/acsnano.7b08997 | ad hoc | Fig. 2 |
| P-13 | FERS: is the feedback/field condition compatible with the fitting formula? Benchmarks: Grewal et al., Beilstein J. Nanotechnol. 12, 559 (2021), doi:10.3762/bjnano.12.46; Schulz et al., PRB 89, 235429 (2014), doi:10.1103/PhysRevB.89.235429 | ad hoc | §2.4, Fig. 5 |
| P-14 | STS assignment: are reference spectra recorded on the substrate in the same window, and stabilization conditions comparable? (no verified benchmark: unverified judgement) | ad hoc | Figs. 3, 4 |
| P-15 | DFT vs STS: is the computed quantity the one the tip senses, and is the orbital character shown? Benchmark for Tersoff–Hamann simulation practice: Schulz et al. 2014, doi:10.1103/PhysRevB.89.235429 | ad hoc | Fig. 4b |

No core card was dropped. Human-subject items (blinding, randomization) in C-CONTROLS are not applicable.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on identifiers supplied by the reviewer (the paper gives none). "Matches" means first author and year agree.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 39 Thaler 2020 PRResearch | PES work function, ARPES bonding state, prior DFT, B not hybridized | §1, 2.3, 2.4, Fig. 4 | matches | none reported | high |
| 25 Steiner 2019 ACS Nano | structure, DFT corrugation 0.10 nm, computational settings | §1, 2.1, 4 | matches (10.1021/acsnano.9b02377) | none reported | high |
| 61 Armbrust 2017 Sci. Rep. | theoretical basis for interface-resonance shifts | §2.2, 2.3 | matches | none reported | high |
| 37 Schulz 2014 PRB | Ir(111) modulation 400 meV; CB-onset method; potential approach | §2.2, 2.4 | matches | none reported | high |
| 32 Grewal 2021 BJNANO | Cu(111) corrugation and modulation values | §2.1, 2.4 | matches | none reported | high |
| 24 Auwärter 2019 SSR | push-back; surface-state behaviour in other systems | §1, 2.2 | matches | none reported | medium |
| 36 Farwick zum Hagen 2016 | Ir(111) corrugation 0.15 nm | §2.1, 2.4 | matches | none reported | medium |
| 30 Preobrajenski 2005 | Cu, Ni work-function reductions | §1 | matches | none reported | medium |
| 47 Garnica 2016 | DFT surface-state shift h-BN/Ag(111) | §2.2 | matches | none reported | medium |
| 28 Schwarz 2017 | Cu(111) height and corrugation | §1, 2.1, 2.4 | matches | none reported | medium |

Background, low priority: refs 1–23, 26, 27, 29, 31, 33–35, 38, 40–46, 48–58, 60, 62–82. Of those looked up, 27, 31, 33, 35, 38 and 57 match their records; the rest were not checked. Ref 59 (surface-state ARPES on clean Pt) and ref 76 were not found under the identifiers tried, which were the reviewer's guesses, so this says nothing about the references themselves; they are treated as not checked.

Incomplete or placeholder citations: none found. Uncited relevant work: none that can be named with a verified source.
