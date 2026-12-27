# Phase 0: Extraction

## 1. Bibliographic header

- Title: Agent-authored deposition recipes for X-ray multilayer mirrors: schema-bound LLM control of a magnetron sputtering system with reflectivity-verified outcomes
- Authors (as printed): Oleksiy V. Penkov, Haoyu Fu, Yueying Zhan, Jingjing Peng, Pengyuan Wu, Jiong Jin
- arXiv:2609.12796v2 (v1 11 Sep 2026, v2 14 Sep 2026); public preprint. https://arxiv.org/abs/2609.12796
- Notices: none found on the arXiv abstract page. No ancillary files listed.
- 19 pages of main text and 10 of supplementary material in one PDF.

## 2. Abstract (verbatim)

"Periodic multilayer mirrors for X-rays require a layer period controlled to about 0.1 nm, set by deposition rates held in the laboratory's own notebook. A supervising model session gave a large language model agent a target multilayer specification and calibration constants derived from a laboratory archive. The agent authored recipes in the magnetron sputtering system's native recipe language and submitted them through a Model Context Protocol bridge of 17 tools in three tiers, with enforcement in the control application. The target was a 30-bilayer Ru/C multilayer with a period of 6.85 nm, a pair chosen because each period is fitted as two layers. The agent could read and write only its own working project, so it could alter neither the calibration record nor the measurements that scored it. We scored mirrors by X-ray reflectivity and fixed the 3% acceptance threshold on relative period difference before deposition. Across four scored depositions, the relative period difference fell from 20% on the calibration as given to 2.26% after one measured-feedback iteration and 0.79% after a second. We identified sixteen failure modes of the agent-facing interface. The result is bounded to the period, pair, and chamber observed."

The arXiv listing abstract is the same.

## 3. Figures, tables, equations

No numbered equations.

- Fig. 1 (p.4): chamber cutaway and photograph.
- Fig. 2 (p.4): division of control authority. Fig. 3 (p.5): control path. Fig. 4 (p.7): data path and division of labour.
- Fig. 5 (p.12): (a) XRR, measured and fitted, for reference and runs 2, 4, 5 (run 3 and run 6 not shown), offset by three decades, 2θ up to 12° (reference 11°). Peak positions read from the panel at 600 dpi (±0.02° in 2θ), orders m: reference 1.40, 2.64, 3.91, 5.18, 6.46, 7.75, 9.03, 10.32 (m=1-8); run 2 1.19, 2.20, 3.25, 4.32, 5.38, 6.44, 8.58, 9.65, 10.72 (m=1-6, 8-10); run 4 1.41, 2.70, 3.99, 7.93, 9.25, 10.57 (m=1-3, 6-8, automatically detected); run 5 1.43, 2.66, 3.94, 5.22, 7.81, 9.10, 10.39. (b) mean period: 8.254, 8.191, 6.695, 6.796 nm; band 6.85 nm ± 3%.
- Table 3 (p.11): runs 1-6; periods 8.254, 8.191, 6.695, 6.796 nm; Γ 0.144, 0.146, 0.192, 0.208; scores 20.5, 19.6, 2.26, 0.79%; run 6 single Ru film 12.82 nm.
- Table S1 (p.S2): 17 tools (12 Read, 4 Recipe, 1 Manual). Table S2 (p.S3): Ru 0.04711 nm/s (50 mA, spread 1.5%, 4 runs); C 0.04030 nm/s (300 mA, spread 4.6%, 6 runs). Table S3 (p.S3-S4): 16 defects. Table S4 (p.S4-S6): decisions.

## 4. Methods

- Chamber: vertical cylindrical magnetron sputtering system, holder moves between magnetrons, shutter timing on stepper controllers (p.3).
- Reference recipe (S6.1, p.S7): 50 bilayers, glass, C 300 mA 133 s, Ru 50 mA 31 s, C first, 2 mTorr, two gas flows of 40 sccm, both supplies pulsed 50 kHz 60% duty, Ru buffer 419 s, C cap 33 s. Deposited April-May 2026 with the previous software.
- Agent target (p.9): d = 6.85 nm, Γ = 0.215, 30 bilayers, 19.7 nm Ru adhesion layer, glass, constants of Table S2.
- Agent dwells: runs 2-3 Ru 31.26 s, C 133.43 s, adhesion 418.17 s (emulator values, p.11-12); run 4 Ru 37.29 s, C 103.55 s, adhesion 423.65 s; run 5 Ru 43.3 s, C 103.0 s; run 6 Ru film 423.65 s.
- XRR fitted in X-Ray Calc [9][10][30]; each period two layers (Ru, C); reference fitted with period distributed through the stack.
- Profiler screen before XRR (p.10, S6.7). Scoring (p.10): mean fitted period, success if difference ≤3% with same number of resolved Bragg orders.
- Samples: abstract "four scored depositions"; Sec. 6 "written by the agent from the calibration record alone and repeated four times"; Table 3 runs 2-5 scored (specimens), run 6 single film; reference specimen plus a second reference-family specimen (6.835 nm) and a third (6.741 nm); conclusion "Four specimens were scored". Fig. 5 shows reference, runs 2, 4, 5.
- Unstated: XRR instrument, wavelength, resolution, angular step; fitted layer thicknesses, densities and roughnesses of each specimen; fit ranges, constraints and goodness of fit; uncertainties on any period or Γ; power mode, frequency, duty cycle and currents used in the agent's recipes; substrate motion and source-to-substrate distance; the recipes themselves; the instructions given to the agent in full.

## 5. Supplementary material

Supplied in the same PDF (S1-S7). Not supplied: data CSV files (on request), recipes, session records, process logs, notebook items.

## 6. Data and code availability

XRR curves and scores "available from the corresponding author"; recipes, records and logs "on reasonable request"; no code repository.

## 7. Headline claims

1. The agent authored native recipes and submitted them through a 17-tool, three-tier bridge (Abstract; Sec. 2.3). Tier 2.
2. Mirrors were scored by XRR against a 3% threshold fixed before deposition (Abstract; Sec. 6). Tier 1.
3. 20% relative period difference on the calibration as given (Abstract; Sec. 7.3). Tier 2.
4. 2.26% after one measured-feedback iteration (Abstract; 7.3). Tier 2.
5. 0.79% after a second (Abstract; 7.3). Tier 2.
6. Sixteen failure modes of the agent-facing interface identified (Abstract; 7.4). Tier 1.
7. The result is bounded to the period, pair and chamber observed (Abstract). Tier 1.

## 8. Open questions

- Q-1: Why did dwells within 1% of the reference's give a period 20% larger? (p.9, p.12)
- Q-2: Is the dead time t0 = 6.07 s identified by data, given one dwell per material at the time it was derived? (p.12)
- Q-3: Do the measured Ru thicknesses of runs 4-6 agree with the agent's rate model? (p.12-13)
- Q-4: Is the 2.26% to 0.79% change larger than the run-to-run scatter? (p.10, p.12)
- Q-5: Do the specimens meet the 1% / 0.1 nm period tolerance the paper states? (p.3, p.12-13)
- Q-6: Was the profiler screen applied to runs 4 and 5? (p.10, p.S6)
- Q-7: Were the measurement files stored inside the agent's writable project? (p.6-7)
- Q-8: What XRR wavelength and fit parameters were used? (p.10)
- Q-9: Do the counts in Sec. 7.4 agree with Table S3? (p.13, p.S3-S4)
- No text addressed to a reviewer or AI system was found.
