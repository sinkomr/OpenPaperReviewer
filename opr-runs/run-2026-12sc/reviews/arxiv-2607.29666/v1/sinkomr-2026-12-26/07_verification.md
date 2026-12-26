# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open among those opened. `verify_citations.py` on `citations.json`: 14 of 14 records match (C-004 carries a correction notice that points to the article's own DOI). Supporting quotations of C-001 to C-011 were matched against the downloaded copies; C-002's matches apart from a dropped superscript reference number. The passages of [27] behind I-1 were reread, with its Fig. 3 looked at.

One statement about a source was wrong in wording and was corrected (row 4 below): [27] says "we suspect ... temperature-independent", not that it found a power-independent limit.

Valid: C-001 to C-011 (11 sources). Not opened, unverified as before: C-012, C-013, C-014 (no verdict rests on them).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | 73 MHz for "10 fF", so 63 MHz contradicted | 63 MHz | App. F: Cµ,tot = Cµ + CIDT = 10 + 3.3 fF; sqrt(2π·67e3/(4·50·13.3e-15))/2π = 63.2 MHz | no; corrected |
| D-05 | 33 MHz needs 13.4 fF, not the stated 10.1 fF | 32.7 MHz from the stated inputs | 10.1 + 3.3 = 13.4 fF; sqrt(2π·18e3/(200·13.4e-15))/2π = 32.7 MHz | no; corrected |
| D-06 | 4g², not 2g²; printed form gives 42 MHz | same | b = igₑₘa/(iΔ_m+γ/2) gives 4g²/(γ+2iΔ_m) after doubling; √2·30 = 42.4 MHz. Also checked in the LaTeX source | yes |
| D-14 | about 1.6e3 squares | same | Fig. 11c crossing near 40 pH/sq; 64 nH/40 pH = 1600 | yes |
| C-03 | LiSa 1.00e4 ± 100 | 9.98e3 highest point | Fig. 4e vector source rendered at 1200 dpi; 10000 tick and marker centres; LNOS 1.016e4 | yes, narrowed |
| C-03 | "near one phonon 7e3 to 9e3" | those are the values below one phonon | Fig. 4d,e: from 1 to 1e4 phonons mostly 9e3 to 1e4 | no; corrected |
| C-05 | γc about 160 kHz | 170 kHz | Fig. 4b inset: width 0.67 MHz at half depth, |S11|min 0.49, γc/γ = 0.255; consistent with Qi = 1e4 | yes |
| C-09 | Al Q of 1.2 to 2e3 gives Qi 1e4 | same | p/Qi = 0.12e4 to 0.20e4 | yes |
| D-02 | 30.6 MHz, rms 0.55 MHz | same | digitisation script rerun | yes |
| D-04 | 174 to 180 | 174, 181 | 4g²/(κγ) with κ = 4.79, γ = 4.33 MHz | yes |
| D-13 | 108 MHz | 108.4 MHz | sqrt(2π·198e3/(200·13.4e-15))/2π | yes |
| B-07 | 940 | 937 | 1/(0.15/300 + 0.85/1500) | yes |

## 3. Quotations

All 43 claim texts were run through `build_claims.py` against the paper's text; those not matched exactly were also compared with the LaTeX source. D-10 was not verbatim ("the main mode" for "the main mechanical mode") and was corrected. A-02, D-06, E-03 and E-06 fail the plain match only through hyphenation, equation layout and table layout; they agree with the source. Quotations in I-1 to I-3 were checked and are verbatim.

## 4. Consistency

After the corrections, `claims.json` was rebuilt from the registry and the scrutiny blocks, and the synthesis table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Sec. V already says Qi = 10^4 at high phonon number; "above" is rounding | partly | answered with evidence; severity kept (rubric rule for a headline claim that holds in narrower form) | — |
| C-08 | App. G cites [27] near 1e5 and SAW values of 1e4 to 1e5 | no | answered with evidence: neither number is derived, App. G's low-excitation values are near 1e4 | — |
| C-09, E-05 | [27]'s on-defect aluminium devices reach about 1.4e5, so electrode loss cannot give 1e4; the paper says only "likely" | no | answered with evidence; wording of I-1 weakened on electrode loss; severity kept because Sec. VII drops the metal-loss caveat of App. G | — |
| E-03 | State transfer needs g well above κ and γ, which Fig. 5 shows | no | severity lowered Major to Minor | Sec. VI, Fig. 5 (g = 30 MHz, C = 180): the compatibility statement stands without the sweep showing confinement |
| E-04 | Compact and strongly coupled; "scalable" refers to the architecture | yes, I-2 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 ignored that App. F adds CIDT to the resonator capacitance | Contradicted/Minor to Supported | group_A, 05, 06 | A-03 | yes |
| 2 | D-05 said the paper used a capacitance other than the one stated | statement dropped; confidence High to Medium | group_D, 05, 06 | D-05 | no |
| 3 | D-07: Fig. 12 uses "simulated" for the fitted model, which answers the contradiction | Contradicted/Minor to Partially Supported/Cosmetic | group_D, 06 | D-07 | yes |
| 4 | [27] described as finding a "power-independent" limit; its authors suspect a temperature-independent one, near 1.4e5 | reworded, counter-evidence added | group_C, group_E, 05, ref_27, 06 | C-08, C-09, E-05 | no |
| 5 | E-03 severity above what the rubric's tests give (row in section 5) | Major to Minor; I-2 now E-04 only | group_E, 06 | E-03 | severity |
| 6 | E-06 Contradicted, although the caption calls the entries "representative" | Partially Supported | group_E, 06 | E-06 | yes |
| 7 | C-03 reading precision and phonon range | numbers corrected | group_C, 06 | C-03 | no |
| 8 | D-10 claim text not verbatim | "mechanical" restored | registry, group_D | D-10 | no |
| 9 | [38] tagged C-009 in D-13 | C-003 | group_D | D-13 | no |
| 10 | "eight times" below standalone Qm | "six to eight times" | group_D, group_E, 06 | D-03, E-04 | no |

Final sweep: no source was marked as an error for removal; a search of the phase files found no remaining "power-independent" attribution to [27].

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 [28] (B-07 benchmark), C-013 [35] (E-07), C-014 [37] (D-09). No verdict depends on them. The findings from [27] rest on its preprint (arXiv:2010.01025v3).
