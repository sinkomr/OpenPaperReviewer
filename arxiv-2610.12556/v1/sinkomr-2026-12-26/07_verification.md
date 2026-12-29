# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Checchin et al. 2022, publisher correction notice (Ref. [43]) | metadata | could not open (link.aps.org HTTP 403) | — | kept, marked unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

- Record lookup: the first run showed five year mismatches between the printed (published) year and the arXiv record. C-002, C-005, C-007 and C-008 now carry the published DOI, checked against Crossref; C-006 carries the arXiv year, 2025.
- Quotations: seven of the eight matched the source text mechanically. C-008 did not (two-column text); it was read by hand. The C-004 and C-008 quotations were replaced by passages that state what the review uses them for (power dependence; permittivity of about 10).
- C-003 was reread: Table 3 and Table 2 values as used, units not printed, and no interface thickness or permittivity stated. This limits the comparison in D-01 and D-02.
- C-007 (arXiv:2401.14764v5) was reread: lumped-element Nb resonators at 1.58 to 1.80 GHz on silicon, Table I values 2.48, 1.81 and 1.97e-6 from drive-power fits. No FδTLS from the temperature sweep was found in that version. The published version was not read.
- Ref. [40] is the same article as C-001; its record lists McRae first. Refs. [44] and [76] support no statement of the review beyond the triage table and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 medians (Fig. 3 reading) | 4.6e-6, 1.7e-6; σ 1.66e-6, 0.50e-6 | 4.63e-6, 1.70e-6; 1.66e-6, 0.50e-6 | median and population σ of the eight lowest-power points per chip | yes |
| F-03, I-1 | Qi 6.1e5 to 2.2e5, factor 2.7 | 6.06e5, 2.22e5, 2.73 | 1/1.65e-6; 1/4.50e-6 | yes |
| B-04 hBN R3 FδTLS | 5.35e-6; non-TLS at least 4e-6 | 5.7e-6; about 3.4e-6 | Fig. 4c at resonator number 3 (5.35 is R4); 9.1 − 5.7 | no, corrected |
| B-04, R3 and R6 floors | 5e-6, 1.65e-6 | 5.1e-6, 1.65e-6 | Fig. 3, identified by marker colour | yes |
| C-04 | 1.62 | 1.62 | 5.54/3.43 | yes |
| D-01 δMS | 5.7e-3; SA 44% | 5.67e-3; 44% | (3.43 − 1.50 − 0.003)e-6 / 3.4e-4 | yes |
| D-02 δMS | 5.7e-3 | 5.69e-3 | (5.54 − 1.50 − 0.003)e-6 / 7.1e-4 | yes |
| D-01 with mask participations | about 6e-4 | 5.4e-4 | (3.43 − 1.3e-3×1.5e-3 − 8e-5×1e-3 in e-6) / 2.6e-3 = 1.40e-6/2.6e-3 | no, corrected to about 5e-4 |
| I-2 frequency ratios | 0.999 to 1.054; 0.925; 0.880 | same | Table I; Table I over 4.6 + 0.4n GHz | yes |
| E-03 | 1.26 and 1.06 orders | 1.26, 1.06 | Fig. 11: 9.5e-18/5.3e-19; 1.9e-18/1.65e-19 | yes |
| E-05 | 5.7 | 5.70 | 4.65e-18/8.16e-19 | yes |
| B-05 | r = 0.29, 0.91, −0.17 | 0.29, 0.91, −0.17 | Pearson r, Fig. 3 points against Table I | yes |
| C-01 | +3e-6 at 1.1 K for hBN R1 | +3.0e-6 | Eq. (1) with Fδ = 6.35e-6, f = 4.63 GHz | yes |

## 3. Quotations

All 34 claim texts were matched against the paper's text: 29 exactly, 3 as words only (C-03, C-04, C-05) and 2 not found (B-07, F-02). B-07 and F-02 are verbatim; line breaks and a split superscript defeat the match. The numbers of C-03, C-04 and C-05 agree with p. 5 of the paper. The location of A-04 was corrected from "Sec. I–II" to "Sec. II".

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for the four severity changes below; no verdict or confidence changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Growth recipe, RHEED, Raman, STEM and AFM results are reported; data are in Ref. [46]. | yes: no data on the tested film can be seen | none | — |
| A-05 | One layout, one sputtering batch; variation across the chip is acknowledged (Sec. III.A). | yes: neither explains the control-only frequency pattern | none | — |
| B-04 | The claim says only "the majority of resonators"; the medians are robust to the two exceptions. | no | severity Major → Minor | Sec. III.A, p. 4: "for the majority of resonators". Without R3 and R6 the hBN median is about 4.3e-6, still above the control, and without R3 the median FδTLS is 5.35e-6, so the conclusions survive. |
| C-04 | Co-sputtered and co-cooled, and every hBN FδTLS exceeds every control value. | yes: one chip per condition and unequal pre-growth history remain | none | — |
| D-01 | The paper says a material loss is hard to isolate from CPW data; the values are side estimates; the mask paper gives no thickness, so the participations may not be comparable. | partly | severity Major → Minor; comparison qualified | Sec. III.C, p. 7: "emphasize the caveats of accurately extracting an isolated materials loss from CPW resonator measurements". Neither the abstract nor Sec. IV uses δMS, so every conclusion stands. |
| D-02 | As D-01. | partly | severity Major → Minor | As D-01. |
| E-03 (Contradicted, Minor) | "About 1.5" is a loose rounding, or another power or frequency is meant. | yes: 1.5 orders is a factor of 32; Figs. 5b and 11 give about 11 to 20 | none | — |
| F-02 | The hBN-containing interface has the same δ as the bare one, and Sec. III.C says effective losses do not reveal the material's own loss. | yes: the equality follows from the assumed thicknesses (D-02), and Sec. IV goes on to claim low material loss | none | — |
| F-03 | Loss stays at a few 1e-6, far below typical deposited dielectrics (Sec. III.B). | yes | none | — |
| F-04 | The sentence says "supports the feasibility", not that suppression was shown. | yes: noise and stability worsen and no thermal measurement exists | none | — |
| F-05 | The idea is framed as a hypothesis ("We posit"), and no result depends on it. | partly | severity Major → Minor | Sec. I ("We posit") and Fig. 1 caption ("We hypothesize"). It is an outlook sentence; rewording it changes no conclusion. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | hBN R3 FδTLS given as 5.35e-6 (the R4 value) | 5.7e-6; non-TLS part about 3.4e-6 | group_B, synthesis | B-04 | no |
| 2 | B-04 rated Major although the claim allows exceptions | Minor; issue moved to Section 4 | group_B, synthesis, claims.json | B-04 | no (severity) |
| 3 | Mask participations used as like-for-like, though the mask paper states no thickness; "about 6e-4" | qualified; about 5e-4; Major → Minor | group_D, synthesis, ref_45, 05_methods, citations.json, claims.json | D-01, D-02 | no (severity) |
| 4 | F-05 rated Major for an outlook framed as a hypothesis | Minor | group_F, synthesis, claims.json | F-05 | no (severity) |
| 5 | A-04 location | Sec. II, p. 2 | registry, claims.json | A-04 | no |
| 6 | Ref. [67] resonator frequencies "1.5 to 1.8 GHz" | about 1.6 to 1.8 GHz | group_C, ref_67 | C-05 | no |
| 7 | Source list omitted the Ref. [43] notice; verification line "all" | C-009 added as unverified; line "partial" | citations.json, synthesis, run.json | none | no |
| 8 | Weak or mistranscribed supporting quotations; published years against arXiv identifiers | replaced; DOIs given | citations.json, ref_21, ref_73 | none | no |
| 9 | Limits listed Ref. [40] as unread, although it is C-001 | range given as [55–63] | synthesis | none | no |

Final sweep: no source is marked as an error; a search of the phase files for the superseded values (5.35e-6 for R3, 6e-4) found no remaining use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009, only the statement in Section 4 that the record of Ref. [43] lists a publisher correction.

Not verified: published versions of the sources; the film data of Ref. [46]; the Allan-deviation curves of Fig. 6 were not re-read (no Critical finding or Contradicted verdict rests on them).
