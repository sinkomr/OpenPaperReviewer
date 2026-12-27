# Phase 1: Checklist and reference triage

Phase 1 was done in the main agent (the paper is 5 pages; a card-selector sub-agent was not worth it).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- T-TRANSPORT, `references/checklists/physics/condensed-matter/transport.md` (room-temperature four-point R□, resistivity).
- T-THIN-FILM-GROWTH, `references/checklists/physics/condensed-matter/thin-film-growth.md` (sputtered films; thickness from QCM and XRR; composition from rates; substrate comparison).
- T-XRD, `references/checklists/physics/condensed-matter/xrd.md` (claim of absence of crystalline phases).
- T-COMPOSITION-ANALYSIS, `references/checklists/physics/condensed-matter/composition-analysis.md` (every claim is indexed by a stated composition x; item 1 applies, the method-specific items do not).
- CL-SUPERCONDUCTIVITY, `references/checklists/physics/condensed-matter/superconductivity.md` (Tc values reported from resistance; the material is a known superconductor, so only items on the definition of Tc apply).
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md` (one film per composition/thickness/substrate cell; comparisons with other laboratories).
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md` (XRR three-layer fits; exponential guide in Fig. 1).

Folders whose indexes were read: condensed-matter, methods. Not selected: T-CRYOGENICS-THERMOMETRY (Tc values are 5–8 K, above the card's ≈4 K scope), T-ELECTRON-MICROSCOPY and T-ANALYTICAL-EM (not used), CL-PHASE-TRANSITIONS (superconductivity card covers Tc).

Techniques with no card: XRR is covered by T-THIN-FILM-GROWTH item 2 (benchmark Colombi et al. round robin); the kinetic-inductance estimate from Eq. (3) has no card and gets two `ad hoc` items.

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–4 and Tables I–II available? | C-AVAILABILITY-1 | Whole paper |
| P-2 | Is the analysis (XRR fits, composition from rates, geometric correction factors) described well enough to redo? | C-AVAILABILITY-2 | II.A, II.B, II.D |
| P-3 | Do R□, d, x, Tc and ρ carry uncertainties, and how were they obtained? | C-UNCERTAINTY-1 | Abstract, Tables I–II, Figs. 1, 4 |
| P-4 | Are thickness and composition uncertainties carried into ρ and into the R□ ∝ 1/d and composition trends? | C-UNCERTAINTY-2 | III.B–III.D |
| P-5 | Is the calibration of the QCM, the deposition rates, the four-point probe and the thermometry described? | C-UNCERTAINTY-3 | II.B, II.D |
| P-6 | Is there a control where the effect should be absent (e.g., XRD sensitivity check; bare substrate R□)? | C-CONTROLS-1 | II.C, III.C (Mo film), III.E |
| P-7 | Are ordinary alternatives for the substrate effect (thickness calibration on different substrates, coalescence, cap) tested by measurement? | C-CONTROLS-3 | III.E |
| P-8 | Does more than one independent measurement support each headline claim (amorphousness, thickness)? | C-EVIDENCE-2 | II.B, II.C, III.A |
| P-9 | Does each statement in the abstract and conclusion correspond to a result in the body, stated no more strongly? | C-EVIDENCE-3 | Abstract, IV |
| P-10 | Is each step from raw data to plotted values described (XRR fitting, R□ correction factor, Tc criterion)? | C-PROCESSING-1 | II.B, II.D, Table I |
| P-11 | Are unprocessed data (R–T curves, XRR fits) shown for headline results? | C-PROCESSING-2 | Table I, Fig. 3 |
| P-12 | Does each quantity have the same value wherever it appears (R□ range, ρ range, x of the Tc series, thickness range, sample count)? | C-CONSISTENCY-1 | Abstract, III.C, III.D, IV, Tables I–II, Figs. 1, 4 |
| P-13 | Can derived numbers (ρ from R□·d, Δ, LK, factor of two, ρ 273–478) be recomputed from the given values? | C-CONSISTENCY-2 | III.C, III.D, III.F |
| P-14 | Does each figure show what the text says, with checkable axes and labels (Fig. 1 "exponential guide", Fig. 3 axis, Fig. 4 range)? | C-CONSISTENCY-3 | Figs. 1–4 |
| P-15 | Are the films that enter Fig. 4 and Table II separate or shared, and are they consistent where they overlap? | C-CONSISTENCY-4 | Fig. 4, Table II, Fig. 1 |
| P-16 | Is the number of films per result stated, with what counts as one sample and how selection was done ("well-defined composition and thickness")? | C-STATISTICS-1, C-STATISTICS-3 | II.D, IV |
| P-17 | Are trends and substrate differences judged by effect sizes against uncertainties? | C-STATISTICS-2 | III.C, III.E |
| P-18 | Is the scatter (Fig. 1, Table II) consistent with stated uncertainties? | C-STATISTICS-4 | Fig. 1, Table II |
| P-19 | Which contact configuration and geometric factor convert the measurement to R□; do probe spacing and sample size meet the formula's assumptions; is the conducting-layer thickness (MoSi vs Si cap) known? | T-TRANSPORT-2 | II.D |
| P-20 | Is the four-terminal configuration and the excitation level stated, with ohmic contacts? | T-TRANSPORT-1, T-TRANSPORT-6 | II.D |
| P-21 | Are the growth conditions sufficient to repeat (target–substrate distance, powers, substrate holder, cap thickness, Al2O3 substrate details)? | T-THIN-FILM-GROWTH-1 | II.A, III.E |
| P-22 | Was thickness measured on the reported films, and is XRR shown with fit, model and values? | T-THIN-FILM-GROWTH-2 | II.B, Fig. 3 |
| P-23 | Was the film composition measured on the films, or assumed from rates? | T-THIN-FILM-GROWTH-4, T-COMPOSITION-ANALYSIS-1 | II.A, Eq. (1) |
| P-24 | Is the substrate comparison free of differences in growth (side-by-side growth, same run)? | T-THIN-FILM-GROWTH-5 (comparisons between substrates), T-THIN-FILM-GROWTH-7 | III.E |
| P-25 | For the absence-of-crystallinity claim, is a detection limit stated and is the signal-to-noise adequate, especially for 2–6 nm films? | T-XRD-2 | II.C, III.A, Fig. 2 |
| P-26 | Is the amorphous-phase claim supported by more than a symmetric scan on one film? | T-XRD-8 | Fig. 2 |
| P-27 | Are the observed peaks of the Mo reference assigned (40°, 58°, 73°) and features of the alloy pattern (≈88°) accounted for? | T-XRD-1 | Fig. 2 |
| P-28 | What criterion defines each Tc, and is the resistive transition shown? | CL-SUPERCONDUCTIVITY-4 | Table I |
| P-29 | Does R fall to zero, with residual given? | CL-SUPERCONDUCTIVITY-1 | Table I |
| P-30 | How many films were made and measured per cell, and are the headline values typical? | T-REPRODUCIBILITY-ACROSS-SAMPLES-1 | Tables I–II, Fig. 1 |
| P-31 | Are substrate-series films from one deposition run (pieces of one run) or independent? | T-REPRODUCIBILITY-ACROSS-SAMPLES-2 | Table II |
| P-32 | Is the spread related to measured per-sample properties (actual thickness, composition)? | T-REPRODUCIBILITY-ACROSS-SAMPLES-3 | III.C, III.D |
| P-33 | Ageing and storage: time between deposition and measurement; effect of the Si cap? | T-REPRODUCIBILITY-ACROSS-SAMPLES-5 | II.A |
| P-34 | When agreeing with literature Tc and ρ, is the difference compared with combined uncertainties and do conditions differ (thickness, composition determination)? | T-REPRODUCIBILITY-ACROSS-SAMPLES-6 | III.C |
| P-35 | Is the XRR model (three layers, free parameters) justified and are fitted values and residuals reported? | T-MODEL-FITTING-1, T-MODEL-FITTING-4 | III.C, Fig. 3 |
| P-36 | Is the Fig. 1 "exponential guide" a fit, with parameters and justification? | T-MODEL-FITTING-1 | Fig. 1 |
| P-37 | Does the LK estimate use the normal-state resistance just above Tc (not room temperature) and the gap of the film in question, and are assumptions stated? | ad hoc (benchmark: Annunziata et al., Nanotechnology 21, 445202 (2010), doi:10.1088/0957-4484/21/44/445202, the paper's Ref. 15) | III.F |
| P-38 | Is the direction of the bound (lower bound on LK) correct given the approximations? | ad hoc (same benchmark) | III.F |

Dropped card items (plainly not applicable): T-TRANSPORT-3, -4, -5 (no Hall or magnetoresistance); T-THIN-FILM-GROWTH-3 (no in situ monitoring), -5 strain part (amorphous films; only its substrate-comparison clause is kept in P-24), -6 (no claim resting on interface width), -8 (no ALD); T-XRD-3 to -7 (no intensities, lattice parameters, sizes, refinements or phase fractions); T-COMPOSITION-ANALYSIS-2 to -7 (no ICP, EPMA, SIMS or dopant claims); CL-SUPERCONDUCTIVITY-2, -3, -5, -6 (superconductivity of amorphous MoSi is established; the paper claims no new superconductor); T-REPRODUCIBILITY-ACROSS-SAMPLES-4 (covered by P-21), -7 (no round robin); T-MODEL-FITTING-2, -3, -5 to -8 (no fitted parameters are quoted); C-CONTROLS-2 (blinding is not standard for this kind of characterisation study; noted only); C-EVIDENCE-1 and -4 (no tier-3 claim, no value beyond established limits).

## Part B: Reference triage

`scripts/verify_citations.py` was run on the 21 references that have a DOI (input file in the work directory, not in the review folder). All 21 records were found and the script reported first author, year and title in agreement; it found no correction or retraction notices. Venue, volume and page were then compared by hand with the Crossref records.

### References a claim, number, method or argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Banerjee et al., SUST 30, 084010 (2017), doi:10.1088/1361-6668/aa76d8 | Comparison/benchmark for Tc (7.3 K, Mo0.83Si0.17, 20 nm; Tco 7.5–7.8 K), for the amorphous structure and the resistivity range | II.C, III.A, III.C | matches | none found | high |
| 14 Bosworth et al., AIP Adv. 5, 087106 (2015), doi:10.1063/1.4928285 | Comparison/benchmark for Tc ≈ 7.4 K at Mo0.83Si0.17 and monotonic decrease with Si; amorphous structure; resistivity range | II.C, III.A, III.C, Intro | matches | none found | high |
| 15 Annunziata et al., "Tunable superconducting nanoinductors" | Theoretical basis of Eq. (3), used for the LK estimate | III.F | mismatch: cited as Applied Physics Letters 96, 122501 (2010); the record with these authors and title is Nanotechnology 21, 445202 (2010), doi:10.1088/0957-4484/21/44/445202 (venue, volume and article number differ) | none found | high |
| 23 Semenov et al., PRB 80, 054510 (2009), doi:10.1103/PhysRevB.80.054510 | Source of the NbN data plotted in Fig. 4 and of the NbN comparison | III.D, Fig. 4, Table II caption | matches | none found on this record (Crossref returns an unrelated 2026 erratum for a different NbN paper, PRB 110) | high |
| 17 Kubo, J. Appl. Phys. 63, 2033 (1988), doi:10.1063/1.341105 | Source for "Mo content exceeding ≈80% … bcc structure with suppressed Tc", used to set the composition bound | II.C, III.A | matches | none found | medium |
| 16 Erbe et al., Phys. Rev. Appl. 22, 014072 (2024), doi:10.1103/PhysRevApplied.22.014072 | Basis of the composition method, Eq. (1) | II.A | matches | none found | medium |
| 9 Zhang et al., PRB 94, 174509 (2016), doi:10.1103/PhysRevB.94.174509 | Comparison: resistivity comparable to amorphous WSi; small gap | Intro, III.C | matches | none found | medium |
| 21 Mooij, Phys. Status Solidi (a) 17, 521 (1973), doi:10.1002/pssa.2210170217 | Theoretical basis for "strongly disordered amorphous conductors" | III.C | matches | none found | medium |
| 24 Semenov et al., Eur. Phys. J. B 47, 495 (2005), doi:10.1140/epjb/e2005-00351-8 | Cited for "the practical relevance of R□ … lies in its relation to the kinetic inductance" | III.F | matches | none found | low |
| 25 Tinkham, Introduction to Superconductivity (Dover, 2004) | Dirty limit, T ≪ Tc, BCS gap | III.F | not checked (book, no identifier) | – | low |
| 18 Topsoe, "Geometric factors in four point resistivity measurement" (1968) | Basis of the four-point method and correction factors | II.D | not checked (no venue or identifier given; incomplete reference) | – | medium |
| 19 Zhitlukhina et al., J. Nano- Electron. Phys. 18, 02008 (2026), doi:10.21272/jnep.18(2).02008 | Cited for nonlocal four-probe effects in inhomogeneous films | II.D | matches | none found | low |
| 20 Zraichenko et al., CM&LTP 2025 proceedings (Kharkiv, 2025) | Cited for sample-inclusion criterion | II.D | not checked (conference proceedings, no identifier) | – | medium (cannot be obtained) |
| 22 Zraichenko et al., NANO-2026 poster (Chernivtsi, 2026) | Prior presentation of the XRD and XRR data | III.C | not checked (poster, no identifier) | – | low |

### Background references (low priority)

Refs 1, 2, 3, 4, 6, 7, 10, 11, 12, 13: records match (verify_citations.py, venue checked by hand), no notices. Ref 5 (Avitabile et al., NbRe nitride SNSPDs): record found as Applied Physics Letters 127, **172601** (2025), doi:10.1063/5.0282478; the paper gives article number 062601 (mismatch, article number). Ref 5 lists "F. Colangelo" as second author; not compared further (background).

### Incomplete or placeholder citations

- Ref 18 has no venue, publisher or identifier.
- Refs 20 and 22 are the authors' own conference contributions without identifiers; Ref. 20 is the only support offered for the sample-inclusion criterion.
- Broken in-text cross-references (rendered as bare numbers): "Kiessig fringes 3", "≈ 73 2", "values in I" (Fig. 3, Fig. 2, Table I respectively).
- Ref 15 venue error (above).

### Relevant work not cited

- A direct composition measurement is the standard for co-sputtered MoSi: Banerjee et al. (Ref. 8, already cited) is expected to report one; whether it does is checked in Phase 4. No other specific source is added here.
