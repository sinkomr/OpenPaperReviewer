# Verification log

Done in a fresh context: yes (a separate agent without the reasoning of Phases 0–6)
Web access: yes (some hosts blocked by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Retraction notice, Co THT paper | abstract | error (record): reference gave no authors | misattributed | authors, volume and page added; lookup now matches. status now corrected |
| C-014 | Retraction notice, Fe THT paper | metadata | error (record), then could not open | misattributed | authors added; notice text not reachable (PubMed host blocked); stays unverified |
| C-016 | Cinquanta et al., ref. [24] | metadata | could not open (not attempted beyond the record) | — | entry added; D-03 says it was not opened |
| C-017 | Kar et al., ref. [25] | metadata | could not open (not attempted beyond the record) | — | entry added; same |
| C-018 | Xie et al., ref. [33] | metadata | could not open (not attempted beyond the record) | — | entry added; statement of what it reports removed from G-02 |
| C-019 | Skorupskii et al., ref. [28] | metadata | could not open | — | entry added; "opened as abstract" removed from the limits |

Valid: C-001 to C-012, C-015, C-020, C-021, C-022 (16 sources). C-020 to C-022 were added in this phase. C-022 was suggested by the coordinating agent, then opened and read here (Europe PMC full text).

Quotations: C-001 to C-004 and C-008 to C-011 and C-013 were matched against abstracts refetched from OpenAlex; C-002 against Europe PMC; C-005 to C-007, C-012 and C-015 against the stored full texts; C-022 read in the fetched XML. All are within 40 words. Record lookup after the fixes: 22 of 22 match. The Phase 1 lookup of all 40 references of the paper was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-10 | ωp too large by 2500–3200; needed 4.8, 5.3, 7.1, 4.6 ×10^12 rad/s | 3200, 2700, 2700, 2500 | Eq. 1 with tabulated τ, c, ωp gives max Re σ = 9.7, 12.8, 11.3, 5.4 ×10^7 S/m (Co, Cu, Fe, Ni); plotted 9.4, 17, 15, 8.8 S/m; ωp scales as √σ | yes |
| D-10 | τ, c reproduce peak positions | 1.73, 1.14, ~2.3, 1.69 THz | f = 1/(2πτ) for c = −1; Fe c = −0.94 peaks higher | yes |
| Fig. 3 fit peaks | 9–17 S/m | 9.4, 17, 15, 8.8 | read from the image | yes |
| D-05 | 27 mJ/cm2 (19 Gaussian peak) | 27.4; 19 | 260 µJ / (π·0.055² cm²); ×4 ln2/π·FWHM² | yes |
| E-02 | 0.36–0.70 eV, 1.8–3.5 µm | 0.359–0.704 eV, 1.76–3.46 µm | 2Ea; 1.2398/E | yes |
| D-04 | ±40–60 % thickness | 40–58 % | 2.6/6.3, 3.0/7.4, 4.5/7.8, 4.3/10.7 | yes |
| D-06 | τ differ twofold | 2.0 | 139/69 | yes |
| F-03, F-09 | 1.9, 1.9, 0.72, 0.23 eV | same within 0.1 eV (0.02 for Fig. 5c) | Figs. 4, 5c | yes |
| E-04 | 2+ models and Ni3+ cross EF | yes | Fig. 4, Γ–A | yes |
| F-02 | Ni2+ and Cu2+ cross EF in plane | Ni2+ yes; Cu2+ no resolvable crossing (gap about 0.06 eV, upper band touches EF at Γ) | zoom of Fig. 4 | no, corrected |
| F-10 | Γ–A conduction width 0.07 eV (mixed) | about 0.02 eV (0.31 to 0.29) | Fig. 5c; 0.07 or more only with L, H | no, corrected |
| F-10 | in plane 0.06 vs <0.01; valence 0.03 vs 0.1; Fe3+ Γ–A 0.3 | 0.06, flat; 0.03, 0.1; 0.3 | Figs. 4, 5c | yes |

## 3. Quotations

All 49 claim texts were matched against the paper text with `build_claims.py`: 45 exact, 2 as words only (D-03, E-04: extraction differences), 2 not found (C-03, F-11: words split across lines, "temperature-activated" and "M-THT"; checked by hand, verbatim). No claim text changed.

## 4. Consistency

`build_claims.py --write` rebuilt `claims.json` from the blocks. Synthesis titles for F-02 and D-08 follow the changed blocks. No verdict or severity differed between block, synthesis and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | The abstract speaks of the combined approach; 2+ models are narrow-gap in plane (p. 11); mixed valence gives a gap (p. 13–14); Ni is admitted as an exception (p. 14) | no | answered in the block and I-1; kept: "all the samples" fails for Ni in every computed state, and the Fe-only result is judged under F-09 | — |
| G-01 (Critical) | Conclusions: oxidation states control gap opening, a source of conflicting reports | partly | answered; kept: no conflicting data are analysed and the single-valent films contradict the mapping. Confidence High to Medium, as experts may weigh a candidate explanation differently | — |
| A-06 (Major) | 2p3/2 near 934.2 eV favours Cu(II); 2+ precursor | partly | answered with C-022; kept | — |
| A-07 (Major) | Fe(III) is present "already in the as-prepared material" | yes | none; XPS films were uncapped (p. 5) | — |
| B-01 (Major) | Wording is only "consistent with"; three methods are combined | yes | none; resolution 0.6 eV exceeds the gaps at issue | — |
| D-03 (Major) | The sentence says only "typical of semiconductors", which is true | yes | none; p. 9 uses it to say the semiconducting nature has been revealed. Wording on [22]–[25] corrected | — |
| E-01 (Major) | p. 10 says "likely" and names disorder | yes | none; the abstract and Conclusions drop the caveat | — |
| E-03 (Major) | "signatures of"; Drude-Smith free carriers, τ comparable to [7] | yes | none | — |
| F-10 (Major) | Wording is "suggests" | yes | none; number corrected | — |
| F-11 (Major) | "can acquire", a possibility | yes | none | — |
| G-02 (Major) | Computed gap falls from 1.9 to 0.22 eV | yes | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Cu2+ said to cross EF in plane | only Ni2+ does | group_F, synthesis, claims.json | F-02 | no |
| 2 | Mixed-model Γ–A conduction width 0.07 eV | about 0.02 eV; cell equivalence caveat | group_F, synthesis | F-10 | no |
| 3 | "mostly negative" Im Δσ (not so for Cu) | negative at low frequency | group_D, synthesis, claims.json | D-08 | no |
| 4 | Said [22]–[25] do not cover disordered conductors, with [24], [25] unopened and [23] about disorder | limited to what the two opened abstracts show | group_D, synthesis | D-03 | no |
| 5 | Reported what unopened [33] says | removed | group_G | G-02 | no |
| 6 | "not better than Co within uncertainty", though σ has none | "not clearly better" | group_G, synthesis | G-02 | no |
| 7 | Cu(I) satellites rested on recall | C-022 opened and cited; 934.2 eV counter-indication stated | group_A, synthesis, citations.json | A-06 | no |
| 8 | Missing defences | replies added | group_A, group_E, group_G, synthesis | A-06, E-02, E-04, G-01 | no (G-01 confidence to Medium) |
| 9 | Missing or incomplete citation entries | C-016 to C-022 added; C-004, C-010, C-011 titles completed; C-013, C-014 authors added | citations.json, synthesis | — | no |

Final sweep: the record errors in C-013 and C-014 were in the reference strings only, and both are fixed; no other source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-014: that the Fe THT metallic report was retracted (G-01 literature, I-2); seen from records only. No verdict rests on it.
- C-016, C-017: refs [24], [25], named in D-03 and I-3 as not opened. No statement rests on them.
- C-018, C-019: refs [33], [28], named as not opened. No statement rests on them.
- Judgements marked as unverified in the checklist (P-12, P-13, P-15) remain field recollection.
