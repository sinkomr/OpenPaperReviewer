# Verification log

Done in a fresh context: yes
Web access: yes

Scope note: Phase 7 was done by an agent that had the phase files and the output folder but not the reasoning that produced them. Sources re-opened in this phase: [1] (arXiv:2011.05059v2, full text), [2] (Nature Communications article page, main text), [18] (arXiv:1001.5449v1, full text), the Crossref records and abstracts of [4], [13], [17] and [19], and the arXiv listing page of the paper itself (v1 30 Nov 2026, v2 4 Dec 2026; no notice, correction or withdrawal). The publisher hosts of [14] (opg.optica.org), of [13] (onlinelibrary.wiley.com) and PubMed were blocked by the network policy; no attempt was made to get around that, and [14] is recorded as not reached beyond the Crossref record.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

No source was found to be an error (no misattributed, unsupported or nonexistent citation). All 20 records match on first author, year and title (`verify_citations.py`: 20 matches; for C-013 the script could not compare the title because of formula markup, and it agrees by hand). The DOIs in `refs_p1.json` came from a Crossref title search; each one returns the record of the cited paper.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | [3] Levy-Falk et al. 2023 | metadata | could not open | none | stays unverified; F-07 (Minor, Low) does not depend on it |
| C-004 | [4] Zhao et al. 2018 | abstract (Crossref) | could not open (abstract does not name host or GQD structure) | none | stays unverified; F-07 text updated |
| C-005 to C-012 | [5] to [12] | metadata | could not open | none | stay unverified; each is a background citation for a Minor or Supported-on-[1] claim |
| C-014 | [14] Chen et al. 2015 | metadata (publisher blocked) | could not open | none | stays unverified; C-09 is Unsupported on the paper's own evidence and a geometry calculation, not on a negative reading of [14] |
| C-015, C-016 | [15], [16] | metadata | could not open | none | stay unverified; E-04 is Partially Supported, Low |
| C-017 | [17] Noé et al. 2018 | abstract (Crossref) | could not open for the statement (abstract has no meV size or temperature) | none | stays unverified; E-05 Partially Supported, Low |
| C-019 | [19] Gmeiner et al. 2016 | abstract (one sentence) | could not open | none | stays unverified; E-07 Cannot Evaluate; E-12 does not rest on it |
| C-020 | [20] Tamarat et al. 2000 | metadata | could not open | none | stays unverified; F-06 Cannot Evaluate |

Valid (opened, the recorded quotation occurs in the source and supports the statement the review attaches to it): C-001, C-002, C-018 (3 sources, full text), and C-013 (abstract; see below) (4 sources).

Checks on the three full-text sources:
- C-001: the quotations used in group F, group E and ref_01 occur in the arXiv text ("planar and rigid polycyclic aromatic hydrocarbons (PAHs) are of particular interest because their linewidths tend to be dramatically reduced at temperatures below 2 K"; "are also influenced by local charges and strain in their environment"; "very rigid matrices and well-behaved PAH emitters, negligibly small spectral diffusion can be achieved"; "a DBT molecule replacing three host molecules"; "reach their Fourier-limited natural linewidth at liquid helium temperature"; "as small as few GHz"; visibility 0.94 ± 0.03; 30 MHz). One quotation in group F (F-08) had shortened "polycyclic aromatic hydrocarbons (PAHs)" to "PAHs" inside quotation marks; corrected (item 3 below).
- C-002: "GQDs show very high PLQY (91% and 88%, respectively)" occurs, and the sentence names C114-tBu10; the 2.9 ns solution lifetime in the main text is for C96-tBu8 only, and no "16 D" dipole and no 664 nm PS value occur in the main text. The review's "not found" statements stand (the Supplementary Information was not opened).
- C-018: "the new track may be tens of GHz away from the previous one", "indicates the presence of charge traps close to the NV" and the limitation sentence ("to determine if it is possible to reduce the large spectral diffusion observed in these near-surface NV centers") occur; the depth 14 ± 5 nm is for the 10 keV sample, as recorded. E-06 stands as Supported, High.
- C-013 (new reading, Phase 7): the Crossref abstract says "For rare earth doped LaF3 nanocrystals, real-cavity model well explains the influence of surrounding medium on the fluorescence relaxation rate" and does not mention a 1/n scaling. It does not change a verdict (C-04 was already Partially Supported, Minor, on the paper's word "rough" and the review's sensitivity calculation). It is recorded as an additional point in C-04, ref_13, the synthesis (I-2, section 6, Appendix B and C). Status confirmed for the review's statement about what the abstract says; what the paper cites it for (τR = τvac/n) is not settled by an abstract, and the full text was not read.

## 2. Numbers

The review's own calculations were recomputed from the stated inputs. Values read off figures that the Major findings rest on were re-read at 300 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | τR = 2.89 ns (2.86 at QY 0.91, 2.74 at 0.95) | 2.889; 2.857; 2.737 | 2.6/0.90; 2.6/0.91; 2.6/0.95 | yes |
| C-03 | τR,PS = 2.57 ns | 2.567 ns | τvac = 2.889 × 1.404 = 4.056 ns; 4.056/1.580 | yes |
| C-04 | τPS/τTHF 0.885 against nTHF/nPS 0.889 | 0.8846; 0.8886 | 2.3/2.6; 1.404/1.580 | yes |
| C-04 (Minor) | virtual cavity: rate ratio 1.44, τR,PS = 2.00 ns, QY 105–128% | 1.443; 2.002 ns; 1.049–1.273 | rate ∝ n((n²+2)/3)², PS over THF; QY = 2.1 to 2.55 divided by τR,PS | yes |
| C-04 (Minor) | real cavity: ratio 1.23, τR,PS = 2.35 ns, QY 89–108% | 1.228; 2.353 ns; 0.892–1.084 | rate ∝ n(3n²/(2n²+1))² | yes |
| C-04 / paper | "82% to 99%" for the paper's 1/n | 0.818–0.993 | 2.1/2.567; 2.55/2.567 | yes |
| C-07, C-08, I-2 (Major) | mean τ 3.2 ns: QY 1.0, 0.8, 0.64, 0.5 for τR 3.2, 4.0, 5.0, 6.4 ns | 1.00, 0.80, 0.64, 0.50 | QY = τ/τR | yes |
| C-06 | τR in NP ≥ 3.2 ns, above 2.89 (THF) and 2.57 (PS) | holds | τ = QY·τR ≤ τR for each emitter, so mean τR ≥ mean τ | yes |
| D-04 (Major) | difference below ≈0.3–0.4 ns not detectable (4 values 2.7–3.27 ns against 3.2 ± 0.6 ns, n = 17) | consistent | standard error of the room-temperature mean 0.6/√17 = 0.15 ns; the quoted 12 K range alone spans 0.57 ns, so a shift of 0.3–0.4 ns is within the scatter | yes (an estimate, as labelled) |
| E-12 (Major) | S8 histograms n = 24 and 25, overlap 600–800 nm | 24 and 25; overlap present | S8 re-read at 300 dpi. Blue bars 1+2+3+2+4+5+3+2+2 = 24; red bars 1+1+1 (in the overlap, 600–800 nm) +5+7+3+2+2+1+2 = 25; three of the 25 larger-preparation particles lie at 600–800 nm, inside the small-preparation range | yes |
| E-12 (Major) | integration times 3 s and 1 s; sizes 585 and 900 nm | as printed | Fig. 4 caption; p. 6; S8 text (mean 585 nm, median 590; mean 900 nm, median 870) | yes |
| E-12 / SI | concentration "1 → 2 mg/mL" and "0.1 → 0.2 mg/mL" for the same experiment | as printed | SI p. 12–13 text read in the paper text | yes |
| E-11 | FWHM ≈0.3 nm "= 0.7 meV" at 660 nm | 0.85 meV (0.71 meV for 0.25 nm; 1.0 meV for 0.35 nm) | 1239.84 × Δλ/λ²; Fig. 4d re-read at 300 dpi: half-maximum edges near 659.88 and 660.2 nm | no: the conversion in the block was off; corrected to 0.7–1 meV, printed value ~0.7 meV (item 2 below); E-11 stays Partially Supported, Minor |
| E-11 | ħ/τ for 3 ns = 0.22 µeV (53 MHz); 0.7 meV is about 3200 times wider | 0.2194 µeV; 53.05 MHz; 3190 (3900 at 0.85 meV) | 6.582e-16 eV·s / 3e-9 s | yes |
| E-02 | span 659.0–661.3 nm = 4–6 meV | 4.3–6.5 meV | 1.5 nm = 4.3 meV; 2.3 nm = 6.5 meV (6.54 meV for 659.0 against 661.3) | partly: upper end was 6.5; corrected (item 1 below) |
| E-03 | FWHM 0.5 nm at 661 nm = 1.4 meV | 1.42 meV | 1239.84 × 0.5/661² | yes |
| E-06 | 10 GHz = 41 µeV, 30 GHz = 124 µeV | 41.4; 124.1 µeV | h × ν | yes |
| D-01 | replicas 1263 and 1579 cm⁻¹; 1 nm FWHM = 2.8 meV | 1262.6; 1578.6 cm⁻¹; 2.81 meV | 10⁷(1/664.2 − 1/725); (1/664.2 − 1/742); 1239.84/664.2² | yes |
| C-09 | volume within 20, 50, 100 nm of the surface: 19%, 43%, 71% (585 nm); 13%, 30%, 53% (900 nm); half-volume depth ≈60 nm | 19.1, 43.0, 71.5; 12.7, 29.8, 52.9; 60.3 nm (92.8 for 900 nm) | 1 − ((R − d)/R)³ with R = 292.5 and 450 nm | yes |
| A-06 | 57 of 67 = 85% | 57/67 = 85.1% | S4 left re-read: 8+24+12+10+3+4+3+2+1 = 67; first five bins 57 | yes |
| B-05 / C-05 | 17 entries; mean 3.16, SD 0.59 ns; 10 of 17 at or above 3.0 ns | 17; 3.162; 0.593 | S4 right re-read: 1+6+8+1+1 = 17, bin centres 2.25, 2.75, 3.25, 4.25, 4.75; 8+1+1 = 10 | yes |
| A-02 | mean ≈588 nm from the S8 bin centres | 586 nm | blue bar centres 324, 423, 473, 524, 574, 624, 673, 724, 774 nm with counts 1, 2, 3, 2, 4, 5, 3, 2, 2, sum/24 | yes |
| B-04 | 22 of ≈35 = 63% | 62.9% | 22/35 (the counts were not re-read in Phase 7) | arithmetic yes |
| B-01 | 3.7 nm ≈ 10 meV at 666 nm | 10.3 meV | 1239.84 × 3.7/666² | yes |

Not recomputed: the digitized fits of Figs. 2b and 3b (B-06: 3.08 ns with ≈10 counts, 2.79 ns with ≈66 counts; ≈3.8 and ≈4.0 ns without offset). No Major finding depends on them (they appear only as a ≈25% caveat in C-06), and the review labels them as its own digitization.

## 3. Quotations

- Claim texts: `build_claims.py --paper` matched all 50 against the paper text exactly (50 exact, 0 as words only, 0 not found).
- Quotations from the paper inside the scrutiny blocks, the synthesis and the methods file were matched mechanically against the paper text (normalising case, punctuation and line breaks). Those that the match could not find were looked at by hand. Findings: (a) every quotation in the Major findings and in the synthesis's three Major sections is verbatim and correctly located ("isolating a single graphene quantum dot within a single nanoparticle"; "is preserved in the solid-state C78 dendrimer nanoparticle"; "82% to 99%"; "we show that increasing nanoparticle size reduces spectral jitter"; "statistical measurements are now needed"; "will lead to a significant reduction in the linewidth"; "planned"; "close enough to the surface"); (b) two quotation marks in the synthesis enclosed paraphrases that the paper does not contain (the heading of I-3 and the plain-language phrase "bigger grains are steadier"); rewritten without quotation marks; (c) one quotation from source [1] in group F (F-08) had an abbreviation inside quotation marks; corrected. Quotations shorter than 25 characters were not matched mechanically; "planned", "rough", "preliminary", "barely modifies" were checked by eye.
- Locations: the page and figure locations in the claim blocks were spot-checked against the paper text (pp. 3–7, Figs. 1–4, S1–S8) and agree; E-09's two-page span (the sentence runs across the Fig. 4 caption) is as stated.

## 4. Consistency

`build_claims.py --write` built `claims.json` from the registry and the blocks. A script compared all 50 rows of Appendix A (tier, verdict, severity, confidence, summary) with `claims.json`: no difference. The five headline claims in the registry (A-08, A-09, C-08, E-12, E-13) match the headline table in section 9 of the synthesis. E-13 is the only claim with a blocked-by entry (E-08, E-09, E-12), and it is not Supported. Severity is empty exactly for the 23 Supported claims. No Contradicted verdict and no Critical severity exists, so the rule on unverified sources does not bite. The counts (23 Supported, 18 Partially Supported, 7 Unsupported, 2 Cannot Evaluate; 21 Minor, 6 Major) agree between the scrutiny blocks and `claims.json`. The summary's statement "three Major findings" covers the six Major claims (A-08; C-07, C-08, D-04; E-12, E-13) correctly.

## 5. Defence pass

Each Major finding was re-rated on the rubric's tests alone (Major: a headline claim or substantial conclusion must be narrowed, weakened or given evidence it lacks, but survives in that form; Minor: after a caveat every conclusion stands as written). The paper's own stated limitations were read against the rule that a limitation the paper states is at most Minor unless its conclusions go on to ignore it.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 (Major) | The abstract says "possibility", and the claim is that single emitters are isolated in single particles; g(2) on SEM-identified particles and the 85% yield show it. The GQDs are co-precipitated with the dendrimer, and p. 5 itself treats the GQDs as inside the particle ("close enough to the surface"), so "within" is the working picture, not an unsupported extra. | yes, in the block (alternatives a–c; "possibility" discussed in the strongest reading) and in I-1 | none; severity stays Major (the title and the abstract's "embedding" assert location; if the finding is right the headline narrows to "single emitter associated with a particle") | p. 3 ("demonstrating that a single GQD is embedded in this C78 nanoparticle" follows from g2(0) < 0.5 only); p. 5 (the "close enough to the surface" reading is itself an inference from lifetimes, judged Unsupported in C-09); p. 6 (TEM "planned", for crystallinity, not for depth). Fig. S2 shows fused particles and agglomerates. |
| C-07 (Major) | The paper compares τ with the reference τ in PS: non-radiative channels can only shorten τ, and τ is longer than in PS, so there is no extra quenching. QY near unity is then a fair reading, and the emitters are bright and photostable. | yes (QY = τ/τR; table of 3.2/τR; "no lower bound") | none. Verdict stays Unsupported (the stated inference, "longer total lifetime shows QY maintained", is invalid once τR is allowed to change, which the same paragraph concludes); the narrower statement (no sign of a new fast non-radiative channel) is recorded in the block. | p. 4 ("it indicates that the radiative lifetime is the one that is modified" and "a large portion of the measured lifetimes is even longer than the expected radiative lifetime"): with τR increased, τ gives QY only as τ/τR. The paper's own surface-proximity case ([14], "a few times lower" radiative rate, p. 5) allows τR of several ns, i.e. QY 0.4–0.8 with the same τ. |
| C-08 (Major, headline) | The conclusion is drawn from two lines of evidence plus the measured solution QY (>90%, confirmed by [2]); "preserved" means "not noticeably reduced", which the lifetimes, the brightness (up to 100 kcounts/s in Fig. 1d) and the photostability (Fig. S5) support. | yes (block: "Qualitative evidence ... does not separate a QY of 0.9 from 0.5") | none; Partially Supported with the narrower form stated; severity Major by the headline rule | Conclusion, pp. 6–7, states the QY as "preserved", not "not strongly reduced"; the paper reports no QY or τR measurement in the NPs (pp. 4–5). |
| D-04 (Major) | The lifetimes at 12 K (2.7–3.27 ns) match room temperature, which is the standard argument for the absence of thermally activated quenching; a temperature-independent loss would be unusual for a rigid PAH. | yes (block: excludes thermally activated decay only; temperature-independent loss and τR(NP) unknown) | none. Verdict stays Unsupported for the claim as written ("must be negligible ... close to unity"). The narrower statement the data support (no thermally activated channel to within ≈0.3–0.4 ns) is in the block, so Partially Supported would also be defensible; kept Unsupported because the part of the sentence that carries the weight ("close to unity") is not constrained at all. | p. 5 (four lifetimes only, individual values not shown, one decay in Fig. 3b); p. 4 (τR modified). |
| E-12 (Major, headline) | The text says "preliminary" and asks for statistics (p. 6), so the limitation is stated and the finding should be Minor. The mean sizes differ clearly (585 against 900 nm, Fig. S8), the excitation (13 kW·cm⁻²) is the same, and the 170 s trace of Fig. 4c shows a stable line directly, whatever the integration time. | yes (block items i–vi; p. 6 passages cited) | none; severity stays Major. The p. 6 hedge is not carried into the abstract, which says "we show that increasing nanoparticle size reduces spectral jitter", and the conclusion says "a narrow linewidth ... has been observed in the case of larger nanoparticles" without a count. The rule for stated limitations therefore does not lower it. The reply on stability is accepted for E-10 (Supported) and is the narrower form that stands. | p. 6 ("encouraging preliminary results"; "statistical measurements are now needed to link nanoparticle size to GQD emission stability"); abstract; Fig. S8 (24 and 25 particles; 3 of the 25 larger-preparation particles lie at 600–800 nm, inside the small-preparation range, so the particle that hosted the Fig. 4c emitter may be of either size; its size is not given); Fig. 4 caption (3 s against 1 s). |
| E-13 (Major, headline) | The sentence itself says "as suggested by our preliminary results", and p. 6 says the mechanisms "may" and "might" apply; it is an outlook, so the limitation is stated and the rating should be Minor. | yes (block: the narrower form is "may reduce"; "will" and "a significant reduction" unsupported) | none; severity stays Major. The hedge is present, but the sentence asserts the outcome ("will lead to a significant reduction") and rests on two untested premises (E-08, E-09) and one pair of emitters. After the caveat the conclusion would no longer stand as written, which is the Major test, not the Minor one. | Conclusion, p. 7 (the sentence); p. 6 ("might also explain", "may be due", TEM "planned"). |

Headline rule check: every headline claim that is not Supported (A-08, C-08, E-12, E-13) has a narrower form that stands (stated in each block), so Major, not Critical, is right. A-09 stays Supported, Medium: "a first step" is modest, but its word "embedding" inherits the question in A-08; this is noted in the block and in I-1, and no severity applies. No severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The span of the Fig. 4a line (1.5–2.3 nm) was converted to "4–6 meV"; 2.3 nm is 6.5 meV | "4.3–6.5 meV"; summary "4–6.5 meV" | 03_scrutiny/group_E.md; 06_synthesis.md (Appendix A) | E-02 | no |
| 2 | The Fig. 4d width was read as 0.3 nm and converted as 0.7 meV; 0.3 nm is 0.85 meV (re-read at 300 dpi; the printed value is ~0.7 meV) | stated as ≈0.3 nm, 0.7–1 meV, near the printed 0.7 meV; the ratio to ħ/τ given for both values; summary changed | 03_scrutiny/group_E.md; 06_synthesis.md (Appendix A) | E-11 (the scale remark in the same block) | no |
| 3 | A quotation from [1] had "PAHs" in place of "polycyclic aromatic hydrocarbons (PAHs)" inside quotation marks | quotation completed | 03_scrutiny/group_F.md | F-08 | no |
| 4 | Two paraphrases were set in quotation marks in the synthesis (I-3 heading; plain-language box) | quotation marks removed | 06_synthesis.md | none (text only) | no |
| 5 | [13] had been recorded as metadata only; its abstract is available and names the real-cavity model, not 1/n | ref_13 rewritten (access abstract, quotation, consequence); C-04 literature paragraph, I-2, section 6, Appendix B (C-013 abstract, confirmed) and Appendix C updated; the Phase 2 reading list line updated | 04_references/ref_13.md; 03_scrutiny/group_C.md; 06_synthesis.md; 02_claims_registry.md | C-03, C-04 | no (C-04 stays Partially Supported, Minor) |
| 6 | [4] had been recorded as not opened; its abstract is available and does not name host or GQD structure | F-07 block, B-02 literature line, section 6, Appendix B (C-004 abstract, unverified) and C updated | 03_scrutiny/group_F.md; 03_scrutiny/group_B.md; 06_synthesis.md | F-07, B-02 | no |
| 7 | `citations.json` did not exist | written for C-001 to C-020 with the recorded access, status, quotation and URL | citations.json | all | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found to be an error). Status wording about [4] and [13] ("not opened", "metadata only") was searched for and replaced where it was now out of date.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: [3], [5]–[12], [14]–[16], [20] (record only), [4], [17], [19] (abstract only, not settling the statement). Statements that rest on them: E-04, E-05, E-07, F-03, F-06, F-07 and the surface-proximity argument (C-09, E-09). Where these underlie a verdict the verdict is Minor with Low or Medium confidence or Cannot Evaluate, and no Contradicted or Critical rating depends on an unverified source. Confirmed: [1], [2], [18] (full text) and [13] (abstract, for what the review says about it).
