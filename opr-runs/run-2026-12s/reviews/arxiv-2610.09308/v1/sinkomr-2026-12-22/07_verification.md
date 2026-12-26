# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found misattributed, nonexistent or not saying what was attributed to it. Sources that could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Takematsu et al. 2010 [1] | metadata | could not open | none | keep, marked unverified; A-02 rests on later works that repeat it |
| C-009 | Rogers et al. presentation [12] | none | could not open | none | keep, unverified; D-03 stays Cannot Evaluate |
| C-010 | Bonura et al. presentation [6] | none | could not open | none | keep, unverified; A-04 stays Cannot Evaluate |
| C-011 | Esparseil et al. presentation [7] | none | could not open | none | keep, unverified; A-04 |
| C-012 | Yanagisawa et al. [3] | metadata | could not open (record only) | none | added; triage only, no finding rests on it |
| C-013 | Long et al. [4] | metadata | could not open (record only) | none | added; triage only |
| C-014 | Dixon et al. presentation [10] | none | could not open | none | added; triage only |

Valid: C-001 to C-007 (7 sources). `verify_citations.py` reported a year mismatch for C-001, C-002, C-003 and C-007: the script compared the arXiv year with the year in the reference text. DOI records give May 2026, July 2026 and August 2025 for the first three, as cited; C-007 is the 2019 arXiv record. C-001 and C-002 were read in the downloaded preprints; the C-003 and C-006 quotations were matched there; the C-004, C-005 and C-007 abstracts were fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, synthesis I-3 | K about 3-4e5 A/m "extrapolated to 16 T"; K x B about 4-6 MPa | K 2.5-3.8e5 A/m at 11.4-16.4 T; 4.2-5.8 MPa | K(9 T) = 3.6 MPa / 9 T = 4.0e5; K(B) = K(9) (B/9)^-a, a = 0.2-0.8: 3.8e5 (11.4 T, a = 0.2), 3.55e5 (16.4 T, 0.2), 2.5e5 (16.4 T, 0.8); K B = 4.4, 5.8, 4.2 MPa | MPa yes; K range corrected |
| C-02 | K about 3.6e5 A/m, 1.4 kA per 4 mm | 3.57e5 A/m; 1.43 kA | 2.5e6/7; x 0.004 m | yes |
| A-06 | one event 3.6 MPa; survivals 5.0 and 7.1 MPa; others' 3.9-5.5 MPa | as stated in [C-001] | read in Sec. III-V of the preprint | yes |
| D-09 | crack about 0.3-0.7 µm above the buffer | not recomputed | no Major finding rests on the value | not checked |
| methods, Topic 1 | torque-to-transport factor up to about 1.3 | 1-1.3 in [C-006] | quotation matched | yes |

## 3. Quotations

All 44 claim texts were matched against `paper_raw.txt`: 39 exactly on the first pass, 40 after the B-03 correction. Checked by hand: A-05 (ellipsis; footnote interrupts the sentence), A-08 (line-break hyphen), B-02 (figure interrupts the sentence), C-07 (page break) are verbatim. B-03 was not verbatim ("TapeStar data" for the paper's "TapestarTM data") and was corrected. The paper quotations in the C-11 block and the synthesis were compared by eye with the text.

## 4. Consistency

No claims.json existed before this phase; it was built from the registry and blocks. The synthesis appendix was compared with the blocks and updated for A-06, C-11 and D-09 (the changes below). B-01 (Supported, includes REBCO degradation at joints) sits close to B-11 (REBCO damage at joints not shown): B-01 is read as the report of degradation in test, and its block now says so.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | Hedged ("seem to be"); the next sentence gives 77 K transport Ic for the bumped section. | partly | none: that covers one section, not the TapeStar co-location | — |
| B-09 (Major) | Ic loss, bumps, etching, SEM and TEM. | yes, but overstated in the authors' favour | narrower statement corrected (different samples); severity kept | — |
| B-11 (Major) | Fig. 4 mechanism, crease and surface bumps. | yes | none | — |
| B-13 (Major) | Fig. 5(b) bumps resemble coil bubbles; bridge "carefully desoldered". | yes | none: no joint feature was opened | — |
| C-09 (Major) | A screening-current test delaminated an island too, and earlier work used the method; "can happen" needs only one case. | partly | answered with evidence in I-3; verdict kept, since the paper's own flux-jump caveat (Sec. IV) is not carried into "proves" and there is no before image | — |
| C-11 (was Contradicted, Major) | Sec. IV defines strength as the stress just before delamination; 3.8 MPa was the last level before the run that degraded the sample. | no | verdict lowered to Partially Supported; severity lowered to Minor; confidence Medium | Sec. IV, p. 4 ("The delamination strength presented here was the stress at the REBCO/buffer interface just before delamination occurred") with Sec. III C, p. 3 ("At 12 T ... considerable degradation already occurred"). The value holds as a lower bound; Sec. V and the abstract do not use it, and the edge-copper direction is unchanged by a bound. |
| D-05 (Major) | Winding geometry excludes nominal tension (Sec. IV); paraffin limits thermal stress; short-sample test. | yes | none: no coil stress value | — |
| D-06 (Major) | Same tape, 4.2 K, 7-12 T, screening current (Sec. II). | yes | none: constraint and stress state not compared | — |
| D-09 (Major) | SEM, TEM, island faces, both peeled faces in Fig. 2(b), [9]. | partly (Fig. 2(b) not discussed) | answered in the block; verdict and severity kept (headline generalisation from few sites); confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-11 judged Contradicted/Major without addressing the Sec. IV definition | Partially Supported, Minor, Medium; main problem I-4 moved to minor points, I-5 renumbered I-4; summary reworded | group_C, synthesis | C-11, C-12 | yes |
| 2 | The 50 % Ic section was said to have confirmed delamination; it was peeled, and etching and sections were on other or unnamed samples. Module 5 was also said to have shown resistive voltage, which the paper does not say | Narrower statement and alternatives rewritten | group_B, synthesis | B-09 | no |
| 3 | Sheet-current range in the D-05 estimate did not match the 4-6 MPa | 2.5-3.8e5 A/m over 11.4-16.4 T | group_D, synthesis | D-05 | no |
| 4 | [C-001] and [C-002] called independent support; they share authors with the paper | Reworded | group_D | D-04 | no |
| 5 | [13] abstract described as giving nothing on edge copper; it states a protective role as background | Block, reference note, quotation updated | group_C, ref_13, citations, synthesis | C-12 | no |
| 6 | C-12 said the earlier island sample was from the same spool sample (the paper does not say which earlier sample) and treated 3.8 MPa as a value | Rewritten with 3.8 MPa as a bound; [8]'s 7.1 MPa copper-intact survival added | group_C, ref_8 | C-12 | no |
| 7 | A-06 did not note that the paper's range is cited to [6]-[8] together | Noted; confidence Medium | group_A, synthesis | A-06 | no (confidence) |
| 8 | B-03 claim text not verbatim | Corrected | registry, group_B | B-03 | no |
| 9 | Small overstatements: helium-gas cooling attributed to this paper's sample; an inspection gap asserted in C-05; D-09 did not discuss Fig. 2(b) | Reworded | group_C, group_D | C-05, D-06, D-09 | no |
| 10 | Triage sources [3], [4], [10] had no citation entry; source table printed "et al. et al." | Entries added; table rebuilt | citations, synthesis | none | no |

Final sweep: no source was marked as an error, so none remains in use as one. A search of the phase files found no remaining use of the superseded statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [1] (A-02, supported through later works); [6], [7] (A-04, Cannot Evaluate; upper part of the range in A-06); [12] (D-03, Cannot Evaluate); [3], [4], [10] (no finding). No Critical or Contradicted finding remains, and no Major finding rests on an unverified source.
