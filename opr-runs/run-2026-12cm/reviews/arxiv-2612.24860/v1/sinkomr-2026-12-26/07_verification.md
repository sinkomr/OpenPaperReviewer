# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none failed to open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-011, C-012, C-013 (10 sources).

Record lookup: C-001 to C-006, C-011 and C-012 matched on the first run. C-007 showed a year mismatch because the preprint identifier was paired with the journal reference; with the journal DOI it matches. C-013 is a DataCite DOI that the lookup does not cover; title, authors, date and the checksums of the downloaded files were confirmed through the Zenodo API. Recorded quotations of C-001 to C-007, C-011 and C-012 were found in the text of the copies read; that of C-013 is in the record description. The quotations of C-005, C-006 and C-012 did not by themselves support the attached statement and were replaced from the same copies (section 6).

## 2. Numbers

No finding is Critical or Major. The reviewer's scripts were rerun (t1 to t6, var), and one new script (v_path) was written.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, H_ch ratio | 238, 42 | 238.5, 42.1 | 5th/4th (3rd/2nd) eigenvalue magnitude of H_ch | yes |
| B-07, full matrix | 2.4 (4.3), 1.01 (1.37) | 2.39 (4.34), 1.01 (1.37) | same for −G⁻¹ (mean diagonal removed) | yes |
| B-07, band maximum | 5.8, 3.4 | 5.78, 3.41 | 2250-2325 Hz, default processing (up to 8.5 without gate, Case 1) | yes, qualified |
| B-07, "no isolated four-state cluster" | Case 2 | cluster exists | magnitudes 0.69, 0.76, 1.25, 1.27, next 1.75; real-part ratio 3.0; traces −0.765, 0.750, 0.774, −0.745 | no, rewritten |
| B-02, coupling spread | 1.35-3.42 (2.5); errors 0.54, 0.27 | 1.35-3.42 (2.53); 0.54, 0.27 | mean of bond pair; one fitted complex scale | yes; single bonds 1.30-3.42 |
| B-02, intracell magnitudes | not stated | 0.19-0.81 of design (Case 1 interior), 0.24-0.93 (Case 2) | real part of H_ch diagonal over mean intercell, divided by design ratio | added |
| D-04, power fraction | 50-59 % | 0.501, 0.590, 0.527, 0.551 | same-chirality receivers over all, per source | yes |
| B-05, window of correct winding | "almost all of 2250-2325 Hz" | 189/240 (Case 1), 221/240 (Case 2) frequencies | contiguous ranges 2266-2325 and 2256-2325 Hz | no for Case 1, corrected |
| B-09, trace stability | about 0.04 over 2260-2305 Hz | up to 0.075 at 2260, 0.044 over 2270-2305 | difference from printed traces | no, corrected |
| C-01, C-02 | 21.4, 20.0 dB unprojected; 33.5, 33.7 projected | same | A/B norm ratio | yes |
| D-03 | 0.9605, 0.9865 | 0.9605, 0.9865 | cosine similarity | yes |
| A-07 slopes | −0.17, −0.16, −0.15 | −0.173, −0.157, −0.150 | difference of ln(1 − trace) per cell | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 25 exactly, 6 as words only (A-03, A-07, A-09, B-08, B-11, D-03; numbers checked by hand, all correct) and 1 not matched (B-02; checked by hand on pp. 6-7, verbatim apart from the omitted reference marker).

## 4. Consistency

Verdicts, severities and confidences agreed between blocks, synthesis and `claims.json` before the changes. `claims.json` was rebuilt after them.

## 5. Defence pass

There is no Critical or Major finding. The four Minor findings and the headline Supported verdicts were still tested.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Only signs and zeros are needed for the windings | yes | none; still Minor | — |
| B-07 | The operator is stated to be Hermitianised (p. 7), and the 2- and 4-state clusters exist without that step | no | finding rewritten; confidence High to Medium; verdict and severity kept, since the factor of 30 holds only for H_ch | — |
| B-11 | Unprojected matrix gives the same traces | no | added to the block and synthesis; verdict kept, as the response is the same | — |
| D-04 | The sentence rests on experiment "Together with" simulated windings, and the paper says the topology is simulated (pp. 3, 9) | partly | none; Minor is right, not Major, because the limitation is stated and no headline claim depends on it | — |

Headline verdicts: A-02, B-01, B-05, C-01, E-01 and E-02 were not found too lenient. B-01 is the closest case: the magnitude deviations are judged separately under B-02.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the full inverse response shows no isolated four-state cluster in Case 2 | Cluster is present but weakly isolated, with similar traces | group_B, 05, 06 | B-07, B-11 | no (B-07 confidence lowered) |
| 2 | Coupling magnitude problem presented as mainly Case 2 | Intracell couplings are far from design in both chains | group_B, 06 | B-02 | no |
| 3 | Frequency range of correct windings overstated | Ranges given per chain | group_B | B-05 | no |
| 4 | Trace stability figure too tight at 2260 Hz | Restated | group_B | B-09 | no |
| 5 | Weak supporting quotations for C-005, C-006, C-012 | Replaced; access of C-005 updated; ref. 50 rated Supports | citations.json, ref_25, ref_50, 06 | A-04, A-08, E-01 | no |
| 6 | C-007 identifier pointed to the preprint | Journal DOI | citations.json | none | no |
| 7 | Lattice raw archive not downloaded, not listed as a limit | Added to Appendix C | 06 | D-03, D-04 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read only as abstracts or selected passages of arXiv versions, as recorded in `citations.json`.
