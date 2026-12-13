# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run; the whole method ran in one agent, which SKILL.md allows; the checks below were done by re-opening the sources and the paper rather than from memory)
Web access: yes

Run continuity: during Phase 6 the orchestrating session sent a message that a usage limit had reset and asked the run to continue "from where you stopped (you were about to write the claims registry)", reusing saved files. At that point the output folder already held complete files for Phases 0–6 (checked: every phase file present, each ending with its required closing section; the synthesis complete through Appendix C). The message's description of the stopping point did not match the files on disk; nothing was redone, and the run continued with Phase 7. Recorded here as an interruption notice; no phase output was lost or repeated.

## 1. Sources

All seven outside sources were re-opened in this phase (local copies of the full texts fetched in Phases 1–4, and the arXiv abstract for C-006); each quotation in `citations.json` was matched against the source text. `scripts/verify_citations.py citations.json` reports 7 of 7 records matching.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Bao et al., PRL 102, 247001 (2009) | abstract | valid after identifier change | other | First draft of `citations.json` gave the preprint identifier arXiv:0809.2058, whose 2008 record failed the year check against the 2009 journal reference. Identifier changed to the journal DOI, whose title and year were confirmed on Crossref; note records that the abstract was read on arXiv. No statement in the review changed. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The C-005 quotation renders the source's MathJax "\(\cos\)" as "cos"; otherwise verbatim.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, Fig. 1(b) Tc^zero arrow | about 24.4 K | 24.4 K | 300 dpi crop: 0 K at px 108, 40 K at px 373 → 6.63 px/K; arrow tip px 270 → (270 − 108)/6.63 | yes |
| A-03, curve leaves zero | 25–26 K | 25.6 K | px 278 → (278 − 108)/6.63 | yes |
| A-03, onset arrow | about 40.7 K | 40.7 K | px 378 → (378 − 108)/6.63 | yes |
| C-01 numerical check | agreement to 10^−15 | 0.65293°, 0.15962°, 0.16785° from both | explicit B·n vs Eq. (1), θfield 0.34°, θsample 0.52°, φ0 37°, φ = 0, 1, 2 rad | yes |
| C-03 example | minimum 0.18°, maximum 0.86° | 0.18°, 0.86° | θfield − θsample = 0.52 − 0.34; sum 0.86 | yes |
| C-04 / D-07 zero crossings | 40.8° and 139.2°, 98° apart | 40.8°, 139.2° | arcsin(tan 0.34°/tan 0.52°) = arcsin(0.6538) = 40.8° | yes |
| D-07 local maximum | 0.18° | 0.18° | θsample − θfield | yes |
| A-05 / D-07 slope at 17 K | about 10 Ω per degree; ~10 Ω at 0.9° | 12.4 Ω/° average over 2.5°; 10.7 Ω at 0.86° | (58 − 27)/2.5; × 0.86 | yes (order of magnitude, as stated) |
| D-07 comparison | R(φ) at 17 K spans about 13 Ω | 13 Ω | 23 − 10 from Fig. S4(b) | yes |
| D-05 / D-08 twofold amplitude | about 0.09 Ω | 0.085 Ω | (161.52 − 161.35)/2 from Fig. 4(b) | yes |
| D-08 ratio | under 1% of the modulation | 0.6% | 0.085/13 | yes |
| Synthesis 4, Fig. S4(c) vs (b) at 30 K | about 30% more resistive | 33% | 265.5/199 = 1.33 | yes |
| Verdict counts | 25 / 8 / 3 | 25 / 8 / 3 | counted in `claims.json` | yes |

## 3. Quotations

All 36 claim texts were compared programmatically with the paper's text layer (whitespace and Unicode normalized): 33 match exactly. The other three (A-02, E-03, E-07) differ only where the sentence crosses a page break (a page number intervenes in the text layer) or a line-end hyphen ("in-plane" broken across lines is extracted as "inplane"); each was compared with the rendered page and is verbatim as printed. Locations were checked against the page images. Quotations from the paper used in scrutiny blocks (p. 9 caveat; Data availability) were checked the same way.

## 4. Consistency

Verdict, severity and confidence of every claim were compared across the scrutiny blocks, the synthesis Appendix A and `claims.json` (generated from the scrutiny blocks and then compared with Appendix A line by line). No difference found. Headline flags agree between the registry, `claims.json` and synthesis Section 9 (10 headline claims).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-04 (fit not assessable; R(θ) on a different scale) | The fit is illustrative of a model whose geometry is exact; any reasonable rescaling of R(θ) gives the same shapes, and Fig. 4(a) shows the agreement directly. | yes, in D-04 and Topic 5: the shapes are credited (strongest reading), but a claim of "excellent agreement" used to extract parameters needs the procedure and uncertainties; the paper itself says R(θ) "can be estimated using the measured R(θ) curves", which leaves the scaling undefined | none |
| E-08 (only one sample fitted) | The single-dip case is the θsample < θfield branch of the same equation, already shown in Fig. 3(f); fitting it adds nothing new. | yes, in E-08: qualitative reproduction is credited; the sentence claims quantitative reproduction and identification of misalignment conditions for both lineshapes, which is shown only for one | none |
| E-11 (framework partly established) | The paper explicitly does not claim intrinsic symmetry breaking and says the twofold mechanism is not understood; the framework's job is only to remove misalignment, which it does. | yes, in E-11 and D-03: the caveat is quoted and D-03 is only Minor; E-11's own wording includes "investigating the in-plane rotational symmetry breaking", and removing misalignment is demonstrated once without uncertainties or independent check, so the narrower form stands (Major, not Critical) | none |
| B-05 (Supported; checked whether it should be lower) | (reverse check) Could a reviewer argue the attribution needs more than one remount? | yes: the sample 4 remount (Fig. S4) and the onefold-symmetry argument are additional, independent support from the paper's own data | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 identifier pointed to the 2008 preprint record, failing the year check against the 2009 journal reference | Identifier set to doi:10.1103/PhysRevLett.102.247001; note states the abstract was read on arXiv | citations.json | D-03 | no |
| 2 | Short-form claim blocks give no basis line, so `claims.json` initially carried only the location for claims that rest on sources | Added the source ids (A-04 C-007; E-01 C-003, C-005; E-02 C-001–C-003; E-03 C-001; E-05 C-003, C-005; E-06 C-002; C-03 C-003) | claims.json | listed | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source is so marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 was read at abstract level; it is confirmed for the narrow statement it supports (antiferromagnetic order in bulk parent FeTe), and it supports only the raising of an alternative in D-03, not any negative verdict on its own.
