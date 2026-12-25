# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: IBS film growth with EDX; θ-2θ and tilted XRD; STEM-HAADF and SAED; AFM; lateral transport; R/T optical spectroscopy; temperature-dependent junction I-V under filtered Xe light; DFT. Ad hoc items are written for XRD strain, SAED ordering, transport, optics and photovoltaics. None for AFM, growth or DFT (no headline depends on their detail).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p39 |
| P-2 | Does each quantity carry an uncertainty, carried into derived values? | C-UNCERTAINTY | Tables I-V, Figs 6, 8, 12 |
| P-3 | Are instruments and calibrations described? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a control in which the claimed effect should be absent (dark, bare substrate junction, disordered film)? | C-CONTROLS | Sec. III.E, V |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. III.C, III.E, V |
| P-6 | Are processing steps (satellite fits, background, Ea derivation, Gaussian decomposition) described and robust? | C-PROCESSING | Figs 6, 8, 9 |
| P-7 | Do conclusions match results, with independent lines of evidence? | C-EVIDENCE | abstract, V, VI |
| P-8 | Are samples and values the same everywhere; do recomputed numbers agree? | C-CONSISTENCY | throughout |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs 7, 8, 11, 12 |
| P-10 | Is the number of films and junctions stated, and repeatability shown? | C-STATISTICS | Sec. II |
| P-11 | XRD strain: are lattice-parameter uncertainties smaller than the strain being claimed? (JCGM 100:2008 for stating uncertainty; the resolution criterion is the reviewer's judgement) | ad hoc | Tables II, IV |
| P-12 | SAED ordering: are superlattice wavevector, indexing and scale reported, with temperature dependence above the noise? (unverified judgement) | ad hoc | Figs 5, 6 |
| P-13 | Junction photovoltaics: does the dark I-V pass through the origin, and are scan rate, direction and illumination power stated? (unverified judgement) | ad hoc | Figs 10-12 |
| P-14 | Is Uoc(T) compared with what an ordinary diode with thermally activated saturation current would give? (unverified judgement) | ad hoc | Fig 12 |
| P-15 | Absorption from R and T: is the formula the established one? (benchmark Look and Leach 2016) | ad hoc | p23 |

Dropped: expectation/blinding item of C-CONTROLS (not meaningful for these measurements); image-duplication item of C-CONSISTENCY (no panels presented as repeats were seen).

## Part B: Reference triage

Record checks were run with verify_citations.py on references with a DOI found by title search.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 | source of Tco values of single crystals, transport comparison | p2-3, 17-22, 28 | matches (DOI lookup) | none found | high |
| 6 | sole support that order controls Uoc; n=1 Tc and Uoc onset | p2, 21, 26, 28, 33 | matches | none found | high |
| 26 | stacking faults and order in n=1 films | p12, 15, 18, 22 | matches | none found | high |
| 27 | source of n=1 film lattice and transport data | p14-21, 32 | matches | none found | high |
| 40 | onset of Uoc in Pr0.5Ca0.5MnO3 | p28 | matches; title not printed differently | none found | medium |
| 36 | basis of absorption formula | p23 | lookup failed (rate limit); found by title search and OpenAlex | none found | medium |
| 45 | strain suppresses CMR | p32 | matches | none found | medium |
| 30 | point defects suppress order in manganites | p18 | matches | none found | low |
| 29 | order far above Tc; single-crystal comparison | p17, 28, 33 | matches (no title printed) | none found | medium |
| 15 | cation order; single-crystal satellites | p8, 17, 30 | matches; identifier printed with a stray "/24452" | none found | medium |
| 11 | 370 K transition | p17, 33 | matches | none found | medium |
| 25 | fault tendency increases with n | p12 | matches | none found | low |
| 7 | bulk lattice parameters | p10, 29 | matches | none found | high |
| 38 | Uoc dependence; A peak does not contribute | p24, 27 | matches | none found | low |
| 3 | Tco of Pr0.5Ca1.5MnO4 | p2 | matches | none found | medium |
| 1 | Tco of PCMO; Uoc onset correlation | p2 | matches | none found | low |

Other references (2, 5, 8-10, 12-14, 16-24, 28, 31-35, 37, 39, 41-44) are background or method, low priority; records not all checked. Ref 21 and ref 43 are the same work listed twice. Table IV cites [21] for the bulk Pr0.5Ca1.5MnO4 parameters while its header cites [28].

Incomplete citations: all supplementary pointers print as "S.??"; ref 29 has no title.
