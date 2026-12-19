# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: Laue and Bragg–Brentano XRD, single-crystal XRD, SEM-EDX, relaxation calorimetry with a Debye reference and entropy integration, DC magnetometry with Curie–Weiss analysis, in-plane resistivity, magnetoresistance, Hall effect with an ordinary/anomalous decomposition, weak-(anti)localisation interpretation, and the symmetry criteria for altermagnetism. Ad hoc items below cover the ones the headline depends on: the altermagnet criteria, the heat-capacity/entropy analysis, the Curie–Weiss analysis, and the magnetotransport interpretation. XRD/EDX get no ad hoc items because the core cards and the claims cover them.

Core-card items dropped as not applicable: C-CONTROLS 2 (randomisation and blinding: a physical-property measurement on a few crystals has no allocation to arms) and C-STATISTICS 2 (effect sizes against significance thresholds: the paper tests no hypothesis by a significance test).

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis described precisely enough to repeat (Debye fit, entropy integral, Hall decomposition, symmetrisation)? | C-AVAILABILITY 2 | Sec. III C, E |
| P-3 | Does each headline quantity (TN, θD, Smag, μeff, θCW, nH, μH, ρAHE) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Sec. III C–E |
| P-4 | Are uncertainties carried into derived quantities (Smag, μeff, impurity fraction, n, μ)? | C-UNCERTAINTY 2 | Sec. III C–E |
| P-5 | Are calibrations, masses, addenda (grease), sample dimensions and contact geometry described? | C-UNCERTAINTY 3 | Methods, Sec. III C, E |
| P-6 | Is there a comparison in which the claimed effect is absent or tested: second crystal, other field orientation for MR/Hall, non-magnetic or Cr1/3 reference? | C-CONTROLS 1 | Sec. III D, E |
| P-7 | Is each ordinary alternative to the headline interpretations (intergrowths, WL/WAL, AFM nature) tested by a measurement and not only argued? | C-CONTROLS 3 | Sec. III D, E; Summary |
| P-8 | Is each step from raw data to plotted/quoted result described (symmetrisation, Debye subtraction, R0 fit, AHE subtraction)? | C-PROCESSING 1 | Sec. III C, E |
| P-9 | Are unprocessed data (raw ρxx, ρxy, Cp before subtraction) shown or available? | C-PROCESSING 2 | Sec. III C, E |
| P-10 | Do the features a claim rests on (Cp anomaly, AHE sign change, nH dip, MR cusps) survive reasonable processing changes? | C-PROCESSING 3 | Fig. 2, Fig. 5 |
| P-11 | Is the evidence for each tier-3-like claim (quantum diffusive transport, intergrowth origin, platform for altermagnetism) stronger than for a routine result? | C-EVIDENCE 1 | Abstract; Summary |
| P-12 | Does more than one independent measurement support each headline claim (AFM order, intergrowths, QDT)? | C-EVIDENCE 2 | whole paper |
| P-13 | Does each conclusion and abstract sentence trace to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Summary |
| P-14 | Does any quoted value lie beyond an established limit (θD, entropy, RRR, μeff)? | C-EVIDENCE 4 | Sec. III C–E |
| P-15 | Are the same samples, formula unit, ranges and values used everywhere (wavelength, f.u., ranges, 110 K MR description)? | C-CONSISTENCY 1 | Methods vs Table I, Figs. 3–5, text |
| P-16 | Can the quoted numbers be recomputed (density, V, Dulong–Petit, R ln(2S+1), μ, impurity fraction)? | C-CONSISTENCY 2 | Tables I–III, Sec. III C–E |
| P-17 | Does each figure show what the text says (Fig. 1 panel letters; Fig. 5d vs text)? | C-CONSISTENCY 3 | Figs. 1, 5 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY 4 | Fig. 5c vs 5d; Fig. 3b vs 3c |
| P-19 | Is the number of independent samples behind each result stated, with the unit of replication? | C-STATISTICS 1 | all figures |
| P-20 | Are exclusions, representative-curve choices and fit ranges disclosed? | C-STATISTICS 3 | Sec. III C–E |
| P-21 | Is the scatter what the measurement should give (Cp ripple, MR noise at 110–130 K)? | C-STATISTICS 4 | Fig. 2 inset, Fig. 5d |
| P-22 | Does the paper establish, or take from a measurement, a collinear magnetic structure in which the two spin sublattices are related by a symmetry that is neither inversion nor a lattice translation? | ad hoc; benchmark C-004 (Spaldin et al., arXiv:2602.17181, read in Phase 4) | Abstract; Sec. III B |
| P-23 | Is the magnetic order of this compound measured (neutron or equivalent), and what order does the cited prediction assume? Can the order be inferred from a related compound? | ad hoc; benchmarks C-001 (Guo et al.) and C-002 (Xie et al.) | Intro p. 3; Sec. III C, D |
| P-24 | Is the lattice reference for Cmag constrained over the range integrated, and is the entropy given an uncertainty that includes the reference and the mass error? | ad hoc; benchmark: standard calorimetry practice (unverified judgement, no source opened) | Sec. III C |
| P-25 | Is a small Cp anomaly shown against the point-to-point scatter, with a background fitted across it? | ad hoc; benchmark C-002 (Xie et al. show the same transition in the Ta analogue) | Fig. 2 inset |
| P-26 | Are Curie–Weiss parameters tested against the fit range and a physically plausible χ0? | ad hoc; benchmark: standard magnetometry practice (unverified judgement) | Table III |
| P-27 | Is weak localisation versus antilocalisation assigned from the sign and zero-field line shape of the MR, with a model fit (HLN) and the T-dependence of the coherence field? | ad hoc; benchmark C-005 (Liu et al. PRL 108, 036805, the paper's own [74]) | Fig. 5c, d; Summary |
| P-28 | Are the quantum-diffusive field scale and size consistent with the carrier density and mean free path of a 3D metal? Is a T-independent cusp field compatible with a coherence-length origin? | ad hoc; benchmark: derivation in Phase 3 (unverified judgement) | Fig. 5d |
| P-29 | Is the Hall decomposition robust when M(H) is linear in an antiferromagnetic matrix (R0 from 8–9 T absorbs any ρxx²M term)? Is a two-band alternative tested? | ad hoc; benchmark: the paper's own [77] (not opened, unverified judgement) | Sec. III E, Fig. 5f–i |
| P-30 | Is the transition at 141 K shown to be magnetic and antiferromagnetic by a probe sensitive to order (neutron, high-field χ along the easy axis, μSR), not only by transport and calorimetry? | ad hoc; benchmark C-002 (Xie et al. use neutron diffraction plus Cp) | Sec. III C–E |

## Part B: Reference triage

References whose bibliographic record was looked up: all 79, by Crossref (title, first author, year; the paper gives no DOIs) and, for the eight with an identifier worth a formal check ([11], [22], [31], [38], [39], [40], [56], [74]), by `verify_citations.py` (all eight match; no correction or retraction was reported on them). Notices were checked only for those eight.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [22] Guo et al. 2023 | theoretical basis of the altermagnet candidacy; source of "spin splitting without SOC" | p. 3; Abstract (implicitly) | matches | high |
| [56] Xie et al. 2025 | comparison/benchmark for Cp, RRR, θCW, AHE, intergrowths (cited seven times) | pp. 10, 11–12, 14, 17 | matches | high |
| [40] Van Laar et al. 1971 | basis of the structure; "all prior investigations on polycrystalline specimens" | pp. 3, 6 | matches (not openable here) | high |
| [39] Regmi et al. 2025 | motivation: "clear evidence of altermagnetic band splitting ... DFT calculations and ARPES" | p. 3 | matches | high |
| [38] Spaldin et al. 2026 | "altermagnetism ... the default behavior in antiferromagnets" | p. 2 | matches (arXiv preprint; the record also shows a 2026 journal version) | medium |
| [74] Liu et al. 2012 | basis of the WL/WAL interpretation | p. 16 | matches | high |
| [72] Mitra et al. 2019 | cited for "disordered metals" quantum diffusive transport and for WAL | pp. 16, 18 | matches | high |
| [44] Hall et al. 2022 | source of Cr1/3NbS2 χ(T) and magnitude for the intergrowth argument | pp. 6, 11 | matches | medium (comparison data are in the unsupplied Supplement) |
| [54] Cao et al. 2020 | Cr1/3NbS2 TC range 111–127 K | p. 11 | matches | medium |
| [55] An et al. 2023 | "γ consistent with reports" | p. 9 | matches | low (comparison not tested here) |
| [57], [58] | disorder suppresses TC | p. 11 | [57] matches; [58] not checked (rate-limited) | low |
| [59], [60], [61], [62] | A-type AFM with θCW > 0 precedents | p. 12 | [59], [61], [62] match; [60] **not found by lookup** (the Crossref top hit is Koehler & Wollan, J. Phys. Chem. Solids 1957, a different paper) | low |
| [63]–[65] | other families with positive θCW; "weak FM like α-MnTe" | p. 12–13 | match | low |
| [66] Rao & Wallace 1970 | spin-disorder scattering suppression at TN | p. 13 | matches | low |
| [67]–[70] | RRR values of related compounds | p. 14 | match ([39] separately: RRR = 2.3 stated in its text) | low |
| [71] Pippard | quadratic MR "multi-carrier" | p. 16 | book, not checked | low |
| [73] Neumaier 2007; [75] Altshuler 1985 | WL in (Ga,Mn)As; electron interactions in disordered conductors | p. 16 | match | medium |
| [76]–[79] | Hall and anomalous Hall background | p. 16–17 | match | low |
| [4], [2], [3], [5]–[10], [12]–[21], [23]–[37] | altermagnet background | Intro | all match except [18] and [31]: [18] not checked (rate-limited); [31] matches by `verify_citations.py` | low |
| [1], [41], [43], [47], [49]–[53] | background and software | | match | low |
| [42] CrysAlisPro, [48] Lévy book, [46] Supplemental Material | software, book, supplement | | not checked ([46] is a placeholder: "[URL will be inserted by publisher]") | low |

Background references with a record that does not match or cannot be found: [60] only. No reference carries a notice in the lookups made.

Incomplete or placeholder citations:
- [46] Supplemental Material: "[URL will be inserted by publisher]"; none of its content is available.
- p. 10: "Cr1/3TaS2 [56]": [56] reports Cr1/4TaS2 (see Phase 4).
- p. 3: "[39]" is cited for ARPES evidence that [39] does not contain (see Phase 4).
- pp. 16, 18: "[72]" is cited for quantum diffusive transport/weak antilocalisation in disordered metals; the paper it points to is about linear-to-quadratic MR in TmB4 (see Phase 4).
- p. 12 "Cr1/4XS2" (X undefined).

Relevant work not cited: none that I can name from a source opened in this run. (The review notes only that the paper does not cite any neutron measurement of the magnetic structure of Cr1/4NbS2; whether one exists is not established here.)

Reading list for Phase 4: [22], [56], [40], [39], [38], [74], [72].
