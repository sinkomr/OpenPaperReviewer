# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review, but not the reasoning that produced them)
Web access: yes (arxiv.org, export.arxiv.org and api.crossref.org reachable; doi.org redirects to the American Physical Society were refused with HTTP 403; no other host was tried)

Mechanical checks run first: `verify_citations.py` on `citations.json` (first run: 11 records match, 3 have no identifier; after the additions in section 6: 24 match, 3 have no identifier) and `build_claims.py <folder> --paper paper_raw.txt --write` (34 of 34 claim texts found exactly in the paper text; 0 problems; `claims.json` rebuilt after the changes below, not retyped).

## 1. Sources

Sources whose result is error or could not open. No source was found to be misattributed, unsupported or nonexistent.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Ebner and Punyanitya, Phys. Rev. A 19, 856 (1979), paper ref. [29] (source of a_s = 0.38 Å) | metadata (record matches by Crossref; doi.org to APS refused, HTTP 403) | could not open | none | D-09 stays Cannot Evaluate, Low; no negative statement on [29] |
| C-010 | OSTI record 6314781 (gas-phase e-Ne scattering length, about 0.22 a0) | none (seen only as a search summary in the review; not retried, host is on the refused list) | could not open | none | stays unverified; used only as a sensitivity in D-09, D-04, D-06, never as a basis for a verdict |
| C-013 | Troyanovskii and Khaikin, Sov. Phys. JETP 54, 214 (1981), ref. [7] | none (no DOI; a Crossref bibliographic search found no matching record) | could not open | none | stays unverified; F-01 and D-05 are marked accordingly |
| C-014 | NIST WebBook species page, ref. [30] | none (host refused by the network policy; not retried) | could not open | none | stays unverified; D-10 is Minor, Low |

Opened in full in this run and re-checked:

- C-001, Zhou et al., arXiv:2106.10326v3 (Nature 605, 46): the recorded quotation is verbatim ("the electron's z-motion has a ground-state energy Ez0 = −15.8 meV", Electronic structure section). The same page gives U ≈ 0.7 eV, ε = 1.244, "Pt = 0.43 bar" and "∼ 10^4 cm² V⁻¹ s⁻¹ high mobility" for earlier work on solid neon (that is 1 m²/Vs). These are the uses the review makes of it (F-01 as a secondary report, F-02 within 8% of 17 meV, D-04, D-05, D-09, D-10, E-01). It is not the source the paper cites for 17 meV ([4], [5]), and the review says so.
- C-002, Matkovic et al., arXiv:2510.21029 (v2): the recorded quotation is verbatim ("introducing a post-deposition anneal at 12 K for one hour improves the film homogeneity", abstract) and the film-thickness spread (63 ± 85 nm before, 28 ± 3 nm after annealing, Fig. 4) is as the F-03 block states. It supports F-03 for thin neon films only, as written.
- C-015, Dizdar et al., arXiv:2610.24167: opened in full (it was named in Phases 1 and 2 as opened, but had no entry in the citations table). The record matches ([12] of the paper). Background only; no claim rests on it.

Record checks (identifier lookup through Crossref or the arXiv API) all match for C-001 to C-009, C-011, C-012 and C-015 to C-027. The mismatches the review reports were reconfirmed in Crossref: [8] is PRL 132, article 250603 (the paper prints 025603); [35] is by Classen, Eschenröder and Weiss, PRB 52, 11475 (the paper prints "Classe"); [33] is J. Low Temp. Phys. 85, 423 (the paper prints volume 83); [27] is Harris-Lowe (the paper prints "Harris-Lower"). These records give titles and authors only, so the access level for every one of them is `metadata` and the status is `unverified`.

Valid (opened and confirmed): C-001, C-002, C-015 (3 sources). Record only, status unverified: C-003 to C-009, C-011, C-012, C-016 to C-027 (21 sources). Not reached: C-010, C-013, C-014 (3 sources).

## 2. Numbers

All run with `python3 -I` (script kept at `/root/opr-work/S0141/scr7/calc7.py`). Constants: e = 1.602177e-19 C, eps0 = 8.854188e-12 F/m, kB = 1.380649e-23 J/K, hbar = 1.054572e-34 J s, a0 = 0.529177 Å; omega = 2π × 750 kHz, C = 0.42 pF, so omega C = 1.979e-6 S.

Values the Major findings rest on:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05; I-1 | C = 0.420 pF; V0 = 255 µV | 0.4202 pF; 255.05 µV | 0.214 × 1.178 × 1.667; 10 mV × 10 × 0.42 pF / 164.674 pF | yes |
| C-01; I-1 | lumped Vy = −97 µV at Vx = 45 µV | −97.2 µV | x = sqrt(255/45 − 1) = 2.161; Vy = −V0 x/(1 + x²) = −255 × 2.161/5.668 | yes |
| C-01 | with V0 = 45 µV the model still predicts \|Vy\| up to 22 µV | 22.5 µV | maximum of V0 x/(1 + x²) = V0/2 | yes |
| D-01; I-1 | in-phase R = 1.09 MΩ; phase-based R = 56 kΩ at Vx = 45, Vy = −5 µV | 1.092 MΩ; 56.1 kΩ (ratio 19.4) | 2.161/1.979e-6; (5/45)/1.979e-6 | yes |
| D-01; I-1 | at 20 K (R = 14 MΩ) the model gives Vx = 0.33 µV, Vy = −9.2 µV | 0.332 µV; −9.19 µV | x = 1.979e-6 × 14e6 = 27.7; Vx = 255/(1 + 767.8); Vy = −255 × 27.7/768.8 | yes |
| D-01 | phase-based R at 20 K "20 to 50 times" below the in-phase value | 0.05 to 0.77 MΩ against 14 MΩ (ratio 18 and above) for Vy/Vx of 0.1 to 1.5 | (Vy/Vx)/1.979e-6, with Vy = 0.1 to 0.5 µV and Vx = 0.33 to 1 µV read off Fig. 4 (below) | partly: a lower bound of about 20, not a band; wording changed to "at least about 20 times" |
| D-04; I-3 | mobility 94.5 m²/Vs; "equals slope/Rs" | 94.45; slope/Rs = 1.124e8/1.18e6 = 95.2 | 1/(e × 5.6e10 × 1.18e6); slope = (13 − 1.2) MΩ/0.105 Vs/m² | yes |
| D-04; I-3 | mobility from the phase reading "about 40 m²/Vs" (factor 1.5) | 12 to 121 m²/Vs for the Vy and Vx readings tried (Vy 0.25 or 0.5 µV; Vx 0.33 or 1 µV); a negative slope for Vy of 0.1 µV | mu = ((R20/Rs) − 1)/(1/mu_vapor(20 K) = 0.1039), with phase-based R20 and Rs | no: 40 sits inside the range but the range is much wider, because Vy at 20 K is at the offset level; text corrected |
| D-06; I-2 | ns = 1.6e10 m⁻²; shortfall 166 (174 with 2.82e12) | 1.624e10; 166.3 and 173.6 | 5.6e10 × 0.29; 2.7e12/1.624e10 and 2.82e12/1.624e10 | yes |
| D-06; I-2 | phase mapping gives ns of about 3e11 m⁻², 9 times below screening | 2.7e11 (10.6 times) for Vy 0.5 µV over Vx 0.33 µV; 9.6e11 (2.9 times) for 0.5 over 1.0; 5.8e11 (4.9 times) for 0.25 over 0.33; 2.7e12 (1.1 times) for 0.25 over 1.0 | slope = (R20,ph − Rs,ph)/0.1039; ns = 0.29/(e × slope) | partly: 3e11 is the most favourable reading, and other readings reach the screening value; text corrected |
| C-04; I-2 | screening density 2.82e12 (stated 2.7e12) | 2.820e12 m⁻² | 8.854e-12 × 1.244 × 32/(1.602e-19 × 0.78e-3) | yes (4% above the stated value) |
| D-04; D-05 | mobility with the screening density 0.57 m²/Vs | 0.568 | 0.29/(e × 2.7e12 × 1.18e6) | yes |
| D-09; I-2 | A = 1.815e-20 m²; with 0.22 a0 about ten times smaller | 1.8146e-20; 0.22 a0 = 0.1164 Å gives 1.70e-21 m² (ratio 10.7) | 4π a_s² | yes |
| D-10; I-2 | Antoine pressures 1.45, 3.87, 9.15, 19.6, 38.7 mbar at 16 to 20 K; 5% below 0.43 bar at 24.56 K | 1.452, 3.868, 9.151, 19.62, 38.73 mbar; 0.4076 bar, 5.2% low | P = 10^(3.7564 − 95.599/(T − 1.503)) | yes |
| D-02; D-09 | mu_vapor = 205, 82, 37, 18, 9.6 m²/Vs; inverse 0.0049 to 0.104 | 205.4, 81.9, 36.7, 18.1, 9.6; 0.0049 to 0.1039 | 8 e b/(3π hbar A nG), nG = P/(kB T), b = 1.9 nm, A = 1.815e-20 m² | yes |
| D-02 | density rises by a factor of about 20 from 16 to 20 K | 21.3 | (P/T) at 20 K over (P/T) at 16 K | yes |
| C-05 (new, added by this check) | R, ns and mu move little with C | for C = 0.1, 0.2, 0.42, 0.6, 1.0 pF: plateau R 1.56, 1.53, 1.18, 1.01, 0.80 MΩ; ns changes by 0.48, 0.69, 1, 1.20, 1.55 (taking 1/slope); slope/Rs 151, 107, 95, 93, 90 m²/Vs; for C below 0.074 pF V0 would fall under the measured Vx (45 µV) | model R(T) = 1.18 MΩ + 1.124e8 × mu_vapor⁻¹; Vx = V0/(1 + (omega C R)²) at C = 0.42 pF; then R′ = sqrt(V0′/Vx − 1)/(omega C′), V0′ = 607 µV/pF × C′; slope from a least-squares fit over 16 to 20 K | review's statement "high-T resistances move little with C" confirmed; its range "0.7 to 1.4 MΩ" is for Vx = 45 µV (computed: 0.75 and 1.38 MΩ at 1 and 0.2 pF) |

Other values: five chosen at random (Python `random.seed(7)`, `random.sample` from eleven candidate numbers in the review outside the table above), plus one more that I checked because it supports a headline finding:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-09 | hydrogenic b = 1.95 nm | 1.947 nm | Lambda = 0.244/2.244 = 0.1087; 4 a0/Lambda | yes |
| B-01, B-02 | cooling and warming differ by 0.6% | 0.59% | 0.012 pF/2.040 pF (Fig. 3a readings) | yes |
| D-08 | vapor term at 15 K about 0.19 MΩ | 0.189 MΩ | 1.124e8 × mu_vapor(15 K)⁻¹ = 1.124e8/593 | yes |
| A-05 | in-phase and phase-based R differ by about 14% on helium | 13.8% | (1.45 − 1.25)/1.45 (Fig. 2c readings) | yes |
| 00_extraction, B-05 | electron signal at 20 K about 3e-4 of the cross-talk | 2.7e-4 | 0.332 µV/(10 mV × 10 × 2.0 pF/164.674 pF = 1.215 mV); with the empty-cell Cc the cross-talk is 1.173 mV | yes |
| D-08 (extra check) | excess at 15 K is a Vx change of about 16 µV (1.4% of the cross-talk), "twice the whole expected variation of Cc" | 10.3 µV (6.2 to 13.6 for R_data of 1.46 to 1.74 MΩ), 0.85% of 1.215 mV; the expected Cc variation of 7e-3 is 8.5 µV and the Fig. 3(c) change from 5 to 18 K is 4.2 µV | Vx = 255/(1 + (1.979e-6 R)²) at R = 1.3 and 1.6 MΩ (model and data, Fig. 5 readings) | no: corrected in D-08 to "about 10 µV (6 to 14)" and "larger than the 0.35% change seen in Fig. 3(c), comparable with the 0.7% quoted"; verdict (Supported, weak "consistent with") unchanged |

Figure readings re-checked on the 900 dpi page render (Fig. 4, open circles, the value a Major finding rests on): at the low-T end Vx = 44.5 to 45 µV and Vy = −5 to −6 µV (cluster near −5), maximum |Vy| about 8 µV at Vx near 40 µV: as stated. Near the origin the locus has Vy of about −0.5 µV at Vx = 5 µV and about −1 µV at Vx = 10 µV, and the first points sit at Vy near −0.3 µV: so |Vy| at 20 K is at the offset level (marker size is about 0.6 µV) and Vy/Vx there is between about 0.1 and 1.5. The review's "|Vy| below about 0.5 µV" is right; "phase-based mobility about 40" is not defined that tightly (see above). Fig. 5 and Fig. 2(c) values were not re-read (no Major finding rests on a value from them that the paper does not state).

## 3. Quotations

- All 34 claim texts in the registry were matched mechanically against `paper_raw.txt`: 34 exact, 0 as words only, 0 not found.
- All other quoted strings of at least three words in the review files (00 to 06 and the reference files) were matched mechanically against the paper text and the two opened sources, after removing ligatures, hyphen and spacing differences. First pass: 161 strings, 39 not found. After the corrections below: 165 strings, 134 found and 31 not found. The 31 were checked by hand: 19 are titles of cited works taken from records (not in the paper), 7 are text between two quotations that the matching pattern took for a quotation (no quotation involved), 4 are labels, a question or a listing comment of the review in quotation marks ("9 pages, 5 figures" is the arXiv listing comment; `agree[s] very well` is a bracketed edit of the abstract; "Supplementary material: not needed"; one question in D-06) and 1 is the Zhou et al. quotation in `04_references/ref_1.md`, split across two lines in the two-column layout (matched by hand, verbatim). Three were not verbatim and are corrected: (a) `00_extraction.md` quoted "determined from the measured cross-talk signal", a splice of two phrases, now the full sentence from Sec. II; (b) the registry's coverage table quoted "We note that our analysis is based on an oversimplified model…", which the paper does not say in one phrase (the sentence continues "on the comparison of the experimental data with an oversimplified model"), now its verbatim opening; (c) the synthesis (running text, Appendix A row) and the D-11 heading put the paraphrase "slope reliably determined" in quotation marks; they now quote "to be reliably determined".
- Quotations from the paper that the defence pass added ("Nevertheless, we can try to extract the resistance R", Sec. V; "it is not clear if the electron response on solid neon can be satisfactorily described by conventional models", Sec. VI; "further improvements of the experimental methods are necessary to confirm the results of this work", Sec. VI; "Because the capacitance between the Corbino disk and the charge layer over the solid neon is not known, we estimate it", Sec. V) were checked against the paper text and located: the first and fourth on p. 6, the second and third on p. 8.
- The Zhou et al. quotation in C-001 is split across two lines in the two-column layout extraction, so the mechanical match missed it; it was matched by hand and is verbatim.
- Block word limits (350 for a claim block, 600 for a headline block), quotation limit (60 words) and summary limit (40 words) were checked for all 34 blocks: C-05 was 418 words and D-09 370 words (limit 350); both were shortened (now 336 and 344). No other block, quotation or summary exceeds a limit.

## 4. Consistency

`build_claims.py` reports no difference between the verdict blocks, the registry and `claims.json` (rebuilt). The 34 rows of Appendix A of the synthesis were compared with `claims.json` by program on tier, verdict, severity and confidence: no difference. The headline table (section 9 of the synthesis) agrees with the verdicts of the eight headline claims. Headline rule: every headline claim judged Partially Supported (D-01, D-04, D-05, D-06) is Major; no headline claim is Unsupported or Contradicted; the headline claims B-01, C-01, D-02 and D-08 are Supported with no severity. Counts: 15 Supported, 15 Partially Supported, 3 Unsupported, 1 Cannot Evaluate; severities 15 none, 15 Minor, 4 Major, 0 Critical (previously 13 Minor and 6 Major). Appendix B of the synthesis was regenerated from `citations.json` (27 entries, full references instead of truncated ones). The citation-verification line stays `partial`.

## 5. Defence pass

Every Major finding was re-read as the authors would answer it from the paper, then re-rated on the rubric's tests alone. Two ratings changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (V0 and C scaled from helium; was Major) | The paper says it does not know C and gives an estimate; the scaling by dielectric constant and thickness is the obvious one; the failure of the lumped model does not depend on V0 (C-01); and the high-T resistance depends only weakly on C. | in part (the review said R moves little with C and that D-01 is the larger exposure, but gave no sensitivity of ns or mu) | answered with evidence, severity lowered Major → Minor | Sec. V, p. 6: "Because the capacitance between the Corbino disk and the charge layer over the solid neon is not known, we estimate it" (a limitation the paper states, with its conclusions hedged in Sec. VI). Section 2 above: with C from 0.1 to 1 pF, R, ns and mu move by a factor of about 2 or less, so no headline number is narrowed beyond what D-04 and D-06 already carry; the review's remaining exposure is the model structure (D-01). Verdict Unsupported (no independent determination of V0) kept. |
| D-01 (in-phase R; Major) | The paper concedes the model fails (Sec. V, "Nevertheless, we can try to extract the resistance R"; Sec. VI, "it is not clear if the electron response on solid neon can be satisfactorily described by conventional models"); the in-phase method was validated on helium (Fig. 2c, 14%); R ∝ vapor density over a factor of 20 (Fig. 5 inset) is a nontrivial check; the phase is the less reliable quantity because of the quadrature offset of the cross-talk subtraction. | yes: D-02 credits the shape check, I-1 says R(T) is an effective quantity whose shape is informative; the helium validation is covered in D-01. Added now: the two paper passages, and that Vy at 20 K is at the offset level so the phase-based R is a bound. | none; text corrected (20 to 50 times lower → at least about 20 times) | — The rubric's headline rule makes a headline claim judged Partially Supported Major; and the abstract and Sec. VI go on to state ns and mu as findings, so the stated limitation does not lower it. A rotation of the locus by a lock-in phase error would not shrink it, so the quadrature deficit in C-01 stands whatever the phase offset. |
| D-04 (mobility 94 m²/Vs; Major) | mu = slope/Rs does not depend on the overall scale of R, C, ns or gamma (the review concedes this); the paper hedges (Sec. VI: "oversimplified model", "can not be excluded even at high temperatures up to 20 K", "further improvements ... are necessary to confirm the results"). | yes (D-04 block: scale insensitivity conceded, remaining exposure listed). Added now: the sensitivity to C (90 to 150 m²/Vs), the phase reading range (12 to 121 m²/Vs, not about 40), and the "further improvements" passage. | answered with evidence; text corrected; severity kept | — Not lowered: the paper's hedges cover the T-independence of Rs and the oversimplified model, not the unvalidated in-phase extraction or the A/b inputs; the number 94 has no uncertainty although a factor of 2 to 3 is within the stated assumptions; and a headline claim judged Partially Supported is Major by the rubric's headline rule. |
| D-05 ("significantly larger than previously reported"; Major) | The paper itself says (Sec. V, p. 7) that with the screening density the mobility would be about two orders lower and that "a correct estimate of the electron density is an important factor"; Sec. VI cites the earlier values as not exceeding 10 m²/Vs; so the conditionality is stated. | yes (D-05 block: "The paper says so itself"). | none | — The paper states the conditionality but still gives the comparison without it in the same paragraph and in the abstract context; the claim depends on D-04 (blocked-by), so it cannot be Supported, and as a headline claim judged Partially Supported it is Major. The earlier sources were not opened. |
| D-06 (density two orders below screening; Major) | The same slope method gives 1.2e12 m⁻² on helium against 1.4e12 from screening (Fig. 2b, 14%), so a method that reproduces the screening density on helium found a density 166 times lower on neon; Sec. VI calls it surprising and offers bulk charging only as "A possible reason". | yes (D-06 block, A-03, E-01). The review had overstated one answer: it said "far below screening" stands under every alternative tested, but a phase mapping gives ns anywhere from 10 times below the screening density to the screening density itself. | answered with evidence; text and summary corrected; verdict and severity kept | — The helium check validates the slope method where the lumped and full models agree, not on neon where the model fails (Fig. 4 inset). What stands is the narrower statement: the paper's in-phase analysis gives a density well below the screening value, robust to C (factor of about 2) and in direction to A; the factor 100 is not established. A headline claim judged Partially Supported is Major. |
| D-09 (scattering length 0.38 Å; was Major) | a_s is a literature input with a reference; the paper marks its results as in need of confirmation (Sec. VI). | partly (the review said it was unverified and that the web summaries were no basis for a negative verdict, but still rated Major) | severity lowered Major → Minor; verdict Cannot Evaluate kept | Sec. V, p. 6: "(as = 0.38 Å is the scattering length [29])" cites a reference the review could not open, so no error is established; the only alternative value comes from unopened summaries (C-010). The only direction tried (A ten times smaller) lowers ns and raises mu, the directions of the paper's claims, so every conclusion as written stands; the effect of b (a factor of about 2 either way) and of A on the numbers is carried by D-04 and D-06 (Major). |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 rated Major although the paper states the limitation and the sensitivity is a factor of about 2 | severity Minor; sensitivity added; block shortened to 336 words | `03_scrutiny/group_C.md`, `claims.json`, `06_synthesis.md` (I-1, section 4, Appendix A) | C-05 | no (Unsupported); severity Major → Minor |
| 2 | D-09 rated Major on an unverified source whose only tested alternative moves the numbers the way the paper claims | severity Minor; block shortened to 344 words | `03_scrutiny/group_D.md`, `claims.json`, `06_synthesis.md`, `04_references/ref_29.md` | D-09 | no (Cannot Evaluate); severity Major → Minor |
| 3 | D-06 and I-2 said "far below screening" stands under every alternative tested; the phase-based ns was given as 3e11 without its range | reading range added (3e11 up to the screening value); strongest reading and summary reworded; sensitivity to C added | `03_scrutiny/group_D.md`, `06_synthesis.md`, `claims.json` (summary) | D-06 | no (Partially Supported, Major) |
| 4 | the phase-based mobility was "about 40 m²/Vs, uncertainty a factor of 1.5" and the phase-based R "20 to 50 times lower" | range 12 to 121 m²/Vs because Vy at 20 K is at the offset level; "at least about 20 times lower"; C-sensitivity of mu added | `03_scrutiny/group_D.md` (D-01, D-04), `06_synthesis.md`, `05_methods.md`, `claims.json` (summary) | D-01, D-04 | no |
| 5 | D-08 gave the excess at 15 K as 16 µV (1.4%), "twice the whole expected variation of Cc" | about 10 µV (6 to 14, 0.9%), larger than the 0.35% change in Fig. 3(c), comparable with the 0.7% quoted | `03_scrutiny/group_D.md` | D-08 | no (Supported, Low) |
| 6 | 12 outside sources named in the review had no entry in the citations table, including [12], which Phases 1 and 2 describe as opened in full | C-015 (opened, confirmed), C-016 to C-027 (records, unverified) added; counts and Appendix B of the synthesis updated | `citations.json`, `06_synthesis.md` | none | no |
| 7 | quotations not verbatim: registry coverage row for Conclusion 5; the C0 phrase in `00_extraction.md`; "slope reliably determined" in the synthesis and the D-11 heading | verbatim wording | `02_claims_registry.md`, `00_extraction.md`, `06_synthesis.md` | none | no |
| 8 | claim blocks over the word limit | shortened (C-05, D-09) | `03_scrutiny/group_C.md`, `03_scrutiny/group_D.md` | C-05, D-09 | no |
| 9 | the synthesis counted 2 sources opened in full and 9 records; Appendix B listed references cut off at 150 characters | 3 opened, 21 records, 3 not reached; full references | `06_synthesis.md` | none | no |

No citation was found to be misattributed, unsupported or nonexistent, so no citation has status `corrected` or `removed`, and the field `error` is null throughout.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked). A search for the replaced wording ("20 to 50 times", "about 40 m²/Vs", "far below screening under every alternative", "Major" next to C-05 or D-09) found no remaining instance.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-007 ([29]) and C-010: the scattering length and the alternative value behind D-09 (Minor) and the sensitivity in D-04 and D-06.
- C-013 ([7]), C-008 ([14]), C-021 ([22]), C-026 ([37]): the earlier-mobility comparison in D-05 and F-01 (F-01 is supported by C-001 as a secondary report only).
- C-014 ([30]): the Antoine coefficients (D-10, Minor).
- C-012 ([25]) and C-011 ([23]): the vapor-mobility formula and the roughness-scattering theory behind D-02 and D-08 (record only).
- C-004, C-005 ([35], [36]) and C-006 ([24]): F-03 and F-04 (F-03 is supported for thin neon films by C-002 only).
- C-003, C-009, C-016 to C-020, C-022 to C-025, C-027: background and checklist benchmarks; no verdict rests on them.

No Contradicted verdict and no Critical severity exists in the review, so none rests on an unverified source.
