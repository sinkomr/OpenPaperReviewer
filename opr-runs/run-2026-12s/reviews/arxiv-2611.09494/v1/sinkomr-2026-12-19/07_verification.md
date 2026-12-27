# Verification log

Done in a fresh context: yes
Web access: yes

Order followed: `verify_citations.py` on `citations.json` (19 records, all match), `build_claims.py --write`, then reading of the sources, numbers, quotations, consistency, defence pass, repairs, `validate_review.py`. The paper text, the local copies of Refs. [44], [67], [43], [34], [59] and Mugiraneza and Hallas were reopened in this context; Crossref records were fetched for C-007 to C-019 (abstracts where Crossref holds one).

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Newbury and Ritchie, Scanning 35, 141 | abstract | error (quotation) | other | The review quoted "does not have sufficient accuracy ..."; the abstract reads "... quantitative results that ... do not have sufficient accuracy to solve critical problems, e.g. determining the formula of a compound". Quotation corrected in group_A.md and 05_methods.md; the statement stands. Status corrected. |
| C-008 | An et al., PRB 108, 054418 | metadata | could not open | n/a | Stays unverified. B-07 said it "reports a helical antiferromagnetic order ... by neutron diffraction"; Phase 4 had only a web-search summary of the abstract that did not say "neutron diffraction". Reworded in group_B.md (B-06, B-07) so that the content is stated as unverified. D-04 (Cannot Evaluate) and the 84 K / 1.05 µB values are unaffected. No Contradicted verdict or Critical severity rests on it. |
| C-009 | Hu et al., NJP 27, 063501 | abstract | could not open (full text) | n/a | Unverified; F-03 is already Cannot Evaluate. |
| C-010 to C-019 | Xu; Fisher; Mydosh; Bain and Berry; Cococcioni and de Gironcoli; Timrov et al.; Parkin and Friend [20]; Ramakrishna [42]; Hubbard and Marshall [60]; Nobukane [64] | metadata (Mydosh: abstract) | could not open | n/a | Records match. Unverified. C-016 to C-019 were cited in phases 1–6 as the paper's references but missing from the citations table; added (citations.json, Appendix B). The statements about standard practice that lean on C-011 and C-012 (B-06, B-10) stay marked as unverified judgement. |

Valid (opened and confirmed, statements checked against the text): C-001, C-002, C-003, C-004, C-005, C-006 (6 sources); C-007 corrected.

What the opened sources say, checked against the text:
- C-001 [44]: "the powder data determine the Ni content but not the degree of Ni order"; at x = 0.37 "neither order is well developed ... a large part of the Ni is not long-range ordered"; about 9 % of the Ni on the vacant 2b site at x = 1/3 (9.0(2) %); Ni-layer correlation length along c ≈ 100–200 Å (about ten cells) for 0.25 ≤ x ≤ 0.46; refined Ni content above EDX by up to 0.045 at x = 0.18; grinding degrades the Ni stacking; nothing on annealing. All as the review states.
- C-002 [67]: "these two materials have similar electronic structure as NbS2 without the intercalation at the Fermi level" (FeNb3S6, NiNb3S6); the hole pocket "became smaller" in CoNb3S6; crystals grown from polycrystals made with nominal ratios, XRF reported for the Co compound only; "we cannot derive any strong conclusion due to the poor quality of our data" (Supplement Note 9). That sentence concerns the small EDC peaks near EF of the Fe and Ni compounds, not the pocket size. The review's E-05/ref_67 wording is correct; the synthesis (I-1) said "poor ... for the relevant spectra" and was made specific.
- C-003 [43]: DOS peak 0.25 eV (NbSe2) and 0.30 eV (Ni0.19NbSe2) below EF; "consistent with an effective Ni2−δ valence (δ ≈ x) as reported in [28, 31]". As the review states.
- C-004 [34]: "The band fillings are notoriously hard to assess precisely from ARPES scans"; best practice is to compare intercalated with host and with DFT; 0.25 eV shift at Γ for the S 3pz band; "TN = 95 K, higher than earlier reported 90 K"; RRR 19; electron transfer from Ni "mainly responsible for the observed Fermi level shift". As the review states. (The source also notes that the Ni charge and the band filling are not simply related; this does not change any finding.)
- C-005 [59]: g∥ = 2.149 ± 0.004, g⊥ = 2.188 ± 0.004 for Ni2P2S6. As stated.
- C-006: θCW and µeff "do not retain the same meaning" for itinerant magnets; "it is wise to verify that the magnitude and sign of χ0 is physically consistent with its expected origin". As stated.

## 2. Numbers

Scripts and notes in `/root/opr-work/S0114/scratch/v/` (nums.py, mc.py).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, Curie weight vs χ0 rise, x = 0.10, 0.16, 0.18 (Table 1, H ∥ ab) | missing 0.7, 1.4, 1.7 ×10⁻⁴; χ0 rise 1.2, 1.6, 1.5; ratio 0.6–1.2 | missing 0.69, 1.37, 1.74; rise 1.25, 1.56, 1.48; ratio 0.55, 0.88, 1.18 | missing = (C_ref − µeff²/8)·x/(300 − θCW), C_ref = 2.5²/8 = 0.781, rise = χ0 − (−0.5) | yes |
| C-05, x = 0.37, 0.46, 0.57 | missing 6.6, 8.8, 3.8; rise 2.3, 2.3, 1.7; ratio 2.9, 3.8, 2.2 | 6.57, 8.84, 3.76; 2.30, 2.30, 1.70; 2.86, 3.84, 2.21 | same | yes |
| C-05, robustness | not stated | With a common θ = −60 K for the reference the x ≤ 0.18 ratios are 1.2–1.6 and the x ≥ 0.37 ratios 2.8–5.7 | same formula, reference Curie term at θ = −60 K | the conclusion (conserved for x ≤ 0.18 only) is unchanged |
| C-05, fit correlation of C and χ0 | −0.99 to −1.00 | −0.999 (linearised, three parameters, 200–300 K, 41 points); Monte Carlo with 0.2 % noise: −0.989, −0.996, −0.999 | Jacobian covariance; 400-draw refit, own Gauss–Newton | yes |
| C-01/C-02/C-07, scatter at 0.2 % noise | ±0.35 µB and ±97 K (x = 0.10-like); ±0.10 µB (x = 0.33-like) | ±0.40 µB, ±110 K; ±0.115 µB, ±16 K (x = 0.46-like: ±0.08 µB) | Monte Carlo refit of C/(T−θ)+χ0 | yes (same order, seed-dependent) |
| C-03, total χ per Ni at 300 K, x = 0.46 | ≈3.6 times below a 2.5 µB Curie law | Curie term 2.5²/8/(300+89) = 2.01×10⁻³ against 0.55×10⁻³ read from Fig. 4(a) at 300 dpi: 3.65 (3.3–4.0 for θ = −50…−89 and a reading of 0.5–0.6×10⁻³) | C/(T−θ) | yes |
| C-03, µeff bound with χ0 = 0 | ≤ 1.3 µB | √(8·0.55×10⁻³·370) = 1.28 | | yes |
| C-03, fraction without spin | about 85 % | µeff² of 0.36–0.56 against 2.2²·0.75 = 3.63 gives 10–15 % of S = 1/2 | | yes |
| µeff² ∝ 1/x sensitivity (05, 06, C-01) | ±12 % at x = 0.10 for ±0.03 in x; ±6 % at 0.25; ±3 % at 0.46 | at x = 0.10: −12.3 % (x + 0.03), +19.5 % (x − 0.03); at 0.25: −5.5 % / +6.6 %; at 0.46 ±3.3 % (first order) | µeff ∝ (x₀/x)^½ | corrected: "−12 % to +20 %" at x = 0.10 (05_methods.md, 06_synthesis.md); others agree |
| C-02, Rietveld x = 0.225 against EDX 0.18 | ≈10 % lower µeff | √(0.18/0.225) = 0.894, −10.6 % | | yes |
| D-05, Pauli term | 0.45×10⁻⁴ (1.4 eV⁻¹), 0.32×10⁻⁴ (1.0) | 0.453, 0.323; N = 1.8 gives 0.58 | µB²·N(EF)·N_A/eV | yes |
| D-05, estimate | ≈ −0.5×10⁻⁴; parent ≈ −0.4×10⁻⁴ | −0.8 + (2/3)·0.45 = −0.50; −0.8 + (2/3)·0.32 = −0.59; parent −0.8 + (2/3)·0.58 = −0.41; against +2.5 to +3.2×10⁻⁴ in Fig. 3(a), a gap of about 3×10⁻⁴ | | yes (N(EF) of the parent is the reviewer's assumption, as stated) |
| Table 2 µeff | Ni 2.03, 2.09, 2.03, 1.92; NiS6 2.41, 2.50, 2.40, 2.28 | 2.031, 2.094, 2.031, 1.918; 2.412, 2.496, 2.400, 2.278 | g√(S(S+1)), S = m/2, g = 2.2 | yes (Table 2 prints 2.10 and 2.04 for two Ni entries; rounding of m) |
| D-03, difference to measurement | Ni alone 17–20 % below; NiS6 within ≈5 %; g = 2.0 Ni only 1.85–1.90 | −16.7 to −19.8 %; −2.0 to −4.6 %; 1.85, 1.90 (1.74 at x = 1/2) | | yes |
| D-06, lattice parameters | all within 0.5 % | a: −0.41, −0.29, −0.29, −0.17/−0.37 %; c: −0.23, −0.12, −0.33, −0.44/−0.46 % | (calc − exp)/exp, Tables 1 and 2 | yes |
| E-03, distance to calculated moment | 1.1–2.3 (ab), 2.1–3.3 (c) standard errors | 1.07, 2.27; 2.07, 3.27 | (calc − 1.6 or 1.3)/0.3 | yes |
| B-02, per-Nb factors | 2.5, 3, 7 (x = 0.10, 0.16, 0.18) | 2.5, 3.0, 6.75 | χ per Ni × x / 0.32 | yes |
| Table 1 against Fig. 4(b), Fig. 4(a) at 300 K, Fig. 3 / A1 (re-read at 300 dpi) | x = 0.37 ≈ 1.22/1.21 (Table 1 1.13/1.09); x = 0.46 ≈ 0.78/0.66 (0.75/0.59); A1: anomaly ≈ 0.5×10⁻³ at ≈55 K, ZFC maximum ≈ 10 K after annealing | Fig. 4(b): x = 0.37 both points ≈ 1.22–1.25; x = 0.46 ab ≈ 0.78, c ≈ 0.66. Fig. 4(a) at 300 K: x = 0.46 ≈ 0.55×10⁻³, x = 0.37 ≈ 1.0×10⁻³, x = 0.33 ≈ 1.8×10⁻³. Fig. A1: spike ≈ 3.9 on ≈ 3.4–3.5 ×10⁻³ (≈ 0.5 above); annealed ZFC maximum ≈ 10 K, splitting below ≈ 15 K. Fig. 4(e): AFM shading extends past the 0.33 dashed line to the x = 0.37 point | | yes. Note: in Fig. A1 the annealed curve is also about 25 % higher at 150 K (≈ 1.65 against ≈ 1.3×10⁻³), a change away from the anomaly that the review's alternatives (composition, mass, surface) already cover. |

## 3. Quotations

Mechanical match (`build_claims.py --paper paper.txt`): 45 of 46 claim texts exact; E-05 not found. By hand against the PDF text (page 14): the line break "…as large as in 2H-" / "NbS2, and the Nb bands extend…" is the cause; the text is otherwise verbatim and located on p. 14. All claim locations sampled by page (B-07 p. 12/15, C-05 p. 13, E-05/E-06 p. 14, B-11 p. 16, F-01 p. 15, D-06 p. 9, B-02 p. 7) agree with the PDF pages.

All other double-quoted passages of 25 or more characters in phases 0–6 were matched against the paper and the local source texts after normalisation (hyphen breaks, dashes). The unmatched ones were checked by hand: they are fragments between mismatched quotation marks, two-column interleaving in the source PDFs, or the cases corrected below.

Not verbatim, corrected: (a) the C-007 quotation (grammar of the abstract); (b) in 01_checklist_and_references.md four paraphrases were set in quotation marks (P-27 "short-range order of ferromagnetic clusters", and three reference-triage descriptions); quotation marks removed; (c) the synthesis summary quoted "governed by order rather than by concentration" as if from the paper; replaced by the abstract's wording.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. Verdict, severity, confidence and tier of all 46 claims agree between block, `claims.json` and Appendix A (checked by script after the E-06 change; before it, E-06 was Major in all three). Headline-claim table: the ten headline claims match the registry and their verdicts (established / established in part). Issue headings: B-07, B-11 (I-3), B-10 (I-4), C-05, E-01 (I-1), E-08 (I-2) each appear in exactly one heading; E-06 was removed from the I-1 heading when it became Minor. Counts after the changes: 19 Partially Supported, 17 Supported, 8 Unsupported, 2 Cannot Evaluate; 6 Major, 23 Minor, 17 none (the synthesis states no counts that needed updating). The group E summary line is verdict counts only and is unchanged.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 (headline, Partially Supported) | The paper says the ordered samples are structurally long-range ordered [44], shows clear TN anomalies and ZFC–FC splitting, explains the x = 0.37 anomaly in Appendix A, and "long-range" is the standard reading of a sharp χ(T) cusp in a metal. | yes: χ alone, no structure/specific heat/neutron, x = 0.37 anomaly, x = 0.30, best-TN batch selection, [44] correlation lengths | none. Headline rule gives Major for a narrower form that stands | Sec. IV p. 12 and Appendix A p. 16 explain x = 0.37 only through one annealed crystal with no structure; Table 1 shows TN = 55(3) K at x = 0.37, outside the stated range |
| B-10 (headline, Partially Supported) | The authors call it "short-range ordered (SRO)" as a label, attribute it to Ni clusters "formed around Ni–Ni contacts", cite reentrant spin-glass and AFM plus spin-glass analogues [38], [40], and show field suppression (Fig. B1). | yes: the review states that freezing and blocked clusters are not separated; no ac χ, ageing, µSR | none (Major by the headline rule) | Sec. IV p. 15 itself lists spin-glass states in related materials; no measurement in the paper separates SRO from them |
| B-11 (Unsupported) | The paper says "supports the interpretation" and "presumably stems" (hedged); the comparison is on the same crystal before and after anneal, so composition and mass are controlled, and the annealed crystal looks like x = 0.46 and 0.57. | yes: structural claim from magnetic data only, alternatives (S loss, strain, surface, minority phase), single crystal, no structure or µeff after annealing | none | Appendix A p. 16 reports no diffraction, composition or mass after annealing; "destroyed" is a structural statement. Major stands because the x = 0.37 anomaly is the stated exception to the headline range of B-07 and this is the only explanation offered |
| C-05 (Partially Supported) | The text already says the 200–300 K window "leaves some freedom in how it is divided between Cmol and χ0" and only that the correlation "suggests" a transfer; partial transfer is all that is claimed. | yes, and more: the review shows with Table 1 that the weight is conserved only for x ≤ 0.18 (ratio 0.6–1.2) and not for x ≥ 0.37 (2.2–3.8), i.e. the total χ at 300 K really is lower (Fig. 4(a), factor 3.6), which the fit freedom does not explain | none. The paper's caveat is about fit freedom; it does not address non-conservation, and Sec. IV p. 13 uses the correlation to introduce "a reduced charge transfer" | Sec. IV p. 13; Table 1 and Fig. 4(a) |
| E-01 (headline, Partially Supported) | The abstract says "attributed", Sec. IV says "A natural way for this to happen", the paper states that ARPES across the series "would allow a direct test", and DFT shows concentration at fixed order does not reduce the moment. | yes: exclusion only; no calculation on disorder; x = 0.57 against the calculated stripe moment; size of the effect; alternatives not excluded | none (Major by the headline rule); wording "attributed" is already reflected as "Partially Supported" | Sec. IV p. 14, last sentence of the ARPES paragraph; Sec. V p. 15 ("published ARPES data favor this scenario") |
| E-06 (Unsupported, was Major) | Sec. IV p. 14 itself says that composition and TN of the NiNb3S6 crystals were not reported, contrasts them with a study "where crystal quality was well established", says "Published data already point in this direction" and that a systematic ARPES series "would allow a direct test". | partly: the review gives the cross-laboratory problem and the poor data, but the paper already states the gaps | severity lowered Major → Minor; verdict unchanged | Sec. IV p. 14 (quoted); the Abstract and E-01 do not rest on this comparison, so only the Sec. V sentence "published ARPES data favor this scenario" must be softened, a caveat after which the headline conclusions stand as the review already rated them in E-01 |
| E-08 (headline, Partially Supported) | The abstract says "governed ... rather than by the Ni concentration alone" and Sec. V softens to "to a large extent"; the paper shows that DFT at fixed order gives a concentration-independent Ni state and that the annealed x = 0.37 crystal changes behaviour at fixed x. | yes: order and concentration covary, annealing on one crystal without structure, other batches of x = 0.25 and 0.33 unreported, x = 0.57 moment below the DFT value | none (Major by the headline rule) | Sec. V p. 15; Fig. A1 and Table 1: no sample pair differs in order at fixed x with the structure measured |

Re-rating on the rubric's tests alone gave the same severities as in the blocks for all Major findings except E-06. Verdicts were not changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 rated Major although the paper states the limits of the ARPES comparison and no headline claim depends on it beyond E-01 | Severity Major → Minor, with a Phase 7 note | 03_scrutiny/group_E.md, 06_synthesis.md (issue heading I-1, Appendix A, minor points), claims.json | E-06 | no (severity only) |
| 2 | C-007 quotation worded "does not have" | "gives quantitative results that 'do not have sufficient accuracy ...'" | group_A.md (A-01), 05_methods.md; citations.json status corrected | A-01 | no |
| 3 | B-07 attributed to C-008 "helical order by neutron diffraction", beyond the web-search summary read; B-06 gave 84 K as if from an opened source | Both reworded as unverified | group_B.md | B-06, B-07 | no |
| 4 | Synthesis I-1: the "poor quality" remark of [67] applied to "the relevant spectra" | Specific: Fe and Ni EDCs, with the source's words; added "Minor" note on E-06 | 06_synthesis.md | I-1, E-06 | no |
| 5 | µeff² ∝ 1/x sensitivity given as ±12 % at x = 0.10 | −12 % to +20 % | 05_methods.md, 06_synthesis.md | C-01, C-02 (text only) | no |
| 6 | Paraphrases set in quotation marks (synthesis summary; Phase 1 table and P-27) | Exact quotation or quotation marks removed | 06_synthesis.md, 01_checklist_and_references.md | none | no |
| 7 | Refs. [20], [42], [60], [64] were cited in phases 1–6 but had no citation entry; C-012 abstract had been read | C-016 to C-019 added; C-012 access set to abstract; Appendix B and C updated | citations.json, 06_synthesis.md | F-01, F-04, D-04, E-04, B-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the "does not have sufficient accuracy" wording, of "by neutron diffraction" for C-008, or of "relevant spectra" for [67].

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (An et al.: TN = 84 K, ordered moment 1.05 µB, DFT without U; D-04 Cannot Evaluate, part of F-01); C-009 (Hu et al.: Fe moments 4.77 and 1.76 µB; F-03 Cannot Evaluate); C-010 (F-04); C-011 to C-015 (benchmarks for standard practice in B-06, B-10, D-05 and the checklist; judgement marked unverified); C-016 to C-019 (TN comparison values of Refs. [20] and [42], form-factor and Kondo references; F-01, D-04, E-04). No Critical severity or Contradicted verdict exists in the review, and none rests on an unverified source. The Major findings rest on the paper itself and on opened sources C-001, C-002, C-003, C-004 and C-006, which were checked against their text.

Items for the person who started the review: none reported by `validate_review.py` for run.json (see its final line in the report).
