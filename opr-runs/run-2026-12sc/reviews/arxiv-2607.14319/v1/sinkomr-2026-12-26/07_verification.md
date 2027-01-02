# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` on `citations.json`, 11 of 11 match; the record for ref. 28 carries a publisher correction, not read. Quotations were matched against the downloaded copies; C-001 was checked by eye (two-column text). No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-012 (full text of preprints), C-011 (abstract, record and recorded quotation only) (11 sources). For C-002 the quotation was replaced by one that bears on bulk silicon, and the citation verdict in `04_references/ref_38.md` changed from Contradicts to Supports in part.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 lifetime | 2.86 us | 2.86 us | 75000 / (2π × 4.175e9) | yes |
| B-02 loaded lifetime | 1.6 us | 1.63 us | QL = 1/(1/75000 + 1/1e5) = 42857 | yes |
| B-04 extra loss R1, R2 | 1.2e-5, 7.0e-5 | 1.17e-5, 7.0e-5 | 1/40000 − 1/75000; 1/12000 − 1/75000 | yes |
| B-04 substrate fraction | 0.91 | 0.907 | 9.7/10.7 | yes |
| B-06 treatment loss | 5e-5 | 5.4e-5 | 1/15000 − 1/76000 | yes |
| B-11 ratios, Fig. 2b | 5.2; 2.1, 1.4 | 5.2; 2.1, 1.4 | 80/15.5; 80/38, 81/58 | yes |
| C-02 path loss | 4.6 dB | 4.6 dB | 1.02 × 4.5 | yes |
| C-03 lifetime and range | 7.56 us; 5.1 to 14.6 us | 7.56; 5.1 to 14.5 us | 1/(5629 × α), α = (1.02 ∓ 0.49)/4.343 per cm | yes |
| C-03 phonons in flight | 1e4 to 1e5 | 2e2 to 2e5 | 5.6e-13 W / 2.68e-24 J = 2.1e11 /s; × 0.1 to 1 us = 2e4 to 2e5 if fully converted; × 0.01 to 0.1 for transducer loss (assumed) | no, corrected |
| C-04 lifetime | 3.43 us | 3.43 us | 1/(4004 × 3.16/4.343 × 100) | yes |
| C-06 ratio | 52; 35 to 100 | 52; 35 to 100 | 53/1.02; 53/1.51, 53/0.53 | yes |
| C-09 step for R = 0.071 | 23 dB | 22.97 dB | 20 log10 0.071 | yes |
| C-09 plotted steps | 8 to 16 dB | 4.5 to 15 dB | Fig. 4c peaks −37.5, −53, −63, −71.5, −76 dB | no, corrected (a fourth step was omitted) |
| D-07 | 53, 20 kHz | 53, 20 kHz | 1/(2π × 3 us), 1/(2π × 8 us) | yes |

Figures re-read: Fig. 2a-c and Fig. 4a, 4c, 4d, and Fig. 3d, from 300 and 600 dpi renderings. The values agree with `00_extraction.md`. Fig. 4d was judged by eye only.

## 3. Quotations

All 37 claim texts were matched against the paper's text: 35 exact. B-02 and C-11 fail only on line-break hyphenation or wrapping and were checked by hand (verbatim). The quotations added in this phase ("functional piezoelectric elements", "for future integration") are in Sec. II.

## 4. Consistency

`claims.json` was rebuilt by script from the registry and the blocks after all changes. The synthesis table rows of the changed claims were updated to match. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Sec. II says the squares are for future integration, so function is not claimed | partly | answered with evidence: Sec. II also calls them "functional piezoelectric elements" | — |
| A-03 | Resonators are superconducting quantum circuits, measured at single-photon level; the work is called a first demonstration | no | verdict raised to Supported | Sec. II, first paragraph; Fig. 2a, 2b; Sec. V: compatibility of the process is what is claimed, not qubit-grade loss |
| A-04 | The delay lines use the "remaining" AlScN of the same process (Sec. I, III) | yes | none: no passage says the delay-line chip was etched or carried resonators | — |
| A-05 | The claim is only "promising", and the paper calls the work a starting point | no | verdict raised to Supported; blocked-by removed | Sec. V, last paragraph; title: a "promising platform" does not assert integration |
| B-02 | Sec. II names R4 as best and lists all five lifetimes | yes | none: Abstract and Sec. V still speak of the resonators as a set | — |
| B-04 | µ-metal and filtering remove the other channels, and the wording is "points to" | yes, I-3 | none | — |
| B-05 | Wording is only "more consistent with" | no | severity lowered to Minor | Sec. II hedge; Sec. V lists TLS only as a loss that "may" remain, so no conclusion rests on it |
| B-06 | Geometry trend and SiC immaturity make bulk loss natural | yes, I-3 | none | — |
| B-07 | Wording is interpretive and local to Sec. II | no | severity lowered to Minor | Sec. II ("likely demonstrates"); not repeated in Abstract or Sec. V |
| C-01 | Low loss was measured on this film stack | yes, I-1 | none: "retained regions" is still not shown | — |
| C-02 | The value is given with its 48 % uncertainty and drive level | no | verdict raised to Supported; caveats kept | Sec. III, "1.02 ± 0.49 dB/cm" and "-92.5 dBm" |
| C-03 | The lifetime is called "estimated", and delay-line loss a propagation-limited bound (Sec. III) | partly | answered with evidence; unchanged | — |
| D-06 | "should in principle"; the outlook is not a result | no | severity lowered to Minor | Sec. IV hedge; Abstract and Sec. V do not state 10 MHz, and strong coupling needs only the D-07 rate |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-09 was Contradicted, but the claim says "intrinsic" and ref. 38 agrees bulk silicon is not piezoelectric | Partially Supported, Minor | group_B, ref_38, citations, synthesis | B-09 | yes |
| 2 | B-03 faulted a "low-power" value for not being single-photon | Supported | group_B, synthesis | B-03 | yes |
| 3 | D-07 is a conditional statement whose arithmetic holds | Supported | group_D, synthesis | D-07 | yes |
| 4 | A-03, A-05, C-02 are answered by the paper (section 5) | Supported | group_A, group_C, synthesis, 05_methods | A-03, A-05, C-02 | yes |
| 5 | B-05, B-07, D-06 rated Major | Minor; I-5 moved to the minor points | group_B, group_D, synthesis | B-05, B-07, D-06 | severity only |
| 6 | Phonon number overstated: input photons taken as phonons, ignoring transducer loss | 1e2 to 1e5 | group_C, synthesis, 05_methods | C-03 | no |
| 7 | Fig. 4c step range omitted the last step | 4.5 to 15 dB; C-09 confidence High to Medium, since the all-device fit is not shown | group_C, synthesis | C-02, C-09 | no |
| 8 | A-02 did not mention the Sec. II passages on either side | added | group_A, synthesis | A-02 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. 37 was confirmed from its abstract only; published versions of the preprints read were not opened.
