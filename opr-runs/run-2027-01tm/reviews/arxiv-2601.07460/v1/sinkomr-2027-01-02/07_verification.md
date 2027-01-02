# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Sato et al., Phys. Rev. B 59, 4714 (1999) | metadata | could not open | none | kept as unverified; B-06 rests on C-006, no verdict rests on C-014 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-015 (14 sources).

How checked: the record lookup returned a match for all 15 identifiers (a few titles compared by hand in the returned record). Each recorded quotation was found in the text copy of the arXiv version named. The sources behind Critical, Major and Contradicted findings (C-001 to C-007, C-010) were searched again for the statement attached to them, including the class D, three-dimensional entry of Table I in C-005. The published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-2: temperatures of Fig. 2(b) points | 0.5 to 1.0 K as listed | same | Ticks "0.0, 0.8, 1.5" are equally spaced (490 px each), so they sit at 0, 0.75, 1.5 K; 15 points then fall at 0.1, 0.2, … 1.5 K; Tc line at 0.94 K | yes |
| C-04: Λ readings (µs⁻¹) | 0.056 (0.8 K), 0.062 (0.9, 1.0 K), 0.061 (0.6 K), 0.068 (0.5 K), normal 0.055 | 0.056, 0.062, 0.062, 0.061, 0.068; 1.0–1.5 K mean 0.054 | pixel positions against the 0.04 and 0.12 ticks | yes |
| C-04: BCS-like fraction | 0.64 at 0.84 Tc; 0.87 at 0.63 Tc | 0.64; 0.87 | tanh(1.74√(1/0.84 − 1)) = tanh 0.759; tanh(1.74√(1/0.63 − 1)) = tanh 1.33 | yes |
| C-06: Bin | 0.63 to 0.74 G from ΔΛ 0.054 to 0.063 µs⁻¹ | 0.63 to 0.74 G | γµ = 2π × 0.01355 = 0.0851 µs⁻¹/G; 0.054/0.0851 = 0.63; 0.063/0.0851 = 0.74 | yes (a √2 convention would give 0.44 G; added to the block) |
| C-03: Δ about a constant | χ² ≈ 13, 14 d.o.f., mean 0.131 | 13.8, 0.131 | 15 readings, error 0.0043 | yes |
| C-08: PC scores | PC1 0.127 to 0.105; PC2 above Tc −0.076 to −0.098, about half the total range | 0.126 to 0.104; −0.076 to −0.098; 0.022 of 0.046 | pixel readings of Fig. 2(c) | yes |
| D-10, I-6: ΔC/γTc | 0.8 to 1.0 | about 0.8 | ΔC about 1.8–2.0, γTc about 2.4 mJ/mol K, from Fig. 1(c); rough | yes |

## 3. Quotations

All 43 claim texts were matched against the plain text of the paper: 37 exact, 4 as words only (C-03, C-05, C-08, D-08: symbols or bracketed numbers), 2 not found (A-03, B-01). Both were checked by hand and are verbatim; each runs across a page break interrupted by a figure and caption. The short quotations in the Critical and Major blocks (abstract, p.4, p.5, Fig. 3 caption) were compared with the text and are correctly located.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no problems reported. Verdicts, severities and confidences agree with the synthesis table. C-001 was cited in the C-04 block but its `used_for` list did not name C-04; added.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-10 (Critical) | A Z2 metal with surface states at EF could be a topological superconductor at its surface even with s-wave pairing, so "candidate" is a surviving narrower form and the rating should be Major. The body hedges ("suggest", "propose", "most plausible"). | partly | answered in the block; kept Unsupported, Critical. A bare possibility restates the unproven claim; the paper neither argues nor tests the s-wave route, and the abstract states the result as established. This is a judgement an editor could weigh differently. | — |
| E-10, class D argument | The state might keep a protecting symmetry | yes, I-1 says weak or crystalline invariants could exist | none; Table I of C-005 gives 0 for class D in three dimensions; η = (1, e^{iπ/4}, 0)/√2 breaks TRS and the model has spin-orbit terms | — |
| C-04 (Major) | Tc is broad (zero resistance below about 0.7 K), the signal need not follow a BCS curve, or the x axis was misread | partly | answered with evidence in the block; axis mapping confirmed | — |
| C-05 (Major) | LF decoupling, constant Δ and a field size like other cases | yes (C-05) | none | — |
| C-10 (Major) | First report of such a signature even if not proof | yes, that is the narrower form | none | — |
| C-08 (rated Major) | The PCA only echoes the fit; nothing headline depends on it | not in the rating | severity lowered to Minor | p.4, "These trends are consistent with our analysis based on the Kubo–Toyabe formula [Eq. (1)]"; p.5 Summary rests on the zero-field signal, not the PCA. The onset and TRS conclusions are judged on the fit (C-04, C-05) and are unchanged by removing the PCA. |
| D-09 (Major) | "Confirms a fully gapped type-I state" means the type-I state, the gap coming from specific heat | yes; the p.5 Summary attributes the full gap to TF-µSR | none | — |
| D-10 (Major) | The s-wave fit is in the supplement and earlier work found s-wave | yes (D-10, I-6) | none | — |
| E-04 (Major) | Band splitting from spin-orbit coupling need not mean strong coupling in the pairing channel | yes in substance: p.4 itself uses "strong SOC effects" to exclude weak-coupling states | none | — |
| E-07 (Major) | A Z2 metal's low-energy physics is captured by a Dirac model (p.5) | yes, unfitted model and no invariant | none | — |
| E-11 (Major) | Type-I and topology coexist regardless | yes, that is the narrower form | none | — |
| E-02, E-08 (Contradicted, Minor) | "Point nodes" is loose wording; a linear slope at Γ is too small to resolve in Fig. 3(a) | yes | none; E-08 read again from the figure | — |
| C-06 (Contradicted, Minor) | A √2 convention | no | added to the block and synthesis; the stated relation still gives a different value | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 rated Major although no headline statement rests on the PCA | Severity Minor; former I-3 moved to section 4; later issues renumbered | group_C.md, 06_synthesis.md, claims.json | C-08 | no (severity only) |
| 2 | Likely source of the Bin mismatch not mentioned | √2 note added | group_C.md, 06_synthesis.md | C-06 | no |
| 3 | Authors' best reply not addressed for the onset and for topological superconductivity | Added to the blocks | group_C.md, group_E.md | C-04, E-10 | no |
| 4 | C-001 `used_for` omitted C-04 | Added | citations.json | C-04 | no |
| 5 | Rounded axis labels not explained | Note in the limits | 06_synthesis.md | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (ref. [54], the Yb 4f position). It is noted as not read; B-06 rests on C-006.
