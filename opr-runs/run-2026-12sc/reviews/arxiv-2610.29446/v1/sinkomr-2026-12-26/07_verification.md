# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error or could not be opened among those the findings rest on. Record lookup: 22 records matched, C-001 has no Crossref record (confirmed through doi.org and arXiv:1711.00011), C-023 has no identifier.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-011 and C-024 (12 sources). C-012 to C-023 are checklist benchmarks: records only, left unverified. C-024 (ref. 28, Sticlet et al.) was cited in C-05 without a table entry and was added. C-007's supporting quotation was matched in the PubMed Central copy opened in this phase. C-010's quotation is in the source, but the statement D-05 attached to it went further than the source; it was reworded (correction 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1: Eq. (1) at ξ = 10.5 Å | 9.5 µeV | 9.51 µeV | 2 × 7.620 × 0.3402/10.5 × e^(−114/10.5) eV | yes |
| E-02, I-1: ξ for 16.8 µeV | 11.1 Å | 11.15 Å | inversion of the same | yes |
| E-02: ξ for 8.4 µeV (added) | 10.4 Å | 10.37 Å | inversion with half the splitting | new |
| E-02, I-1: cos(kF L) | 0.86 | 0.858 | cos(0.3402 × 57) | yes |
| E-02: effect of L and cos on ξ | under 20 % | under 10 % each | 10.12 Å (L = 52.25), 11.33 Å (cos 0.86), against 11.15 | tightened |
| E-02, I-1: heuristic range | 18–50 Å | 15–50 Å | nL/ln(2Δ/δε), Δ = 84, 204 µeV; n = 1, 2; δε = 8.4, 16.8 µeV | changed |
| E-03 | 2.2 spacings | 2.21 | 10.5/4.75 | yes |
| C-01, C-02, I-4: computed Cr12 centre line | −0.08 meV | −0.11 meV | pixel position on a 300 dpi crop of Fig. 2b (347 px/meV after ×3 scaling) | no, corrected |
| C-01: ratio of measured to computed energies | about 3 | 2.3–2.4 | 0.25/0.11; 204/84 | no, corrected |
| A-07 | 0.18 a.u. | 0.183 | 0.4 × 10⁶ / 2.188 × 10⁶ | yes |
| D-01, D-02 | ratio 4–5; 0.78 vs 0.81 | 4.2–5.2; 0.77 vs 0.81 | from Fig. 4b,d | yes |
| D-07 | 182 µeV | 182 µeV | h × 44 GHz | yes |

## 3. Quotations

All 39 claim texts were matched against `paper.txt`: 32 exact, 5 as words only (A-05, A-07, B-01, C-03, C-05: citation numbers and symbols), 2 not found (F-02, F-04). F-02 and F-04 were compared by hand and are verbatim; the mismatch is hyphenation at line breaks. Source quotations for C-002, C-003, C-006, C-007, C-008, C-009, C-010, C-011 and C-024 were located in the copies read.

## 4. Consistency

`claims.json` was built from the registry and blocks, and Appendix A from `claims.json`. No verdict or confidence differed. The one severity change is in section 5.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | J = 2.5 eV is a fit made for this work | yes: S2 refers to ref. 23, which gives about 2 eV with the same vF and N | none | — |
| A-05 | ref. 20 only motivates the material; no result rests on it | partly | severity lowered Major → Minor | p. 3, Fig. 4b and Eq. (1) inputs: the end profiles are measured directly, and kF and L on p. 3 give cos(kF L) = 0.86, which moves ξM by about 2 %, so every conclusion survives once the citation is corrected |
| B-02, B-05 | the model reproduces the sequence; four lengths bracket the change | yes | none | — |
| C-01 | only qualitative agreement is claimed (Fig. 2 caption) | yes: the central structure differs qualitatively (line near −0.11 meV against a dip) | energy and ratio corrected | — |
| C-02 | broadening merges the computed lines | answered now with an estimate of the merged lines | answered with evidence | — |
| C-04, C-06 | a zero crossing with αR or length is the expected signature | yes: no invariant or bulk spectrum | none | — |
| D-04 | S7 defines the gap and Fig. S3 shows the spectrum; the number is compatible | yes; the procedure, the ±50 and the word topological remain unsupported | none | — |
| D-08 | Fig. 4d keeps end peaks at zero energy | yes: broadened LDOS cannot exclude a small splitting | none | — |
| E-02 | half the splitting in Eq. (1) gives 10.4 Å, so the arithmetic closes | no: the review said the numbers did not reproduce | text corrected; verdict and severity rest on the host-velocity input, which stands | — |
| E-03, F-03, F-01, F-05 | end profiles are short and no splitting is resolved | yes: features 0.2 mV wide, one length | none | — |
| E-05 | renormalization is expected for Shiba bands | yes: the value uses the bare velocity | none | — |
| E-06 | the large gap implies a different regime | yes: no length dependence measured | none | — |
| F-02, F-04 | several independent observations are combined | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Eq. (1) does not return 10.5 Å; it does (10.4 Å) if half the stated splitting is used | Both readings stated; the finding rests on the velocity input | group_E, 06 | E-02 | no |
| 2 | Heuristic range omitted the half-splitting convention | 15–50 Å | group_E, 06 | E-02 | no |
| 3 | Computed Cr12 centre line read as −0.08 meV; ratio "about three" | −0.11 meV; two to three | 00, group_C, 06 | C-01, C-02 | no |
| 4 | D-05 attributed "whatever its origin" to C-010 | Marked as the review's reasoning from the Tien–Gordon description; D-06 now says C-010 used a superconducting tip | group_D | D-05, D-06 | no |
| 5 | A-05 rated Major | Minor; moved from issue I-5 to section 4 | group_A, ref_20, 06 | A-05 | severity only |
| 6 | "Broadening cannot turn" asserted without a calculation | Estimate added in C-02; wording in I-4 softened | group_C, 06 | C-02 | no |
| 7 | C-06 described the content of ref. 26, which has no table entry | Now reports only what S4 says | group_C | C-06 | no |
| 8 | Ref. 28 cited without a table entry; unverified benchmarks unmarked in the methods notes | C-024 added; marks added | citations.json, 05 | C-05 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the superseded numbers as findings.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 to C-023, checklist benchmarks. C-012 (line cuts where features are weak) and C-013 (data and code deposit) are cited in methods Topics 4 and 8; no verdict rests on them. The version of record of refs. 10, 18, 19, 20, 23, 24, 28, 31, 32, 39 and Das Sarma et al. was not opened.
