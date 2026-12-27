# Verification log

Done in a fresh context: yes
Web access: yes

Same model and reasoning effort as the review (run.json).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [46] Saraswati et al. | full_text (preprint) | error | unsupported | The review said [46] gives 1165, not 1730. The preprint body gives a total AHC of about 1730 and an intrinsic 1165-1166. E-02 redone: Supported |
| C-004 | [15] Bouaziz et al. | full_text (preprint) | error | unsupported | The alloy calculation is for SmAlSi only, not "a centrosymmetric Al/Si compound". Narrowed in D-04, D-06, the D-07 block, ref_15 and synthesis; argument survives as an alternative |
| C-006 | [37] Ram et al. | full_text (preprint) | error | unsupported | C-11 said the source gives no mechanism for its moment difference; it names the simplified CEF model. C-11 rewritten; verdict kept |
| C-010 | [36] Darone et al. | metadata | could not open | none | Kept unverified; no finding rests on it |

Valid: C-002, C-003, C-005, C-007, C-008, C-009 (6 sources). C-001, C-004 and C-006 are now "corrected".

Record lookup: seven matched. C-001 and C-004 differed in year only (preprint year against the published year in the reference). C-006 first failed (HTTP 429) and on retry differed in year only, for the same reason. The published [46] abstract (read through OpenAlex) also gives 1165; its body was not read. [47], [59]-[61] and [88] are named in the review as not opened; no verdict rests on their content.

## 2. Numbers

The crystal-field results were recomputed with new code written from Tables IV-VI (exact diagonalization of J = 9/2; self-consistent molecular field, H = H_CEF − gJ µB J·(B + λM)).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 levels | 0, 16.16, 32.8, 63.2, 83.8 K | 0, 16.16, 32.81, 63.15, 83.76 K | Table IV | yes |
| C-01 purity, moment | 97.2 %, 2.46 µB | 0.986² = 97.2 %, 2.460 µB | gJ⟨Jz⟩ = (8/11)(3.382) | yes |
| C-01 cap | 2.55 µB | 2.545 µB | (8/11)(3.5) | yes |
| C-01 2 K moment along c | 2.50 µB at 9 T, 2.51 at 20 T | 2.497, 2.513 | mean field, λc = 1.539 | yes |
| C-01 mean-field TC; λ for 11 K | 3.5 K; 5.2 mol/emu | 3.49 K; 5.20 | λc χc(T) = 1 | yes |
| C-02 offsets | +1.7e-3, −0.5e-3 emu/mol | +1.70e-3, −0.48e-3 | 1/115 − 1/143.0; 1/169 − 1/156.2 | yes |
| C-02 plot readings | 115, 169 at 250 K | 115, 169 | new 400 dpi crop | yes |
| C-05 15 K, 9 T | model 1.98 (c), 1.16 (a); data 2.48, curve 2.29 | 1.98, 1.16; 2.47, 2.29 | new code; new crop | yes |
| C-10 2 K along a | 1.58 µB at 9 T, no step | 1.584 µB, smooth to 14 T | vector mean field including the spontaneous c component | yes |
| C-09 | ma 0.129, ratio 19.1 | 0.129, 19.0 | Table IV doublet | yes |
| Topic 6 | 95 %, 63 % | 94.9 %, 62.6 % | half and full NdAlSi m = ±2 terms added | yes |
| D-01, D-03 | 76.2 %; 13.0 K, 78 K, −20.9 K, 47 K | 76.1 %; 13.0, 78.3, −20.9, 46.6 | Table VI | yes |
| C-03 | 5.7 J/mol K at 11 K | 5.69 | Schottky | yes |
| A-06 | resolution 0.20 Å; rms 0.10-0.14 Å | 0.196; 0.105-0.135 | π/(2×8); √σ² | yes |
| B-02, A-06 figure readings | 2.90, 1.85 µB; peaks 2.4, 2.75 Å | same | new crops of Figs. 1a, 3c | yes |

## 3. Quotations

All 45 claim texts were matched against plain.txt: 43 exact, 2 as words only (A-01, B-08), checked by hand (subscript and prime of the space-group symbols). One quoted phrase in the A-02 block was not verbatim ('average higher-symmetry (D2d)'; the paper has 'averaged, higher-symmetry (D2d )', Sec. III.C) and was corrected. Other short quotations behind Major findings ('main structural difference', 'slightly smaller', 'We argue') are verbatim.

## 4. Consistency

After repair, claims.json is built from the blocks and matches them and Appendix A. A trial lowering of C-10 to Major was rejected by the headline rule and reverted (see section 5).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The deficit is acknowledged (Sec. IV.B); 2.46 is near 2.9 | yes: doublet cap, neutron 3.03, TC, Fig. 4 | none; the stated limitation does not count in favour because Sec. V ignores it | — |
| C-10 | The scheme gives c as easy axis with most of the moment | partly | lowering to Major considered and rejected: the narrower form drops both things the claim says are explained (size of moment, 7.9 T step) | — |
| D-04 | Canting and amplitude modulation both cost CEF energy | yes: an up-up-down stacking needs neither | none; the Sec. IV.B caveat that exchange is unresolved is ignored by the abstract and Sec. V | — |
| D-05 | Offered as an argument ("We argue") | yes | none | — |
| D-06 | Worded as "can" | yes: no control at fixed composition | none | — |
| A-02 | Sec. III.C and IV.B say "averaged" symmetry | partly | answered: abstract and Sec. V drop the qualifier | — |
| A-06 | The wording says "broadened by static disorder" | yes: the 0.045 Å spread is still below resolution | none | — |
| A-07 | The abstract credits four probes jointly; diffraction carries the structure | yes | none (headline narrowed, so Major by rule) | — |
| A-08 | The next sentences say ordering is the "main" difference between isoelectronic compounds | no | verdict lowered from Contradicted to Partially Supported; severity stays Major because the "clean test" still needs narrowing | Sec. I, same paragraph: the narrower form "main structural difference" holds |
| C-02 | χ0 was subtracted | yes: χ0 enters the data side of Eq. 3, not the model curve | none | — |
| C-05 | Agreement is qualitatively good; hard axis fits | yes: easy-axis curve misses data and does not follow from Table IV | none | — |
| C-09 | The ratio is right for the model | yes (blocked by C-01) | none | — |
| C-11 | [37] also ascribes such differences to a simplified CEF model | no | answered with evidence in the C-11 block: exchange is in Eq. 7, parameters were fitted | — |
| D-02 | A D2d model sufficed | yes: no alternative compared and the model fails independent checks | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [46] said to contradict the 1730 Ω⁻¹cm⁻¹ value | 1730 is [46]'s total AHC; 1165 its intrinsic part | group_E, ref_46, synthesis, citations, 05_methods, claims | E-02 | yes: Contradicted (Minor) to Supported |
| 2 | [15] alloy result generalised beyond SmAlSi | stated as SmAlSi, with the finite-q peak remaining | group_D, ref_15, synthesis, citations | D-04, D-06, D-07 | no |
| 3 | [37] said to give no mechanism | it names a simplified CEF model | group_C, citations | C-11 | no |
| 4 | A-08 judged Contradicted although the narrower "main difference" holds | Partially Supported | group_A, synthesis, claims | A-08 | yes |
| 5 | Misquoted phrase from Sec. III.C | corrected | group_A | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form. The Phase 1 and Phase 0 open question on the AHC value (Q-8) is left as the question it was.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([36]), named in A-01 and in the reference notes as not reached; no verdict rests on it.
