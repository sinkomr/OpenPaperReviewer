# Verification log

Done in a fresh context: yes
Web access: yes (api.openalex.org and record lookups; publisher and repository hosts not retried)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Delgado-Ferreiro et al. 2025 | abstract | error (first page 4179, record says 40179); could not open full text | misattributed | page fixed in citations.json; no claim relies on the source; stays unverified |
| C-002 | Lu et al. 2013 | metadata | could not open | none | E-03 stays Cannot Evaluate |
| C-006 | Correction to reference 59 | metadata | could not open | none | no claim relies on it |

Valid: C-003, C-004, C-005 (3 sources). Their quotations or abstract content were compared with the OpenAlex abstracts in this phase. `verify_citations.py`: C-001 to C-005 match; C-006 differed only by a missing year, now added (1980).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1 | ΔH/ΔS 330, 292, 174, 239, 244, 270 K | same | 67.6/204.6, 37.4/128.2, 19.2/110.2, 26.0/108.7, 28.0/114.9, 33.1/122.4 | yes |
| E-02, I-1 | ΔS ≤ 82 at n = 0.8 | 81.7 | 19.2/0.235 (traces start at 235 K) | yes |
| E-02, methods | ΔS from traces 59–67, 94–96, 101–103 | same | reran the integration script on the Fig. 9a vector paths | yes |
| E-02 | ΔH and ΔS agree "within a few per cent" at n = 0.5 | 114–131 against 128 | same run | no: up to 11 %, reworded |
| E-01, I-1 | 19.2 J g⁻¹ "matches the upper peak alone" | not reproducible | traces have no ordinate; areas scaled from other compositions put the upper peak below 19.2 and the whole signal above it, with a baseline-dependent scale | no: removed |
| E-01, I-1 | ΔS below both end members for all mixed samples | 128 (n = 0.5) > 122 (OA) | Fig. 9d | no: corrected |
| E-08, I-2 | 158, 118; two chains 316, 235 | 158.0, 117.6, 316, 235 | 8.314·ln 3·10 / 0.57807; ·6 / 0.46585 | yes |
| A-02 | d = 26.8 and 28.7 Å, difference 1.8 Å | 26.75, 28.66, 1.9 | Bragg, Cu Kα | difference corrected |
| C-01, I-7 | C12 LAM 170–190 cm⁻¹ | 167 by carbon number | 250·8/12, end corrections raise it | yes |
| C-02 | 202 cm⁻¹ area ratios 0.31–0.41 | same; heights 0.23–0.30; raw heights 0.39–0.52 | reran fit script; own unfitted height check | areas yes; "does not increase" too strong |
| D-06 | DDA 1295 step 17, OA 11 | about 17, 11 | Fig. 8c,i | yes |
| D-06 | "only the ~1296 cm⁻¹ mode is like-for-like" | the 250 cm⁻¹ band is also plotted for both | Fig. 8a,g | no: corrected |
| A-03, A-04, E-05, E-06, F-04 | 20.2 %, 24.4 %, 2.6 K, 58.6 K, −7 to −1 °C | same | (805 − 642.13)/805; 1 − 22.04/29.15; 281.3 − 278.7; 330.5 − 271.9; 266.5 and 271.9 K | yes |

## 3. Quotations

All 41 claim texts were matched with `build_claims.py` against the plain-text extraction: 38 exact, 3 (B-03, D-04, F-05) as words only, none missing. The three were compared by hand with the text and pages and differ only by line breaks, hyphenation and symbols.

## 4. Consistency

No claim differed between block, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | ΔS independently shows low values at intermediate compositions | partly; its ΔS statement was wrong | corrected; kept | — |
| E-02 (Contradicted, Major) | ΔH may be the main peak only and ΔS cumulative, or integration extends below the plot | yes | answered with evidence; kept (the text states one integration; traces are flat at 235 K) | — |
| E-08 (Contradicted, Major) | the formula is per chain and was meant so | yes | kept: the compound has two chains and the comparison is per kg of compound | — |
| C-01 (Contradicted, Major) | the Conclusions do not rest on the LAM | no | weight stated; kept, because the Introduction says the LAMs show how chain packing responds | — |
| C-02 (Contradicted, Minor) | the 202 cm⁻¹ shoulder does grow in height toward OA | no | verdict lowered to Partially Supported | Fig. 5a: fitted height 0.23 to 0.30 of the 280 cm⁻¹ band; the 178 cm⁻¹ decrease holds. Only the plotted magnitudes disagree |
| D-04 (Contradicted, Major) | the largest 1062 cm⁻¹ step spans the transition, and Sec. 2.5 already reports broadening before it | no | verdict lowered to Partially Supported; severity lowered to Minor; confidence High to Medium | Fig. 8e (10.9 to 15.0 cm⁻¹, 273–283 K) and Sec. 2.5 p. 26 (progressive broadening before the transition); the paper's conclusions use that reading, so they stand with the caveat. The discontinuity claim is carried by D-05, still Major |
| D-05 (Major) | bands vanish at the transition in the mixed compound too | no | added to the block and I-5; kept (linewidth discontinuities still unresolved) | — |
| D-06 (Major) | two like-for-like bands step more in DDA | no; the review said one | block and I-6 rewritten; kept (headline, holds only for end-member linewidths) | — |
| D-08 (Unsupported, Major) | Fig. 7a–c show Cu–Cl modes changing with chain modes | no | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 7a–c (Cu–Cl modes merge or vanish at the dashed lines); what remains is the 250 cm⁻¹ labelling, covered by C-01, and no conclusion needs more than that caveat |
| A-02 (Major) | elemental analysis and Vegard agree; Le Bail fits are good | yes | kept: averages do not show a single phase | — |
| B-04 (Major) | the low transition is barely discernible in DSC at 25–40 % (Sec. 2.4) | yes, in substance | kept: Sec. 2.2 and Fig. 4 still give two transitions | — |
| E-09, E-10 (Major) | worded as "appears" and "indicate"; NH3+ data are in the SI | yes | kept | — |
| F-03 (Major) | Sec. 2.3 states that inorganic distortion cannot be excluded | yes | kept: the Conclusions drop the caveat | — |
| F-04 (Contradicted, Minor) | "about 5 °C" refers to the mixed compositions | yes | kept: the text says the series | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ΔS said to be below both end members for all mixed samples | restricted to 40–55 % OA | group_E, synthesis | E-01 | no |
| 2 | 19.2 J g⁻¹ said to match the upper peak alone | removed; hypothesis restated | group_E, synthesis | E-01 | no |
| 3 | n = 0.5 agreement and A-02 spacing difference misstated | about 10 %; 1.9 Å | group_E, group_A | E-02, A-02 | no |
| 4 | C-02 too strong | rewritten | group_C, synthesis, claims.json | C-02 | yes |
| 5 | D-04 too strong | rewritten | group_D, synthesis, claims.json | D-04 | yes (and severity) |
| 6 | Fig. 7b mode losses in the mixed compound omitted | added | group_D, synthesis | D-05 | no |
| 7 | 250 cm⁻¹ like-for-like comparison missed | D-06 rewritten | group_D, synthesis, claims.json | D-06 | no |
| 8 | Cu–Cl mode changes in Fig. 7a–c missed | D-08 rewritten; I-7 retitled and narrowed | group_D, synthesis, claims.json | D-08, C-01 | yes (and severity) |
| 9 | Reference 10 page number | 40179 | citations.json, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for any claim.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (formula behind the configurational estimate and the DDA phase sequence; E-08 rests on the paper's stoichiometry instead), C-002 (35.0 J g⁻¹ literature value; E-03 Cannot Evaluate), C-006 (existence of a correction to reference 59; no claim relies on it).
