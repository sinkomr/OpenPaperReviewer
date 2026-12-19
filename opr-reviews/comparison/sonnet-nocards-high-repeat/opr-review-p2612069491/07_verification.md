# Verification log

Done in a fresh context: no. The tool offered no sub-agent facility to this run, so the whole method, Phase 7 included, ran in one agent and one context; the checks below were made by the same agent that wrote the review, and the defence pass in section 5 is therefore a self-check.
Web access: yes

## 1. Sources

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Markowitsch 2004 (ref. 9), Physica C 405, 173 | metadata | could not open | | claim C-10 left Cannot Evaluate; marked unverified |
| C-012 | Cava 1988 (ref. 3) | metadata | could not open | | claim E-12 judged Partially Supported on the part confirmed by C-003; marked unverified |
| C-013 | Il'in 2005 (ref. 18) | metadata | could not open | | claim D-02 left Cannot Evaluate; unverified |
| C-014 | Stockhausen 2012 (ref. 19) | metadata | could not open (publisher page refused) | | as C-013 |
| C-015 | Kaiser 2014 (ref. 12) | metadata | could not open | | used only for E-09; unverified |
| C-016 | Hu 2014 (ref. 13) | metadata | could not open | | used only for E-09; unverified |
| C-017 | Markowitsch 2009 (ref. 11) | metadata | could not open | | used only for E-11; unverified |

No source was found to be misattributed, unsupported by the review's own use, or nonexistent. Sources opened at abstract level (C-002 to C-010) are recorded as confirmed for the specific statement the review attaches to them, not for statements outside their abstracts; for C-003 the formation energies were not checked. C-001 was read as full text on the publisher page.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

Record check of the paper's own 23 references with `scripts/verify_citations.py` (23 DOIs identified in Crossref from the reference text): all 23 match; no correction, expression of concern or retraction was returned.

No Contradicted verdict or Critical severity rests on an unverified source: the Contradicted verdict (C-02) rests on Fig. 2g and Fig. 5; the Critical findings (E-07, E-10) rest on paper locations and, for E-07, also C-007 (confirmed at abstract level).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, A-08, 3.1.1 | spot area about 1.09 cm2 | 1.094 cm2 | pi x 0.59^2 | yes |
| E-07, A-08 | beam power about 0.03 W at 27.7, 0.17 W at 155.9, 0.19 W at 172.9, 0.9 W at 833.0 mWcm-2 | 30.3, 170.5, 189.1, 911 mW | density x 1.094 cm2 | yes |
| B-03, E-02, E-05 | 900 nm = 1.38 eV; 400 nm = 3.10 eV | 1.378 and 3.100 eV | 1239.84 / wavelength in nm | yes |
| E-02, E-05 | range 1.35-1.91 eV equals 918-649 nm, covering 700 (1.77 eV), 800 (1.55 eV), 900 nm | 918.4 and 649.1 nm | 1239.84 / energy | yes |
| D-07 | 75/300 = one-fourth | 0.25 | 75/300 | yes |
| D-07 | a 15 nm film absorbs about 18% for a 75 nm 1/e depth | 0.181 | 1 - exp(-15/75) | yes |
| C-04, E-07 | Rn rises 15% at 155.9 and 32% at about 242 mWcm-2 (300 nm); 4-8% (15 nm) | 14.7%, 32.2%; 4.5% and 8.5% | (1.64-1.43)/1.43; (1.89-1.43)/1.43; (39.2-37.5)/37.5; (40.7-37.5)/37.5 | yes (values read from Figs. 2f, 3d, about 2% reading uncertainty) |
| E-07, 3.1.1 | R(T) slope about 0.0125 ohm/K, roughly 0.6-0.8% per kelvin | 0.01253 ohm/K; 0.81% at 1.55 ohm, 0.63% at 2.0 ohm | (4.13 - 2.0) / (300 - 130) from Fig. 1f | yes (read from the figure) |
| E-07, 3.1.1 | temperature rise of order 10-40 K if heating alone | 18 K at +0.21 ohm and 40 K at +0.46 ohm | dR / (0.0125 x 1.43/1.55 ohm/K) | yes, order of magnitude only |
| C-01, 3.2 | dome I rise 1.0 K (300 nm) | 1.0 K | 87.1 - 86.1 | yes |
| C-03 | recovery 7.5 K (300 nm) | 7.5 K | 81.6 - 74.1 (74.1 read from Fig. 2g) | yes |
| C-05 | recovery 3.2 K (15 nm) | 3.2 K | 79.1 - 75.9 | yes |
| C-06, 3.1.1 | suppression about 15 K (300 nm) and about 6 K (15 nm) at about 417 mWcm-2 | 14.7 K and 6.2 K | 86.1 - 71.4; 81.7 - 75.5 | yes |
| A-03 | c from the (008) peak near 63.5 degrees is about 11.70 A | 11.71 A | 8 x 1.5406 / (2 sin 31.75 degrees) | yes (peak position read from Fig. 1e, uncertainty about 0.04 A) |
| ref_21.md | Li writing power 2.3 mW/um2 is about 2 x 10^8 mWcm-2, some 10^5-10^6 times 833 mWcm-2 | 2.3 x 10^8 mWcm-2; ratio 2.8 x 10^5 | 1 mW/um2 = 10^8 mWcm-2 | yes (after correction, see section 6) |

## 3. Quotations

All 49 claim texts were compared with the extracted paper text after removing punctuation and page-number lines: all match verbatim (the lambda character is dropped by the PDF text extraction and was ignored in the comparison). Short quotations used in the prose (for example "cannot be quantitatively excluded", "remains unclear", "preliminary conjecture", "thickness-tunable") were checked the same way. Locations were re-checked against the rendered pages (Figs. 1-5 viewed at 100-400 dpi). Quotations from sources are within 40 words and come from the abstract or page text actually read.

## 4. Consistency

Claim blocks, the registry, `claims.json` and the synthesis table were all generated from one data set, so verdict, severity and confidence agree for every claim (49 claims: 8 Supported, 15 Partially Supported, 17 Unsupported, 1 Contradicted, 8 Cannot Evaluate). No claim differed between files. Headline claims (C-08, E-07, E-10, F-02) have the severities the rubric prescribes (Major for Partially Supported, Critical for Unsupported).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-07 (Critical): heating not excluded | Tc recovers as power rises, which a monotonic heat load cannot give; Fig. S5 checks the thermocouple; the 1% Rn change across wavelengths is small | yes, in E-07 and 3.1.1: the offset need not be monotonic in power and Rn(P) is itself non-monotonic; ramp rate addresses lag, not offset; Fig. S5 not supplied; the paper's own p. 11 concession | none; reply added to the E-07 block during this phase |
| E-10 (Critical): mechanism untested | The text says "likely" and "presumably"; "attributed" is an interpretation, not a claim of proof | yes: the abstract states the attribution unqualified while the body says the interplay remains unclear | none |
| C-08 (Major): double dome | The dip and 7.5 K recovery are far above noise and appear in two films | yes: the recovery is accepted in the strongest reading; the Dome I rise (0.4-1 K) is the part not established | none |
| C-01 (Major): Dome I within baseline scatter | The 0.4 K rise in the 15 nm film and ref. 9 confirm it | yes: 0.4 K is also within scatter; ref. 9 could not be read (C-10 Cannot Evaluate) | none |
| C-07 (Major): intrinsic vs substrate | MgO is transparent in the visible, so the substrate absorbs little, and two thicknesses behave alike | yes in C-07: the point at issue is the thermal environment, absorbed fraction and a missing second substrate, not substrate absorption | none |
| C-11 (Major): thickness dependence | Two thicknesses show different peak positions and suppression, as stated | yes: the observation is accepted, the cause (dimensionality) and 'tunable' are not shown | none |
| A-05 (Major): optimally doped | Linear R(T) is the standard signature of optimal doping; Tc of 86-87 K on MgO is normal | partly: the review had judged this Unsupported; the reply has force for the linear-R(T) signature | verdict lowered from Unsupported to Partially Supported, on the merits (linear R(T) near optimum is a recognized signature; the remaining problem is the internal inconsistency with the oxygen-optimization argument) |
| A-07 (Major): ramp-rate control | Fig. S5 shows rate independence | yes: not judged without Fig. S5 (Cannot Evaluate); the conceptual limit is stated | none |
| D-08 (Major): two humps | The authors hedge with "likely" | yes: no dark 9 T control; the 0 T curve shows the whole thickness suppressed | none |
| E-02, E-03, E-06, E-08 (Major) | Each is hedged ("can energetically", "likely", "presumably", "corroborates") | yes: plausibility is recorded in reasoning and confidence; verdicts are about evidence in the paper | none |
| F-02 (Major, headline) | "Reveal" and "insights" describe the observed non-monotonic Tc | yes: Partially Supported keeps what is observed | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | In the draft of the Li (ref. 21) deep-dive the writing power density was compared with this paper's using a wrong unit conversion (0.0014-0.008 mW/um2) | Corrected to 2.3 mW/um2 = about 2 x 10^8 mWcm-2, some 10^5-10^6 times higher | 04_references/ref_21.md | D-07 (none) | no |
| 2 | A-05 was judged Unsupported; the defence pass showed this was too strong | Changed to Partially Supported (Major, Medium) | 02, 03_scrutiny/group_A.md, claims.json, 06_synthesis.md | A-05 | yes |
| 3 | The E-07 block did not answer the authors' best argument (non-monotonic recovery) | Reply added | 03_scrutiny/group_E.md | E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. 9: C-10, E-11), C-012 (ref. 3: E-12 numbers), C-013 and C-014 (refs. 18, 19: D-02), C-015 and C-016 (refs. 12, 13: E-09), C-017 (ref. 11: E-11). The formation energies in ref. 7 (E-01) and the 70-80 nm penetration depth in ref. 21 (D-07) were not reached at full-text level; both claims are Cannot Evaluate.
