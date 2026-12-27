# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) thermal triple-axis inelastic neutron scattering on a single crystal, with resolution-convoluted peak fitting; (2) DFT (GGA+U) finite-displacement phonon calculations with neutron-weighted spectra; (3) crystal-field level scheme taken from earlier work [14]. Ad hoc items were written for (1), (2) and for the CF/magnetic-order aspect of (3).

Core-card items dropped: C-UNCERTAINTY 2 (uncertainty carried through): the paper derives no quantity beyond the fitted peak parameters, so there is nothing to propagate. All other core items apply.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the INS data behind Figs. 1–4 available (repository, identifier) or is a reason given? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the fit model (line shapes, number of peaks, background, constraints) described or the code/configuration available so the Fig. 2/4 numbers could be reproduced? | C-AVAILABILITY 2 | p. 4; Figs. 2, 4 |
| P-3 | Do the reported energies, intensities and widths carry uncertainties, and is their origin stated? | C-UNCERTAINTY 1 | text p. 4–8; Figs. 2, 4 |
| P-4 | Are the instrument configuration and energy calibration stated well enough to repeat (Ef, monochromator/analyser, filters)? | C-UNCERTAINTY 3 | p. 4 |
| P-5 | Is there a comparison in which CF-phonon coupling should be absent (e.g. a Q or energy region far from the acoustic branch, a temperature baseline, a non-magnetic analogue), and is the effect shown to be absent there? | C-CONTROLS 1 | Secs. A, B |
| P-6 | Was the peak assignment and fitting done without knowledge of the hoped-for result, or is this stated? | C-CONTROLS 2 | p. 4 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement (thermal shifts of the CF level, change of Fe order, other phonon branches, excited-state CF transitions)? | C-CONTROLS 3 | Secs. A–C |
| P-8 | Is each processing step between raw counts and Figs. 2/4 described (background, normalisation, fitting)? | C-PROCESSING 1 | p. 4 |
| P-9 | Are the unprocessed scans shown beside the fitted parameters? | C-PROCESSING 2 | Figs. 1, 3 |
| P-10 | Do the features the claims rest on (narrowing, shift, intensity) survive reasonable changes of the fit model (number of peaks, fixed vs free widths)? | C-PROCESSING 3 | Figs. 2, 4 |
| P-11 | For any tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | registry |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Secs. A–C |
| P-13 | Does each conclusion in the abstract and Sec. IV correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-14 | Does any value lie beyond an established limit (e.g. acoustic branch shape, LA vs TA velocity) without comment? | C-EVIDENCE 4 | Figs. 2a, 4a |
| P-15 | Are the same values (CF energies, temperatures, q points) used consistently across abstract, text, figures and captions? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can the derived statements (shifts, ratios, "more intense") be recomputed from the plotted values? | C-CONSISTENCY 2 | Figs. 2, 4 |
| P-17 | Does each figure show what the text says, with legends that identify every element? | C-CONSISTENCY 3 | Figs. 1–5 |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1, 3 |
| P-19 | Is the number of independent samples and repeated scans stated? | C-STATISTICS 1 | p. 3–4 |
| P-20 | Are conclusions based on effect sizes with uncertainties (e.g. size of shift relative to its error)? | C-STATISTICS 2 | Figs. 2, 4 |
| P-21 | Are analysis choices (which peaks are fitted at each q, which points are omitted) disclosed? | C-STATISTICS 3 | Figs. 2, 4 |
| P-22 | Does the scatter of fitted values match their error bars? | C-STATISTICS 4 | Figs. 2, 4 |
| P-23 | Is the magnetic (CF) vs nuclear (phonon) origin of each peak established from its Q dependence across Brillouin zones and temperature, rather than assumed from energy? Benchmark: [C-003]. | ad hoc (INS) | Secs. A, B |
| P-24 | Is the temperature dependence of intensities compared with the expected thermal factors (Bose factor for phonons; Boltzmann populations of CF levels computed from the CF scheme)? Benchmark: [C-003] (thermal occupation P_n in its cross-section), CF scheme [C-001]. | ad hoc (INS) | p. 5, 8, 10 |
| P-25 | Is a coupled-mode (magnetoelastic) model fitted to the dispersions, giving a coupling constant and showing level repulsion or a bound state? Benchmark: [C-003], [C-002]. | ad hoc (INS) | p. 5–6, 10 |
| P-26 | Are the energy resolution and the deconvolution of widths stated, so that "linewidth narrowing" can be judged against resolution? Benchmark: unverified judgement (standard triple-axis practice). | ad hoc (INS) | Figs. 2c, 4c |
| P-27 | Is there a baseline for the uncoupled CF line shape (e.g. low-temperature data, or a Q far from the acoustic branch)? Benchmark: [C-003] (temperature series), [C-002]. | ad hoc (INS) | Secs. A, B |
| P-28 | Are the DFT phonon dispersions validated against the measured phonons, with discrepancies discussed? Benchmark: [C-003] (ab initio phonons compared with data). | ad hoc (DFT) | Figs. 2a, 4a, 5 |
| P-29 | Are the DFT magnetic configuration, supercell and 4f treatment stated? Benchmark: unverified judgement. | ad hoc (DFT) | p. 4 |
| P-30 | Is the effect on the Er CF levels of the internal (Fe exchange) field, and of its change near the Fe ordering temperature, considered at the measurement temperatures? Benchmark: [C-001]. | ad hoc (CF) | p. 3, Secs. A–C |

## Part B: Reference triage

Records were checked with `verify_citations.py` on all 25 references (DOIs found by Crossref search, since the paper gives none). All 25 records match; no correction, expression of concern or retraction was reported on any. DOIs used for [6] and [7] were the PRL 67, 144 and PRB 46, 11792 records.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Deng, Physica B 726, 418310 (2026) | source of the CF energies (5.5, 12.5 meV) and of the CF scheme the assignments and the thermal-population argument rest on | p. 3, p. 4 | matches | none found | high |
| [2] Thalmeier & Fulde, PRL 49, 1588 (1982) | theoretical basis (vibronic bound state; perturbation-theory signatures, p. 5 cites "2") | p. 2, p. 5 | matches | none found | high |
| [16] Deng & McIntyre, J. Appl. Cryst. 58, 2149 (2025) | basis of the fitting method | p. 4 | matches | none found | medium |
| [15] Danilkin & Yethiraj, Neutron News 20, 37 (2009) | instrument description | p. 4 | matches | none found | low |
| [8] Gaudet et al., PRB 98, 014419 (2018) | comparison: vibronic bound state in Ho2Ti2O7 | p. 2 | matches | none found | medium |
| [12] Čermák et al., PNAS 116, 6695 (2019) | comparison: magnetoelastic hybrid excitations in CeAuAl3 | p. 2 | matches | none found | medium |
| [9] Matsuhira et al., JPCM 12, L649 (2000) | cited as support for hybrid CF-phonon excitations in Ho2Sn2O7 | p. 2 | matches | none found | low (checked because the title suggests a different topic) |
| [10] Zhou et al., PRL 108, 207206 (2012) | cited as support for hybrid CF-phonon excitations in Ho2Ge2O7 | p. 2 | matches | none found | low (checked as for [9]) |
| [17]–[25] VASP, PAW, DFT+U, PW92, PBE, PBEsol, Phonopy (2), Euphonic | basis of the DFT method | p. 4 | all match | none found | low |

Background, low priority, records all match with no notices: [1], [3], [4], [5], [6], [7], [11], [13].

Note on citation form: the PBEsol functional is cited as [20–22], which includes PW92 [20] and PBE [21] with PBEsol [22]; GGA+U is cited as [17–19], which includes VASP [17] and PAW [18] with Dudarev [19]. This is grouping, not an error.

**Incomplete or placeholder citations.** On p. 5 the hybridization paragraph ends "…changes in the excitation linewidth. 2" — a superscript-style "2" that appears to be citation [2] in a different style. No "[ref]" placeholders.

**Relevant work not cited.** None identified with a source opened in this run. The paper's own earlier CF study [14] (opened, see Phase 4) discusses the internal-field dependence of the Er CF levels, which bears on the temperature dependence reported here; the present paper cites [14] only for the CF energies.

## Outside sources opened in this phase

- C-001: [14], arXiv:2505.04976 (preprint version of the Physica B paper), full text.
- C-002: [8], arXiv:1805.08909, full text.
- C-003: [12], arXiv:1812.01020, full text.
- C-004: [10], abstract via Europe PMC (PubMed 23003185).
- C-005: [9], bibliographic record only.
- C-006: [2], bibliographic record only.
