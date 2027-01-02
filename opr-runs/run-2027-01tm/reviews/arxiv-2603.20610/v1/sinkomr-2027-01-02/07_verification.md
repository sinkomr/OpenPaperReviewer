# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source checks used the copies downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Nakatsuji et al. 2015 (ref. [7]) | metadata | could not open | none | kept as unverified; F-01 rests on ref. [17] |
| C-018 | Krén and Kádár 1970 (ref. [21]) | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-011 and C-013 to C-017 (16 sources). All 18 records match (`verify_citations.py`). The record for the journal DOI carries no notices. All quotations from sources with a downloaded copy (C-001 to C-008, C-013 to C-017) were found in it. For C-001, Table II and the surrounding pages were reread. Quotations for C-009 to C-011 (abstracts) were not re-fetched.

Access: the full-text sources were mostly read by text search, not cover to cover; the notes now say so. C-017 was recorded as full_text after reading only the title and introduction; it is now `abstract`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-3 | hex σzx 347; mono 199, −201; magnitude 283 S/cm | 347; 199, −202; 283 | vector paths of Fig. 5 re-extracted; axis 48.29 units = 1000 S/cm; sqrt(199² + 202²) | yes |
| D-05 | at −0.05 eV: 72 hex, 220 mono; at +0.05 eV: 176, 264 | 62, 216; 171, 266 | linear interpolation between plotted points | no, small; corrected |
| D-01, I-3 | about 4 × ref. [29] | 4.3 | 347 / 81; Table II, σzx element, (Ω cm)⁻¹, same axes (x along a, z along c), each at its own Fermi level | yes |
| B-03, I-4 | intensities independent of global spin angle | independent to 1e-13 at five other angles | script rerun and extended to angles 7, 23, 45, 90, 137 degrees; the other chirality does vary | yes |
| B-05 | net moment only along y | same | m′ mirror normal to x and m mirror normal to y both keep only a y component | yes |
| C-05 | pair sums 3.70, 3.23, 0.41 µB; net 2.14 | same | oblique components with β = 119.45°; the same convention returns the tabulated 2.56 µB per site | yes |
| C-04 | 0.33 µB/Mn; 0.56 and 0.36 powder limits | same | 23.5 × 234.5 / 5585 / 3; π/4 and 1/2 of 0.71 | yes |
| C-02 | areas about 1 : 1.4 : 2 | 42 : 57 : 83 | Fig. 3b component heights at 400 dpi, equal widths. The 502 : 485 : 584 estimate uses the 30 K structure, not 260 K | yes |
| E-02 | 26 (Ω cm)⁻¹; ratios 1.9 and 2.2 | same | 0.6 / 152²; 25.8/13.7; 25.8/11.5 | yes |
| E-08 | extrapolation about sixfold | 6.2 | 0.775 / 0.125 (Suppl. Fig. 5d) | yes |
| A-01 | 2.0 % | 2.0 % | 0.06 / 3 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper text: 31 exactly, 4 (B-01, C-03, C-05, E-01) only as words. Those four were read against the text and are verbatim. Locations of the claims behind Major and Critical findings were checked.

## 4. Consistency

No mismatch was found between scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | The abstract rests the demonstration on neutrons, magnetometry and calculation; transport only accompanies it, and the summary asks for single-crystal and ARPES work | no | headline flag removed; severity lowered Critical → Major | Abstract ("neutron diffraction, magnetization characterizations and first-principles calculations reveal"); Summary, pp. 16–17. The proof statement still fails (Unsupported), but the calculated transition (D-06) and the observed Hall change (E-02) do not depend on it |
| E-06 | Humps are the usual hallmark; ref. [25] saw a similar signal; a field-induced non-coplanar state is plausible | partly | kept Unsupported, Critical; reason added: a hump is an observation (E-05), not a narrower form of a spin-chirality effect | — |
| B-03 | DFT and the Mn3Ge analogy select Cm′cm′ | yes (B-06, B-03) | none | — |
| C-04 | Powder averaging and incomplete saturation explain M(H) | yes, C-04 block | none | — |
| D-01 | The curves agree in overall range; lattice parameters differ; no conclusion rests on the agreement | partly | severity lowered Major → Minor | Sec. 2.3, pp. 8–9: the conclusions drawn there rest on the allowed tensor components and node symmetry, not on agreement in size with ref. [29]. The size of the calculated AHC is judged separately in D-05 |
| D-05 | At energies slightly off E_F the monoclinic value is larger | yes | verdict kept; confidence High → Medium, since the ordering depends on E_F | — |
| D-06 | Node sets must differ by symmetry | yes | none | — |
| D-07 | The Discussion words the type change as "could be accompanied" | yes | none: the abstract and summary state it without the hedge | — |
| E-07 | Called a plausible scenario in Sec. 3.2 | partly | none: the Summary says the phase "is identified" | — |

E-06 is the most debatable rating: a reader who counts "a topological-like hump appears" as a narrower form of the claim would make it Partially Supported and Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the calculation shows no sign change. A powder Hall sign depends on the Hall vector relative to the net moment, which is not reported for both phases; σzx keeping its sign does not settle it | Now: Fig. 5 neither predicts nor excludes the sign change | group_D, group_E, synthesis | D-05, E-03 | no |
| 2 | E-03 marked headline although title and abstract do not depend on it | Re-flagged; severity Major | registry, extraction, group_E, synthesis | E-03 | severity only |
| 3 | D-01 rated Major although no conclusion rests on the agreement | Severity Minor | group_D, synthesis | D-01 | severity only |
| 4 | D-05 confidence too high for an E_F-sensitive comparison | Medium; window averages added | group_D, synthesis | D-05 | confidence only |
| 5 | Values at ±0.05 eV slightly wrong | 62/171 and 216/266 | group_D | D-05 | no |
| 6 | Ref. [25] "did not need Weyl nodes" overstates the source | "explained it without invoking Weyl nodes" | synthesis | E-03 | no |
| 7 | C-017 access overstated; text-search reading not noted in the citations table | Access `abstract`; notes added | citations, ref_11, synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [7]), only the statement that it could not be read (F-01 uses ref. [17]); C-018 (ref. [21]), nothing beyond its bibliographic record. No Contradicted verdict or Critical severity rests on either.
