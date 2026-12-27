# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All outside sources cited in phases 1 to 6 were searched for. Two entries were missing and were added (C-011, C-012). Records were looked up with the record script; the quotations for C-001 to C-010 were matched against the downloaded texts, and the passages behind Critical, Major and Contradicted findings were read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Badura et al., arXiv:2311.14498 | full_text | error | unsupported | The source gives evenness under time reversal, not under field reversal in a fixed magnetic state. Patched; D-08 and E-05 reasoning redone |
| C-010 | Crandles et al., arXiv:1008.0299 | full_text | error | unsupported | Had been cited for low-temperature upturns; it measures at 295 K. Patched in B-04 and the synthesis |
| C-011 | Yin et al., erratum, APL 112, 249901 | metadata | could not open (record only) | none | unverified; only its existence is stated |
| C-012 | Hwang et al., PRL 75, 914 | metadata | could not open (record only) | none | unverified; only the page number is stated |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources). C-003's statement on positive MR is its account of earlier films; this is now said in E-02. C-006's antiparallel-moment statement is likewise its report of earlier work.

## 2. Numbers

The Fig. 4 curves were re-extracted independently from `pdftocairo -svg` output of PDF page 6: filled marker paths grouped by colour and panel, axes calibrated from tick paths (20 kOe = 30.70 units; ΔR/R 0.1 = 18.44 units in panel a, 28.86 in panel b), linear interpolation, odd part = [MR(+H) - MR(-H)]/2.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-1: odd part at 10 kOe, 5/10/20/40/50 K | -0.4, -0.4, -0.6, -0.2, -0.2 % | -0.38, -0.43, -0.61, -0.20, -0.20 % | as above | yes |
| D-08, I-1: odd part at 40-50 kOe, 5-40 K | -0.4 to -0.7 % | -0.37 to -0.94 % (at 40 and 49.5 kOe); -1.10 % at 30 kOe, 20 K | as above | no; corrected |
| Topic 1: largest odd part | up to about 0.7 % | about 1.1 % | 20 K, 30 kOe | no; corrected |
| D-07: odd part at 100 K | below 3 × 10⁻⁴ | largest 7 × 10⁻⁴ (15 kOe) | as above | no; corrected to below about 1 × 10⁻³ |
| I-1: zero at 100 K and above | within about 0.1 % | largest 0.13 % (150 K, 2 kOe) | as above | yes |
| D-08: half-differences of peak heights | 0.2, 0.4, 0.6, 0.2, 0.1 % | 0.19, 0.41, 0.58, 0.18, 0.12 % | (peak at -H minus peak at +H)/2 | yes |
| B-07: size of the slow 5 K rise | excess over 200 K of 5.5 × 10⁻⁵ emu, called too large for Ir | about 4 × 10⁻⁵ emu above the steep initial rise | 1.1 - 0.7 (×10⁻⁴ emu), Fig. 2b | the 200 K comparison was the wrong quantity (it includes the temperature dependence of the LCMO moment); replaced |
| B-07: Ir share | too large for Ir | about 1 % of the moment | 0.05/3.7 | yes |
| A-04: fringe thickness | 10.8 nm | 10.7 nm | 1.5406/(2 × (sin 23.88° - sin 23.43°)) Å | no; corrected |
| E-02: 4πMs | 5-7.5 kOe, "the range" of peak fields 6.5-10.5 | 5.0-7.5 kOe, overlapping only in part | 4π × 400, 4π × 600 | wording corrected to "comparable" |
| B-02: θ | about -700 K | -732 K | 150 - 5.0/(0.85/150) | yes |
| C-04: ρ at 80 and 200 K | 10.2, 44.8 mΩ cm | 10.16, 44.8 | Eq. 2 | yes |
| A-05: strain | +1.0 % LCMO, -1.0 % SIO | +1.04 %, -1.02 % | (3.90-3.86)/3.86; (3.90-3.94)/3.94 | yes |

## 3. Quotations

All 41 claim texts were matched against the paper's text: 38 exactly, 1 as words only (A-01, a line-break hyphen in "3d5d"), 2 not found by the matcher (B-03, C-04). B-03 and C-04 were checked by hand and are verbatim; symbol spacing and a page break defeat the match. Other quotations from the paper inside Critical and Major blocks were read against the text; no error found.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for C-03 (severity), D-08 and E-04 (confidence). No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | ZFC maximum and splitting at 42 K, a 47 K resistive anomaly and asymmetric MR appear together; SrIrO3 can order in films | partly | answered with evidence (coincidence does not assign a layer; no control) | — |
| B-09 | Falling M_ZFC and slow 5 K rise match the antiparallel Ir-Mn coupling known for related interfaces | yes | answered in block | — |
| E-02 | Worded "we ascribe"; an interface mechanism is a proposal | partly | none: the conclusion says the evolution "is understood due to" interfacial scattering (p. 8) | — |
| E-03 | ZFC-FC splitting starts near 55 K, so asymmetry at 50 K fits SrIrO3 ordering | no | answered in block and synthesis; verdict stands on the absence of a control | — |
| E-05 | Even curves at 100 K and above argue against a fixed contact offset; pinned moments make a field-odd resistance legitimate; Hcr is asymmetric | no | answered with evidence: no field cooling or loop shift, so pinning is not shown; Hcr follows the same offset | — |
| D-08 | Same as E-05: the asymmetry switches on below 100 K in one set-up | no | reply added to block and synthesis; confidence High to Medium; verdict and severity kept (no Hall separation or sweep protocol) | — |
| B-07 | Hedged with "likely"; SrIrO3 adds paramagnetic moment at low temperature; coupling could act on Mn spins | no | Ir-size argument narrowed; verdict and severity kept, since p. 8 uses the data as substantiation | — |
| C-03 | Worded as the authors' understanding; no headline or concluding statement rests on it | no | severity lowered, Major to Minor | Sec. III C ("We understand that..."); Sec. V reports the metal-insulator transition and not the 47 K anomaly, as does the abstract. Every conclusion stands as written; the ordering it points to is rated under B-04 and B-09 |
| E-01 | Conditional wording and a "Proposed" schematic | no | reply added; severity kept, since p. 7 states that the symmetric MR "arises due to" chiral textures and E-02 depends on it | — |
| E-04 | Claims only that a dominant extrinsic contribution is unlikely, after a stated caveat | no | confidence High to Medium; severity kept, since the abstract and conclusion drop the caveat | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Onsager statement ("fixed magnetic state ... even in field") was wrong | Evenness is under reversal of field and magnetisation together; pinned moments named as a third possibility | group_D, group_E, 05_methods, synthesis, citations | D-08, E-05 | no (D-08 confidence) |
| 2 | Odd-part range understated | -0.4 to -0.9 % at 40-50 kOe, up to about 1.1 % | group_D, 05_methods, synthesis | D-08 | no |
| 3 | 100 K evenness bound too tight | below about 1 × 10⁻³ | group_D | D-07 | no |
| 4 | 5 K excess over 200 K used against the Ir explanation | Slow-rise amplitude used; limits of the argument stated | group_B, synthesis | B-07 | no |
| 5 | C-010 cited for low-temperature upturns | Cited for room-temperature substrate ferromagnetism | group_B, synthesis, citations | B-04, E-04 | no |
| 6 | 10.8 nm; "range of peak fields" | 10.7 nm; "comparable" | group_A, group_E, synthesis | A-04, E-02 | no |
| 7 | Statements about [9] and [45] went beyond what was read; [9] erratum and [32] record had no citation entry | Reworded; C-011, C-012 added | group_E, synthesis, citations | E-01, E-05 | no |
| 8 | Severity of C-03 | Minor (Section 5); moved to minor points | group_C, synthesis | C-03 | severity only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001 and C-010 remain in use only for the statements they support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (that the paper's Ref. [9] has a published erratum; E-01, minor points) and C-012 (that Ref. [32] starts at page 914; minor points). No verdict or severity rests on either. Statements marked "recalled" in the blocks (manganite behaviour above Tc, activated transport, magnet remanence, oxygen in magnetometers) have no source and remain unverified; no Critical or Major severity rests on them. The statement in synthesis Appendix C on blocked hosts was not checked in this phase; after it, the authoring agent corrected the count from two to three and named the hosts, from the proxy errors it received.
