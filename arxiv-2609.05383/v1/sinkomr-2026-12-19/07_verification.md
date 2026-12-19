# Verification log

Done in a fresh context: yes (a separate checker that had the phase files and the paper, not the reasoning that produced them)
Web access: yes

## 1. Sources

`citations.json` holds all 18 sources (C-001 to C-018). Sources whose result is "could not open" or only a record check are listed here; none was found to be an error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Röhlsberger et al., PRL 89, 237201 (2002) | metadata (Crossref matches; APS page HTTP 403) | could not open | none found | stays unverified; C-01 and Topic 3 use it only as a record |
| C-005 | Röhlsberger, monograph (2004) | none (publisher host refused by proxy) | could not open | none found | stays unverified; C-02 is judged from the paper's own errors |
| C-006, C-009 | Blundell and Bland 1992; Causer et al. 2023 | metadata (records match; Crossref abstract of C-009 read) | could not open for the statement | none found | unverified; B-05 now says its argument does not rest on them |
| C-007, C-008 | Vansteenkiste et al. 2014; Hellman et al. 2017 | metadata / arXiv abstract (C-008) | abstract does not address the benchmark statement | none found | unverified |
| C-010 to C-016 | Willing, Schlage (refs. 24, 28), Bubendorff, refs. 31–34, Cullity, JCGM 100 | none | could not open | none found | added to citations.json (they were named in blocks but had no entry); unverified |
| C-017, C-018 | Wilkinson et al. 2016; Munafò et al. 2017 | metadata (Crossref matches) | could not open | none found | added; unverified |

Valid (opened in this run, support the statement attached to them): C-001 (full text, Sci. Rep. 5, 16153: "When the external field is removed, the trilayer can relax into the metastable state, where the helix exists"; also "stays stable without the presence of an external magnetic field", φg adjustable 0–90° by OID, "a few kJ/m3", FMR filter), C-002 (full text, Sci. Rep. 6, 33986: Dy-Fe, PNR at 15 K), C-003 (arXiv:1312.4342 abstract: integer-twist helices; the partial 40–70° twists here are a different regime) (3 sources). Record lookup by `verify_citations.py`: 10 matches, 8 without identifier; the C-003 year flag is the preprint date (2013) against the PRL (2014).

No Contradicted verdict and no Critical severity rests on an unverified source. The Major findings rest on the paper's own text and figures; C-001 supports the "metastable" remark in D-01 and E-01 and was opened. B-05 (now Minor) mentions C-006 and C-009 for standard practice only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 thin total | 50.4 ± 2.5° | 50.43 ± 2.53° | 79.7 − 29.27; √(2.4² + 0.8²) | yes |
| C-05 centre total | 57.7 ± 2.6° | 57.67 ± 2.56° | 81.54 − 23.87; √(2.4² + 0.9²) | yes |
| C-05 thick total | 40.8 ± 1.9° (46.4° with 15.65°) | 40.77 ± 1.93°; 46.35° | 62 − 21.23; √(1.8² + 0.7²); 62 − 15.65 | yes |
| C-05 paper's 42, 57, 51 | within 1.5° | 42 uses 20° (Fig. 7b) = 42.0; 57.7; 50.4 | as above | yes |
| C-05 centre − thin | 7.2 ± 3.6° (2.0σ) | 7.24 ± 3.60 = 2.01σ | √(2.56² + 2.53²) | yes |
| C-05 centre − thick | 16.9 ± 3.2° (5.3σ) | 16.90 ± 3.21 = 5.27σ | √(2.56² + 1.93²) | yes |
| C-05 thin − thick | 9.7 ± 3.2° (3.0σ) | 9.66 ± 3.18 = 3.04σ | √(2.53² + 1.93²) | yes |
| D-10 thick vs centre / thin | 19.5 ± 3.0° (6.5σ); 17.7 ± 3.0° (5.9σ) | 19.54 ± 3.0 = 6.51σ; 17.7 ± 3.0 = 5.90σ | 81.54 − 62; 79.7 − 62; √(2.4² + 1.8²) | yes |
| D-09 | 5.4 ± 1.2° (4.5σ); 2.6 ± 1.1° (2.4σ) | 5.40 ± 1.20 = 4.48σ; 2.64 ± 1.14 = 2.32σ | 29.27 − 23.87; 23.87 − 21.23 | 2.4σ corrected to 2.3σ |
| B-02 SLD to moment | 1.3 μB gives 2.97 × 10^-6 Å^-2; 2.8 is 1.2 μB | 2.974 × 10^-6 Å^-2; 2.83 → 1.24 μB | 8.49 × 10^22 cm^-3 × 0.2695 × 10^-12 cm/μB × 1.3 μB = 2.97 × 10^10 cm^-2 = 2.97 × 10^-6 Å^-2 | yes |
| B-05 SLD ratio | 1.7/2.8 ≈ 0.6 | 1.68/2.83 = 0.594 (re-read, see below) | direct | yes |
| B-05 SQUID ratio | 0.78/1.3 = 0.6 | 0.78/1.30 = 0.60 | Fig. S3a: 1.3 μB at the 110 mT arrow, remanence ≈ 0.77–0.78 (inset); 1.58 at 1 T | yes |
| A-05 Ku/Ms rescaling | Ms from 1.3 μB ≈ 1.0 × 10^6 A/m, factor ≈ 0.6 | 1.024 × 10^6 A/m; 0.602 | 8.49 × 10^28 m^-3 × 1.3 × 9.274 × 10^-24 J/T; Ku = ½μ0 Ms Hk scales with Ms | yes |
| E-02 uniform twist energy | 7.6 × 10² J/m³ | 7.62 × 10² J/m³ | A(Δφ/d)² = 10^-11 × (0.8727 / 10^-7)² | yes |
| E-02 ratio | 7 × 10^-4 of ½μ0Ms² = 1.8 × 10^6 | 1.816 × 10^6 J/m³; 7.2 × 10^-4 | ½ × 1.2566 × 10^-6 × (1.7 × 10^6)²; 1.3 × 10³ / 1.816 × 10^6 | yes |
| B-07 Hk | μ0Hk ≈ 62 mT; 0.5 mT ≈ 1% | 61.8 mT; 0.81% | 2 × 5.25 × 10^4 / 1.7 × 10^6 T | yes |
| C-07 wedge gradient | 82/15 = 5.5 nm/mm; 13.7 nm per 2.5 mm | 5.47; 13.67 | 82 / 15 | yes |
| C-07 plotted step | ≈ 10.3 nm per 2.5 mm (4.1 nm/mm); 33% | ≈ 10 nm (4.0 nm/mm); ≈ 35% | caption: first and last of 7 points at 15 and 75 nm, 60/6 = 10 nm; Fig. 7a read 15.5 to 75 nm; (5.47 − 4.0)/4.0 = 37% | corrected to ≈ 10 nm, ≈ 35% |
| D-12 slopes (° per nm) | centre 1.18, 0.77, 1.68, 1.53, 0.09, 0.39; thick 0.44, 1.77, 1.06, 1.33, −0.40, −0.12; thin 0.21, 0.07, 2.95, 0.37 | centre 1.30, 0.77, 1.68, 1.53, 0.10, 0.39; thick 0.48, 1.77, 1.06, 1.33, −0.43, −0.12; thin 0.22, 0.07, 3.04, 0.38 | Table 1 differences ÷ 10 nm (centre, thick) or ÷ 13.6 nm (thin: 3.4 mm × 4.0) | 4 centre/thick values and 3 thin values were off by up to 0.12; corrected; the conclusion (centre not clearly more uniform) is unchanged |
| E-03 ratios | "8–80 times the highest anisotropy measured"; "10–100 times" | top 5.0 × 10^5 is 7.6 times 6.6 × 10^4 and 13 times 3.8 × 10^4; bottom 4.0 × 10^6 is 61 times 6.6 × 10^4 and 76 times 5.25 × 10^4 | direct ratios | corrected to 8–13 (top) and 60–76 (bottom), "8–76 times" overall |
| C-04 step | 75.8 → 34.5° over ≈ 14 nm | 41.3° over 13.6–14 nm | 75.76 − 34.46 | yes |
| A-06 slopes | 0.67, 0.48, 0.56 × 10^4 J/m³/nm | 0.667, 0.481, 0.5625 | (4.0 − 1.4)/3.9; (5.25 − 4.0)/2.6; (6.6 − 5.25)/2.4 (Fig. S2d values) | yes |
| C-01 background | 90 nm × 2% ≈ 1.8 nm vs 10 nm ≈ 16% | 1.8/11.8 = 15% | direct | yes |

Plot-read values re-read from enlarged crops (500 dpi, `verify/fig4d_hi.png`, `fig4i_hi.png`, 300 dpi `s3.png`, 400 dpi `fig7a.png` in the scratch folder), measured by pixel position against the tick marks:

- Fig. 4d: mx = m ≈ 2.83 × 10^-6 Å^-2 plateau; my ≈ 0 except a ≈ −0.2 dip near 78 nm and +0.45 bump near 83 nm (angle ≲ 9°). Agrees with the stated 2.8 and the "approximately 5°" (B-01).
- Fig. 4i: m ≈ 1.68–1.70 (ratio 0.59–0.60 to 4d, as stated). Bottom (z ≈ 12 nm): mx ≈ 1.17, my ≈ 1.18, angle 45° from x. Top: at z ≈ 75 nm my ≈ −0.41, mx ≈ 1.61 (−14°); at z ≈ 80 nm my ≈ −0.52, mx ≈ 1.40 (−20°). The review had a top angle of −12° and a total of 57 ± 8°; the re-read gives −17 ± 4° and 62 ± 6°, about 1σ from the quoted 68°. Corrected (B-05, B-06, D-07, I-2, Topic 2, extraction). The B-05 argument (0.6 moment ratio) is unchanged.
- Fig. S3a: 1.3 μB at 110 mT, ≈ 1.58 μB at 1 T (the review had 1.55), remanence ≈ 0.77: ratio 0.6 as used.

## 3. Quotations

`build_claims.py` matched 35 of 38 claim texts exactly and 2 as words only (B-06: the "my" subscript; E-03: "20˚ and 160˚" symbols); B-07 was not found only because of a hyphen line break ("x-/axis"). All three were checked by hand against the paper text and page image and are verbatim. All Major-finding claim texts (D-01 to D-05, E-01, B-05, C-05) matched exactly.

Quotations from the paper inside the blocks and synthesis were matched mechanically against the paper text (normalised for symbols and hyphenation): "depends on the model assumed and the quality of the fit" (p. 7), the uniform-pitch sentence (p. 6), "Therefore, only the SF (R+ −) and both NSF (R++ and R− −) channels ... were fitted" (Methods, p. 11), "we observe a strong change of the rotation angle in the top part of the film with the bottom Pt thickness" and "the strength of anisotropy of the crossed top easy axis will be reduced" (p. 10), "is expected to damp" (p. 10), "related but not magnetically identical specimens" (p. 10), the SI "reduction of up to 10% ..." (p. 16) and the XRR sentence (p. 11) were all verbatim. Mislocated or not verbatim and corrected:

- Methods statements located on p. 12 are on p. 11: the three fitted channels (B-04, B-01, B-05, Topic 2, registry B-04), the probe-layer "does not affect the magnetic state" (C-03), the XRR calibration (C-07), sample preparation (Topic 1) and the 00_extraction entries. The NFS Methods are on p. 12 only (not "12–13").
- The SI sentence on the 10% remanence loss is on p. 16, not p. 17 (B-05, C-06, extraction Q-7); the A-06 claim text is on p. 16, not p. 17.
- ref_9.md quoted "topologically stable even in the absence of chiral DMI" inside quotation marks; the paper writes "Dzyaloshinskii-Moriya interaction". Fixed.
- A-06 block quoted "amplitude directly governs", which is not contiguous in the paper; now "directly governs".

Not matched and not Major: none left.

## 4. Consistency

After the repairs, `claims.json` was rebuilt from the registry and the blocks, and the synthesis Appendix A was compared with it row by row. After the repairs (including the severity changes of B-05 and C-05, applied in the blocks and Appendix A together), a row-by-row program comparison of Appendix A (verdict, severity, confidence, tier) with `claims.json` found no difference for any of the 38 claims. The check was run once, after the edits; the earlier state was not compared separately. Counts now: 19 Partially Supported, 12 Supported, 6 Unsupported, 1 Contradicted; 6 Major, 20 Minor, 12 none, 0 Critical. Every Major (D-01 to D-05, E-01) appears in the heading of an issue in section 3.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The uniform-pitch model is a standard parametrisation; the paper says the profile depends on the model (p. 7); Ms was a free parameter in the remanent fit (Methods p. 11) and the 0.6 moment ratio is matched by the SQUID remanence of the same sample (Fig. S3a), so it is a property of the film; the figure supports ≈ 68° | Only in part: the review said 57 ± 8° (1.4σ) and made the moment drop the main point | severity lowered Major to Minor (verdict Partially Supported kept) | Fig. 4i (re-read: bottom 45°, top −17°, total 62 ± 6°, about 1σ from 68°) and p. 7 ("the exact profile depends on the model assumed and the quality of the fit"). The numerical claim stands within reading error; the remaining gaps (no uncertainty or χ², unexplained 0.6 moment, domains) are a missing uncertainty plus an alternative that is already carried by D-01 (Major) and I-1. The narrower statement "a twist of ≈ 55–70° with a reduced moment" leaves every conclusion standing |
| C-05 | The totals follow from Table 1 and Fig. 7a; the thick region differs at 3–5σ; the paper reports the totals descriptively (p. 9, p. 10) and does not claim a significance for the centre-versus-thin ordering | Yes for the arithmetic; the Major rating added the single-sample and systematics caveats | severity lowered Major to Minor | Table 1 and Fig. 7a (totals recompute within 1.5°; thick differs from centre at 5.3σ and from thin at 3.0σ); Sec. 2.3 p. 9 and Sec. 3 p. 9 present the totals as approximate values. Single sample, fit-only errors and the 2σ ordering are caveats that leave the quoted values standing; their effect on the tunability claims is already in D-04 and D-05 (I-3) |
| D-01 | Both methods see a remanent twist at room temperature; the end angles follow the designed axes (Table 1: bottom 21–29° from BEA, top 62–82°); ref. 18 predicts a twisted ground state for crossed boundaries; a control stack is an optional extra | Partly: the review did not mention that the end angles track the axes and quoted ref. 18 only as "metastable" | answered with evidence; verdict and severity kept (Partially Supported, Major; the validator's headline rule) | The end angles (Table 1, Fig. 7a, Fig. 4i) make pinning by the designed axes plausible and are now stated in D-01, but layer-averaged PNR and NFS cannot separate a single-domain twist from a laterally averaged state (SI p. 16: out-of-plane contribution "very difficult to estimate"; Fig. S3a and Fig. 4i moment ≈ 0.6), and the stability claim has no retention test. C-001 reports the helix as a local energy minimum that "stays stable" without a field; D-01 and I-1 now say so |
| D-02 | The profile does change with the bottom Pt thickness (up to 6σ at the top angle, 5σ in total); the paper reports the differences and says the specimens differ (p. 10) | Yes (Fig. 7 evidence, D-07) | none | Fig. 7a and Table 1 support "the profile changes with bottom Pt thickness"; what is not shown is attribution to the bottom anisotropy alone, which p. 10 itself undermines |
| D-03 | The paper says PNR is model-dependent (p. 7) and that is why NFS is used; the NFS signal is 85% from the isotope layer, so its angle is close to a direct read-out; the background spiral was fixed from the extreme positions | Partly: the review did not say how small the background share is | answered with evidence; verdict and severity kept | Methods p. 12: the natFe background is 15% of the signal. D-03 now notes this. "Precise" is still not shown: fit-only errors (0.7–2.4°), uncalibrated depth scale, fixed θ = 1.8° (Table 1 caption, p. 17) and a PNR profile without uncertainty (p. 6–7, Methods p. 11) |
| D-04 | Strength tuning is shown (Fig. S2d, Ku 1.4 to 6.6 × 10^4 J/m³), direction by OID azimuth (Figs. 1, 2; 100° and 90° samples), and the wedge profiles differ (Fig. 7) | Yes (A-06, D-04 block) | none | Figs. 1e, 2c, S2d support tunable anisotropies in reference films (A-02, A-06), which the review accepts; the 100° and 90° samples differ in other respects and the top strength was not varied (p. 7: "approximately the same over the wedge") |
| D-05 | "Independently" means independently set in the deposition (Figs. 1–3: p. 4, "OID enables independent control of the orientation and relative strengths"); the paper reports the top coupling change as a possibility ("could be due to correlated roughness") | Yes | none; the paper's own caveat (p. 7: "correlated roughness transferred from the bottom film can be present at the top layer"; p. 10) added to D-05 | The caveat is stated by the paper, but the rubric rule lets it cap a finding at Minor only if the conclusions do not ignore it; the abstract and p. 11 call the anisotropies independent design parameters while Table 1 (top 79.7, 81.54, 62°) shows a ≈ 18–20° change in the top angle with the bottom Pt thickness, so the finding stays Major |
| E-01 | The review itself accepts novelty as an experimental single-film realisation; ref. 18 is theory and cited as such in the introduction (p. 2) | Yes | none | Sec. 1 p. 2 cites the trilayer theory and the low-temperature multilayer work; the narrower novelty stands, and "stabilizing and tailoring" is narrowed with D-01 and D-04 (blocked by D-01) |

Overstatements found beyond the two lowered findings: the PNR top-angle reading and the "25° short of the TEA" (now ≈ 18°); the depth-step "10.3 nm" and "33%"; the D-12 slopes; the E-03 anisotropy ratios (8–80 and 10–100 times); and "the SI on p. 17" and "Methods p. 12" mislocations. Statements checked and found accurate: Methods does say R+−, R++ and R−− only were fitted (p. 11), contradicting "four polarization channels" (p. 6); the "top coupling" discussion is on p. 10 and is quoted correctly; Table 1 values were transcribed correctly; the SI statement about out-of-plane remanence concerns 5 nm Fe films on Pt ≥ 8 nm (p. 16), which the review states.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 severity Major, resting partly on a plot reading (57 ± 8°, 1.4σ) that was low | Re-read Fig. 4i: 62 ± 6°, about 1σ from 68°; severity lowered to Minor with the reasons logged in section 5 | group_B, synthesis (I-2 heading, I-2 text, section 4, Appendix A), 05_methods, 00_extraction | B-05 | severity Major to Minor |
| 2 | C-05 severity Major although the totals recompute and the paper states them descriptively | Severity lowered to Minor; summary reworded; I-3 heading no longer lists it | group_C, synthesis (I-3, section 4, Appendix A) | C-05 | severity Major to Minor |
| 3 | PNR top angle −12° and "25° short of the TEA" | −17° and ≈ 18° short; D-07 comparison updated (totals differ by ≈ 16–27°) | group_B (B-05, B-06), group_D (D-07), 00_extraction | B-05, B-06, D-07 | no |
| 4 | Methods page numbers (p. 12 for p. 11 material), SI p. 17 for p. 16, NFS "p. 12–13", D-03 basis "pp. 11–13" | Corrected locations | registry (B-04, C-03, C-06, C-07), group_A, B, C, D, E, 05_methods, 00_extraction | B-04, B-05, B-01, C-02, C-03, C-06, C-07, A-06, D-03, E-05 | no |
| 5 | C-07 depth step "10.3 nm, 4.1 nm/mm, 33%" and "sample may be longer" | ≈ 10 nm, ≈ 4.0 nm/mm, ≈ 35%; notes Methods p. 12 "15 mm-long sample" | group_C | C-07 | no |
| 6 | D-12 slopes off by up to 0.12 °/nm; D-09 "2.4σ"; D-02 "10–17°"; D-04 "about 15°" | Recomputed (7–17°, about 17°, 2.3σ) | group_D | D-12, D-09, D-02, D-04 | no |
| 7 | E-03 "8–80 times"/"10–100 times" | 8–13 times (top), 60–76 times (bottom), "8–76 times" | group_E, synthesis, 05_methods, 01_checklist | E-03 | no |
| 8 | D-01, E-01 and I-1 quoted "metastable" without the source's statement that the helix "stays stable" without a field | Wording extended; end-angle evidence added | group_D, group_E, synthesis | D-01, E-01 | no |
| 9 | D-03 did not give the 15% background share; D-05 did not cite the paper's own p. 7 caveat | Both added | group_D | D-03, D-05 | no |
| 10 | Non-verbatim quotations ("amplitude directly governs", "chiral DMI") | Made verbatim | group_A, ref_9 | A-06 | no |
| 11 | Sources named in blocks without a citations entry (C-010 to C-018) and C-004 to C-009 access | Added entries (all unverified); access set to what was read | citations.json, synthesis (section 6, Appendix B) | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found to be in error), and no remaining use of the corrected values (57 ± 8°, −12°, 10.3 nm, 8–80 times, SI p. 17 for the 10% sentence, Methods p. 12 for the PNR channels).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (ref. 14; C-01 method background, Topic 3), C-005 (ref. 40; the ≈ 1° NFS accuracy in C-02, Low confidence), C-006 and C-009 (PNR practice benchmarks in B-05, Topic 2), C-007 (micromagnetic benchmark in E-02, Topic 7), C-008 (anisotropy practice benchmark in Topic 1; D-08), C-010 and C-011 (refs. 24, 28; the novelty judgement in E-01 was made against the cited works only), C-012 to C-015 (A-04, A-05, A-06, D-08, D-11), C-016 to C-018 (Topics 6 and 8). No Major finding depends on an unverified source for its verdict; the novelty judgement in E-01 is flagged as limited by the unopened refs. 24 and 28.

Not fixable from the material: the in-text reference numbers of the paper (refs. 8–18) disagree with its list (already recorded in the review); the 82 nm wedge over a "15 mm-long sample" against the ≈ 4.0 nm/mm implied by Fig. 7a cannot be reconciled without the XRR data, which the review flags in C-07.
