# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened. Valid: C-001 to C-011 (11 sources).

- C-001 to C-008: each recorded quotation was found in the source again (abstract through OpenAlex; C-003 and C-004 in a freshly downloaded arXiv copy). The C-007 abstract is served with the ratio in LaTeX.
- C-009 to C-011 were cited in the Phase 1 reference triage and had no entry; added.
- Record lookup (`verify_citations.py`): 11 of 11 match. For C-007 the script cannot compare the MathML title; compared by hand.
- C-001 full text was tried again (nature.com, link.springer.com: HTTP 503; Europe PMC: no record; arXiv search: none). It stays abstract only.
- Phase 4 citation verdict for [20] (C-002) changed from "Contradicts" to "Could not access": the abstract does not say whether hysteresis was seen.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1 | 2.1–2.3 A/cm² | 2.12–2.26 | 0.15 or 0.16 µA / 7.07e-8 cm² | yes |
| C-01 | 0.91 µA behind 12.87 A/cm² | 0.910 | 12.87 × 7.07e-8 | yes (added) |
| C-01 | 10 µm table Ic 13.7 µA | 13.70 | 17.44 × 7.85e-7 | yes |
| C-02, I-1 | 0.39–0.41 mV | 0.388–0.414 | 0.15 or 0.16 µA × 2587 Ω | yes |
| C-02 | 2.87 mV | 2.870 ± 0.45 | mean and sample s.d. of positive-branch IcRN | yes |
| C-03 | EJ/kB ≈ 27 K | 26.7 K | Φ0 Ic/(2π kB), Ic = 1.12 µA | yes |
| C-03, I-1 | "several kelvin" | about 2 K | barrier 2EJ[√(1−γ²) − γ arccos γ] ≈ 43 K at γ = 0.134; ωp/2π ≈ 26 GHz (C = 9ε0A/4.5 nm ≈ 0.125 pF); ln(26 GHz/10 Hz) = 21.7 | no, corrected |
| C-06, I-3 | side lobe 0.54 against 0.13 | 0.53; 0.132 | 0.084/0.157; maximum of 2J1(x)/x | yes |
| C-06, I-3 | third lobe 0.045 expected | 0.065 | the lobe beyond ±19 mT is the second side lobe | no, corrected |
| C-09 | 6e-11 A/cm² at 4.5 nm | 5.6e-11 | 1.13 × exp(−9.84 × 2.41) | yes |
| D-04, I-4 | φ ≈ 0.03 eV (m* = 0.3 m0) | 0.027 eV; 0.008 eV with m0 | ħ²κ²/2m*, κ = 0.46 nm⁻¹ | yes; m0 value added |
| D-03 | 2.8 decades | 2.80 | log10(500/0.8) | yes |
| D-05, D-10 | Δ/Δ0 ≈ 0.74–0.77 at 8.08 K | 0.739, 0.767 | tanh[1.74 √(Tc/T − 1)] | yes |
| D-08 | RA ≈ 2e5 kΩ·µm², 400 × | 2.1e5; 413 | 6 mV/0.57 nA × 19.6 µm² / 500 | yes |
| D-06 | 1.1e20; 1.4e19 cm⁻³ | 1.15e20; 1.4e19 | 18.1 ΔE/(kB T0 l³), ΔE = 33 meV | yes |
| B-03 | 3.97, 4.10 | 3.97, 4.10 | 3.70/(0.08617 Tc) | yes |
| D-01, D-02 | RA 16.5; 4.76 × | 16.51; 4.76 | mean of RN × A; 15.7/3.3 | yes |

Figures looked at again: 2(c,d), 4(a), 5, 6(b) and S6(b).

## 3. Quotations

All 33 claim texts were matched mechanically: 30 exact, 1 as words only (B-05), 2 not found (D-04, D-06). The three were checked by hand against the text and are verbatim; line and page breaks defeat the match. Quoted phrases from SI S4, SI S6, p.3 and p.7 used in Major findings were found in the text.

## 4. Consistency

`claims.json` was built from the registry and blocks. Verdict, severity and confidence were compared with the Appendix A table: B-04 was changed in both (section 5); no other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Rsg is a low-bias value: the 3 µm curve is flat near zero, and p.3 says the subgap current is small at low voltages and large nearer the sum gap | no; the 2 mV reading did not test the low-bias value | verdict Contradicted → Partially Supported; severity Major → Minor; confidence High → Medium | p.3 "While the subgap current in Figure 2 (d) is small at low voltages…"; Figs. 2(d), 4(a). The statement that 3 µm leaks less survives at low bias; neither abstract nor conclusion uses 245, so a stated bias suffices |
| C-01 | The paper says Ic comes from the knee (p.6, Fig. 2(c)) and shows the smaller Isw (p.4) | partly | answered with evidence; Major kept, because the abstract states 17 A/cm² as measured coherent tunnelling | — |
| C-02 | Same; inferring Ic from the gap current is common [C-003, C-004] | yes, C-01 | none | — |
| C-03 | The wording is "consistent with", with references | partly | answered; Major kept | — |
| C-06 | "Bessel-like" is qualitative; SI S6 states the deviation and names thin-film and tilt effects | partly; "non-uniform current path" overstated the cause | wording narrowed; Major kept, because p.7 still concludes full-area transport | — |
| C-09 | p.3–4 and p.7 state transparency, polarization and non-uniformity caveats | partly | answered; Major kept (abstract and p.7 conclude tunnelling regardless) | — |
| D-03 | The trend with error bars is plain in Fig. 4(c) | yes; "error bars not given" was wrong, they are drawn | text corrected; Major kept (conditions unstated, 5 nm and 10 nm values conflict with other data) | — |
| D-04 | Polarization may lower the effective barrier (p.3–4) | no | added to the block; unproven by the paper's own words; Major kept | — |
| D-05, D-10 | Temperatures are FSE thermometer readings (p.6); the sample may be warmer | yes | none; the Tc used is still unstated and the curve is then not independent of the data | — |
| D-06 | SI S4 calls the origin unresolved | partly | answered: p.6 and p.7 ignore the caveat; Major kept | — |
| D-08 | The claim only says RN rises as area falls, which is true | yes (Partially Supported) | none; Major kept: the scaling is far steeper than area and the control backs barrier transport | — |
| E-01 | p.1 and p.7 restrict to NbN/AlN/NbN with three signatures | yes | none; Major kept: the abstract's headline sentence is unrestricted | — |
| E-02 | p.1 defines the hurdle as three signatures together, which the [C-002] abstract does not show | no | added to the block and to Phase 4; verdict and Major kept for the unrestricted abstract sentence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 judged at 2 mV only; low-bias data allow a ratio of the order claimed | block rewritten; moved from Major to Minor points; later Major issues renumbered | 03_scrutiny/group_B.md, 05_methods.md, 06_synthesis.md | B-04 | yes |
| 2 | Expected height of the outer Airy lobe (0.045) | 0.065 | group_C.md, 06_synthesis.md | C-06 | no |
| 3 | Cause of the field pattern stated too firmly | alternatives from SI S6 added | group_C.md, 06_synthesis.md | C-05, C-06, C-09 | no |
| 4 | Noise temperature "several kelvin" | about 2 K, with estimate | group_C.md, 06_synthesis.md | C-03 | no |
| 5 | Fig. 4(c) error bars said to be absent | drawn, meaning unstated | group_D.md | D-03 | no |
| 6 | Mass assumption mixed in the barrier comparison | m0 value and paper's hypothesis added | group_D.md | D-04 | no |
| 7 | 5 µm step position in Fig. S6(b) (3.3 mV) | 3.4 mV, positive side | group_D.md | D-08 | no |
| 8 | Conversion from knee current not noted; measured values not tied to one junction | added | group_C.md, 06_synthesis.md | C-01 | no |
| 9 | [20] verdict and wording too strong for an abstract; p.1 reply missing | changed | ref_20.md, group_E.md, 06_synthesis.md | E-02 | no |
| 10 | Three cited sources missing from the citations table; verification line "partial" | C-009 to C-011 added; "all" | citations.json, 06_synthesis.md, run.json | references | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001, C-002 and C-005 to C-010 were read as abstracts only, so E-01 and E-02 rest on abstracts. Textbook relations marked "not checked here" (side lobes and current uniformity, the barrier-height estimate) are judgements, not cited sources.
