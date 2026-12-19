# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: flux crystal growth; XRD and Laue; EDS; dc magnetization (MPMS-3) on a single crystal for H ∥ c and H ⊥ c; ac susceptibility; Curie–Weiss analysis; specific heat with a lattice fit and magnetic entropy; longitudinal resistivity ρzz and ρxx; Hall resistivity with the anomalous Hall scaling analysis. Ad hoc items were written for four techniques that carry the headline claims: dc magnetometry on an anisotropic crystal, Hall/AHE analysis, magnetic specific heat and entropy, and ac susceptibility dynamics. XRD, Laue, EDS and the Curie–Weiss fit got no ad hoc items; the core cards cover them and the paper does not lean on them for a headline result.

No user concerns: this is a standard review, so there are no `user` items.

Core-card items dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding; the measurements are instrumental and deterministic, and analysis choices are covered by P-22), and C-STATISTICS item 2 (effect sizes against significance thresholds; no significance tests are used, and uncertainties on effects are covered by P-3 and P-4).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no availability statement |
| P-2 | Is the analysis described precisely enough to repeat (fits, scaling, entropy integral, CSD fit, Hall analysis)? | C-AVAILABILITY 2 | Figs. 3, 6, 8; Eq. 1–7 |
| P-3 | Does each headline quantity carry an uncertainty and a stated way of obtaining it (TN, θ, µeff, Smag, Tg, τ0, zν, AHC)? | C-UNCERTAINTY 1 | Figs. 2, 3, 6, 8 |
| P-4 | Are uncertainties carried into derived quantities (geometry factors into ρ and σ; fit systematics into A, B, AHC)? | C-UNCERTAINTY 2 | Fig. 8 |
| P-5 | Is the instrument calibration and sample normalization (mass, dimensions, contact geometry) described? | C-UNCERTAINTY 3 | Methods; Figs. 4, 7, 8 |
| P-6 | Is there a comparison in which the claimed effect should be absent (a non-magnetic analogue for Cmag; a paramagnetic-state Hall measurement; a sample-rotation check for H ⊥ c)? | C-CONTROLS 1 | Figs. 3, 4d, 8 |
| P-8 | For each headline interpretation, is every ordinary alternative excluded by a measurement (glassiness vs metamagnetic crossover; intrinsic vs skew vs normal-Hall change; spin flop vs rotation)? | C-CONTROLS 3 | Figs. 4d, 6, 8 |
| P-9 | Is every processing step between raw and plotted data described (lattice subtraction, entropy integration, antisymmetrization, OHE subtraction)? | C-PROCESSING 1 | Figs. 3, 8 |
| P-10 | Are unprocessed data shown for the Hall results where antisymmetrization was not used? | C-PROCESSING 2 | Fig. 8a, b |
| P-11 | Do the features survive reasonable changes in processing (lattice fit range, scaling range, frequencies included in the CSD fit)? | C-PROCESSING 3 | Figs. 3b, 6g, h, 8h |
| P-12 | Is the evidence for each tier-3 claim in proportion? (No tier-3 claims were registered; this item is answered for the strongest claims.) | C-EVIDENCE 1 | headline claims |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and conclusion rest on a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; Sec. IV |
| P-15 | Does any value lie beyond an established limit or scale (AHC, side jump, µeff, entropy)? | C-EVIDENCE 4 | Figs. 2, 3, 8 |
| P-16 | Are the same values and samples given everywhere (1 T vs Fig. 4a; 500 vs scaling total; "irreversible spin-flop–like transitions at 2 K and 3 K" vs Fig. 4d)? | C-CONSISTENCY 1 | abstract, text, figures |
| P-17 | Can the quoted numbers be recomputed (µeff from C; 3NR; 6R ln 3; σ from ρ; the scaling fit)? | C-CONSISTENCY 2 | Secs. III |
| P-18 | Do the figures show what the text says (axes, labels, ZFC/FCW identification, curve numbering)? | C-CONSISTENCY 3 | Figs. 4–8 |
| P-19 | Are separately labelled measurements different data? | C-CONSISTENCY 4 | Figs. 4, 7, 8 |
| P-20 | Is the number of independent crystals stated, and is the unit of replication clear (same crystal for M, Cp, ρ, Hall?) | C-STATISTICS 1 | whole paper |
| P-22 | Are choices that affect results disclosed (data excluded from fits, frequencies dropped, field ranges used for OHE, which ρxx is used in the scaling)? | C-STATISTICS 3 | Figs. 6, 8 |
| P-23 | Is the scatter in the data what the measurement allows? | C-STATISTICS 4 | Figs. 6g, h, 8h |
| P-24 | **dc magnetometry on an anisotropic crystal.** Is the demagnetizing field accounted for (sample shape and size given), are sweep rate and protocol stated, and is crystal movement excluded for the hard-axis run? | ad hoc. Benchmarks: J. A. Osborn, Phys. Rev. 67, 351 (1945), doi:10.1103/PhysRev.67.351; A. Aharoni, J. Appl. Phys. 83, 3432 (1998), doi:10.1063/1.367113 | Figs. 2, 4, 5; S1 |
| P-25 | **Hall/AHE.** Is ρxx admixture (contact misalignment) removed or shown to be negligible where the Hall signal is hysteretic, and is the ordinary-Hall term separated in a way that does not depend on one fit? | ad hoc. Benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), doi:10.1103/RevModPhys.82.1539 | Fig. 8a–f |
| P-26 | **AHE scaling.** Does ρxx vary over a range wide enough for A and B to be separate, is the regime of σxx the one where the scaling form applies, and is M constant over the fit range? | ad hoc. Benchmarks: Onoda, Sugimoto, Nagaosa, Phys. Rev. Lett. 97, 126602 (2006), doi:10.1103/PhysRevLett.97.126602; Nagaosa et al. (above) | Fig. 8g–i; Eq. 7 |
| P-27 | **Specific heat.** Is the magnetic entropy obtained against a non-magnetic analogue or a lattice model whose own uncertainty is propagated, with the CEF contribution above 80 K considered? | ad hoc. Benchmark: M. Bouvier, P. Lethuillier, D. Schmitt, Phys. Rev. B 43, 13137 (1991), doi:10.1103/PhysRevB.43.13137 (the paper's own [27]; unverified judgement unless read) | Fig. 3 |
| P-28 | **ac susceptibility dynamics.** Are enough frequencies and a wide enough range used for the critical-slowing-down fit, are fit uncertainties given, and are memory/aging or a comparison with a first-order boundary used to distinguish glassiness? | ad hoc. Benchmark: J. A. Mydosh, Rep. Prog. Phys. 78, 052501 (2015), doi:10.1088/0034-4885/78/5/052501 | Fig. 6 |

Numbers P-7 and P-21 are intentionally absent (the dropped items above).

## Part B: Reference triage

The record check used Crossref (DOI lookup with `verify_citations.py` on 30 references, with identifiers found by a Crossref title search). Result: 30 of 30 records match the reference text for first author, year and, where the reference gives a title, title. One record carries a notice: [42] has a correction dated 2020-01-14 (Crossref `update-to`, type "correction"; its content was not read). The paper's reference list gives no DOIs. Refs [1], [2], [5]–[7], [13]–[17], [30], [33], [34] were not individually looked up (background, or no identifier); [33] is the supplementary material, [34] a book.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Wolff et al., JMMM 223, 1 (2001) | Sole cited source for the family's magnetic properties and "metamagnetic transitions … in several compounds"; cited for the structure type and for the comparison with Yb6Ta4Al43 | p. 1, p. 3 | matches | none found | high |
| [23] Niemann, Jeitschko, JSSC 116, 131 (1995) | Cited together with [22] for the metamagnetic transitions; it is a synthesis and crystal-structure paper | p. 1 | matches | none found | high |
| [26] Karakchieva et al., Materials 15, 8584 (2022) | Cited with [22] for the space group P63/mcm and the structure type | p. 3 | matches | none found | high |
| [40] Onoda, Sugimoto, Nagaosa, PRL 97, 126602 (2006) | Theoretical basis of the scaling analysis and of the claim that the quadratic term is intrinsic; also the side-jump estimate | p. 10 | matches | none found | high |
| [9] Nagaosa et al., RMP 82, 1539 (2010) | Theoretical basis of Eq. 6 and the interpretation of AHE | p. 9–10 | matches | none found | high |
| [21] Roychowdhury et al., PNAS 121, e2401970121 (2024) | Comparison: distortion of the kagome lattice enhances the AHE | p. 1 | matches | none found | medium |
| [28] Khan et al., PRMater. 3, 114411 (2019); [29] Tamura et al., PRB 82, 220201 (2010) | Cited for the claim that Smag below the full value means only a few CEF levels are populated | p. 5 | match | none found | medium |
| [35] Lipika et al., PRB 113, 104406 (2026) | Basis of the CSD analysis (with [34], [36], [37]) | p. 7 | matches | none found | medium |
| [38] Berger (1970), [39] Karplus and Luttinger (1954), [41] Nozières and Lewiner (1973) | Theoretical basis of Eq. 7 and of the side-jump estimate | p. 9–10 | match | none found | medium |
| [24] Kangas et al. (2013), [25] Maurya et al. (2014) | Prior single-crystal work on the family, "reveal a strong magnetic anisotropy" | p. 1 | match | none found | low |
| [27] Bouvier et al. (1991) | Debye–Einstein lattice model | p. 4 | matches | none found | low |
| [30]–[32] Manekar, Mukherjee, Roy | Metastability at first-order transitions | p. 5 | [31], [32] match; [30] not looked up | none found | low |
| [36], [37] Manna et al.; [42] Liu, Petrovic; [43] Xu et al. | Background for the CSD analysis and the side-jump estimate | p. 7, p. 10 | match | [42]: correction, 2020-01-14 | low |
| [3]–[8], [10]–[12], [18]–[20] | Background on kagome materials and AHE | p. 1 | [3], [4], [8], [10]–[12], [18]–[20] match; [5]–[7] not looked up | none found | low |

Incomplete or placeholder citations in the text: none found. [33] is the supplementary material; its note in the list is a sentence, not a reference. The citation "[22, 26]" for the space group, and "[22]" for the related compound Yb6Ta4Al43, are checked in Phase 4.

Relevant work the paper does not cite, where a specific source can be named: none added. The reviewer did not search the literature for prior studies of Tb6Ti4Al43 itself beyond [22] and [23].
