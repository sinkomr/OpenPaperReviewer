# Verification log

Done in a fresh context: no (the run had no sub-agent tool, so Phase 7 was done by the same agent, in the same session, that wrote Phases 0 to 6; a fresh-context check would be better and is recommended)
Web access: yes

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds all 16 entries.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Bean, Phys. Rev. Lett. 8, 250 (1962) | metadata | could not open (no abstract) | none | kept as unverified; used only to name the likely intended source of "the Bean Model"; no verdict rests on it |
| C-010 | Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) (paper's ref. [18]) | metadata | could not open (record only) | none | kept as unverified; ref_18.md says "Could not access"; no verdict rests on it |
| C-014 | Kamerlingh Onnes, Leiden Communications (paper's ref. [1]) | none | could not open | none | kept as unverified; A-07 (Cosmetic) rests on C-001 and C-016 for the value and only notes that [1] could not be checked |
| C-015 | Deutscher and de Gennes, Proximity Effects (paper's ref. [36]) | none | could not open | none | kept as unverified; D-01, D-06, C-02, B-05 were judged by recomputation and C-001, not by this source |

Partly opened: C-011 (only the abstract of the companion paper [23](c); the main reference [23] was not reached). The review uses it only for the statement that the 1974 paper concerns Josephson-coupled grain assemblies with "peculiar quantum interference properties", which the abstract supports.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011 (as limited above), C-012, C-013, C-016 (12 sources). Of these, full text was read for C-001, C-002, C-003; the rest are abstract-level.

Record checks on the paper's own reference list (done in Phase 1 with `scripts/verify_citations.py`, Crossref and OpenAlex): 21 of 22 DOI-bearing entries matched; entry [18] failed on a rate limit and was matched by hand. No correction or retraction notice was found on any record. These are checks of the paper's references, not sources the review relies on, and are not in the citations table except where listed.

No source was found to be misattributed, nonexistent or unsupportive of the statement the review attached to it; none is marked `corrected` or `removed`.

## 2. Numbers

All run in `python3 -I` in the work folder (`num.py`, plus a short check for the penetration depth).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07 (Eq. 5) | 2.0 eV (printed 1.0 eV) | 2.00 eV | n (Delta/EF) xi^3 Delta = 1e22 x (1e-3/5) x (1e-5 cm)^3 x 1e-3 eV | yes |
| D-02 (Eq. 12) | xi = 148 A without the T factor, 129 A with it | 148.1 A; 128.8 A | sqrt(Phi0 / (2 pi 15000 Oe)), Phi0 = 2.0678e-7 G cm2; times sqrt(1 - 2/8.2) | yes |
| D-02 | 187.5 A corresponds to Hc2 = 9.4 kOe | 9.36 kOe | Phi0 / (2 pi (187.5e-8 cm)^2) | yes |
| D-03 (Eq. 14) | 1285 A (1118 A with the factor); paper 1248 A | 1285.2 A; 1117.5 A | sqrt(Phi0 / (2 pi 199.25)); times sqrt(1 - 2/8.2) | yes |
| D-01 (Eqs. 6-8) | xi x Tc = 1.38 um K; xi(8.2 K) = 168 nm | 167.7 nm | 0.18 hbar vF / (kB Tc) with vF = 1e6 m/s (equal to hbar vF / (pi x 1.76 kB Tc)) | yes |
| D-06 (Eq. 15) | 532 A (m = 9.109e-28 g), 557 A (1e-27 g); lambda(2 K) = 535.9 A | 531.4 A; 556.8 A; 535.95 A | sqrt(m c^2 / (4 pi n e^2)), n = 1e22 cm^-3; 535 / sqrt(1 - (2/8.2)^4) | yes (rounded) |
| D-04 (Eq. 18) | kappa = 2.858 | 2.858 | 535.94 / 187.5 | yes |
| B-06 | GL Hc1/Hc2 = 0.064; Hc1 about 960 Oe | 0.0643; 964 Oe | ln kappa / (2 kappa^2) with kappa = 2.858; times 15000 Oe | yes |
| B-06 | Hc2 about 8 kOe from Bc about 200 mT | 8.08 kOe | sqrt(2) x 2.858 x 200 mT x 10 kOe/T | yes |
| C-03 (Eq. 20) | 5e-23 ohm (printed 5e-24); 2e-22 with the right geometry | 5e-23 (stated inputs); 2.0e-22 | 1e-24 x 0.20 / (0.01 x 0.40); 1e-24 x 0.40 / (0.20 x 0.01) | yes |
| C-04 (Eq. 25) | (1-f)/(1+2f) = 0.571 against 1-3f = 0.4 at f = 0.2; Eq. 26 would be 1.21e-9 ohm cm | 0.5714; 0.4; 1.21e-9 | 8.48e-10 x 0.5714 / 0.4 | yes |
| C-04 | Nb volume fraction 0.2 at 20 wt % | 0.207 | (0.2/8.57) / (0.2/8.57 + 0.8/8.96) | yes |
| A-09 (Table 1) | densities 26 and 22.5 g/cm3; mass expected about 0.0072 g for 11-02 | 26.25; 22.5; 0.0072 g | 0.0210 / (0.4 x 0.2 x 0.01); 0.0270 / (0.5 x 0.15 x 0.016); 9 x 0.0008 | yes |
| E-08 (Eqs. 59-62) | area 8.62e-9 cm2; diameter 1.047 um | 8.616e-9 cm2; 1.0474 um | Phi0 / 24 Oe; 2 sqrt(A / pi) | yes |
| E-08 | grain-scale loop: 2.2 um disc gives 5.4 Oe; 3.4 um (centre spacing) gives 2.3 Oe; 4-12 um2 gives 5.2-1.7 Oe | 5.44; 2.28; 5.17-1.72 Oe | Phi0 / (pi (D/2)^2) | yes |
| E-02 (Eq. 48) | zeta = 0.065 gives a 97 Oe period (zeros every 48 Oe) | 96.7 Oe; 48.3 Oe | 2 pi / 0.065; pi / 0.065 | yes |
| E-02 | zeta = 0.27 needs H1 = 15 Oe; 24 Oe needs zeta = 0.262 | 0.270 (period 23.3 Oe); 0.262 | 2.7 x 1.5 / 15; 2 pi / 24 | yes |
| E-02 | H1 = 99.93 Oe gives zeta 0.041, period 155 Oe; H1 = 3.61 Oe gives zeta 1.12, period 5.6 Oe | 0.0405; 155.0; 1.122; 5.60 | 2.7 x 1.5 / H1; 2 pi / zeta | yes |
| E-09 | lambda_j = 0.1 cm / 1.5 = 0.067 cm (printed 0.06 cm) | 0.0667 cm | 0.1 / 1.5 | yes (the printed value is rounded) |
| A-03 | one grain per 0.56 um2; a 2.2 um disc covers 3.8 um2, coverage 6.8 | 0.560; 3.80; 6.79 | 1 / 1.785; pi x 1.1^2; 3.80 x 1.785 | yes |
| B-03 | 4 Oe at 2.5 kOe/K gives 0.0016 K (paper: 0.33 K between 1 and 5 Oe) | 0.0016 K | 4 / 2500 | yes (slope read from Fig. 7, approximate) |
| C-06 | 156 mA gives 78 A/cm2; 406 A/cm2 needs 0.81 A; 0.17-0.18 A gives 85-90 A/cm2 | 78; 0.812 A; 85-90 | I / 0.002 cm2 | yes |
| B-05 (Eqs. 32-37) | kB x 7.31 K = 1.0093e-22 J; 7.64 K = 1.0549e-22 J | 1.0093e-22; 1.0548e-22 | kB T | yes |
| B-05 | per-junction Ic about 0.3 uA at 7 K | 0.29 uA | 2 pi kB T / Phi0 | yes |
| C-07 | residual field mean 0.21 Oe | 0.21 Oe | (0.19 + 0.23) / 2 | yes |

Values read from figures (for example the 0.17-0.18 A crossing of Fig. 16, noise of about 3e-8 V in Fig. 18, the 2.5-3 kOe/K slope of Fig. 7) are approximate readings of the plots at 90 dpi and are described as such in the claim blocks.

## 3. Quotations

All 45 claim texts (60 words or fewer each; segments joined by an ellipsis) were compared programmatically with `papers/2610.36482v2/paper.txt` after whitespace normalization: every segment was found verbatim (after one correction: the ohm sign in C-02 and C-03 used a different code point from the paper's and was replaced by the paper's). Locations of the Sec. III quotations (E-01 to E-09), the Conclusion quotations (A-01, A-03, A-10, C-02) and the abstract quotations were checked against the text file by section and page.

A second programmatic pass compared every single-quoted fragment of three words or more in the scrutiny, reference and methods files with the paper text and the text of ref. [16]. It found fragments that were not verbatim (for example "more than 50", "will be shown elsewhere", "to see the oscillations in greater amplitude", "measured in M x H (T = 4 K)", "possesses peculiar...", unit renderings such as "um"). They were corrected to the paper's wording or the quotation marks were removed where the text was a paraphrase (see the corrections log). Remaining unmatched fragments are either quotations from outside sources (the abstract of C-011, titles) or contain an ellipsis.

## 4. Consistency

A script compared verdict, severity and confidence for all 45 claims across the scrutiny blocks, the synthesis Appendix A and `claims.json`. After the corrections below, there are no differences (45 of 45 agree). Two further consistency checks: every claim id appears in the registry, in the scrutiny files and in the synthesis; every citation id used in the claim files exists in `citations.json`; no Contradicted verdict or Critical severity has an unverified citation as its only basis (all rest on locations in the paper, with C-001 or C-002 as additional bases where used).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 (Cannot Evaluate, Critical) | The figure exists ("figure 26"); it was left out of the preprint by an editing slip, and the reviewer should ask for it | yes: the verdict is Cannot Evaluate, not Unsupported, and says what would settle it | none |
| E-02 (Unsupported, Critical) | Eq. 48 is a general expression; in the fit H1 = 15 Oe is the measured intergranular field at 4 K, so zeta = 0.27 and the period is 23 Oe, which is the model working | partly: the review states that H1 = 15 Oe gives 23 Oe and says the measured value is from a curve not shown, while the same paper's M(H) values (99.93 Oe at 2 K, 3.61 Oe at 3 K) and Eq. 48 give other periods | answered with evidence; E-02 stays Unsupported, since the period then depends on a choice of one parameter from an unshown curve and the exponent is changed in the plotted function (E-06) |
| E-06 (Contradicted, Major) | "Without any change" refers to the model equations; the exponent 2 is only for display (the paper says so) | yes: the review quotes that wording; the fitted and plotted function is then not the model's, which is what the claim denies | none |
| E-08 (Unsupported, Major) | The 13 % agreement between 1.05 and 1.20 um is good for a random array | yes: the review notes that the quantity compared is a loop area against a spacing, that the SEM statistics give 2-5 Oe, and that no uncertainties are given | none |
| A-04 (Contradicted, Critical) | "Nanometric" is used in the loose sense of ref. [16] ("around or below 1,000 nm") | yes: the review cites that sense and notes that the histogram of the same source exceeds it (mean 2.2 um, range 1-4 um) | none |
| A-03 (Contradicted, Major) | The Conclusion and captions give 1.0475 um as an average and the SEM list gives a bound | yes: the three sizes are listed and none is reconciled with the density | none |
| A-05 (Unsupported, Major) | The SEM images in [16] look regular | yes: no spacing statistics exist and the histogram spans 1-4 um | none |
| F-01 (Unsupported, Critical) | "Quantum fluctuation properties" refers to the quantum interference of the junctions | partly: the review says that the interference claim is E-02 and that no fluctuation analysis exists; the title phrase is judged as a separate claim | none |
| B-02 (Partially Supported, Major) | The transport onset and the tail are the two transitions | yes: Topic 3 and the claim say a lower transport step is not identified and no current dependence is shown | none |
| B-06 (Partially Supported, Major) | The fields are read to 0.01 Oe from the loop by a fit | yes: no fit or criterion is described; GL consistency with kappa = 2.86 is not met | none |
| B-08 (Contradicted, Major) | Figs. 7-8 are for another sample or another criterion | yes: both figures are described as Cu10wt%Nb and as built from the M x T curves | none |
| C-07 (Partially Supported, Major) | The Hall calibration was done and the residual field subtracted | yes: stated as established in the narrower form | none |
| E-03, E-04 (Unsupported, Major) | Both follow from the model of [23] | yes: the model's own formulae are not reproduced by the stated parameters (E-02) and the figure is absent | none |
| E-05 (Partially Supported, Major) | A 3D array need not have a lattice; random Josephson arrays are standard (refs. [19]-[21], [23]) | yes: the review grants granular weak links and asks for junction-level evidence | none |
| E-07, F-03 (Cannot Evaluate, Major) | as for E-01 | yes | none |

No Critical or Major verdict was lowered in this pass. The pass led to two severity changes and two headline-flag changes; they are described in the corrections log.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The validator reported that headline claims judged Contradicted or Unsupported must be Critical. On the merits: A-04 ("nanometric") is in the title and the first abstract sentence, and micrometre-scale grains are a different statement, not a narrower form of it, so the rubric's "Major if a narrower form stands" does not apply; the same for F-01 (the phrase "quantum fluctuation properties" in the title has no counterpart in the paper). | A-04 and F-01 severity raised from Major to Critical. | 03_scrutiny/group_A.md, group_F.md, claims.json, 06_synthesis.md (3.1.3, 3.1.4) | A-04, F-01 | severity only (the verdicts are unchanged) |
| 2 | E-03 and E-04 had been flagged headline. On the merits they are supporting statements (a damping mechanism and a model description) for E-02 and E-05, whose failure does not by itself remove the title or the main abstract result, so their severity is Major and they are not headline. | headline flag set to no for E-03 and E-04. | 02_claims_registry.md, claims.json, 06_synthesis.md | E-03, E-04 | no |
| 3 | In Phase 4, OpenAlex gave abstracts for C-011 (Rosenblatt 1974, companion paper [23](c)) and C-016 (Finnemore 1966), which had been planned as metadata-only. | access set to abstract and status confirmed for the narrow statements stated in the notes; text in E-01, E-02, E-04, F-02 and A-07 now says that only the abstract of [23](c) was read and that the main reference [23] was not reached. | citations.json, group_A.md, group_E.md, group_F.md, ref_23.md | A-07, E-01, E-02, E-04, F-02 | no |
| 4 | Single-quoted fragments that were not verbatim (see Section 3), and an overlong A-03 block (361 words against the 350 limit). | Fragments corrected to the paper's wording or unquoted; the A-03 block shortened. A sentence in A-03 that inferred where the figure 1.0475 um came from was replaced by a plain statement that Eq. 62 gives the same number. | group_A.md, group_C.md, group_D.md, group_E.md, group_F.md, 04_references/*, 05_methods.md, 06_synthesis.md | A-03, A-04, A-10, C-02, D-03, E-02, E-08 and others | no |
| 5 | Earlier in the run (found while writing Phases 3 to 5): the Phase 1 reference list was garbled by a text replacement; the B-03 note about Fig. 14b ("under 1 %") and the B-08 description of Fig. 8 were wrong; A-10 had been written in short form with a non-Supported verdict. | Text replaced and A-10 rewritten in full form. | 01_checklist_and_references.md, group_B.md, group_A.md | B-03, B-08, A-10 | no |
| 6 | The coverage table in the registry and the reading list were edited so that each sentence of the abstract, Conclusion and Final remarks is mapped, and so that [47] and [18] have a true reason; refs. [18] and [47] are not tied to claim ids they do not support. | Rewritten. | 02_claims_registry.md | none | no |

Final sweep: after the corrections, a search of every phase file found no remaining use of a source marked as an error (no source is marked as an error). Sources that remain unverified (C-009, C-010, C-014, C-015) are marked as such wherever they are mentioned and none carries a Contradicted or Critical verdict.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-009 (Bean 1962): the statement that the intended source of "the Bean Model" is probably this paper (a recollection; citation-form point only).
- C-010 (Kulkarni 2012, the paper's ref. [18]): the statement that its title does not fit the use. Judged on the title only, so no negative verdict is given.
- C-014 (Onnes, ref. [1]): A-07 notes that the Leiden communications could not be checked for the Nb value and its uncertainty; the 9.25 K value itself is supported by C-016 and C-001.
- C-015 (Deutscher and de Gennes, ref. [36]): the paper's statements attributed to [36] (vF, xi(T), resistivity 1e-24 ohm cm, Josephson energy) could not be compared with the source. D-01, D-06, C-02 and B-05 do not rest on it.

Also noted: the main reference [23] (AIP Conf. Proc. 58, 33) was not read, only the abstract of its companion paper [23](c); E-02, E-04 and E-07 are judged on the paper's own equations and numbers.

Run conditions to record: no sub-agents; the same agent did all phases, so the checks in this file are not independent. One command listing a parent folder outside the permitted sandbox paths was attempted by mistake and was blocked by the permission system before returning any output; nothing from it was used. A web search on a bibliographic aggregator incidentally returned, among its results, a hosted copy of the paper under review (its title and abstract snippet only); it was not opened or used and nothing in it was taken into the review.
