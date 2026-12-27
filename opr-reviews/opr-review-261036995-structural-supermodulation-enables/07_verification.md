# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run in one agent (SKILL.md allows this). To limit the effect, the checks below were done mechanically where possible: scripts re-parsed the registry and the scrutiny files, compared every claim text with the paper's text layer, and compared the verdict table of the synthesis with the scrutiny blocks.
Web access: yes
Run: not resumed (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Konstantinova et al., Sci. Adv. (2018) | abstract | could not open (full text not reachable) | | A-03 kept as Cannot Evaluate |
| C-006 | Loa et al., Proc. SPIE 2696 (1996) | metadata | could not open | | B-01, B-02 kept as Cannot Evaluate; no verdict rests on it |
| C-007 | Boekholt and Güntherodt, Physica C (1991) | metadata | could not open | | no verdict rests on it; noted as a limit |
| C-009 | Pimenta et al., PCCP (2021) | metadata | could not open | | ad hoc items P-34, P-35 stand as unverified judgement |
| C-010 | Yelpo et al., JPCM (2021) | abstract | could not open beyond an abstract that does not settle the point | | B-01 kept as Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-008 (5 sources). `scripts/verify_citations.py citations.json` reported all 10 records as matching their identifiers, with no correction or retraction notices.

Checks on the valid sources against the statements the review attaches to them:
- C-001: the B1g/B2g geometry passage (crossed polarizations, BZ axes versus diagonals) and the D4h decomposition were read in the arXiv text; quotation compared verbatim by script.
- C-002: lattice parameters and the b* modulation were read in the arXiv text; the arXiv title differs from the published one, which is stated wherever the source is used.
- C-003: the b* modulation sentence was read; the absence of Raman or optical content was checked by text search ("Raman", "optical", "resonan").
- C-004, C-008: abstracts from Crossref; quotations copied from the record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | (b − a)/a ≈ −0.07% | −0.074% | (5.397 − 5.401)/5.401 | yes |
| A-04, ref_19 | 0.28% | 0.278% | (5.414 − 5.399)/5.399 | yes |
| ref_20 | b > a, 0.5–1.1% stated by source | (547 − 542)/542 = 0.92% | from a ≈ 542, b ≈ 547 pm | yes, within the source's range |
| E-05 | 4.7 | 4.714 | 1.65/0.35 | yes |
| E-05 | 39 | 39.0 | 1.95/0.05 | yes |
| E-06 | 1.53 | 1.528 | sqrt(1.40/0.60) | yes |
| E-06 | 2.17 | 2.171 | sqrt(1.65/0.35) | yes |
| E-06 | 1.10 | 1.095 | sqrt(1.09/0.91) | yes |
| G-02 | about 9 minutes per scan | 9.05 min | 181 × 3 s = 543 s | yes |

## 3. Quotations

All 48 claim texts were compared with the paper's text layer by script after normalizing whitespace and line-break hyphens. 43 matched directly. The other five (A-03, B-02, B-05, D-05, G-02) were checked by hand: each differs from the text layer only by a page break, a page number or figure inserted mid-sentence, the glyph "˚A" for "Å", or the hyphenated "in-plane" split across lines, and each is verbatim as printed in the PDF. Locations were checked against the rendered pages. Quotations from sources C-001, C-002 and C-003 were compared verbatim by script with the downloaded texts.

## 4. Consistency

Verdict, severity, confidence and tier for every claim were compared by script between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (which was generated from the scrutiny blocks). No differences. The registry count in `02_claims_registry.md` was corrected from 41 to 48 claims (see section 6).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-06 (Critical) | The 27 and 52 cm−1 modes exist only because of the SM, and their anisotropy and that of the 118 cm−1 mode all change together with wavelength, which ties the resonance to the SM. | yes, in F-06: SM-activated modes follow the SM direction whatever the resonance mechanism; and the 27 cm−1 mode was measured at only one wavelength, so "change together" is not shown (Table I) | none |
| F-06 (Critical) | ARPES [24] shows SM bands only along b, so b-polarized transitions are a natural consequence. | yes, in F-06/F-07 and ref_24: the source concerns meV-scale states probed by photoemission, not eV-scale optical selection | none |
| D-02 (Major) | The bulk calibration is unambiguous and the flake is a piece of the same material; the 118 cm−1 extremum gives the axes. | yes, in D-02: the paper itself says flake anisotropy "cannot simply be assumed" (p. 1), only one flake, no independent check, Fig. 3b shows no clear contrast, and S4 is missing | none |
| E-01/E-04 (Major) | The two setups are standard commercial confocal microscopes with the same objectives and gratings; instrument effects are small. | yes, in E-01: at 458 nm the very reference modes that are isotropic at 532 nm show 22–25%, and no calibration is reported | none |
| E-03 (Major) | The 118 cm−1 mode is the mode used for flakes, so its collapse at 660 nm is what matters. | partly: this supports the narrower practical statement, which the review accepts (D-06 strongest reading); it does not support "in-plane contrast" in general | none |
| F-01/F-03 (Major) | Optical anisotropy of Bi-2212 in the visible is small, so the measured ratio is the tensor ratio. | yes, in F-01: the paper itself states the optical response is anisotropic (p. 1); no values at these wavelengths are given | none |
| F-04, F-05 (Major) | A tensor ratio that rises then falls cannot come from a non-resonant tensor. | yes, in F-04: three single points from two setups; an offset between setups gives the same pattern | none |
| F-07 (Major) | See F-06. | yes | none |
| G-01/G-02/G-03 (Major) | The method was demonstrated in both bulk and flake and is plainly non-destructive at the powers used. | yes, in G-01/G-02: no before/after test; power not stated for bulk scans; the paper's own wording ("to not burn the sample") shows a damage risk | none |
| D-01 (Major) | Fig. S4 contains the data. | yes: verdict is Cannot Evaluate because S4 was not available, not a negative finding | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry header said 41 claims | Changed to 48 | 02_claims_registry.md | none | no |
| 2 | ref_20 quotation rendered a formula in a non-verbatim form | Replaced by a verbatim sentence and a described (not quoted) wavevector | 04_references/ref_20.md | none | no |
| 3 | Synthesis lacked the section-5 heading | Added "Concerns raised at intake: not applicable" | 06_synthesis.md | none | no |

Final sweep: no source has the result "error"; the sources that could not be opened (C-005, C-006, C-007, C-009, C-010) are used only as unverified, and no Contradicted verdict or Critical severity rests on them. The Critical F-06 rests on paper locations (pp. 6–7, Table I, Methods) and the confirmed C-003.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-005 (Konstantinova et al.): the lattice parameters of A-03 (Cannot Evaluate).
- C-006 (Loa et al.): the SM-mode assignment and a/b behaviour of the 27/52 cm−1 modes (B-01, B-02 Cannot Evaluate; G-04 context).
- C-007 (Boekholt and Güntherodt): earlier resonance profiles (context for E-04, F-04, F-05; not the basis of any verdict).
- C-009 (Pimenta et al.): benchmark for ad hoc checklist items P-34, P-35 (unverified judgement).
- C-010 (Yelpo et al.): the 27 cm−1 assignment (B-01).
