# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, ran in one agent, as SKILL.md allows. To make up for the missing fresh context, every source was reopened, every claim quotation was compared with the PDF text by a script, and every number was recomputed by a script, rather than checked from memory. The run was not resumed: the output folder did not exist at the start.
Web access: yes

## 1. Sources

Every outside source the review cites (C-001 to C-008) was opened in this run, at the access level recorded in `citations.json`. No source has the result "error" or "could not open".

Valid: C-001 (abstract), C-002 (full text, arXiv version), C-003 (full text), C-004 (full text), C-005 (abstract), C-006 (abstract), C-007 (abstract), C-008 (abstract) (8 sources).

Each source was checked against the specific statement the review attaches to it:
- C-001: TN ≈ 7 K and DFT J′/kB = −0.01 K, both in the abstract. The K2Ni(SeO3)2 lattice parameters the paper takes from [33] are not in the abstract; the review marks them unverified (A-02, ref_33.md) and does not cite C-001 as their basis.
- C-002: L rods "centered around L = 0 and L = ±3", the 120° three-branch magnon signature, TN = 7.1 K, quasi-2D interpretation, quantum reduction of the ordered moment for S = 1/2 lattices. All found on pp. 1–2 of arXiv:2602.24212v1.
- C-003: easy-axis anisotropy (abstract), TN = 6.6 K, the hump above TN, ΘCW −74.1/−90.2 K, f ≈ 11 and 14 (Sec. III), and Fig. 6 Cp data (viewed as a rendered page).
- C-004: electronic interlayer coherence vanishing at TN (abstract and text).
- C-005, C-006, C-007, C-008: abstracts contain the quoted statements.

Statements in the review that rest on reasoning and cite no source, flagged so that nobody reads them as checked literature: the C ∝ T^d counting of Goldstone modes (B-08); the exchange-driven broad maximum as an alternative for the 28 K feature (B-06); the cancellation of the interlayer exchange field for 120° order on ABC-stacked layers (E-01, E-05). This last one is geometry derived from the paper's own structure and Eq. S5.

The paper's references were checked for their records only (Phase 1, `verify_citations.py`, 48 matches; [31] not found). The review does not use them as evidence except as listed above.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | 4.8%, 0.8% | 4.82%, 0.84% | 19.3614/18.4717 − 1; 5.5333/5.4873 − 1 | yes |
| A-02 | V = 513.37 Å³ | 513.376 | 5.5333² × 19.3614 × sin 120° | yes |
| A-05 | 7.162 Å | 7.1625 | √((5.5182/√3)² + (19.2447/3)²) | yes |
| B-10 | 11.40, 13.90 | 11.403, 13.903 | 70.7/6.2; 86.2/6.2 | yes |
| C-01 | 0.407 MHz | 0.4065 | 13.55 kHz/G × 30 G | yes |
| D header | a* = 1.3156, length of (1,1,0) = 2.279, Q(1/3,1/3,0) = 0.760, Q(2/3,2/3,0) = 1.519 Å⁻¹ | 1.3156, 2.2787, 0.7596, 1.5191 | a* = 4π/(√3 × 5.5147); √3 a* | yes |
| D-05 | 0.759 Å⁻¹ (NPD cell) | 0.7591 | same with a = 5.5182 | yes |
| D header, D-04 | c* = 0.327 Å⁻¹; ±0.3 r.l.u. = ±0.098 Å⁻¹ | 0.3271; 0.0981 | 2π/19.2109 | yes |
| D-02 | 0.175 Å⁻¹; 23% of Q; 36 Å; 6.5 a | 0.1755; 23.1%; 35.8 Å; 6.49 | 0.077 × 2.2787; 0.077/0.333; 2π/0.1755; 35.8/5.5147 | yes |
| D-04 | ≈ 30 Å | 31.4 Å | 2π/0.2 | yes |
| D-07 | 0.777, 0.904 Å⁻¹ | 0.7770, 0.9042 | √(0.7596² + (k_z × 0.3271)²), k_z = 0.5, 1.5 | yes (corrected from 0.776 and 0.903) |
| D-10 | g ≈ 2.44 | 2.447 (ab), 2.425 (c) | µeff/√(S(S+1)) = µeff/√2 | yes |
| D-11, synthesis 3.2b | collinear amplitude ≈ 3.1 µB | 3.11 | √2 × 2.2 (equal line shape; F² of 120° is twice that of collinear (1, −½, −½) at equal M) | yes |
| D-11 | polarisation factor 2 − κ²/Q² (in-plane) vs 1 + κ²/(2Q²) (plane containing c) | derived | ⟨2 − (Q̂·û)² − (Q̂·ẑ)²⟩ with ⟨(Q̂·û)²⟩ = κ²/(2Q²), (Q̂·ẑ)² = 1 − κ²/Q² | yes |
| B-11, Topic 5, synthesis | Sample A vs B differ by 11–22% | 11.4%, 20.9–22.4% | 1.66/1.49; 1.53/1.27 (or 1.25) read from Fig. 3 | yes (corrected from 11–20%; χc of Sample A corrected from 1.25 to 1.27 × 10⁻²) |
| D-02 | powder (0,0,3) width ≈ 0.011 Å⁻¹ | read from Fig. 5(c) inset bar | 0.757 to 0.768 Å⁻¹ | yes (reading) |
| B-05 | 97.6% of R ln 3 = 8.91 J mol⁻¹ K⁻¹ | 8.915 | 0.976 × 8.314 × ln 3 | yes; consistent with Fig. 2(c) right axis |

Values read from figures (Vmag, BTF, Cp, χ levels) are readings at about 2–5% precision and are labelled as such in the blocks.

## 3. Quotations

All 48 claim texts in `claims.json` were compared by script with the text extracted from the PDF, with whitespace removed and each "..." segment tested separately. 39 matched exactly. The other nine (A-02, A-05, B-01, B-07, C-05, D-05, D-06, D-10, E-06) were checked by eye against the PDF and match. The script misses came from text extraction: Å is extracted as A plus a combining ring, hyphenation at line breaks ("λ-shaped", "di-mensionality"), "Ni2+" and "Å−1" spacing, and a column break before "ordered moment". The review renders one superscript as "T^α" (B-07); the paper typesets T with superscript α. Locations were checked against the rendered pages. The quotations from sources in `citations.json` were compared with the source texts; the C-008 quote was made verbatim (see corrections).

## 4. Consistency

`claims.json` was generated from the verdict lines of the scrutiny blocks, and Appendix A of the synthesis was generated from `claims.json`, so verdict, severity and confidence agree across the three. After the headline correction below, the registry, `claims.json` and synthesis section 9 agree on 9 headline claims. Totals in the group summaries (A 5/0/0; B 10/4/2; C 6/2/0; D 9/3/0; E 0/3/4) add up to 30 Supported, 12 Partially Supported and 6 Unsupported, as stated in the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 ("vanishing") | The L scan is flat, the random-layer fit is excellent with no free shape parameter, and "vanishing" is shorthand for "not detectable". | yes, in E-01, D-04: the paper itself says the interlayer correlation length "cannot be determined", and no partial-correlation model was fitted | none |
| D-11 (120° assumed) | The 120° state is the established ground state of near-Heisenberg TLAFs and is seen in K2Ni(SeO3)2; a collinear model would need an unphysical amplitude. | yes, D-11 states the collinear argument in the authors' favour; out-of-plane orientations remain untested, and [C-003] reports easy-axis anisotropy | none |
| D-12 (single-crystal order) | NPD and µSR prove long-range in-plane order. | yes: the review accepts this in E-01; the claim is specifically about the single-crystal data | none |
| B-14, C-03, C-08 (7 K scale) | Cp, χ and µSR all show something between 6.2 and 7 K; within µSR alone the precursor precedes the ZF oscillations, so a thermometry offset cannot explain it. | partly: the within-instrument precursor is acknowledged in C-03; a spread of TN across the powder is not excluded, and µSR shows nothing at 7 K | none |
| B-08 (T³) | Excitation and static dimensionality can differ; the neutrons settle the static case. | yes: logic granted; the review asks only for the tension to be reconciled | none |
| E-02 (disorder) | R(F²) = 2.6% with full occupancies and a 0.075° rocking curve show a well-ordered crystal. | yes: acknowledged; stacking faults are not probed by these checks | none |
| E-04, E-05 (K2Ni contrast) | K2Ni(SeO3)2 has a sharper, higher TN and sharp magnetic Bragg peaks [34], showing 3D order. | yes: [C-002] reports L rods in K2Ni(SeO3)2 as well; a sharp in-plane peak says nothing about stacking | none |
| E-07 | "Model platform" is a reasonable description of a clean new compound. | yes: the narrower "promising candidate" is granted | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 and E-05 were marked headline although the title and abstract do not depend on the comparison with K2Ni(SeO3)2. The validator flagged their Major severity as inconsistent with a headline Unsupported verdict. On the merits, failure of either leaves every title and abstract claim standing, so Critical would overstate them, and the headline flag was the error. | Headline flag set to no; verdict (Unsupported) and severity (Major) unchanged | 02_claims_registry.md, claims.json, 06_synthesis.md (section 9), 00_extraction.md (note on headline 8) | E-04, E-05 | no |
| 2 | Sample A/B susceptibility difference stated as 11–20%; Sample A χc maximum read as 1.25 × 10⁻² | 11–22%; 1.27 × 10⁻² | group_B.md, 05_methods.md, 06_synthesis.md | B-11 | no |
| 3 | Powder peak positions for k_z = 0.5 and 1.5 given as 0.776 and 0.903 Å⁻¹ | 0.777 and 0.904 Å⁻¹ | group_D.md | D-07 | no |
| 4 | D-06 mentioned the paper's ref. [47] as "record checked; not opened", which reads like a cited source | Rephrased as the paper's own method reference; no outside source relied on | group_D.md | D-06 | no |
| 5 | C-008 quotation was condensed, not verbatim | Replaced with a verbatim fragment of the abstract | citations.json | B-02, B-12 | no |
| 6 | C-03 block exceeded the 350-word budget | Standard-practice paragraph shortened; content unchanged | group_C.md | C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in `citations.json`. Two caveats: C-001 was read at abstract level only, so the K2Ni(SeO3)2 lattice parameters the paper quotes from [33] are not verified (stated in A-02), and C-002 was read as its arXiv preprint.
