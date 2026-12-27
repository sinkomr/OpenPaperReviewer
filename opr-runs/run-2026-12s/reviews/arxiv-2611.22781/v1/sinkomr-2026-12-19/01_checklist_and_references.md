# Phase 1: Checklist and reference triage

## Part A: Checklist

**Techniques the paper uses:** single-crystal growth, EDXS, out-of-plane XRD, SQUID-VSM dc magnetization (M(T) ZFC/FC, M(H), 1/χ Curie-Weiss), ac susceptibility with dynamic scaling (power law, Vogel-Fulcher), ZFC and TRM relaxation with stretched-exponential and power-law fits, aging via S(t), memory protocols (stopped FC cooling, stopped ZFC cooling, temperature cycling after Sun et al.).
**Ad hoc items written for:** ac-susceptibility dynamic scaling; relaxation and aging; memory and temperature-cycling protocols; low-field dc magnetometry. No ad hoc items for EDXS and XRD (they carry no headline). Core cards used: all seven in `references/checklists/INDEX.md`.
**Dropped as plainly not applicable:** none dropped; P-7 (randomization and blinding) is kept and will be answered "not applicable" in Phase 5 because it concerns allocation of subjects, which a single-crystal magnetometry study does not have.

### Core items

| Item | Question (short) | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY 2 | Figs. 3 to 6, Eqs. 2 to 6 |
| P-3 | Does each headline quantity (Tf, δTf, τ0, zν, T0, Ea, n, τ, β, θCW, C) carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | pp. 3 to 6 |
| P-4 | Are uncertainties carried into derived quantities (Ea/kBT0, α, comparison ranges)? | C-UNCERTAINTY 2 | p. 4 |
| P-5 | Is the magnetometer calibration, field accuracy and zero-field condition described? | C-UNCERTAINTY 3 | p. 3 |
| P-6 | Is there a control comparison in which the claimed effect should be absent (a reference system with a known spin glass, cluster glass or superparamagnet; a no-halt reference run)? | C-CONTROLS 1 | pp. 4 to 9 |
| P-7 | Randomization, blinding or a pre-fixed analysis? | C-CONTROLS 2 | (dropped to "not applicable", see above) |
| P-8 | Is each ordinary alternative to each headline interpretation (cluster glass, superspin glass, superparamagnetism, ferromagnet with domain-wall pinning) tested by a measurement? | C-CONTROLS 3 | Abstract; pp. 4 to 9 |
| P-9 | Is every step from raw data to plotted or quoted result described (peak finding, normalization of M(t), derivative for S(t) and W(t), fit ranges)? | C-PROCESSING 1 | Figs. 3, 5, 6 |
| P-10 | Is raw data shown next to processed data for the headline results? | C-PROCESSING 2 | Figs. 3 to 6 |
| P-11 | Do the features survive reasonable changes in processing (fit range, TSG, f0, τ = 1/f or 1/2πf, time window)? | C-PROCESSING 3 | Figs. 3 to 6 |
| P-12 | Is the evidence for the tier-3 claim (hierarchical over droplet) stronger than for routine claims? | C-EVIDENCE 1 | Abstract s9; pp. 8 to 9 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; p. 9 |
| P-15 | Does any value lie beyond a limit set by established theory or far beyond others' values (unphysical τ0, Ea/kBT0 outside the range quoted)? | C-EVIDENCE 4 | Fig. 3; p. 4 |
| P-16 | Same samples, compositions and numbers everywhere (x = 0.45 ± 0.02 against EDXS 0.472; Tf 45.5 K against ac Tf; "within the range" against "around the range")? | C-CONSISTENCY 1 | abstract, text, figures |
| P-17 | Can the quoted statistics and derived numbers be recomputed (δTf, α, Ea/kBT0, C and θCW, μeff)? | C-CONSISTENCY 2 | pp. 3 to 5 |
| P-18 | Do figures show what the text says (axes, units, legends; S(t) maximum, M(0) normalization, absolute M levels across figures)? | C-CONSISTENCY 3 | Figs. 2 to 11 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 9 to 11 |
| P-20 | Number of independent samples stated and what counts as one? | C-STATISTICS 1 | whole paper |
| P-21 | Conclusions based on sizes of effects with uncertainties (depth of memory dips, shifts in τ with tw)? | C-STATISTICS 2 | Figs. 5, 8 |
| P-22 | Analysis choices disclosed (which curves are shown, fit windows, TSG choice)? | C-STATISTICS 3 | Figs. 3 to 6 |
| P-23 | Does scatter match the measurement (Tf(f) values read to 0.05 K from 1 K spaced data; smoothness of M(t))? | C-STATISTICS 4 | Fig. 3 |

### Ad hoc items

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-24 | Are Tf(f) values extracted by a stated method with an uncertainty, and are the fit's free parameters (TSG, f0), method and parameter uncertainties and covariance reported for the power-law and Vogel-Fulcher fits? | ad hoc; benchmark: unverified judgement (Souletie and Tholence, ref. [48] of the paper, not opened) | Fig. 3b, 3c |
| P-25 | Are the ranges used to call the material canonical (δTf, τ0, zν, Ea/kBT0, Tholence α) given with sources that were checked, and does the measured set exclude a cluster glass or interacting-cluster reading? | ad hoc; benchmark: unverified judgement (Mydosh, Spin glasses: an experimental introduction, 1993; not opened) | p. 4 |
| P-26 | Is aging shown with several waiting times, with the position of the S(t) maximum or the effective relaxation time following tw (sub-aging exponent μ)? | ad hoc; benchmark Vincent et al., arXiv:cond-mat/9607224 (opened, Phase 4) | Fig. 5 |
| P-27 | For the ZFC memory dip: noise level, depth against the reference run, matched cooling rates, and a comparison that separates a non-interacting superparamagnet from an interacting system? | ad hoc; benchmark Sasaki et al., PRB 71, 104405 (opened, Phase 4) | Fig. 8 |
| P-28 | Do the temperature-cycling results (Sun protocol) separate interacting systems from non-interacting ones, and do they separate hierarchical from droplet pictures (several ΔT, both signs, several T)? | ad hoc; benchmarks Sasaki et al.; Zheng and Zhang, PRL 93, 139702; Jönsson, Yoshino and Nordblad, PRL 89, 097201 (all opened, Phase 4) | Figs. 9 to 11 |
| P-29 | For the TRM exponent n: does the temperature and field range probed reach the range in which cluster systems show a changing n? | ad hoc; benchmark Rivadulla et al. (preprint cond-mat/0403686; opened, Phase 4) | Fig. 6 |
| P-30 | For low-field SQUID magnetometry (50 Oe, "zero-field" steps, 2 Oe ac drive): is the remanent field of the magnet handled (reset or compensated), the field direction relative to the plate stated, and the demagnetizing geometry stated? | ad hoc; benchmark: unverified judgement (magnetometer manufacturer's low-field application notes; the host was not reachable) | pp. 3 to 9 |

## Part B: Reference triage

Record check: every entry below with a DOI was looked up with `verify_citations.py` (19 records, all `matches`: first author, year and title agree; no correction or retraction notice reported). Two entries have no record I could match beyond the printed text (see "Not checked"). In-text names in the paper that differ from the first author of the listed reference are under "Incomplete or placeholder".

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [58] Sasaki et al., PRB 71, 104405 | sole support for "ZFC memory is the stronger signature of spin glasses, separating them from superparamagnets" | p. 7; H-7 | matches (doi:10.1103/PhysRevB.71.104405) | none | high |
| [63] Sun et al., PRL 91, 167206 | basis of the temperature-cycling protocol and of the hierarchical reading | p. 8; H-8 | matches | none found in the record; two published Comments and a Reply exist (PRL 93, 139702/139703) | high |
| [62] Lefloch et al., EPL 18, 647 | theoretical basis for the droplet versus hierarchical discrimination | p. 7; H-8 | matches | none | high |
| [56] Rivadulla et al., PRL 93, 167206 | sole support for "n independent of T and H is a signature of a canonical spin glass" | p. 6; D-08 | matches | none | high |
| [40]–[42] Mulder; Mydosh; Tien | source of the canonical δTf values (AuMn 0.0045, CuMn 0.005, AgMn 0.006, AuFe 0.01) | p. 4 | [40] matches; [41] book, no identifier; [42] matches (doi:10.1103/PhysRevB.61.12151, not run) | none | high (key numbers) |
| [37] Yuan et al., Nano Lett. 25, 4260 | basis for the Ni site-occupancy statement | p. 3 | matches | none | medium |
| [35] Zhu et al., PRB 109, 104402 | basis of the novelty statement about earlier glassy behaviour in (Ni,Fe)3GaTe2 | p. 2 | matches | none | medium |
| [55] Ulrich et al., PRB 67, 024416 | basis of the power-law relaxation model (Eq. 6) | p. 6 | matches | none | medium |
| [48] Souletie and Tholence | theoretical basis of Vogel-Fulcher | p. 4 | matches | none | medium |
| [19], [44]–[47] | sources of τ0 and zν ranges for canonical and cluster glasses | p. 4 | [19] matches; [44]–[47] not looked up | none | medium |
| [49], [50] Yeshurun; Tholence | Tholence parameter range | p. 4 | not looked up | n/a | medium |
| [51], [52] Khan; Lago | Ea/kBT0 range "2-3" | p. 4 | not looked up | n/a | medium |
| [53], [54] Chu; Pakhira | β range; method for memory | pp. 5, 7 | both match | none | medium |
| [57] Khan et al., PRB 90, 024421 | memory-effect protocol, history | p. 7 | matches | none | low |
| [59]–[61] droplet and hierarchical theory | theoretical basis | p. 7 | [59] matches; [60], [61] not looked up | none | medium |
| [36] Zhang et al., Nat. Commun. 13, 5067 | structure of Fe3GaTe2, growth method | p. 3 | matches | none | low |
| [32] Pal et al., Science 392, 624 (2026) | background; spin glass in Fe3GeTe2 | p. 2 | matches (doi:10.1126/science.adp0091) | none | low |

Background, low priority, record matches: [19], [21], [28], [32], [34], [36], [57]. Not checked (no DOI looked up, background only): [1]–[18], [20], [22]–[27], [29]–[31], [33], [38], [39], [43]–[47], [49]–[52], [60], [61]. None of the checked records carries a notice.

**Incomplete or placeholder citations:** none found; every number [1]–[63] has an entry. In-text names differ from the first author of the entry: "Parkin et al." for [32] (first author listed: Pal); "Chen et al." for [35] (first author listed: Zhu); "Kurebayashi et al." for [28] (first author listed: Khan); "Zhang et al." for [29] (first author listed: Wang). Cosmetic.

**Relevant work not cited (named, with reasons):**
- M. Sasaki, P. E. Jönsson, H. Takayama, P. Nordblad, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", arXiv:cond-mat/0311264: shows that every curve of Sun et al. [63] is reproduced by non-interacting particles with a distribution of barriers; the paper uses [63]'s protocol to discriminate models.
- R. K. Zheng and X. X. Zhang, Comment on "Memory Effects in an Interacting Magnetic Nanoparticle System", PRL 93, 139702 (2004), arXiv:cond-mat/0403368: same point, experimentally, on dilute Co particles.
- P. E. Jönsson, H. Yoshino, P. Nordblad, Symmetrical temperature-chaos effect with positive and negative temperature shifts in a spin glass, PRL 89, 097201 (2002), arXiv:cond-mat/0203444: a canonical spin glass shows equivalent restart of aging for positive and negative shifts, the point on which "asymmetry" is used here.
- E. Vincent et al., Slow dynamics and aging in spin-glasses, arXiv:cond-mat/9607224: the standard account of the tw dependence that the paper's aging claim rests on.

## Reading list for Phase 4

[58], [56], [63] (reached through its published Comments), [62], [37], and [40]–[42] for the canonical δTf values. The four uncited works above are on it because findings on H-7 and H-8 rest on them.
