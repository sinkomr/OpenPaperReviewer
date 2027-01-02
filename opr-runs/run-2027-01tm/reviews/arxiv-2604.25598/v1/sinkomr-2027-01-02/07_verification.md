# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Hammer et al. 2024 (ref. [46]) | abstract | could not open (publisher PDF, HTTP 403 again) | — | status changed from confirmed to unverified; no finding rests on it |
| C-011 | Damascelli et al. 2003 | full_text (preprint) | error | unsupported | corrected: the quotation concerned self-energy analysis; statement narrowed to separating features by lineshape fits, quotation replaced, C-003 added for gap sizing by EDC fits |

Valid: C-001 to C-009 (9 sources; C-004 and C-009 as abstracts, re-fetched). Added: C-012 to C-014 (refs. [41], [48] and the correction to [48], cited for record facts; metadata only, unverified). Record lookup: 14 of 14 match (C-012 against the record year 2025). The lookup on refs. 1–48 gave 47 matches and one year mismatch ([41]), as Phase 1 states.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | hollow − bridge = 4\|V(G2)\| ≈ 0.32 eV | same | V(x) = 2V2 cos(4πx/a); +2V2 at x = 0, −2V2 at x = a/4 | yes |
| D-02, I-2 | glide is a symmetry only with one Ag layer | same | fcc(111) mirrors reflect [11̄0]-type directions; y → −y exchanges hcp and fcc, equivalent only without the second layer | yes |
| D-03 | (M̃yT)² = −1 at q_x = π/a | same | glide squared = one translation, spinless | yes |
| C-02, I-1 | width at crossing 0.17–0.19 eV; parent 0.14 | 0.15–0.16 (1f), 0.11 (3c); parent 0.10 | single Lorentzian or Gaussian plus linear background on the colour-inverted bitmaps | **no, corrected** |
| C-03 | drops 0.08 (√3) and 0.10 eV (moiré) | 0.09 and 0.10–0.12 eV | fitted peak centres at k = 0 and ±0.083 Å⁻¹ | yes, within ±0.02 |
| C-03 | v ≈ 3e5 m/s | 3.3e5 | 0.18 eV / (6.58e-16 × 8.2e8) | yes |
| C-03 | second-order correction ≈ 20% | ≈ 4–5% (parabola) | D = 0.08 eV; shifts V²/Δ from α±2G: 0.010 eV at k = 0, 0.013 eV at k_D | **no, corrected** |
| E-03, I-4 | gap in 3b ≈ 0.08 eV; ratio about 2 | 0.09–0.12 eV; ratio 1.3–1.7 | features −0.74 and −0.83/−0.86 (3b), −0.645/−0.80 (3c) | **no, corrected** |
| E-02 | momentum difference 0.4σ | 0.38 | 0.006/√(0.012² + 0.010²) | yes |
| E-01 | 1.2σ | 1.18 | 0.020/(0.012 √2) | yes |
| A-03 | 3c matches 1f best (r = 0.87; 3a 0.35) | 0.89; 3a 0.21; 3b 0.32 | own resampling; k = 0 peaks of 1f and 3c agree within 0.01 eV | yes (values method-dependent) |
| A-03 | g = 0.124 → 51 Å, about 17 spacings | 50.7 Å, 17.5 | 2π/0.124; /2.89 | rounding corrected |
| C-05 | 80 meV | 80 | 160/2 | yes |
| E-05 | points 0.04–0.05 eV above line, up to two error bars | 0.04–0.06 eV, three to four bars | 600 dpi crop of Fig. 3d | **no, corrected** |

## 3. Quotations

All 31 claim texts were matched by `build_claims.py`: 30 exact, 1 as words only (A-02, which contains a bracketed crystal direction; checked by hand against p. 2, the direction [11̄0] agrees), 0 not found. Other quoted passages in phases 0 and 2–6 were matched mechanically; the only non-verbatim one from the paper was "flat layer" (B-04), changed to "flat AgTe layer".

## 4. Consistency

`claims.json` was built from the registry and the blocks. E-03's severity was changed in its block and in the synthesis together. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Crossings in Figs. 1f and 3c show no gap, with widths near the parent band's; symmetry requires none | partly | widths corrected; Major kept: no bound is stated and the symmetry is approximate | — |
| C-03 | "Slow" is defined by superlattice-driven reduced kinetic energy (p. 3); no velocity reduction is claimed | no | reply added to block and synthesis; Major kept: the same passage presents it as the slow-Dirac paradigm of [37–41], where slow means reduced Fermi velocity | — |
| D-01 | Fig. 2b cut 2 shows a single band along the zone edge, as the model predicts | yes | none | — |
| D-02 | p. 5 states the single-subsurface-layer assumption | yes | Major kept: the abstract and discussion say enforced and robust without that condition | — |
| E-02 | Same sample, three indicators move together, reversible (p. 6) | partly | same-sample point added to I-4; Major kept: the period indicator is within error and no paired analysis is given | — |
| E-03 | Gap and period grow together across many preparations (Fig. 3d) | no | severity lowered, Major to Minor | p. 6, Fig. 3d and its paragraph: ΔE rises with g over a factor of about two, so the conclusion that the potential changes with period survives without the temperature pair |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Linewidths at the crossing overstated | 0.11–0.16 eV (parent 0.10); hidden splitting below roughly 0.05–0.1 eV | group_C, 06 | C-02, C-08 | no |
| 2 | Second-order slope change overstated | about 5% for a parabolic band | group_C | C-03 | no |
| 3 | Fig. 3b gap and 3c/3b ratio | 0.09–0.12 eV; 1.3–1.7 | 00, group_E, 06 | E-03 | no |
| 4 | E-03 severity | Major → Minor; I-4 now covers E-02 only, E-03 listed under minor points | group_E, 06 | E-03 | severity only |
| 5 | C-011 did not support its statement | see section 1 | citations, group_C, 05, 01, 06 | C-02 | no |
| 6 | C-010 marked confirmed without support | unverified | citations, 06 | none | no |
| 7 | [41], [48] cited without entries | C-012 to C-014 added | citations, 06 | none | no |
| 8 | Fig. 3d offsets; period rounding; one paraphrase in quotation marks; "period per preparation" attributed to C-002 | corrected or reworded | group_A, group_B, group_E, 05 | A-03, B-04, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous sense.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. [46], line-moiré description, p. 2; no finding depends on it); C-012 to C-014 (record remarks on refs. [41] and [48] only).
