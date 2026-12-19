# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) polarised inelastic neutron scattering (ThALES) with spin-flip cross sections; (2) unpolarised time-of-flight and triple-axis INS with magnetic form-factor analysis; (3) a microscopic RKKY/RPA model with a weak-coupling gap-equation analysis of pairing; (4) estimates from uniform magnetic susceptibility. Ad hoc items were written for techniques (1), (2) and (3). Technique (4) is covered by the core cards. There are no user concerns (standard review).

Dropped core item: C-CONTROLS 2 (randomisation and blinding), which does not apply to a neutron-scattering measurement on a single sample set.

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; p. 23 |
| P-2 | Is the analysis code available, or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | Figs. 2–4; pp. 5–6, 14–19 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Fig. 3c, Fig. 2e–g; pp. 5, 11 |
| P-4 | Are uncertainties carried through into derived quantities (M_a, M_b, M_c; Δ1, t; h*)? | C-UNCERTAINTY 2 | Fig. 3c; pp. 11, 19 |
| P-5 | Is the calibration of each instrument described (flipping ratio, resolution, intensity normalisation)? | C-UNCERTAINTY 3 | pp. 5, 14 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown to be absent? (here: a channel or Q position where M_b = 0 would be tested against a known non-zero projection) | C-CONTROLS 1 | Fig. 3 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | Secs. 3, 4.7, 4.8 |
| P-8 | Is each step from raw data to plotted result described well enough to repeat (BG, F², projection, symmetrisation, Ei merging)? | C-PROCESSING 1 | Figs. 2, 3 |
| P-9 | Is unprocessed data shown or available next to processed data for the headline result? | C-PROCESSING 2 | Fig. 3d–f versus g–i; NSF channels |
| P-10 | Do the features a claim rests on survive reasonable changes to the processing choices? | C-PROCESSING 3 | Fig. 3c; Fig. 2e, g |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | O(2)/QCP claim; d ∥ b claim |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Secs. 2–4 |
| P-13 | Does each conclusion in the abstract and conclusion match a specific result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; Sec. 5 |
| P-14 | Does any quoted value lie beyond an established limit (Pauli limit, form-factor, energy scales)? | C-EVIDENCE 4 | Eqs. 36–38; p. 11 |
| P-15 | Are the same samples, energies and values given everywhere (text, captions, figures, abstract versions)? | C-CONSISTENCY 1 | pp. 5–6; Fig. 3 |
| P-16 | Can the quoted numbers be reproduced from the values given? | C-CONSISTENCY 2 | p. 11; Fig. 4 |
| P-17 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Fig. 3g–i; Fig. 2e |
| P-18 | Where two panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2b–d, g; Fig. 3d–i |
| P-19 | Is the number of independent samples stated, with what counts as one? | C-STATISTICS 1 | Sec. 6.2, 6.3 |
| P-20 | Are conclusions based on effect sizes with uncertainties and not only thresholds? | C-STATISTICS 2 | "no observable magnitude along b" |
| P-21 | Were analysis choices (which energies/l-points to show, background form) disclosed? | C-STATISTICS 3 | Fig. 3 |
| P-22 | Is the scatter the size the stated measurement should give? | C-STATISTICS 4 | Fig. 3d–i; Fig. 2e |

### Ad hoc items (technique-specific)

Benchmark sources: C-004 is Liu et al., PRB 85, 214516 (opened in full in this run). C-001 is Knafo et al., PRB 104, L100409 (opened in full). C-010 is Scalapino, Rev. Mod. Phys. 84, 1383 (2012) (only the bibliographic record was confirmed, so items that rest on it are marked unverified judgement). Citation ids are defined in `citations.json`.

| Id | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Is the polarisation correction done per neutron-polarisation channel (flipping ratios for x, y and z, with SF and NSF used together so that channel-dependent backgrounds cancel), or is it justified that backgrounds are equal across channels? | polarised INS | C-004 (Eqs. 2–3: backgrounds B1, B2, B3 per channel; R measured for all three polarisations) | p. 5; Fig. 3d–f |
| P-24 | Is the out-of-plane (b) component quantified as an upper limit relative to the in-plane components, with the sensitivity at each (l, θ) stated? | polarised INS | C-004 (M_y = M_110 sin²θ + M_001 cos²θ; the out-of-plane component is obtained from several Q) | Fig. 3b, c |
| P-25 | Are the form-factor and structure-factor corrections used to compare l = 0, 1, 2, 3 defined (d_dimer, valence, J0 only), and do the plotted curves follow from them? | polarised and unpolarised INS | C-001 (Supplementary Eq. S3: F² = f²sin²α cos²(πQ_l d1/c), d1 = 3.72 Å) | Eqs. 13–14; Figs. 2g, 3g–i |
| P-26 | Is the comparison of unpolarised l-scans between a-only and a+c fluctuations quantified (fit quality for each hypothesis, the same background and form factor for both)? | unpolarised INS | C-001 (fits for μ ∥ a, b, c shown side by side in Supplementary Fig. S4) | Fig. 2g |
| P-27 | Is the energy and temperature dependence of the isotropy tested where the pairing-relevant fluctuations are (below and above Tc; at the resonance energy ≈ 1 meV)? | polarised INS | none opened; unverified judgement (C-010) | p. 5; Fig. 3 |
| P-28 | Which parameters of the model curves compared with the data (Fig. 2b, e, f) are fitted to those data and which are predicted by the microscopic calculation? | RPA model | none opened; unverified judgement (C-010) | Eq. 8; Fig. 2 |
| P-29 | Are the model inputs (anisotropy D^γ, molecular-field constants, moment size, δ_c, exchange maximum position) taken from sources consistent with the O(2) assumption and the measured Q of the peak? | RPA model | none opened; unverified judgement (C-010) | pp. 9, 11; Fig. 4 |
| P-30 | Does the pairing conclusion (d ∥ b, B1u) hold up against the observations the paper says motivated the triplet picture (Pauli-exceeding H_c2 along b, Knight shift)? | gap-equation analysis | none opened; unverified judgement (C-010) | pp. 12, 19 |

## Part B: Reference triage

Record check: a lookup of every DOI or arXiv identifier with `verify_citations.py` (Crossref and arXiv records, run 2026-12-18) on 56 references: all 56 matched on first author and year; titles agreed or the reference text gave no title that could be compared. Ref. 39 has no identifier in the paper; a Crossref title search found a record with the same title, journal and year (J. Phys.: Condens. Matter, 2023; DOI 10.1088/1361-648x/ace57a); the first author was not compared. Recorded as matches. Refs. 32 and 42 are arXiv preprints. Only ref. 55 carries a notice (see below).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 23 Knafo 2021 | sole support for "assumed" a-axis Ising fluctuations and for the form-factor analysis the paper reuses | p. 3 (Fig. 2g text), p. 11, p. 13 (conclusion (ii)) | matches | none found | high |
| 25 Duan 2021 | source of the data in Fig. 2b–f ("some of the data were published"); earlier "highly anisotropic … along the a-axis" conclusion | pp. 3, 10 | matches | none found | high |
| 42 Scott 2026 (arXiv) | source of D^γ ratios and of the susceptibility-based estimates of Δ1 and t; the paper's own theory preprint | pp. 9, 11, 19 | matches (arXiv record) | none | high |
| 13 Liu 2012 | basis of the method for determining M_b from several l | p. 5 | matches | none found | high |
| 41 Eaton 2024 | tight-binding model and Fermi surface "fitted independently to quantum oscillations data" | p. 6, p. 14 | matches | none found | high |
| 52 Tei 2024 | the "previous model" with Ising anisotropy that the pairing analysis revises | pp. 12, 19 | matches | none found | high |
| 24 Butch 2022 | background (INS found only AFM fluctuations) | p. 2, p. 12 | matches | none found | medium |
| 27 Halloran 2025 | dispersions "consistent with previous work" | p. 3 | matches | none found | medium |
| 26 Raymond 2021 | background (Y-point resonance) | p. 2 | matches | none found | medium |
| 22 Duan 2020 | background (INS found only AFM fluctuations) | p. 2 | matches | none found | medium |
| 21 Matsumura 2026, 49 Matsumura 2023, 50 Kitagawa 2024 | source of H_c and Δχ in Eqs. 36–38; Knight shift | pp. 2, 12, 19 | matches | none found | medium |
| 48 Li 2021 | uniform-susceptibility values used for λ^γ, a:c ratio ≈ 4 | p. 11 | matches | none found | medium |
| 28 Moon 1969 | polarisation-analysis method | p. 5 | matches | none found | medium |
| 40 Christovam 2024 | 5f² configuration basis of the model | p. 6 | matches | none found | medium |
| 54 Hakuno 2024, 55 Haruna 2024 | other pairing models, described in Sec. 6.5.1 | p. 19 | matches | ref. 55: an erratum (J. Phys. Soc. Jpn. 95, 018001, 2026, DOI 10.7566/jpsj.95.018001) is attached to the record; its content was not opened | low (background) |
| 46 Lazarides 2009, 47 Pokrovsky 1979 | basis of the soliton criterion in Eq. 9 | p. 11 | matches | none found | medium |
| 57 Tokunaga 2023, 51 Knafo 2025 | background for the b-axis fluctuations and the pressure AFM order | pp. 12, 20 | matches | none found | low |
| 32 Weinberger 2026, 33 Azari 2025, 56 Scott 2025, 34–38, 43–45 | background and theory context | pp. 6–7, 9–10 | matches | none found | low |

Background, low priority: refs. 1–12, 14–20, 29–31, 34–39, 43–45, 53 (all matched). Ref. 12 and 14–15 are cited for polarised-neutron results on iron-based superconductors; Ref. 18 for FeSe; these are context.

Incomplete or placeholder items in the paper: (1) the "Additional information" section (p. 23) is unfilled template text, including a mandatory competing-interests statement; (2) the author-contribution statement names initials (C.D., A.P., K.K.F., T.M.W.) that do not match the printed author list; (3) the main text points to supplementary material that is not part of the submission (Q-7 in `00_extraction.md`); (4) ref. 39 has no DOI; (5) "UT2" appears for UTe2 on p. 2.

Relevant uncited work: none that I can name from a source opened in this run.

The reading list for Phase 4 is fixed in Phase 2.
