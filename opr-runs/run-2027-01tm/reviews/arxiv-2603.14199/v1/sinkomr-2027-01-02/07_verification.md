# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output, not the reasoning or generator scripts)
Web access: yes

## 1. Sources

No source ended as error or could not open.

Valid: C-001 to C-010 (10 sources), and C-011 (ref. 37), added in this phase. Record lookup: all match; C-004 carries an erratum that restores the author list. Quotations of C-003 to C-008 and C-010 matched the source copies mechanically; C-001 and C-009 were checked by eye (two-column extraction breaks the match). C-002 was compared with the abstract served by OpenAlex. The paper's 61 references were re-run: 61 match, one notice (the ref. 23 erratum).

Refs. 21, 25, 26, 32 and 33 are named in the review only as not read; nothing rests on them, so they have no citations entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G-05, I-6 | 3.5-5.9 k_BT at 300 K | 3.5, 5.9 | 91/25.85; 152/25.85 | yes |
| G-01, G-02, B-02 | gaps 91 and 152 meV | 91, 152 | Fig. 4g, S18 at 300 dpi; S14 90 ± 31, 84 ± 29 | yes |
| G-06 | 91/45 = 2.0, "not more than two" | 2.02, which is more than two | 91/45; intrinsic 91/55 = 1.65; 152/55 = 2.8 | no, corrected |
| E-02, I-1 | control noise floor about ten times higher | about 20-25 times | S15d about 2-2.5e-3; Fig. 3c about 1e-4 | no, corrected |
| B-02, I-5 | 2 QL indirect gap about 15 ± 10 meV, Fig. 1h | 10-15 meV | -0.147 and -0.157 eV, read at 600 dpi | yes |
| I-5 | about 55 meV, Fig. 2g | about 55 | band edges near +0.025 and -0.03 eV | yes |
| D-07, I-2 | upper band about 0.36 eV above the PSS | 0.36 | Fig. 1c: about 0.00 and -0.36 eV | yes |
| C-02, I-2 | cross sections start near 10 eV (Bi), 17 eV (Te) | same | SI Fig. S9a | yes |
| G-06 | HgTe calculated gap at most about 41 meV | about 41 | ref. 7 preprint Fig. 3 | yes |

## 3. Quotations

All 43 claim texts were run against the paper text: 40 exact. D-05 (π extracted as "p"), F-06 and G-02 (hyphenated line breaks) were checked by hand against the text and page images and are verbatim. Nine locations gave a page one earlier than the PDF page (A-01, A-03, A-07, A-08, B-06, B-07, C-01, C-03, G-07); corrected. The review's statement that the SI "says the MBT layer oxidizes" was not what SI Note 3 says ("is susceptible to oxidation, potentially affecting its magnetic characteristics"); corrected.

## 4. Consistency

No verdict or severity differed between blocks, synthesis table and `claims.json`. Confidence changes below were made in all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | AFM (S1c) and Fermi surfaces (S4) show uniform MBT/(BT)n | yes | none | — |
| A-04 | Same 2 QL spectrum over 1 mm; step-climbing growth | yes | none | — |
| B-02 | Deviations are stated on p. 5; GW agrees with experiment | yes; the abstract keeps "excellent" | none | — |
| C-02 | One free scale factor gives near-perfect agreement (S10) | yes | none | — |
| D-07 | In the calculation the PSS moves with the upper CB (S13d) | no | answered with evidence | — |
| E-03 | Several signatures combined; body states the difficulty; 0/1 QL control | yes | none | — |
| F-04 | Note 4, Fig. S21: no magnetic gap, no change across T_c | no | answered with evidence (n = 5 and a Dirac-point feature only; S24 predicts about 0.1 eV at n = 1); severity kept | — |
| F-05 | Note 1: the cross-section trend fixes the sign | yes | none | — |
| F-06 | Theory and thickness series together | yes | oxidation wording corrected | — |
| G-04 | Bulk stability; still ferromagnetic after 5 min in air | partly | answered in the block; confidence High to Medium | — |
| G-05 | Worded "suggest"; WTe2 reaches 100 K with a smaller gap | yes | confidence High to Medium; severity follows from the headline rule | — |
| G-08 | Ref. 37 shows surface states preserved after transfer | no; ref. 37 had not been read | ref. 37 read and added; verdict and severity kept; confidence High to Medium | — |
| G-09 | Growth and transfer make it a candidate platform | yes | none | — |

No verdict or severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "91/45 is 2.0, not more than two" is false arithmetic | Finding now rests on 55 meV (intrinsic) against 45 meV (K-doped) in ref. 8 | group_G, synthesis, claims | G-06 | no |
| 2 | SI misreported as saying MBT oxidizes | "susceptible to oxidation" | group_F, group_G, synthesis, claims | F-06, G-04 | no |
| 3 | SI Note 4, the paper's answer on temperature, not addressed | added and answered | group_F, synthesis | F-04 | no |
| 4 | Ref. 37 unread although it bears on a Major finding | read, added as C-011 | group_G, synthesis, citations, ref_37, checklist, registry | G-08 | no |
| 5 | Ref. 23 erratum missed; "no notice" for all 61 | recorded | ref_23, checklist, synthesis, citations | B-07 | no |
| 6 | Noise-floor ratio | "roughly twenty times" | group_E, synthesis | E-02, E-03 | no |
| 7 | Fig. S13d reply and Note 5 remark missing | added | group_D, group_A, synthesis | D-07, A-06 | no |
| 8 | Page numbers off by one | corrected | registry, ref_23, ref_24, claims | nine claims | no |
| 9 | Confidence High where the judgement is open | Medium | group_G, synthesis, claims | G-02, G-04, G-05, G-08 | no (confidence only) |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Ref. 15 was read as an abstract only; other outside sources were read as preprints.
