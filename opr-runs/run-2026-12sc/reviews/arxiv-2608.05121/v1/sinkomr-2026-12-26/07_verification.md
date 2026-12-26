# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Patel et al., 280 GHz readout (arXiv:2510.06491) | full_text | error | misattributed | patched: title changed to that of the version read (v2); the statements resting on it are unaffected |
| C-006 | Vaskuri et al., 280 GHz arrays | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-005, C-007 (5 sources).

Checks made: record lookup on all seven entries (5 matches; C-003 and C-005 differ only in preprint year against publication year); the recorded quotation of each opened source was matched mechanically against its downloaded text (6 of 6 found). The figures of C-001 (ref. [24]), not inspected in Phase 4, were looked at for G-05 and D-02: nine figures and one table, none showing a waveguide cutoff or passband. Sources cited in phases 1 to 6 are all in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, I-2 | 82% of designed | 82.3% | 11 x 3448/6 = 6321; 5200/6321 | yes |
| C-09, section 2 | 35 of 9942, 0.35% | 0.352% | 35/9942 (0.34% in Table 2 is 35/10344) | yes |
| C-08 | x1.40, x1.19, x1.33 | 1.40, 1.19, 1.33 | 81/58; 88/74; 4/3 | yes |
| E-07 | 22% (18% the other way) | 21.9%, 17.9% | 3.9/3.2 - 1; 1 - 3.2/3.9 | yes |
| G-05 | about 8 µm in radius | 8.3 µm | TE11: d = 1.8412 c/(pi f); 549.1 µm at 320 GHz, 532.5 µm at 330 GHz; half the difference | yes |
| 05_methods, Topic 6 | tilt of 1.3 | 1.32 | (375/327)^2 | yes |

Values read from figures that a Major or Contradicted finding rests on were looked at again: Fig. 3 (-10 dB at 100 mK, -6 dB at 4 K; A-02), Fig. 6 right panel (isolated elements at the ends of the scale; C-06), Fig. 11 (networks 1.3 and 2.3 on the scan boundary; F-05), and Fig. 12 (327 and 330 GHz; G-05).

## 3. Quotations

All 43 claim texts were compared with the paper: 41 exact. D-02 (split by figure captions across a page) and F-03 (line-end hyphen) were checked by hand against the layout text and are verbatim and correctly located. Neither belongs to a Critical finding; F-03 is Major and matches. Other quoted strings in the phase files were matched against the paper and source texts; no misquotation was found.

## 4. Consistency

No difference found between scrutiny blocks, synthesis table and `claims.json`, which was built from the registry and blocks. G-05 was changed in the block and the synthesis together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 (Major) | Sec. 3.1.1 says plainly that two arrays were installed; "fully-integrated" refers to the module's optics, cryogenics and readout | yes, in the block | none; Major kept, since abstract and conclusion do not carry the limit | — |
| F-04 (Major) | The Lyot stop was reduced to bring loading toward on-sky levels, and the yield is called preliminary | yes, in the block | none; Major kept, since the conclusion says "realistic loading" with no loading measured and drops "preliminary" | — |
| F-05 (Major) | The body says exact pixels are hard to identify; the Fig. 11 caption calls the map preliminary and says edge positions are poorly constrained | partly: the caption's edge caveat was left out | block, synthesis I-3 and Topic 5 now state it; Major kept, since the conclusion carries none of these limits | — |
| G-05 (Major) | The claim does not rest on the Array 1 to Array 2 contrast alone: it rests on ref. [24] as well, and a replated array measures at the intended 330 GHz | no | verdict raised to Supported (was Partially Supported), severity removed (was Major); I-4 removed | Sec. 3.1.3, p. 13 ("This result confirms measurements taken at NIST ... as was applied to the feedhorns of Array 2", ref. [24]) and Sec. 4, p. 14 (the claim cites [24]). [24] gives about 320 GHz after first plating; Array 2, replated in both accounts, is at 330 GHz, above that and above Array 1's 326 GHz, so the conclusion survives under either plating history |

The open points from the old finding stay as their own Minor findings: D-02 (no VNA value), D-03 (plating history) and G-06 (no FTS uncertainty).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-05 rated Partially Supported, Major, although the paper with its cited source establishes it | Supported; synthesis summary, section 2, headline table, appendix A and section 8 updated; checklist items P-8 and P-20 updated | group_G.md, 05_methods.md, 06_synthesis.md | G-05 | yes: Partially Supported/Major to Supported |
| 2 | Sec. 3.1.3's VNA sentence, which says Array 2 received the added gold and cites [24], was not used | added to G-05 and D-03; synthesis section 6 notes that [24] reports no VNA cutoffs after re-plating | group_D.md, group_G.md, 06_synthesis.md | G-05, D-03 | no |
| 3 | D-02 and D-03 were missing from the synthesis list of minor points | added | 06_synthesis.md | D-02, D-03 | no |
| 4 | F-05 omitted the Fig. 11 caption's edge-position caveat | stated | group_F.md, 05_methods.md, 06_synthesis.md | F-05 | no |
| 5 | Figures of [24] recorded as not inspected | inspected; notes updated | group_D.md, ref_24.md, citations.json, 06_synthesis.md | D-02 | no |
| 6 | C-004 title did not match the version read | title corrected | citations.json, 06_synthesis.md | F-05, G-08 | no |

The sentence in Sec. 3.1.3 about VNA measurements is not a separate entry in the registry; it is assessed within G-05, D-02 and D-03.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. [18]), cited in C-02 for the 0.5 Hz knee of the 280 GHz detectors, as the paper states it. The C-02 verdict (Unsupported, Minor) rests on the lack of a matched comparison, not on this source.
