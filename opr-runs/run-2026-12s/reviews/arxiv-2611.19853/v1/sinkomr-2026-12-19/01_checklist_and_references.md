# Phase 1: Checklist and reference triage

## Part A: Checklist

Standard review, no user concerns, so there are no `user` items.

**Core cards** (all seven were used). Dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding), because this is a single-apparatus physical measurement with no allocation of subjects. Everything else applies.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper (no statement) |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat (fit range, weights, conversion of Vx to R)? | C-AVAILABILITY 2 | Sec. V, Eqs. 5 to 7 |
| P-3 | Does each reported quantity (Cc variation, C, V0, gamma, ns, Rs, mu) carry an uncertainty, with its origin stated? | C-UNCERTAINTY 1 | Secs. III to V |
| P-4 | Are uncertainties carried into derived quantities (ns, mu) including assumptions of the model? | C-UNCERTAINTY 2 | Sec. V |
| P-5 | Is the calibration of the measurement chain (gain G, C0, Cc, bridge, thermometry) described? | C-UNCERTAINTY 3 | Secs. II, IV, V |
| P-6 | Is there a comparison in which the electron response should be absent (no electrons, or electrons removed) and shown absent? | C-CONTROLS 1 | Sec. V |
| P-7 | For each interpretation (bulk charging, roughness scattering, vapor scattering), is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Secs. V, VI |
| P-8 | Is every step from raw lock-in output to R and mu described (cross-talk subtraction, Eq. 5, fit)? | C-PROCESSING 1 | Secs. IV, V |
| P-9 | Are the unprocessed data (raw Vx, Vy, the cross-talk traces) shown or available? | C-PROCESSING 2 | Figs. 4, 5 |
| P-10 | Do the conclusions survive reasonable changes in processing (cross-talk reference, V0, fit range)? | C-PROCESSING 3 | Fig. 5 |
| P-11 | Is the evidence for the exceptional claims (mobility ten times earlier values; density two orders below screening) stronger than for routine ones? | C-EVIDENCE 1 | Sec. V |
| P-12 | Does more than one independent measurement support each headline claim (e.g. phase and in-phase, several frequencies, magnetoresistance)? | C-EVIDENCE 2 | Secs. III, V |
| P-13 | Does each conclusion in the abstract and Sec. VI correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-14 | Does any value lie beyond an established limit or far beyond others' best values, and is that accounted for? | C-EVIDENCE 4 | mobility 94 m²/Vs |
| P-15 | Are the same samples and values given everywhere (three samples; thicknesses; temperatures; ns)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can the derived numbers be recomputed from stated inputs (ns, C, V0, mu_vapor, gamma, Rs-derived mu)? | C-CONSISTENCY 2 | Secs. III, V |
| P-17 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 2 to 5 |
| P-18 | Are separate measurements (three samples; helium and neon) separate data? | C-CONSISTENCY 4 | Figs. 2, 4 |
| P-19 | Is the number of independent samples behind each result stated? | C-STATISTICS 1 | Sec. V |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Sec. V |
| P-21 | Are choices that affect the result (fit range, which sample is shown, cross-talk reference) fixed or disclosed? | C-STATISTICS 3 | Figs. 4, 5 |
| P-22 | Is the scatter what the measurement should give (e.g. the inset of Fig. 5 at 19 to 20 K)? | C-STATISTICS 4 | Fig. 5 inset |

**Ad hoc items.** Techniques used by the paper: Sommer-Tanner capacitive transport with lumped-element analysis; analysis of vapor-atom-limited mobility; preparation, annealing and charging of solid neon films; capacitance-bridge thickness and cross-talk measurement. Items were written for the first three (the fourth is covered by P-5 and P-8).

| Item | Question | Source | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Is the lumped-element in-phase analysis validated in the regime where it is used, that is, does the phase-based R agree with the in-phase R, and is the full (distributed) electrodynamic solution tried when the lumped model fails? | ad hoc | Sommer and Tanner [16]; Wilen and Giannetta [20]; Kovdrya et al. [19] (record-checked only; judgement unverified) | Secs. III, V |
| P-24 | Is the response measured at more than one frequency and drive amplitude, so that the omega R C scaling of the Sommer-Tanner response is checked? | ad hoc | Sommer and Tanner [16]; Iye [17] (not opened; judgement unverified) | Sec. V |
| P-25 | Is the cross-talk reference reproducible to well below the smallest electron signal used (here about 3e-4 of the cross-talk)? | ad hoc | Iye [17] (judgement unverified) | Secs. IV, V |
| P-26 | Is the geometric factor gamma (and the electron-pool extent) established for the configuration in which it is used? | ad hoc | Wilen and Giannetta [20]; Kovdrya et al. [19] (judgement unverified) | Secs. III, V |
| P-27 | Are the parameters of the vapor-scattering mobility (cross-section A, wavefunction extension b, sublimation vapor pressure) taken from sourced values valid for neon? | ad hoc | Saitoh [25] (record-checked only; judgement unverified) | Sec. V |
| P-28 | Is the claim that annealing changes the sample, and the morphology of its surface, backed by an independent probe of the film? | ad hoc | Matkovic et al. [10] (opened) | Sec. IV |
| P-29 | Are the possible effects of the charging process (filament heating of the surface, bulk charging, trapped charge) tested, for example with helium gas or a changed filament power? | ad hoc | Kajita and Sasaki [31]; Cieslikowski et al. [32] (record-checked only; judgement unverified) | Secs. II, V, VI |

## Part B: Reference triage

Record lookups: `verify_citations.py` on the 16 references for which a DOI or arXiv identifier is known or can be formed (the APS DOIs follow from journal, volume and page; the paper itself prints none); Crossref bibliographic searches for the others where the reference text allowed. No notice (correction, concern, retraction) was reported on any record found.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [14] Kajita, Surf. Sci. 142, 86 (1984) | basis of the model (Eq. 7), comparison for earlier neon mobility | Sec. I, V | matches (Crossref search: "A new two-dimensional electron system on the surface of solid neon", doi:10.1016/0039-6028(84)90290-5) | high |
| [7] Troyanovskii and Khaikin, Sov. Phys. JETP 54, 214 (1981) | benchmark for "mobility below 10 m²/Vs" and trapping | Sec. I, V, VI | not checked (no DOI found) | high |
| [29] Ebner and Punyanitya, PRA 19, 856 (1979) | source of a_s = 0.38 Å (key number) | Sec. V | matches the record; title "Density-functional theory of simple classical fluids. II. Localized excess electron states" | high |
| [30] NIST webbook, species page URL | source of the Antoine coefficients (key numbers) | Sec. V, Eq. 6 | not checked (host not reachable; URL is a species page with no table named) | high |
| [25] Saitoh, JPSJ 42, 201 (1977) | basis of the vapor-limited mobility formula | Sec. III | matches (record "Warm Electrons on the Liquid 4He Surface", doi:10.1143/jpsj.42.201) | high |
| [1] Zhou et al., Nature 605, 46 (2022) | background; binding energy, prior mobility | Sec. I | matches | medium |
| [10] Matkovic et al., arXiv:2510.21029 | support for structural change in neon films | Sec. I, VI | matches | medium |
| [16] Sommer and Tanner, PRL 27, 1345 (1971) | basis of the method | Sec. I, III | matches | medium |
| [17] Iye, JLTP 40, 441 (1980) | lumped-element circuit | Sec. I, II | not checked | medium |
| [19] Kovdrya et al., JLTP 91, 371 (1993); [26] Sivokon et al. (1996) | analytical electrodynamic solution | Sec. I, III | not checked | medium |
| [20] Wilen and Giannetta, JLTP 72, 353 (1988) | Green's function method | Sec. I, III | not checked | medium |
| [22] Paalanen and Iye, Surf. Sci. 170, 80 (1986) | prior mobility (solid H2), roughness scattering | Sec. I, V | matches (doi:10.1016/0039-6028(86)90942-8) | medium |
| [21] Edel'man and Faley (1983); [37] Adams and Paalanen (1987) | prior mobility values on solid substrates | Sec. I, VI | [37] matches; [21] not checked | medium |
| [23] Sokolov, Rino, Studart, PRB 51, 11068 (1995) | theory of roughness scattering (Sec. VI) | Sec. I, VI | matches | medium |
| [24] Kono, Albrecht, Leiderer, JLTP 82, 279 (1991) | annealing raises mobility on solid hydrogen | Sec. I | matches (doi:10.1007/bf00681420, "Surface-state electrons on a hydrogen film. 1. Annealing of the film") | medium |
| [35] Classe/Classen et al., PRB 52, 11475 (1995); [36] Fleischmann et al., EPJB 16, 521 (2000) | support for "drastic structural changes of the noble-gas films" | Sec. VI | [35] mismatch: first author is "Classen", title "Resonant scattering of surface acoustic waves by hydrogen crystallites"; [36] matches the volume and page, title "On dewetting dynamics of solid films of hydrogen isotopes and its influence on tritium spectroscopy" | medium |
| [27] Harris-Lower and Smee (sic), PRA 2, 158 (1970); [28] Acocella et al., PRB 61, 8753 (2000) | sources of density variation (helium, neon) | Sec. IV | match (the first author is Harris-Lowe in the record) | medium |
| [4], [5] Chen et al.; Zou et al. | binding energy of about 17 meV | Sec. I | not checked | low |

**Background, low priority, one line:** [2], [3], [6], [8], [9], [11], [12], [13], [15], [18], [31], [32], [33], [34], [38], [39]. Record mismatches among them: [8] (the paper gives article number 025603; the record, "Single-Electron Qubits Based on Quantum Ring States on Solid Neon Surface", is PRL 132, 250603 (2024)); [33] (the paper gives volume 83; the record "Surface state electrons on a hydrogen film. 2. Influence of adsorbed helium films" is JLTP 85, 423 (1991)). [9] and [11] were found by search (PRL 135 (2025); Phys. Rev. Applied 25 (2026)) but their article numbers were not confirmed. [3] and [9] print truncated author lists. [13] matches (Leiderer, JLTP 219, 262 (2025), a review of surface electrons on solid quantum substrates; it was not opened). [12] matches. Notices: none found.

**Incomplete or placeholder citations in the text:** [30] gives a bare URL to a NIST species page with no table, range or title; [3] ("W. C. S.", "J. D") and [9] ("S. X.") give initials in place of names. All numbered citations in the text have an entry.

**Relevant work the paper does not cite:** none that I can name with confidence from sources opened in this run.

## Reading list for Phase 4 (after Phase 2)

Fixed in `02_claims_registry.md`. Reachable in this run: [1], [10] (full text), [12] (full text). Not reachable (publisher hosts refused by the network policy, or no open copy): [7], [14], [25], [29], [30].
