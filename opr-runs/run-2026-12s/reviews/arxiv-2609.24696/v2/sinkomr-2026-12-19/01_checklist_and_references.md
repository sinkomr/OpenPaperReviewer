# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) magneto-Raman spectroscopy of crystal-field excitations (unpolarized, backscattering, Faraday geometry, 2 K and 5 K, up to 14 T); (2) single-ion CEF plus Zeeman calculation (Eqs. 1–2, Table I); (3) two-state exchange (motional-narrowing) line-shape modelling (Eq. 3); (4) SQUID magnetometry (MPMS, 2 K, up to 7 T); (5) floating-zone crystal growth and X-ray alignment. Ad hoc items were written for (1), (2) and (3), which carry the headline; (4) and (5) have only the core items.

### Core card items

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier, or is a reason given? | C-AVAILABILITY 1 | whole paper (p. 8) |
| P-2 | Is the analysis code available or the analysis precise enough to repeat (Eq. 3 parameters, Γ, ωm, weights)? | C-AVAILABILITY 2 | Sec. II.C, Fig. 3d,e |
| P-3 | Does each reported quantity carry an uncertainty and a stated method? | C-UNCERTAINTY 1 | Table II, Fig. 1d, Fig. 3, ωf = 2 meV |
| P-4 | Are uncertainties carried into derived quantities (ratio 0.247, ωf, Zeeman shifts)? | C-UNCERTAINTY 2 | p. 4, p. 6 |
| P-5 | Is calibration described (energy axis, temperature at the sample, field, magnetization scale)? | C-UNCERTAINTY 3 | Sec. IV, Fig. 4 |
| P-6 | Is there a control in which the effect should be absent, and is it absent? | C-CONTROLS 1 | α line, B ∥ [100] data |
| P-7 | Were randomization, blinding or a fixed analysis used? | C-CONTROLS 2 | whole paper |
| P-8 | Is each ordinary alternative to the fluctuation interpretation tested by a measurement, not only argued against? | C-CONTROLS 3 | Sec. II.B–III |
| P-9 | Is each processing step (χ″ conversion, background, smoothing, normalization, offsets) described? | C-PROCESSING 1 | Figs. 1–3 |
| P-10 | Are unprocessed data shown or available for the headline spectra? | C-PROCESSING 2 | Fig. 3c |
| P-11 | Do the features the claims rest on survive reasonable processing changes? | C-PROCESSING 3 | Fig. 3c (line width and position of β line) |
| P-12 | For each tier-3 claim, is the evidence stronger than for a routine result? | C-EVIDENCE 1 | fluctuation claim, magnetization claim, quadrupole claim |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | fluctuation claim |
| P-14 | Does each conclusion in the abstract and final section trace to a result, at the same strength? | C-EVIDENCE 3 | Abstract, Sec. III |
| P-15 | Does any value lie beyond an established limit, unremarked? | C-EVIDENCE 4 | fluctuation rate at 14 T; moment sizes |
| P-16 | Are samples, conditions and numbers the same wherever they appear? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can quoted derived numbers be recomputed? | C-CONSISTENCY 2 | 0.247 vs 0.33, 70 %, 2ΔωZ = 1.4 meV, Table II |
| P-18 | Does each figure show what the text says, with readable axes? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-19 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 1b, 2b, 2c, 3c |
| P-20 | Is the number of independent samples stated and justified? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Sec. II, III |
| P-22 | Are analysis choices (which data shown, parameter choices) disclosed? | C-STATISTICS 3 | Fig. 3c,e, ωf choice |
| P-23 | Is the scatter in the data what the measurement should give; are calculated curves marked? | C-STATISTICS 4 | Figs. 2–3 |

Dropped core items: none. P-7 and P-21 apply only in a limited way (no group comparison or significance test is made) and are answered as such in Phase 5.

### Ad hoc items

| Id | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Are the "expected" static line positions for α and β in B ∥ [111] taken from the full CEF plus Zeeman diagonalization (including the field component transverse to each local axis and the transverse field Δi), and is that calculation shown against peak positions read from the spectra? | CEF + Zeeman | Table I of the paper (from [17]); the disorder model of C-002. Unverified judgement for the general standard. | Fig. 3b,c |
| P-25 | Is the sample temperature under illumination established independently of the cryostat set point (power dependence, anti-Stokes/Stokes ratio, or an internal thermometer such as the thermal population of G2)? | Raman | None opened: unverified judgement. | Sec. IV, Fig. 2c,d |
| P-26 | Is the exchange line-shape model consistent with detailed balance, are all its inputs (Γ, ωm, weights, rate convention) stated, and is the rate obtained by a fit with an uncertainty? | line-shape model | None opened: unverified judgement (standard two-site exchange theory; the paper cites [23] for it). | Eq. 3, Fig. 3d,e |
| P-27 | Is the interpretation tested against the temperature and field-angle dependence of the anomalous line, which a fluctuation scenario and static mechanisms predict differently? | Raman | None needed: logic. | Sec. II.B–C |
| P-28 | Is the measured magnetization compared with the single-ion expectation for the same crystal orientation, using a stated moment and calibration, before a deficit is attributed to one orientation? | magnetometry | C-001 (reports M[111] ≈ 1 µB against about 1.2 µB expected, 90 mK) | Fig. 4, Sec. III |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the identifiers I found by searching Crossref and arXiv with the reference text; the paper's own reference list gives no DOIs or titles, so first author, year and journal were compared, and the titles were read by hand against each claim's use. All ten records checked were found and match (first author and year agree). No correction, expression of concern or retraction was reported for any of them.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Wen et al., PRL 118, 107206 (2017) | source of a number (transverse field Δi = 0.3 meV) and basis of the disorder alternative | p. 1, 3, 4 | matches (doi:10.1103/physrevlett.118.107206) | none found | high |
| [11] Tang et al., JPS Conf. Proc. 30, 011090 (2020) | sole support for the 2 T spin-orbital-liquid to polarized transition, the "reduced magnetization" and the crossover extrapolation | p. 1, 6, 7 | matches (doi:10.7566/jpscp.30.011090) | none found | high |
| [16] Petit et al., PRB 94, 165153 (2016) | sole support for the neutron-diffraction statements and for "magnetization lower than expected" | p. 2, 6, 7 | matches (arXiv:1609.01391; the arXiv record gives the title, I did not see the PRB volume and page in it) | none found | high |
| [17] Xu et al., PRB 104, 075125 (2021) | source of the CEF parameters (Table I), the six-line assignment and the vibronic picture | p. 2, 3 | matches (doi:10.1103/physrevb.104.075125) | none found | high |
| [14] Lhotel et al., Nat. Commun. 9, 3786 (2018) | comparison: dynamic kagome ice in Nd2Zr2O7 | p. 2, 4, 6 | matches (doi:10.1038/s41467-018-06212-2) | none found | medium |
| [13] Bojesen and Onoda, PRL 119, 227204 (2017) | theoretical basis of kagome ice in [111] field | p. 1, 6 | matches (doi:10.1103/physrevlett.119.227204) | none found | medium |
| [12] An, Desrochers, Kim, PRB 112, 195109 (2025) | theory: quadrupole component may dominate | p. 1, 7 | matches on author, year and volume (doi:10.1103/g5zf-hrb5); article number not checked | none found | medium |
| [15] Schaffer, Bhattacharjee, Kim, PRB 88, 174405 (2013) | theory: spin-orbital liquid on a kagome lattice of non-Kramers ions, Raman signature | p. 2, 7 | not checked (no identifier given; lookup rate-limited) | not checked | medium |
| [23] Kubo, Adv. Chem. Phys. 15, 101 (1969) | theoretical basis of the line-shape model | p. 5 | not checked | not checked | medium |
| [34] Koohpayeh et al., J. Cryst. Growth 402, 291 (2014) | basis of the crystal-growth method | p. 8 | matches (doi:10.1016/j.jcrysgro.2014.06.037) | none found | low |
| [18] Martin et al., PRX 7, 041028 (2017) | background (ground-doublet splitting) | p. 2 | matches (doi:10.1103/physrevx.7.041028) | none found | low |
| [33] Muhammad et al., PRB 114, 105139 (2026) | comparison (broadening in Nd2Zr2O7) | p. 7 | matches (doi:10.1103/3kmk-l7td) | none found | low |

Background, low priority, not individually checked unless listed above: [1]–[9], [19]–[22], [24]–[32]. None is known to carry a notice; I did not look up their records, so they are marked not checked. [21] (Xu et al., PRB 105, 075137) is cited for phonons involving oxygen movement (p. 3) and [22] (Ross et al., PRL 103, 227202) for the magnetic structure of pyrochlores in [111] field (p. 4); the claim at p. 4 that "similar to other pyrochlores [14, 22]" the planes alternate along [111] is textbook geometry and does not lean on [22].

**Incomplete or placeholder citations.** None found. The reference list has no titles or DOIs, so every record had to be located by search; that is a form issue, not an error.

**Relevant work not cited.** I can name none from a source I opened that a reader would expect and that is missing; I did not search the literature for omissions.

### Reading list for Phase 4 (fixed at the end of Phase 2)

[16] (read), [10] (read), [14] (read), [11] (attempted; the host was refused by the network policy, so only the bibliographic record was reached), [17] (attempted; no open copy found, record only). [23] could not be reached (book chapter).
