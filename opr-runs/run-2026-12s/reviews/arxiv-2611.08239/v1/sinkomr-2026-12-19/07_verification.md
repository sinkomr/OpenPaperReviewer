# Verification log

Done in a fresh context: yes
Web access: yes

Scope note: this phase read only the skill folder, the review folder and the paper and work folder (including the fetched texts of [3] and [10] and the page and figure images). Records were checked with `verify_citations.py` (Crossref, arXiv API) and by a few direct Crossref and arXiv API queries (host access worked; no other host was tried). The recomputations are in `/tmp` scratch scripts, not in the review folder; each calculation is shown below.

## 1. Sources

Mechanical record check (`verify_citations.py`, run on the draft table first): 13 matches, 1 mismatch (C-006), 1 no identifier (C-013), 2 not found (C-012, C-014). After the corrections below, a second run gives 15 matches, 1 no identifier, 1 not found.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Bekaert et al., PRB 94, 144506 (2016) [10] | full_text (re-opened) | error | other (the review misdescribed what [10] compared with) | The review said [10]'s Fig. 7 compares its calculated Hc(T) with "the same data" as [3]. [10] compares it with its Ref. 19 = Singh et al., PRB 82, 144532 (2010) = the paper's [4] (single crystals; about 120 Oe at T/Tc = 0.5, measured on the figure), not with the polycrystal data of [3] (Hc2 about 420 Oe at 0.5 K). Patched in B-05, F-01, the synthesis (I-1, section 6), ref_10.md and the C-002 note. κ, ξ, λL, vF and the "imaging" sentence were all correct. |
| C-014 | Mehta et al., PRB 113, 134529 (2026) [8] | metadata | error | other (wrongly reported "no Crossref record") | The draft built a DOI from the citation and found nothing. Crossref has the record under 10.1103/l3bd-c4my ("Topology driven magnetic memory of OsB2 surface states", authors match the paper's list). Identifier, reference and access corrected; status stays unverified (record only). Statements "no Crossref record for [8]" removed (synthesis sections 4, 6, App. B, C; 01_checklist; citations.json). |
| C-006 | Gupta et al., arXiv:2604.11047 | abstract | error (record) | other (reference text lacked the year and authors; the script flagged a year mismatch) | Reference rewritten with the five authors and "(2026)"; the arXiv record lists journal reference PRB 109, 134507 (2024) for an April 2026 posting, which is stated in the note and used for nothing. Status confirmed (abstract quotation verified). |
| C-012 | Gao, Wang, Chen, PRB 113, 075115 (2026) [13] | none | could not open | – | Crossref has no record for the DOI built from the citation and four author/subject searches found no match. Because [8] showed that a built DOI can fail for a real paper, the note now says non-existence is not shown. Stays unverified. |
| C-013 | Bekaert et al., Univ. Antwerp report (2015) [11] | none | could not open | – | No identifier; unverified. |

Valid (record, and quotation checked against the opened text or abstract): C-001, C-003, C-005, C-009 (4 sources). C-002 valid after the patch above. Opened only to record level and unverified, as recorded: C-004, C-007, C-008, C-010, C-011, C-015, C-016, C-017, plus C-012, C-013 and C-014.

Quotations in `citations.json` (C-001, C-002, C-003, C-005, C-006, C-009) were matched against the opened text or the arXiv API abstract: all verbatim and at most 28 words.

**C-001 (arXiv cond-mat/0612605v3) re-opened; the numbers the review attributes to it:**

| Item | In the review | In the source | OK |
|---|---|---|---|
| λ(0) | 0.38 µm | "λ(0) = 0.38(2) µm" (unannealed); 0.30–0.40 µm annealed | yes |
| BCS Hc(0) | 270 G | "Hc(0) = 270 G" (unannealed, with Δ(0)/kBTc = 1.90); 190 G annealed | yes; but the review paired 270 G with the annealed 330 Oe (see Corrections) |
| Hc2 | about 420 Oe (0.5 K), 330 Oe (1 K) | abstract: Hc2(0.5 K) ∼ 420 Oe unannealed, Hc2(1 K) ∼ 330 Oe annealed (text: 420 and 335 G) | yes |
| Slope near Tc | about −200 Oe/K | "∼ −200 Oe/K" unannealed, "∼ −180 Oe/K" annealed | yes |
| ΔC/γTc | 0.94 and 1.38 | "∆C/γTc = 0.94"; "∆C/γTc = 1.38" | yes (paper's 1.32 is not in [3]; the review says so) |
| κ | κ ≥ 1.08–1.2; 2.0–2.6 annealed; κ ∼ 1–2 | "κ(0) ≥ 1.08", "κ(0) ≥ 1.2", "κ(0) = 1.99 and 2.6", abstract "κ ∼ 1–2" | yes |
| Other | M(H) "suggestive of Type-I superconductivity with demagnetization effects"; "lower temperatures are required to see if this is a first order transition"; polycrystalline results "may need revision when single crystal measurements become available" | all present | yes |

I also reproduced [3]'s two BCS Hc(0) values from its own inputs (Hc² /8π = N(εF)Δ²/4 with N(εF) = 1.63 and 0.88 states/eV f.u., Δ = 5.6 and 5.2 × 10^-16 erg, V = 27.4 Å3): 271 G and 185 G against 270 G and 190 G stated.

**C-002 (arXiv 1610.00929v1) re-opened:** κ = λL/ξ = 0.12, ξ(0) = 229 nm, λL(0) = 27 nm, "6.5 · 10^5 m/s and 3.7 · 10^5 m/s", weighted vF = 4.7 · 10^5 m/s: all as stated in the review. ξ(0) is from ħvF/(4πTc)·√(7ζ(3)/3): this gives 228 nm for vF = 4.7 × 10^5 m/s and Tc = 2.1 K, so the review is right that it is not Eq. (1) of the paper. Sentence on imaging: "For direct experimental proof, imaging of the intermediate state of OsB2 should be performed" (correctly quoted). Single κ and single ξ, not the paper's ranges: correct.

## 2. Numbers

Readings from figures were repeated on the 300 dpi crops (Fig. 1 axis calibration from tick pixels: 2225 px/K, 74.6 px per 10^-3 cm³/g; Fig. 3 points read by eye and edges taken where the curve crosses the mid-level between normal and plateau).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, Eq. (1) | ξ0 = 244 and 597 nm | 244 and 597 nm | ħvF/(πΔ), Δ = 1.764 kB·2.1 K; vF = 3.71 and 9.1 × 10^5 m/s | yes |
| B-04 | quoted 133–315 nm implies Δ/kBTc ≈ 3.2–3.3 | 3.23 and 3.34 | ħvF/(π ξ0 kB Tc); with Δ/kBTc = 1.90 [3] the values are 226 and 555 nm | yes |
| B-04 | implied λ 13–76 nm | 13–76 nm | 0.10 × 133, 0.24 × 315 | yes |
| B-05/I-1(a) | λ(0) 14 times the calculated one | 14.1 | 380 nm / 27 nm | yes |
| I-1(b), F-01 | κ ≈ 0.9–1.1 if 330–420 Oe is Hc2 and Hc = 270 G | 1.10 (420/270) and 1.25 (335/190); the pairing 330/270 gives 0.86 | κ = Hc2/(√2 Hc) | **no**: mispaired; replaced by 1.1 and 1.25 as [3] itself states |
| I-1(b) | parabolic Hc(0) ≈ 200 Oe | 194 Oe (44 Oe at 1.834 K) and 204 Oe (33 Oe at 1.910 K) | Hc/(1 − (T/2.086)²) | yes |
| C-03 / synthesis | Hc slope −160 to −200 Oe/K from Fig. 1; Hc(2.00 K) 19, Hc(1.90 K) 35 Oe | slope −136 Oe/K (finite-field peaks 14–44 Oe at 2.055, 2.022, 1.981, 1.910, 1.834 K), −159 if the zero-field point is included; Hc(2.00) 19–21, Hc(1.90) 35 Oe | linear fits | partly: slope overstated (−200 is [3]'s); corrected to −136 to −160 |
| C-02 | peaks +1.2, +1.3, +1.2, +0.8, +0.7 × 10^-3 cm³/g; 11–21% of 6.3 | envelope readings 1.33, 1.43, 1.26, 0.92, 0.83 (thick line adds about 0.1) | pixel envelope | yes |
| C-03 | peak width 0.02–0.04 K | FWHM 0.013 K; base 0.03–0.04 K | pixel envelope | wording refined |
| A-03 / C-03 | N ≲ 0.05 (0.02) from the screening amplitude | density 12.84 g/cm³ (M = 211.85, V = 27.4 Å3 from recalled a, b, c); 1 − N = 1/(4πρχ) = 0.984, so N = 0.016; but density 11.5 or 14.0 gives N = −0.10 or +0.10; stated dimensions (3 mm × 0.4 mm plate, in-plane field, oblate ellipsoid, c/a = 0.133) give N = 0.09 (0.82 along c) | see text | **no**: N ≲ 0.05 is not secure; N ≈ 0.1 from geometry. Corrected |
| C-03 | ideal IS: window 3 mK, peak 200 times larger | N = 0.013: 2.8 mK, peak 0.48 cm³/g (400×). N = 0.1: 21 mK, 0.062 cm³/g (50×). Area ∫χ′dT = Hc/(4πρ\|dHc/dT\|), independent of N: 6.2 × 10^-4 (14 Oe) to 1.95 × 10^-3 (44 Oe) cm³ K/g against 1.9 × 10^-5 to 1.3 × 10^-5 observed (pixel areas × 0.85 for line width): ratio 33, 39, 65, 123, 153 | ρ = 12.84, slope 140 Oe/K | the conclusion (observed response far below the ideal) holds, with N ≈ 0.1: window 20 mK, peak 50×, area 30–150×. Revised |
| D-04 | L ≈ 1 mJ/mol (0.8–1.3) | 1.16 (1.9 K, 31 Oe, 150 Oe/K), 1.10 (142 Oe/K), 0.67–0.76 (2.0 K, 17 Oe), 1.31 (35 Oe) | L = T Vm Hc\|Hc′\|/4π, Vm = 16.50 cm³/mol | range widened to 0.7–1.3 |
| D-04 | excess area of the 20 Oe peak 0.2–0.4 mJ/mol | about 0.2 (net of the zero-field curve), larger if the normal-state line is the baseline | trapezoid on 9 points read from Fig. 2a | roughly (baseline-dependent; stated as read) |
| D-04 | in-field/zero-field jump ratio 1.5 and 1.7; κ ≈ 1.06 and 0.98 (0.9–1.3 for ±20%) | ratio 1.47, 1.72; κ 1.06, 0.98; ±20%: 0.97–1.29 and 0.91–1.11 | R = (T/Tc)·2κ²/(βA(2κ²−1)), βA = 1.16, T/Tc = 0.95; (11.0 − 4.4)/(9.2 − 4.7) and (16.6 − 4.4)/(11.3 − 4.2) | yes (formula recalled, not opened) |
| D-04 | absolute jump 5–9 mJ/mol K at 176–200 Oe/K, observed 6.6 | 5.3–9.1 for κ = 1.0–1.08 at 176–200; 3.6–5.1 at 136–150 Oe/K (the paper's own lines); observed 6.6 (Xtal1), 12.2 (Xtal2) | ΔC = (T/4π)(dHc2/dT)² Vm/(βA(2κ²−1)) | agrees only for [3]'s slope and for Xtal1; text now says so |
| D-02 | ΔC/γTc 1.1 (Xtal1), 1.8 (Xtal2) with γ = 1.90 | 4.5/(1.90 × 2.1) = 1.13; 7.1/3.99 = 1.78 | | yes |
| E-01/E-02 | 2.00 K windows −14 to +9.5 (up), −24.5 to +4 (down); 1.90 K −29 to +24, −38 to +16.5 | −13.7 to +9.5, −23.8 to +3.6; −28.2 to +23.6, −37.7 to +15.9 | edge = crossing of the mid-level (3.8 and 8.5; 3.7 and 7.9 mJ/mol K) | yes within ±2 Oe |
| E-02 | widths 23.5, 28.5; 53, 54.5 ("equal") | 23.2, 27.3; 51.8, 53.6 | | widths differ by up to 4 ± 3 Oe: "equal" softened to "similar" |
| E-02 | centre shifts 8.0 and 8.3 Oe; mean centres −6.3, −6.7 Oe | centres −2.1 and −10.1 (shift 8.0); −2.3 and −10.9 (8.6); means −6.1 and −6.6 | | yes |
| E-01 | up/down edges differ by 8 Oe "at every edge" | edge shifts 10.1 and 5.9 Oe (2.00 K), 9.5 and 7.7 (1.90 K) | | softened (6–10 Oe at single edges) |
| E-02 | Hc ≈ 17 and 31 Oe; supercooled edges 10.5, 5.5 and 9, 7.5 Oe short | SC→N edges only: H0 = −7.1, Hc = 16.6 (2.00 K); H0 = −7.0, Hc = 30.7 (1.90 K); shortfalls 10.1, 5.9 and 9.5, 7.7 | H0 = (up high edge + down low edge)/2 | yes; the two shortfalls differ by 4 Oe against ±3, so "more than the reading uncertainty" was changed to "comparable" |
| E-02 / I-4 | Fig. 1 zero-field Tc 0.06 K below the finite-field line, "about 4–5 Oe (±3)" | line reaches H = 0 at 2.154 K, 0.068 K above Tc(0) = 2.086 K; 0.068 × 136 = 9.3 Oe, and the five points sit 8.8–9.8 Oe off the line through (2.086 K, 0) | | **no**: about 9 Oe, with the opposite sign to Fig. 3 (true = nominal − 9 in Fig. 1; true = nominal + 7 in Fig. 3). Corrected, and "consistent offset" removed |
| New check (E-02) | – | Hc(2.00 K) anchored at Tc(0) with the Fig. 1 slope: 136 × 0.086 = 11.7 Oe, which equals the half-widths of a pure offset (11.6 and 13.7); with the slope of [3] (180–200 Oe/K): 15.5–17 Oe, which equals the supercooling reading (16.6). At 1.90 K: 25 against 26.4, and 34–37 against 30.7 | | supports "cannot be told apart" |
| Synthesis §4 | normal C in Fig. 3 about 15% below Fig. 2 | 3.8 against 4.4–4.5 near 2 K: 14–16% | | yes |
| Synthesis §2 | ΔC/γTc, peaks 20% and 45% above the zero-field maximum | 11.0/9.2 = 1.20; 16.6/11.3 = 1.47 (15.9/11.3 = 1.41) | | yes |

Extra check, not relied on in the review: for a weakly pinned κ ≈ 1 mixed state the recalled Ginzburg–Landau slope at Hc2 gives χ′ ≈ 1/(4πβA(2κ²−1)ρ) ≈ 5 × 10^-3 cm³/g, about four times the observed peak, against fifty times for the ideal intermediate state. This is a recalled formula and is kept out of the review; it points the same way as I-2.

## 3. Quotations

- `build_claims.py` matched the 28 claim texts against `paper_raw.txt`: 23 exact, 1 words-only, 4 not found. The 4 not found (B-01, B-03, E-01, F-02) were checked by hand against `paper.txt` (layout text keeps line-end hyphens): the differences are the hyphens dropped at line ends in `paper_raw.txt` ("electron-phonon-mediated", "multi-sheet", "normal-superconducting" twice); the claim texts are verbatim. The words-only match (D-04) is "(C/T )" with a space from the italic T; verbatim. All 28 claim texts and their locations are therefore correct.
- Every double-quoted passage in 00_extraction.md, 01, 02, 03_scrutiny, 04_references, 05 and 06 was matched mechanically against the paper, [3], [10] and the arXiv abstracts, ignoring spaces and hyphens. Three were not verbatim and were corrected: the heading of C-03 in group_C.md ("signals the intermediate state", paper: "signaling the intermediate state"); the D-01 check ("≈ 2.1 K, consistent with [3, 4]", paper: "Tc ≈ 2.1 K consistent with previous reports [3, 4]"); and the Phase 0 note that shortened the XRD sentence inside quotation marks. The rest not matched are record titles with en-dashes or MathML, the [10] sentence with a "√" inserted by the extraction, and quotation pairs that straddle prose; each was checked by eye.
- Quotations from [3] ("suggestive of Type-I superconductivity with demagnetization effects", "needs to be addressed in future work", the first-order sentence) and from [10] ("deeply in the type-I regime", "direct experimental proof", the "few notable exceptions such as YbSb2, TaSi2" sentence) are verbatim.
- Not matched mechanically and not checked further: none that belong to a Major finding.

## 4. Consistency

- Verdict, severity, confidence, tier and headline flag of all 28 claims were compared between the scrutiny blocks (through `claims.json`, rebuilt from them after each correction) and the Appendix A table of 06_synthesis.md: 0 mismatches after the corrections. The seven headline claims in claims.json agree with the registry and with section 9.
- The Major issue headings of section 3.2 (I-1: F-01, F-02, F-03, F-05; I-2: C-03; I-3: D-04, D-05; I-4: E-02, E-03) list exactly the nine claims with severity Major; B-05 had been listed under I-1 and was moved to section 4 with its severity (see Corrections 9).
- Counts after the corrections: 12 Supported, 14 Partially Supported, 2 Unsupported; 9 Major, 7 Minor, 0 Critical (Appendix A updated).
- `blocked_by` was set on F-01 and F-06, although each also fails on its own evidence (F-01: no κ, M(H) or imaging; F-06: PdTe2 contested, YbSb2 original not cited). The template reserves `blocked_by` for claims that fail only because a claim they depend on fails, so it was removed from both; their `depends_on` is unchanged.

## 5. Defence pass

Severity re-rated on the rubric's tests alone; the rule that a headline claim judged Partially Supported is Major was kept.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major, headline) | "A positive χ′ peak at the top of each transition is the defining DPE of the intermediate state (Sec. III A); the field was in the plane to keep N small; the peak sits at Tc(H) at five fields." A reduced amplitude is expected from slow or pinned domains, and the 0.013 K width is what N ≈ 0.1 gives (20 mK). | Partly. The review compared amplitude and window with the ideal IS but used N ≲ 0.05 (3 mK, 200×), which the authors could dispute. | Answered with evidence: with N ≈ 0.1 the width agrees but the amplitude is 50× too small and the N-independent area 30–150× too small, rising with field while the observed area falls; the κ ≈ 1 mixed-state alternative is named. Severity stays Major (a narrower "positive χ′ peak" stands; the headline says "signaling the intermediate state"). | Sec. III A, p. 2, first paragraph and "To minimize demagnetization effects…"; Fig. 1 |
| D-04 (Major, headline) | "The caption says the jump becomes a sharp peak above the zero-field amplitude on two crystals; in a relaxation measurement a first-order transition shows as a finite sharp peak, so 'divergent' is a figure of speech." | Yes (I-3): no latent heat extracted, area 0.2 against 1 mJ/mol expected; shape asymmetric. | Answered with evidence; one overstatement removed (the κ ≈ 1 absolute jump matches only for the slope of [3] and only for Xtal1: now stated; the ratio match stands). Major kept. | Fig. 2 caption and Sec. III B, p. 2–3 ("sharp, divergent peak exceeding the zero-field amplitude") |
| D-05 (Major, Unsupported) | "Zero-field second-order, finite-field first-order with latent heat is textbook for Type I (Sec. III B, first paragraph); the peaks exceed the zero-field jump." | Yes: no latent heat is extracted; the calculated L (about 1 mJ/mol) exceeds the excess area read from the peak. The finding bears on F-03 (headline), so Major (a headline claim must be narrowed). | none | Sec. III B, p. 2: "This behaviour … confirms the latent heat absorption" |
| E-02 (Major, headline) | "We wrote 'indicative of', not 'proves'; at two temperatures the shift is 8 Oe, much larger than the point spacing; the same size at 2.00 and 1.90 K." Also: the supercooled-edge decomposition (Hc = 16.6, 30.7 Oe) agrees with Fig. 1's Hc (19–21, 35 Oe). | Yes in I-4, but the review said "equal widths" and "exactly as seen" and quoted a Fig. 1 offset of 4–5 Oe of the same sign. | Answered with evidence, and the overstatements were removed: widths 23 and 27 (±3) are similar, not equal; the Fig. 1 offset is about 9 Oe with the opposite sign; the Fig. 1 slope anchored at Tc(0) gives Hc(2.00 K) = 11.7 Oe, which equals the half-widths of a pure offset, while the slope of [3] gives 15.5–17 Oe, which equals the supercooling decomposition: the data cannot decide. The hedge "indicative" does not repair the missing field zero for a headline hallmark. Major kept. | Abstract (iii); Sec. III C; Fig. 3 caption |
| E-03 (Major) | "The sentence is a restatement of Fig. 3; only the traversal wording is loose." | Yes (E-02; the traversal named is the opposite of E-04's). | none. The wrong-way traversal alone would be Cosmetic, but the word "confirms" carries the supercooling claim that feeds F-03 (headline), so Major stands. | Sec. III C, p. 2: "confirms the presence of supercooling during the superconducting-to-normal phase boundary traversal" |
| F-01 (Major, headline) | "[10], which we cite, finds κ = 0.12 and shows that the single-crystal critical field follows the Type-I Hc(T) (Hc2 ≪ Hc); the Type-II reading of [3] used polycrystals and an isotropic analysis, which [3] itself says may need revision. The paper's own three signatures agree with it." | Not fully: the draft wrote that [10] compared with the data of [3] and put the weight on [3]'s κ ≥ 1.08 against a mispaired field. | Answered with evidence and corrected: [10] compares with single-crystal data of [4] (not [3]); [3]'s κ values are stated per sample; the review now says single-crystal data lie below [3]'s. The finding stands: Figs. 1–3 give no κ, no Hc(0), no M(H) and no direct test, and the three signatures do not separate Type I from κ ≈ 1; [10] states imaging is the direct proof. "Establishing" does not stand; the narrower "consistent with Type I" does, so Major (rubric). | Abstract; Introduction last paragraph; Sec. IV ("strongly suggest"); [10] Sec. VI |
| F-02 (Major, headline) | "Three independent probes agree on Tc(H) and all point to Type I." | Yes: they read the same low-field transition and each is also produced by κ ≈ 1 (I-2 to I-4); the slope in the text was corrected to −140 to −160 Oe/K. | none (Major kept; "strong" is not shown) | Sec. IV, p. 2, first sentence |
| F-03 (Major, headline) | "DPE, peaks and hysteresis each indicate an intermediate state and a first-order transition." | Yes (depends on C-03, D-05, E-03; no imaging, no latent heat). | none | Sec. IV, p. 2, second sentence |
| F-05 (Major, headline) | "We wrote 'strongly suggest', which is hedged, and [10] gives theory pointing the same way." | Partly. The draft said the data "equally" favour κ ≈ 1 Type II, which overstated what is known after the [10]/[4] correction. | Answered with evidence: reworded to say the measurements do not themselves separate the two, and the preference for Type I rests on the calculation of [10], which they do not test. Verdict Partially Supported, so Major by the rubric rule; no change. | Sec. IV, p. 2, last sentence; [10] Sec. VI |
| B-05 (was Major) | "The sentence says 'theoretical estimates' and [10] gives κ = 0.12, 'deeply in the type-I regime'; the Introduction already says the earlier classification was κ ≈ 1–2 [3–5] and that anomalies prompted a re-examination." | No: the draft wrote that the text "does not mention measured values". | **Severity lowered, Major to Minor** (verdict stays Partially Supported). The sentence is about calculations, which [10] supports; the missing measured λ(0) is a caveat after which the sentence stands as written, and its weight on the headline is carried by F-01. | Introduction, p. 1, paragraph 1 ("historically assigned … κ ≈ 1–2 [3–5]. Despite this Type-II classification, several experimental anomalies … prompted a re-examination") and "These theoretical estimates … place OsB2 deep inside the Type-I regime" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [10]'s comparison of Hc(T) was said to use the data of [3]; it uses Ref. 19 = the paper's [4] (single crystals, about 120 Oe at T/Tc = 0.5) | Reworded; the contrast between the two data sets is stated | 03_scrutiny/group_B.md, group_F.md; 04_references/ref_10.md, ref_3.md; 06_synthesis.md (summary, I-1, section 6); citations.json (C-002 note) | B-05, F-01 | no |
| 2 | Values from [3] paired wrongly (330–420 Oe with 270 G); κ ≈ 0.9–1.1 | Paired per sample (420 with 270, 335 with 190); κ ≈ 1.1 and 1.25, as [3] gives | group_B.md, group_F.md; 06_synthesis.md | B-05, F-01 | no |
| 3 | [8] reported as having no Crossref record | Record found (DOI 10.1103/l3bd-c4my); C-014 corrected; still unverified | citations.json; 06_synthesis.md (sections 4, 6, App. B, C); 01_checklist_and_references.md | none (background) | no |
| 4 | C-006 reference lacked authors and year | Reference rewritten; record now matches | citations.json | F-04, F-06 | no |
| 5 | N ≲ 0.05 from the screening amplitude, and a peak 200 times too small at 3 mK | N ≈ 0.1 from the dimensions (amplitude cannot fix it better than ±0.1); window 20 mK, peak 50×, N-independent area 30–150× | group_A.md (A-03), group_C.md (C-03); 05_methods.md; 06_synthesis.md (section 2, I-2, App. C) | A-03, C-03 | no |
| 6 | Fig. 1 offset "4–5 Oe, consistent" with Fig. 3 | About 9 Oe, opposite sign; run-dependent | group_E.md (E-02); 05_methods.md (Topic 2); 06_synthesis.md (I-4) | E-02, E-03 | no |
| 7 | Slope −160 to −200 Oe/K attributed to Fig. 1 | −136 to −160 Oe/K | group_C.md, group_F.md; 06_synthesis.md | C-03, F-02 | no |
| 8 | "Equal widths", "exactly as seen", "8 Oe at every edge", "more than the reading uncertainty" | Softened to the readings and their uncertainties | group_E.md; 06_synthesis.md (I-4) | E-01, E-02 | no |
| 9 | B-05 rated Major although its sentence is about calculations and the Introduction already gives the earlier κ ≈ 1–2 | Severity Minor; moved from I-1 to section 4; counts 9 Major, 7 Minor | group_B.md; 06_synthesis.md (I-1 heading, section 4, App. A, counts) | B-05 | severity only |
| 10 | κ ≈ 1 absolute-jump comparison used the slope of [3] only; L range 0.8–1.3 | Both slopes given (5–9 against 3.6–5.1 mJ/mol K; Xtal2 not reproduced); L 0.7–1.3; summaries say "peak-to-jump ratio" | group_D.md (D-04, D-05); 06_synthesis.md (I-3) | D-04, D-05 | no |
| 11 | "the same group's earlier work" (a statement about people) | "the earlier polycrystal work [3]" | 06_synthesis.md | none | no |
| 12 | `blocked_by` on F-01 and F-06 although each also fails on its own evidence | Removed; `depends_on` kept | group_F.md; claims.json (rebuilt) | F-01, F-06 | no |
| 13 | Three quotations not verbatim | Corrected to the paper's words | group_C.md, group_D.md, 00_extraction.md | C-03, D-01 | no |
| 14 | Phase 1 note that [9] was not checked, and [13] "no record" wording | Updated to the later results | 01_checklist_and_references.md; 02_claims_registry.md | none | no |

Final sweep: after corrections, a search of every phase file (00 to 06, 03_scrutiny, 04_references) for "same data", "critical fields of [3]", "330–420", "0.9–1.1", "N ≲ 0.05", "4–5 Oe", "no Crossref record" for [8] and "B-05 (Major)" found no remaining use of a source or statement marked as an error. `claims.json` was rebuilt from the corrected blocks and `citations.json` was rewritten.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them (none of the Major findings rests on these alone; each rests on the paper's own data and on [3] and [10], which were opened):
- [4] (C-008, record only): the upper Fermi velocity 9.1 × 10^7 cm/s (B-03), the ranges in B-04, the earlier classification (B-01), and the single-crystal critical-field data that [10] plots from it (I-1).
- [11] (C-013, not reachable): the ξ0 and κ ranges (B-04) and the Fermi-velocity range (B-03).
- [14] (C-007, record only): the DPE statement (C-04, Low confidence).
- [12] (C-004, record only), [13] (C-012, not found): the PdTe2 and YbSb2 analogues (F-04, F-06).
- [5], [6], [8], [1], [2], [7] (C-010, C-011, C-014, C-015, C-016, C-017, record only): background statements.
- Recalled and not opened: the Ginzburg–Landau jump at Hc2 (D-04), the remanent field of a superconducting magnet (E-02), the lattice parameters behind the molar volume and density (A-03, C-03, D-04). Confirmed: [3] and [10] (arXiv versions) at full text; Zhao et al., D. Singh et al., Gupta et al. (PdTe2) and Gupta et al. (RuB2, the paper's [9]) at abstract level.

Record-keeping items left for the person who ran Phases 0 to 6: `run.json` `models[].phases` does not list phase 7, and `review.citation_verification` ("partial") agrees with the final table.
