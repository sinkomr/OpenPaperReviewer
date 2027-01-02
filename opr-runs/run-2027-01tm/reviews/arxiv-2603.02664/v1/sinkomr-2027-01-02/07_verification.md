# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Saadi et al. (ref. [27]) | metadata | could not open | none | stays unverified; only E-06 (Cannot Evaluate) rests on it |
| C-009 | Kar and Thirupathaiah (ref. [23]) | metadata | could not open | none | stays unverified; named in C-06 only as the origin of the fit form |
| C-010 | Woods-Robinson dataset (ref. [28]) | metadata | could not open | none | entry added; no statement about its content is made |
| C-011 | Xu et al. (ref. [24]) | metadata | could not open | none | entry added; record check only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Record lookup: all entries with a Crossref DOI or arXiv id match; C-010 is a DataCite record, confirmed at OSTI. Quotations: C-001 and C-006 match mechanically; C-003, C-005 and C-007 were matched by hand across column breaks; C-002 and C-004 match the OpenAlex abstracts.

C-002 is read as an abstract only. The abstract itself states the interlayer preference of In by neutron diffraction, SQUID magnetometry and transport over 0 ≤ x ≤ 2, and a metal-semiconductor transition, which is all that A-01, E-01, E-06 and F-01 take from it. C-004 supports the Weyl-node explanation from its abstract. The further statement that its data lie in a disorder-suppressed Berry-phase regime comes from the article body, seen only through a fetch tool (paraphrase with short fragments).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, E-05 | 8 % upturn | 8.0 % | 5.26/4.87 (Fig. 2d) | yes |
| E-05 | factor 0.012 | 0.0117 | exp(-0.23/(2×0.02585)) | yes |
| D-01, I-4 | n ≈ 1.3×10^21 cm^-3 | 1.30×10^21 | R0 = 4.3 µΩ cm/9 T; 1/(R0 e) | yes |
| D-02 | 13 times; In: 1.6×10^22 | 13.3; 1.6×10^22 | 1.3e21/9.8e19; 9/(e×3.5e-9) | yes |
| D-08 | 0.015 %, 0.026 % | 0.0153 %, 0.0266 % | 0.029/190; 0.050/188 | yes |
| D-04 | over four orders | 4.4 orders | 1130/0.05 | yes (against published crystals) |
| B-04, I-3 | under 3 % of Co | 2.6 % | 0.135/1.7/3 (moment of Co unverified) | yes |
| A-04 | 335 Å3 | 335.0 | 0.8660×5.32²×13.67 | yes |
| section 2 (C-04) | "about 300 times" for both end members | 280 and 960 | 5.2/0.0187; 5.2/0.00543 | no, corrected |
| B-02 | M falls about 20 % (both curves implied) | ZFC 18 %, FC under 10 % | Fig. 2a at 380 and 100 K | partly, corrected |
| B-02, I-1 | saturating part against 0.0013 variation | about 0.005 µB/f.u. at 0.01 T | 0.05 µB/f.u. at 0.1 T × 0.1 (Fig. 2c inset) | comparison restated |

Figure values read again: Figs. 2a-e, 3c, S2a-c, S5, S6.

## 3. Quotations

All 47 claim texts were compared with the paper text: 43 exact, E-07 as words only, A-05, B-01 and C-07 not matched mechanically. The three were checked by hand (line-end hyphenation) and are verbatim; E-07 agrees with p. 10-11.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` before or after repair.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Critical) | M falls on cooling, unlike a Curie paramagnet; ZFC peak; this series has in-plane AF order at lower In content (ref. [19]) | partly | answered with evidence; Critical kept: without AF correlations no narrower form of this headline claim remains | — |
| A-01 | abstract wording slip; Table 1 and the DFT use interlayer In; results do not depend on it | no (site list and DFT cell not used) | answered with evidence; Major kept, since the stated cause "substitution in the Co3Sn plane" has to change | — |
| A-02 | XRD shows one phase | yes | none | — |
| B-04 | saturating, hysteretic loop measured | yes | none | — |
| B-06 | ZFC peak is the usual sign of a Néel point | yes (FC rises through it) | none | — |
| C-01 | only "low temperatures" claimed, and dρ/dT < 0 there | yes | none; the upturn is the narrower form | — |
| D-07 | chemical disorder (Sec. 4A); EuTiO3 data sit in a disorder-suppressed regime | no | verdict lowered to Unsupported; severity stays Major | Sec. 4A, p. 8-9: disorder makes the mechanism plausible, so the source is not inconsistent with it |
| D-10 | "pointing to" is hedged; disorder is evident | yes | none | — |
| E-05 | Sec. 4B says agreement is qualitative and invokes defects | no | answered with evidence; Major kept, the Conclusions ignore the caveat | — |
| F-04 | "almost nonmagnetic" holds | yes | none | — |

Severities re-rated on the rubric's tests: none changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 Contradicted, though no source is inconsistent with impurity scattering in this sample | Unsupported | group_D, ref_26, synthesis, claims.json | D-07 | yes |
| 2 | A-01 missed that Supplementary Table 1 and Sec. 3 themselves put In between the Co layers | added as basis | group_A, methods, synthesis, claims.json, citations.json | A-01 | no |
| 3 | Resistivity ratio "about 300" applied to both end members | 280 and 960 | synthesis | C-04 | no |
| 4 | Saturating 0.135 µB/f.u. compared directly with a variation at 0.01 T; "20 %" did not hold for FC | estimate at 0.01 T and separate percentages | group_B, synthesis | B-02 | no |
| 5 | Hysteresis implied at 300 K, where none is shown; coercive field 0.02 T | hysteresis at 2 K; about 0.015 T | group_B, synthesis | B-04 | no |
| 6 | E-05 did not say which caveat the paper gives | added | group_E | E-05 | no |
| 7 | Wording stronger than the evidence ("at this composition"; "That is a disordered poor metal"; E-02 without its scope) | narrowed to this pellet, "points to", "within the ordered-cell calculation" | synthesis | E-02, C-01 | no |
| 8 | Refs [24] and [28] had no citation entries; "et al. et al."; wording on C-004 access | fixed | synthesis, citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 and C-010 (E-06, Cannot Evaluate); C-009 (origin of the fit form, C-06); C-011 (none). The metallic-Co moment used in B-04 and I-3 is a textbook value not checked against a source.
