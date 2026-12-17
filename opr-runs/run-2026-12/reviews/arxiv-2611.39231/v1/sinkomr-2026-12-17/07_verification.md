# Verification log

Done in a fresh context: yes (a separate agent that had the skill folder, the paper and files 00 to 06, and not the reasoning that produced them)
Web access: yes (arXiv full texts re-fetched in this pass; APS abstract pages opened for [14], [33], [36], [37]; the arXiv landing page of the paper reopened; Crossref was rate-limited, so records were checked with `scripts/verify_citations.py` from the shared cache)

## 1. Sources

Sources whose result is error or could not open. No source was found misattributed, unsupported or nonexistent. Two sources were read only as abstracts and the abstract does not settle the statement the review uses them for.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Camley, Grünberg, Mayr, PRB 26, 2609 ([33]) | abstract | could not open beyond the abstract (full text paywalled); the abstract ties the asymmetry to the spin-spin correlation, which contributes "in absorptive materials", and does not say whether surface localization is also required | none | keep status unverified; C-05 and C-07 already say "abstract only" and stay Major on the paper's own gaps (no calculated profile or cross-section, no asymmetry against k) |
| C-007 | Rodriguez et al., PRL 132, 246701 ([14]) | abstract | could not open beyond the abstract | none | keep status unverified; the quantitative check of B-05 rests on C-002 |
| C-011 to C-016 | checklist benchmarks (Demokritov et al. 2001; Scarponi et al. 2017; JCGM 100:2008; Kalinikos and Slavin 1986; Wilkinson et al. 2016; Munafò et al. 2017) | metadata | record confirmed by `verify_citations.py` (16 of 16 records match); content not opened | none | keep status unverified; no verdict rests on them. The Wilkinson record carries an addendum (doi:10.1038/s41597-019-0009-6), irrelevant to its use as a benchmark |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-009, C-010 (8 sources). C-001 to C-005 and C-010 were re-fetched as arXiv full texts in this pass (file sizes identical to the copies the review used) and each statement the review attaches to them was found in the text: C-001 Table 1 (0.59 / 0.62 / 0.61 THz centres, FWHM 0.52 / 0.57 / 0.58 THz), "did not observe any measurable effect" up to 100 mT, "approximately 200 GHz" at 10 T, µ0Ms 0.95 and 0.93 T, and the inertial coefficient ατ in its Eq. 2 and Eq. 4; C-002 Eq. 12 and "up to 12% in the magnetic field of 10T"; C-003 "exact same group velocity"; C-004 "spatially nonlocal and time-dependent prefactor" and the cos(2kF|n−n'|) term in a 1D tight-binding chain; C-005 unbounded medium and elliptical polarization, and its statement that the surface nature of nutation waves was predicted in a film paper that is C-010; C-010 "backward waves", magnetostatic limit with exchange neglected. C-008 ("up to 22.5 km/s", about 10 µm, erratum PRL 131, 079903) and C-009 ("a few 10 km/s", wave vectors to about 24 rad/µm) were read as abstracts, which give exactly what the review uses, so they are marked confirmed at abstract level (the review had them as unverified; the review did not rely on more than the abstract says).

## 2. Numbers

Every figure the review derived was recomputed from values read again off 300 and 600 dpi crops of Figs. 1 and 2 (point values of Fig. 2a agree with 00_extraction.md; Fig. 1b peaks at 14.1, 18.9, 31.3 and 50.2 GHz from the axis ticks; Fig. 1d Stokes (+H) peak 127.7 at −522 GHz from pixel positions and tick spacing, FWHM about 65 ± 3 GHz by a crude half-height crossing against the review's 62 ± 3 GHz, which changes nothing downstream).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 00, D-01 | f0 = 507.6 ± 2.0 GHz, a = 0.0508 ± 0.0072 GHz µm², χ² 4.8 (12 dof) | 507.6 ± 2.0; 0.0508 ± 0.0072; 4.77 | weighted least squares of f = f0 + a k² on the 14 points with the plotted error bars | yes |
| D-01 | linear fit χ² 9.5; constant 55 | 9.47; 54.8 | same | yes |
| D-01 | linear-form velocity about 8.7 km/s | 8.67 km/s | 2π × 1.379 GHz µm | yes |
| D-05 | exchange velocity 0.17 km/s at 24 rad/µm | 0.169 km/s | 2 × (1.76e11 × 2e-17 = 3.52e-6 m²/s) × 24e6 | yes |
| D-05 | parabola velocity 15 km/s at 24 rad/µm | 15.3 km/s | 2π × 2 × 5.078e-5 m²/s × 24e6 | yes |
| D-05 | ratio about 91 (78 to 103) | 90.6 (77.8 to 103.5) | 2π a / Dω, a ± 1σ | yes |
| D-05 | ratio about 50 with Dω = 3.6e-17 | 50 | 90.6 / 1.8 | yes |
| D-04 | Dω about 3.6e-17 γ T m² from peaks 19.0, 31.3, about 50 GHz | 3.6e-17 reproduces the differences (n = 1, 2, 3 gives 4.0, 15.9, 35.8 GHz above the n = 0 mode; 19.0 − 14.3 = 4.7, 31.3 − 14.3 = 17.0, 50 − 14.3 = 35.7), 2e-17 gives 2.2, 8.8, 19.9 | Dω (nπ/50 nm)² / 2π | yes (a linear-in-Dk² reading; a square-root frequency law would raise the inferred Dω, not lower it) |
| B-03 | n ≈ 15 (about 11 at 3.6e-17) | 15.2; 11.3 | k = sqrt(2π × 508 GHz / Dω), n = kd/π, d = 50 nm | yes |
| E-04, E-05 | −η2/η0² = 3.1e-4 m²/s; η2 ≈ −3e-29 s m²; ℓη = 9.9 ± 0.7 nm | 3.19e-4 − 3.5e-6 = 3.16e-4; −3.10e-29; 9.95 (9.2 to 10.6) nm; η0 = 0.3136 ps | 2π a − Dω; × η0²; sqrt((2π a − Dω) η0) | yes (the review's ± 0.7 nm matches the ±1σ range) |
| E-05 | 20 nm needs about four times the curvature | ℓη ∝ sqrt(curvature): 2 × 9.95 = 19.9 needs 4.0 times | ratio of squares | yes |
| E-06 | variation of η about 5% | 5.2% | ℓη² k² = (9.95 nm × 23 rad/µm)² | yes |
| C-01, F-04, F-05 | amplitude decay time 5.1 ps; decay length 50 and 75 nm at 15 and 23 rad/µm; wavelengths 420 and 270 nm | 5.13 ps; 49 and 75 nm; 419 and 273 nm | τ = 1/(π × 62 GHz); L = vg τ, vg = 2π × 2a k; λ = 2π/k | yes |
| A-02 | k ceiling 23.6 rad/µm; sinθ ≈ 0.97 | 23.62; 0.974 | 4π/532 nm | yes |
| B-09, 05 | free spectral range 750 GHz; peak at 0.7 of it | 750 GHz; 0.70 | c/(2 × 0.20 mm); 523/750 | yes |
| B-02 | 1/(γη) ≈ 18 T | 18.1 T | 1/(1.76e11 × 3.136e-13) | yes |
| C-04 | peak-above-baseline ratio about 3.0; thermal ratio ≈ 1.09 | 3.06; 1.087 | (127.7 − 39)/(68 − 39); exp(hf/kT) at 520 GHz, 300 K | yes |
| B-04 | 21 ± 2 GHz/T; about 7% | 21.4 GHz/T; 7.1% | (540.5 − 503.5)/(1.9 − 0.17); 37/520 | yes |
| 06 §1, §2, I-4; 03 C-01, D-05 | rise "about 28 GHz" or "25 to 29 GHz" between 5 and 23 rad/µm | 24 (Stokes), 25 (anti-Stokes), 25.6 (fit) GHz; the 29 GHz is the fit from k = 1 to 24 rad/µm | 0.0508 × (23² − 5²) | no: wording corrected to "about 25 GHz" (see section 6, item 3) |

## 3. Quotations

All 42 claim texts in the registry were compared with `paper.txt` by script, first exactly after whitespace normalization (34 exact, 3 matching with numbers or symbols ignored) and then with hyphens and spaces ignored: all 42 match. The 5 that failed the exact match (C-03, C-07, C-09, D-05, F-03) differ only in a hyphen lost at a line break in the text extraction ("high-frequency", "anti-Stokes", "exchange-based", "spin-inertial"), and were checked by hand on the rendered PDF page. A-01, D-04 and D-07 differ only in superscripts and subscripts (Ni81 Fe19, 10−17 T m2, [35–37]). Page numbers of all 42 claims were checked against the page breaks of `paper.txt` and agree (page 1 = title page, Conclusions begin on p. 4 and continue on p. 5).

Every other quoted string of 12 or more characters in files 00 to 06 (about 60) was matched against the paper and against the full texts of the sources. Not verbatim, corrected: the short quotation "route to wave functionality" (03 group F, 06) omitted "terahertz"; the quotation "of a different film thickness and substrate" (06 I-1) is "with a different film thickness and substrate" in the paper; the claim block C-07 had "antiStokes" for "anti-Stokes". Quotations from sources: the APS abstract quotations in ref_33 ("absorptive materials") and ref_37 ("up to 22.5 km/s", "a few 10 km/s") were checked against the abstract pages in this pass and are verbatim.

Figure readings re-checked on 300 and 600 dpi crops: Fig. 1b peaks, Fig. 1c (11 field points from 0.17 to 1.9 T, 503 to 541 GHz, band 508 to 533 GHz, three series), Fig. 1d and 1e peak heights and positions, Fig. 2a (all 14 points) and Fig. 2b (15 km/s at 24 rad/µm). No reading needed correcting.

## 4. Consistency

Verdict, severity, confidence and tier of all 42 claims in the Appendix A table of the synthesis equal those of the scrutiny blocks and of `claims.json` (checked by script, no differences). The six group summaries match the counts in the blocks. Counts: 17 Supported, 17 Partially Supported, 8 Unsupported, 0 Contradicted, 0 Cannot Evaluate; severities 17 none, 14 Minor, 11 Major, 0 Critical; 8 headline claims, each with the severity the headline rule gives (Supported none; Partially Supported Major). The six issues of section 3.2 of the synthesis cover all 11 Major claims. No claim is blocked by another: each claim that depends on a failing claim also has its own gap.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 (control sample, Major) | The control is a supporting check; the identification also rests on the field dependence, the frequency and the k ∥ M null, and the data are available on request | yes, in B-09 and Topic 2 | none | the paper's own p. 3 sentence calls the control strong support ("strongly support"); the assertion has no data in Figs. 1 and 2 |
| B-09 (identification, Major) | The frequency, the 21 GHz/T field shift of the predicted sign and the magnetic symmetry together fit only the inertial mode | yes, B-09 says "plausible and probably right" and lists the missing linewidth discussion (factor about 9 against [19]), the unspecified fit and the unshown control | none | headline narrowed to "consistent with", which is the Major test; stays Major |
| C-01 (propagating, Major) | In BLS a peak at a defined k with f(k) rising is the standard evidence of a propagating branch; propagation length is not required | yes, in C-01 (decay length 0.1 to 0.3 wavelength, k·L of about 0.7 to 1.7, from the paper's own 62 GHz width) | none | Fig. 1d width and Fig. 2b velocity give L = vg/(π × FWHM); the narrower statement (finite-k dispersive excitation) stands, so Major and not Critical |
| C-05 (chiral surface waves, Major) | Field-odd asymmetry present for k ⊥ M and absent for k ∥ M is the signature of Damon-Eshbach-type chirality | yes, C-05 grants the symmetry and says it is also what the magneto-optic term of an absorbing film gives | none | Fig. 1d, 1e; the narrower statement stands |
| C-06 (localization stated, Major) | Eq. 2 is the established Damon-Eshbach sign rule and the framework is cited | yes, C-06 grants the sign rule and says the localization at 0.5 THz, kd of 0.25 to 1.15, is untested and that [30] to [32] do not contain the film result | none | C-005 treats an unbounded medium; the film paper (C-010) predicts backward low-velocity waves in the magnetostatic limit |
| C-07 ("directly corroborates", Major) | The 10 nm optical penetration gives unequal overlap with the top and bottom surface waves, as the text argues | yes | none | no calculated magnitude and no k or thickness dependence; "directly" is stronger than the evidence |
| C-08 (asymmetry grows with k, Major) | A secondary observation; the headline rests on the field reversal and the k ∥ M null | partly: C-05 treats it as the one discriminating test | none (re-rated on the rubric alone; it stays Major because it is the only test the paper offers that could separate surface localization from the magneto-optic asymmetry, so the headline chirality claim lacks it) | p. 3 "we observe an increasing intensity asymmetry"; no figure shows it |
| D-05 (two orders, Major) | The ratio follows from Fig. 2 and agrees with the text (91 recomputed); the instrumental alternatives are speculative | yes; the review confirms the ratio and ranks the instrumental items as untested, not as findings | none | the narrower statement stands (50 to 100 times, one film); the stiffness factor 1.8 from Fig. 1b and the missing control justify Major |
| D-06 (control dispersion, Major) | As B-08 | yes | none | p. 4 sentence has no data; it is the only replication offered for a tier-3 claim |
| E-03 (nonlocal inertia, Major) | The wording is "pointing to" and "can be captured", with a stated precedent in [9] | yes, E-03 says the wording is close to the strongest reading, and Major is for the interpretation of the headline | none | η2 is fitted to one curvature; no alternative is excluded; [9] gives a lattice-scale model |
| F-04 (route to functionality, Major) | The sentence is a statement of prospect, like any conclusion | yes | none | p. 5 says "These findings establish ... an experimentally accessible route"; only thermal BLS detection is shown; narrower statement stands |

No verdict and no severity was changed on the merits.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Short quotations not verbatim: "route to wave functionality", "of a different film thickness and substrate" | restored the paper's words | 03_scrutiny/group_F.md, 06_synthesis.md | F-04, B-08 | no |
| 2 | Claim block C-07 quoted "antiStokes" (line-break artifact) | "anti-Stokes" | 03_scrutiny/group_C.md | C-07 | no |
| 3 | The rise of f between 5 and 23 rad/µm was given as "about 28 GHz" or "25 to 29 GHz"; the data and fit give 24 to 25.6 GHz (29 GHz is the fit from k = 1 to 24) | "about 25 GHz" | 06_synthesis.md (summary, section 2, I-4), 03_scrutiny/group_C.md, group_D.md | C-01, D-05 | no |
| 4 | C-01 said [37] and [36] show waves "of about 10 km/s"; the abstracts give up to 22.5 km/s ([37]) and a few 10 km/s ([36]), with about 10 µm propagation for [37] only | restated with those values, citing C-008 and C-009 | 03_scrutiny/group_C.md | C-01 | no |
| 5 | Citation status of C-008 and C-009 was unverified although their abstracts were opened and give what the review uses | confirmed at abstract level; Appendix B and section 6 of the synthesis updated | 06_synthesis.md, citations.json | D-07 | no |
| 6 | The header of the synthesis said "pending", and run.json had no Phase 7 entries | Citation verification set to partial; finished date, verification context and the model entry for Phase 7 written; prompt.md note updated | 06_synthesis.md, run.json, prompt.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and no remaining "25 to 29 GHz", "28 GHz between 5 and 23", "antiStokes" or non-verbatim short quotation.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Camley et al., abstract only; the alternative magneto-optic origin of the Stokes/anti-Stokes asymmetry in C-05 and C-07 and issue I-3), C-007 (Rodriguez et al., abstract only; no finding rests on it), and the checklist benchmarks C-011 to C-016 (records confirmed, content not opened; no finding rests on them). No finding is Contradicted or Critical, so none depends on an unverified source in the way the phase forbids.
