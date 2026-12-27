# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (a) time-resolved magneto-optical pump-probe imaging of magnon wavepackets in CrSBr; (b) group-velocity extraction by a correlation function; (c) extraction of London penetration depth and phase stiffness from a dispersion model (magnetic dipolar coupling to Meissner currents); (d) comparison of a step in ρs with the Berezinskii-Kosterlitz-Thouless (BKT) universal jump; (e) parallel-field Josephson-vortex physics in a layered superconductor. Ad hoc items were written for (a) and (b) together, (c), (d) and (e). No concerns were given, so there are no `user` items. This is a standard review.

Core-card items dropped: none. Every card applies: C-PROCESSING applies because the velocities and stiffnesses are derived from processed traces.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis described precisely enough to write again (correlation analysis, v0 from Eq. S130, inversion of Fig. S3c)? | C-AVAILABILITY 2 | SI Secs. 3 to 6 |
| P-3 | Does each reported quantity (⟨vg⟩, λL, ρs, Tc, thicknesses) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Figs. 1e, 2, 4; SI p. 24 |
| P-4 | Are uncertainties carried from L, h, d, ω0, v0, Δs, τmax and model assumptions into λL and ρs? | C-UNCERTAINTY 2 | Eqs. 3 to 6; Fig. 4b, d |
| P-5 | Is the calibration described (temperature, field, spatial separation by galvo, thickness by AFM)? | C-UNCERTAINTY 3 | SI p. 23; p. 4 |
| P-6 | Is there a comparison in which the effect is absent, and is it shown to be absent there (bare CrSBr; above Tc; non-superconducting or hBN-spaced sample)? | C-CONTROLS 1 | Figs. 1, 2 |
| P-7 | Was anything done against expectation shaping the data (ordering, blinding, a fixed analysis)? | C-CONTROLS 2 | whole paper |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement (not only argued away)? | C-CONTROLS 3 | pp. 3 to 6 |
| P-9 | Is each processing step from raw traces to ⟨vg⟩ and ρs described to repeat it? | C-PROCESSING 1 | SI pp. 16 to 24 |
| P-10 | Are raw (unprocessed) data shown or available for the key results? | C-PROCESSING 2 | Figs. 1c, d, 2b, S3a |
| P-11 | Do the features the claims rest on survive reasonable changes of processing choices (Δs, beam size, v0)? | C-PROCESSING 3 | Fig. 4; SI Figs. S2, S3 |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H-5, H-6 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each concluding statement trace to a result, stated no more strongly than it? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-15 | Does any value lie beyond established limits or best values reported by others, and is that stated? | C-EVIDENCE 4 | λL, ρs, Tc, v_g |
| P-16 | Does each quantity have the same value wherever it appears (bare v_g, ω0, Tc, τmax)? | C-CONSISTENCY 1 | pp. 2 to 6; SI p. 24 |
| P-17 | Can quoted derived numbers be recomputed (8.2 km/s, 30%, B*, 7.62 km/s)? | C-CONSISTENCY 2 | pp. 2 to 5; SI p. 24 |
| P-18 | Do the figures show what the text says (axes, offsets, labels)? | C-CONSISTENCY 3 | Figs. 2d, 4 |
| P-19 | Where two figures present separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 1c vs 1d; 4a vs 4c; 4b vs 4d; 2e vs 2f |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | flakes, devices, cooldowns |
| P-21 | Are conclusions based on effect sizes with uncertainties (jump height, step width)? | C-STATISTICS 2 | Fig. 4b, d; p. 2 |
| P-22 | Are analysis choices disclosed (which fields and temperatures are shown, how examples were chosen, thresholds)? | C-STATISTICS 3 | Figs. 4, 2d |
| P-23 | Is the scatter in keeping with the measurement noise (bare-flake scatter, point-to-point scatter of ρs)? | C-STATISTICS 4 | Figs. 2d, 4b, d |

### Ad hoc items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-24 | Technique (a, b): is the baseline velocity (bare flake) measured under the same field, temperature and method as each heterostructure point, and does the group-velocity estimator stay within a stated bias (Fig. S2b)? | ad hoc; benchmark: the paper's own SI Sec. 4 and Ref. [1] (Bae et al.) | Figs. 1e, 2d, 4; SI Figs. S2, S3 |
| P-25 | Technique (c): is the penetration depth obtained this way checked against an independent measurement of the same material or one like it? | ad hoc; benchmark: Borst et al. (Science 382, 430), which compared its λL with an independent measurement, and Colson et al. (PRL 90, 137002) for λab of underdoped BSCCO | Eqs. 3 to 6; Fig. 4b |
| P-26 | Technique (c): do the model's assumptions (London σ2 response, kinetic inductance dominates, k²λL² ≪ 1, no vortex response) hold at the frequency, field and temperature of the data used? | ad hoc; benchmark: Borst et al., Supplementary Sec. S1 | SI Eqs. S79 to S83; Fig. 4 |
| P-27 | Technique (d): is the jump identified from data just below and just above the transition with uncertainty, and are finite-frequency and inhomogeneity rounding considered? | ad hoc; benchmark: Beasley, Mooij and Orlando (PRL 42, 1165); Ambegaokar et al. (PRB 21, 1806); Benfatto et al. (PRB 80, 214506) | Fig. 4b, d |
| P-28 | Technique (e): is field-induced layer decoupling tested against the alternative that no decoupling transition exists, and is the field alignment with the layers stated? | ad hoc; benchmark: Korshunov and Larkin (PRB 46, 6395); Blatter, Ivlev and Rhyner (PRL 66, 2392) | pp. 5 to 7; Fig. 4 |

Unverified judgement: none of the ad hoc benchmarks is marked unverified at this stage; the sources opened in this run are listed in Part B and carried into Phase 4.

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` (Crossref) on the DOI of each reference, in two runs. The DOIs were supplied by the reviewer, not by the paper, so a match shows that the printed reference corresponds to the record found. Notices: none found on any record opened (the script reports corrections and retractions; none were reported).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Borst et al., Science 382, 430 (2023) | Theoretical basis of the coupling; basis of the method | p. 1, p. 4 (via SI Sec. 1.4); SI [4] | matches (doi:10.1126/science.adj7576) | none found | high |
| [4] Nelson, Kosterlitz, PRL 39, 1201 (1977) | Theoretical basis of the universal jump | p. 2 | matches | none found | high |
| [5] Beasley, Mooij, Orlando, PRL 42, 1165 (1979) | Basis of the jump in superconductors; source of Eq. 6 | p. 2, p. 5 | matches | none found | high |
| [7] Efetov, JETP 49, 905 (1979) | Sole theoretical basis of the headline interpretation; source of Eq. 7 | p. 2, p. 5 | not checked (no DOI or identifier in the reference) | not checked | high |
| [9] Blatter et al., RMP 66, 1125 (1994) | Source of coherence length and of γ | p. 3, p. 5 | matches | none found | high |
| [21] Korshunov, Larkin, PRB 46, 6395 (1992) | Counter-position cited for lack of consensus | p. 5 | matches | none found | high |
| [22] Blatter, Ivlev, Rhyner, PRL 66, 2392 (1991) | Theoretical basis of the mechanism (smectic liquid, BKT) | p. 5 to 7 | matches | none found | high |
| [25] Colson et al., PRL 90, 137002 (2003) | Source of γ ≈ 700 | p. 5 | matches (title: "Vortex fluctuations in underdoped Bi2Sr2CaCu2O8+δ crystals") | none found | high |
| [1] Bae et al., Nature 609, 282 (2022) | Basis of the optical method | p. 1 | matches | none found | medium |
| [2] Sun et al., Nat. Phys. 20, 794 (2024) | Basis of the optical method; selectivity of the high-frequency mode | p. 1, p. 2, p. 3 | matches (Crossref gives "Dipolar spin wave packet transport in a van der Waals antiferromagnet") | none found | medium |
| [6] Bishop, Reppy, PRL 40, 1727 (1978) | Experimental confirmation of the jump (He films) | p. 2 | matches | none found | medium |
| [8] Diederich et al., Nat. Nanotechnol. 18, 23 (2023) | Mode selectivity in CrSBr | p. 2 | matches | none found | medium |
| [23] Pearl, APL 5, 65 (1964) | Source of the layer stiffness relation (Eq. 6) | p. 5 | matches | none found | medium |
| [24] Koshelev, Dodgson, JETP 117, 449 (2013) | Josephson vortex lattice lengths | p. 5 | not checked by the script (the DOI I tried did not match); a title search finds Koshelev, "Josephson vortex lattice in layered superconductors", JETP 117 (2013), doi:10.1134/s1063776113110125, author list not compared | none found | medium |
| SI [1] to [3] Kalinikos and Slavin; Matsumoto and Murakami (x2) | Dipolar tensor and magnon theory | SI p. 2 | matches (all three) | none found | low |

Background, low priority: [10] Laplace and Cavalleri (matches; source of the Fig. 4e panel); [11] Kosterlitz and Thouless; [12] Berezinskii (no identifier, not checked); [13] Minnhagen; [14] Kosterlitz; [15] Hebard and Fiory; [16] Yong et al.; [17] Misra et al.; [18] Keimer et al.; [19] Basov and Timusk; [20] Lee et al.; [26] Hanna et al. All have records that match as cited except [12] and [24] (not checked); none carries a notice.

Incomplete or placeholder citations: none. Every in-text number has an entry. Reference [7] and [12] give a journal and volume but no identifier.

Relevant work not cited (each opened or looked up in this run):
- V. Ambegaokar, B. I. Halperin, D. R. Nelson, E. D. Siggia, Dynamics of superfluid films, Phys. Rev. B 21, 1806 (1980), doi:10.1103/PhysRevB.21.1806. A reader would expect it because the stiffness here is measured at about 26 GHz and that theory treats the vortex dynamics that governs the response of a film to an oscillating drive near the transition.
- L. Benfatto, C. Castellani, T. Giamarchi, Phys. Rev. B 80, 214506 (2009), doi:10.1103/PhysRevB.80.214506. A reader would expect it because it treats broadening of the BKT transition, including the superfluid density, by inhomogeneity and finite size.
