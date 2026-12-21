# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, but not the reasoning that produced them)
Web access: yes

## 1. Sources

Collection: a search of phases 0–6 for identifiers and citation ids found every outside source in the citations table except the Publisher's Note on ref. [13] (doi:10.1103/physrevlett.111.119902), named in `04_references/ref_13.md` and the synthesis; it was added as C-010. `verify_citations.py` matched all eight records; a later rerun hit HTTP 429 on C-010 only, whose Crossref record had already been read directly in this phase (title "Publisher's Note: Spin Pumping and Enhanced Gilbert Damping in Thin Magnetic Insulator Films"). The arXiv API was queried for every arXiv version used, and each links the DOI cited. For each source, the quotations used in phases 3–6 were found in the downloaded text by search (C-001, C-002, C-003, C-004, C-005, C-006); C-008's abstract was re-read through the arXiv API.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhao et al., Phys. Rev. Applied 13, 054032 (2020) | full_text | error, in one statement | unsupported | patched in place: the E-06 block called their model a "net-attenuating process"; the source reports peaks as well as dips, fitted with "phonon attenuation and generation". The E-06 argument does not depend on the phrase and survives. All other uses (priority, 3912 m/s, 145 ns/45 ns gate with L = 438 µm, linewidth, θ = 90° null, 5th/7th/11th features on the Kittel curve) were confirmed. |
| C-009 | Erratum to Dreher et al., Phys. Rev. B 98, 099901 (2018) | metadata | could not open | — | the APS page returned 403; kept as unverified. It is cited only as a notice on ref. [2]. |
| C-010 | Publisher's Note, Phys. Rev. Lett. 111, 119902 (2013) | metadata | could not open | — | added to the table; APS returned 403; kept as unverified. It is cited only as a notice on ref. [13]. |

Valid: C-002, C-003, C-004, C-005, C-006, C-008 (6 sources).

## 2. Numbers

Every figure behind the Critical and Major findings and the Contradicted verdicts, plus five others (marked *).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D-03, E-09, I-1: Kittel fields | 91.5, 150.1, 221.9 Oe | 91.5, 150.1, 221.9 Oe | H = [−6.9 + √(6.9² + 4(f/2.8)²)]/2 kOe at f = 2.24, 2.88, 3.52 GHz | yes |
| D-02, I-1: Fig. 4 arrow positions | 92.7 ± 1, 150.2 ± 1 Oe | 92.5, 150.1 Oe | 300 dpi render of p. 9 re-cropped; ticks found by pixel scan at x = 883.5 (100 Oe), 1137.5 (200), 1390.5 (300), so 2.535 px/Oe; arrow centres at x = 864.5 and 1010.5 | yes |
| D-02, D-03: scanned ranges in Fig. 4 | ≈ 30–122, ≈ 120–198, ≈ 171–290 Oe | 29.6–121.5, 120.3–196.4, 171.2–290.3 Oe | colour-pixel extents of the orange, blue and red traces on the same calibration | yes |
| D-04: 11th-harmonic peak | 220.7 ± 1 Oe | 220.9 Oe | top of the red trace at x = 1190 | yes |
| C-03, I-6: ΔS21 FWHM | 11.4 ± 2 Oe | ≈ 12 Oe outer edges, ≈ 9–12 Oe after the line thickness | red-pixel extent at half height (1.9 dB): x = 1173–1204, 31 px / 2.535 | yes |
| C-03, I-6: FMR linewidth, Fig. 2(a) | ≈ 120 ± 15 Oe | ≈ 122 Oe | embedded image: ticks 0, 180, 360, 540 Oe at x = 99, 225, 351, 477 (0.70 px/Oe); half-depth crossings x = 214 and 299, i.e. 164 and 286 Oe; minimum at 217 Oe | yes |
| A-05, I-4: acoustic transit | 1.07 µs | 1.074 µs (0.82 µs at 5120 m/s) | 4.2 mm / 3912 m s⁻¹ | yes |
| A-05, I-4: gate as path length | 0.48–0.66 mm | 0.479–0.655 mm | (145 ∓ 22.5) ns × 3912 m s⁻¹ | yes |
| A-05: Zhao et al. transit | 112 ns "within reach of the gate" | 112 ns, just before the 122.5–167.5 ns window | 438 µm / 3912 m s⁻¹ | value yes; wording made exact (see 6) |
| A-03: implied velocity | 5120 m/s, ≈ 30 % above 3912 | 5120 m/s, +30.9 % | 0.32 GHz × 16 µm (f₁ read again from Fig. 1(b): peaks at 0.32, 0.96, 1.6, 2.24, 2.88, 3.52 GHz) | yes |
| A-03* | f₁ = 244.5 MHz; 11th at 2.69 GHz | 244.5 MHz; 2.69 GHz | 3912 / 16 µm; × 11 | yes |
| A-03* | λ = 12 µm gives 3840 m/s, within 2 % | 3840 m/s, 1.8 % | 0.32 GHz × 12 µm | yes |
| A-04* | ≥ 6 mm needed | 6 mm | 1 + 4 + 1 mm | yes |
| C-03* | Kittel field 207.5–244.4 Oe over 3.4–3.7 GHz | 207.5–244.4 Oe | Kittel formula as above | yes |
| B-05* | 10 % change in γ moves 4πM_eff by ≈ 20 % | −18 % / +24 % | 4πM_eff = (f/γ)²/H − H at 3.52 GHz, 221.9 Oe, γ = 2.52 and 3.08 GHz/kOe | yes |

## 3. Quotations

All 40 claim texts were matched mechanically against `paper.txt` by `build_claims.py`: 40 exact. All quoted strings in the synthesis and the scrutiny blocks were then matched against the normalized paper text. The strings that did not match were quotations from outside sources (each found in that source's text, sections 1 and 6), figure axis labels ("FMR Signal (a.u.)", "Frequency (GHz)", read off Fig. 2(b)), and two strings in quotation marks that were the reviewer's own words: "no difference" in C-01 (a scare quote, left) and "occurs only where the FMR condition is met" in E-04, now reworded so that it does not read as a quotation. No quotation from the paper was found to be non-verbatim or mislocated.

## 4. Consistency

`build_claims.py --write` built `claims.json` from the registry and the blocks, before and after the changes: 0 problems, 0 warnings. Appendix A of the synthesis was checked against the blocks and changed for the three claims below; no other claim differed. Counts after Phase 7: 12 Supported, 12 Partially Supported, 6 Unsupported, 10 Contradicted, 0 Cannot Evaluate; 5 Critical, 12 Major, 10 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02, D-03 (Critical) | The 7th and 9th harmonics couple more weakly, so no feature is seen there | yes, in D-02 and D-06: weaker coupling would explain the null, but not the stated reason that the FMR condition is unmet; Fig. 4's own arrows mark the resonance fields inside the scanned ranges (re-measured, section 2) | none | — |
| E-09 (Critical, headline) | Frequency selectivity is what matters, and it holds | yes, in E-09: the claim's content is that the FMR condition explains the selectivity, and that is contradicted by Fig. 2(b) and Fig. 4 | none | — |
| E-01 (Critical, headline) | The new result is for Co, with enhancement measured against a bare reference | yes, in E-01: the claim is not restricted to Co. Zhao et al. report transmission peaks near FMR whose "H positions are in good agreement with the Kittel formula" in Ni/LiNbO3 (re-read) | none | — |
| E-06 (Critical, headline) | The transmission increase is itself energy returned from the precession to the SAW | yes, in E-06 and C-07: the magnons are driven only by the SAW, so the energy came from the phonons; no efficiency is defined; the acoustic origin is not established | none | — |
| A-05 (Major) | The gate values are given in the VNA's time-domain frame | yes, in A-05 (alternatives); the paper gives no frame and no trace | none | — |
| A-03 (Major) | λ is a design value; every conclusion uses measured frequencies | no | severity lowered to Minor | p. 3–4 and Fig. 1(b): the harmonic frequencies are used directly in the Kittel comparison and Fig. 4 (p. 8–9). f₁ ≈ 0.32 GHz with λ = 12 µm gives a Rayleigh velocity, so a misstated w, g or λ is the likeliest resolution, and every conclusion stands after the correction. The acoustic identity of the gated signal stays under A-05 (Major). |
| C-09 (Major) | "Purely electromagnetic coupling" means direct IDT-to-IDT crosstalk, which has no field resonance | no | verdict lowered: Contradicted → Partially Supported; severity stays Major; confidence High → Medium | p. 8 pairs the phrase with "instrumental artifacts", as p. 7 lists "electromagnetic crosstalk" with artifacts. Read so, localization excludes non-resonant crosstalk; it still does not exclude electromagnetic driving of the Co FMR (Fig. 2(a)), so the conclusion drawn from it still needs the angle test (I-5). |
| D-06 (Major) | Within the 11th-harmonic data the feature appears only at the Kittel field and only inside the passband, which is evidence that both conditions are necessary | no (the block had said there was no evidence of necessity beyond the 7th/9th argument) | verdict lowered: Unsupported → Partially Supported; severity stays Major; confidence High → Medium | Fig. 4 (p. 9): a single peak at 220.7 Oe on a flat baseline over ≈ 171–290 Oe; Fig. 3(c) (p. 7): localized in frequency. Necessity within one harmonic holds; the claim that the two conditions decide where enhancement occurs does not, since they are met at the 7th and 9th without one. |
| C-03 (Major) | The narrow SAW feature reflects only the film region under the acoustic beam | yes, in C-03: same film, at the same frequency; [C-001] finds SAW-FMR linewidths "very similar to those from waveguide FMR" | none | — |
| C-06 (Major, headline) | The gate isolates the SAW | yes, in A-05 and C-06 | none | — |
| C-07 (Major) | [C-001] shows that generation terms can give transmission peaks | yes, in C-07: a generation term is possible but needs a model, and the paper gives none | none | — |
| C-08 (Major) | Gating removes crosstalk | yes, in C-08 and A-05 | none | — |
| E-02 (Major) | Prior work was not "direct evidence" | yes, in E-02: [C-001] reports the increase and attributes it to the magnon–phonon interaction | none | — |
| E-03, E-04, E-05 (Major, headline) | The Kittel coincidence and the bare-substrate null establish magnetoelastic coupling | yes, in E-03 to E-05: they do not separate it from electromagnetic FMR of the film; no angle dependence is shown | none | — |
| E-08 (Major, headline) | The FMR association is shown | yes, in E-08: the association is granted; "magnon pumping" is undefined and the mechanism is not shown | none | — |

Severity re-rated on the rubric's tests alone for every Critical and Major finding: the only change is A-03 (Major → Minor), for the reason and passage above. The headline rules still hold: E-01, E-06 and E-09 are Critical; C-06, E-03, E-04, E-05 and E-08 are Partially Supported and Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The E-06 block described [C-001]'s model as a "net-attenuating process" | Now says that they fit dips and peaks with "phonon attenuation and generation", in a system where the SAW is the only drive and no transfer efficiency is given | 03_scrutiny/group_E.md; citations.json (C-001 corrected) | E-06 | no |
| 2 | A-05 said that Zhao et al.'s 112 ns transit is "within reach of the gate" | Now states that 112 ns lies just before the 122.5–167.5 ns window, to which the IDT lengths and electrical delays add | 03_scrutiny/group_A.md | A-05 | no |
| 3 | A-03 was rated Major, though no conclusion rests on λ | Severity Minor; A-03 removed from the I-4 heading and added to section 4 | 03_scrutiny/group_A.md; 06_synthesis.md; claims.json | A-03 | severity only |
| 4 | C-09 was Contradicted under a reading of "electromagnetic coupling" that the paper's wording does not force | Partially Supported, Major, Medium; narrower statement given; I-5 text adjusted | 03_scrutiny/group_C.md; 06_synthesis.md; claims.json | C-09 | yes |
| 5 | D-06 said the paper offered no evidence of necessity, overlooking the localization within the 11th harmonic | Partially Supported, Major, Medium; I-1 text adjusted | 03_scrutiny/group_D.md; 06_synthesis.md; claims.json | D-06 | yes |
| 6 | The Publisher's Note on ref. [13] was cited but had no table entry | Added as C-010 (metadata, unverified) to citations.json and Appendix B | citations.json; 06_synthesis.md | none | no |
| 7 | The E-04 block put the reviewer's own words in quotation marks | Reworded | 03_scrutiny/group_E.md | E-04 | no |
| 8 | Statuses in citations.json and Appendix B were provisional | Final statuses set; citation-verification line confirmed as partial; run.json completed | citations.json; 06_synthesis.md; run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001's only error was the one sentence corrected in E-06, and "net-attenuating" now appears only in this log and in the C-001 note, which record the correction.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009, the erratum to ref. [2], is mentioned only as a notice in section 6 and Appendix C of the synthesis and in `04_references/ref_2.md`. C-010, the Publisher's Note on ref. [13], is mentioned only as a notice in the same places and in `04_references/ref_13.md`. No verdict, severity or reasoning rests on either.
