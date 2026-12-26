# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | [21] Pinkas et al. 2010 | metadata | could not open (record only; full text not sought, no Critical or Major finding rests on it) | — | kept as unverified and marked in the synthesis limits |
| C-015 | [31] Foshat et al. 2023 | metadata | could not open (record only; value read from the paper's Fig. 5b) | — | kept as unverified and marked in the synthesis limits |

Valid: C-001 to C-013 (13 sources). All 15 records match the registry lookup after the identifiers of C-002, C-005 and C-006 were changed to their published DOIs (C-002 first mismatched on year, preprint 2025 against journal 2026). Quotations of C-001 to C-004, C-006 to C-008 and C-011 to C-013 were matched mechanically in the downloaded text; C-005 was checked by hand (line breaks and symbols); C-009 and C-010 were compared with the abstracts again through OpenAlex. Versions read are those in `citations.json`; no new copies of paywalled sources were searched for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-05 | AZ300T mean 1.26, sd 0.71, se 0.32 | 1.262, 0.706, 0.316 | values 0.87, 1.22, 1.99, 0.32, 1.91 (re-read from Fig. 4d) | yes |
| C-07, D-01 | 1165 mean 0.40, sd 0.09; ratio 3.2 | 0.400, 0.094; 3.16 | 0.31, 0.42, 0.34, 0.38, 0.55 (Fig. 4e); 1.262/0.400 | yes |
| C-06 | mean 5.09, sd 6.6, median 3.1, without 5.81 GHz 2.2 | 5.09, 6.62, 3.1, 2.18 | 3.1, 3.6, 1.7, 0.33, 16.7 | yes |
| D-02 | ratio of spreads about 7.5 | 7.55 | 0.706/0.0935 | yes |
| C-01 | "six below 1e6 or near it" | seven below 1e6, three above | the ten values above | no, corrected |
| C-03 (added) | mean of all ten 0.83 | 0.831 | 8.31/10 | yes |
| A-02 | factor 8 | 8.0 | 0.04/0.005 | yes |
| A-04 | TiN 200 near 42.6° | 42.6° | 2 asin(1.5406/(2 × 4.24/2)) | yes |
| A-06 | thickness near 49 nm | about 50 nm | fringe spacing 0.187°: 1.5406 Å / (0.00326 rad × cos 18.4°) | yes |
| C-09 | effect below 1 % | about 0.4 % | φ ≈ atan(0.017/0.42) = 2.3°; (1 − cos φ) × Qi/Qc (about 5) | yes |
| D-05 | 0.37-0.42 per µm | 0.37-0.42 | 1.11/3, 1.26/3 | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text by `build_claims.py`: 33 exact, 3 as words only (B-02, C-09, E-04), 0 not found. The three were checked by hand against the layout text and are verbatim.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table was found before the changes below; `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | "Single crystal" means one out-of-plane orientation; twins and columns are reported openly and the outlook only needs crystalline layers. | partly | severity lowered, Major to Minor (verdict kept) | p. 2 (twin domains, columnar grains) and p. 6 ("TiN on sapphire has high Qi despite the columnar structure"): the paper states the limitation and discusses it in its conclusion; with the wording corrected, the results and the crystalline-stack outlook stand |
| A-07 | p. 3 gives the dislocation types and Burgers-vector directions, and Fig. 2b is a three-dimensional reconstruction. | partly | block now says what p. 3 states; rating kept, since one instance does not show a general nucleation statement | — |
| C-01 | The sentence names 5.8 GHz, that resonator reads 1.4-1.9, and the body gives both chip means. | partly | answered with evidence; rating kept, since the sentence speaks of "the TiN resonators" and the nearest 1165 resonator (5.71 GHz) reads 0.38, and a headline claim that stands only in narrower form is Major | — |
| C-02 | The central value is 25 at about 2 × 10^6 photons and the body prints 25.0(17.3). | yes | none | — |
| C-03 | The body states each chip's mean, and the 1.26 is measured. | yes | answered with evidence (all ten average 0.83) | — |
| D-01 | Four of five AZ300T resonators exceed all 1165 ones at low power, and XPS in [13] gives a mechanism; the conclusion says "consistent with". | yes | none; one chip per stripper still does not isolate the cause | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The synthesis called 5.81 GHz the best resonator for the abstract's values; at single photon the 5.08 GHz trace reads higher | reworded to one resonator on one chip; 5.08 GHz noted | 06, group_C | C-01 | no |
| 2 | Count of resonators below 1e6 was wrong | seven of ten | group_C | C-01 | no |
| 3 | "At or below the 1165 values" was imprecise | "within or below the 1165 range" | 06, group_D | D-01 | no |
| 4 | A-04 rated Major | Minor; moved from section 3 to section 4 of the synthesis and in appendix A | group_A, 06 | A-04 | severity only |
| 5 | Statements attributed to the paper's ref [44], which was not opened | removed or marked as recall | group_C, group_D | C-10, D-06 | no |
| 6 | [21] and [31] relied on but absent from the citations table | added as C-014, C-015, unverified | citations.json, 06 | A-07, A-08, D-05 | no |
| 7 | Preprint identifiers and "not checked against a registry" for published works | published DOIs; record lines updated | citations.json, ref_13, ref_8, ref_20 | — | no |
| 8 | A-07 block did not say that p. 3 names Burgers vectors | added | group_A | A-07 | no |
| 9 | "Reference entries agree" omitted the [6] title difference | noted | 06 | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([21]), the remark under A-08 that sub-surface polishing damage in sapphire is already known; C-015 ([31]), one comparison value under D-05, read from the paper's Fig. 5b.
