# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by an agent that had the phase files, the paper text and the review folder but not the reasoning behind the review. C-001 and C-002 were opened again from arXiv (1009.5798v2, 1910.08148v1) for `citations.json`; their access level and quotations are from this pass.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zhao et al., Phys. Rev. Applied 13, 054032 (2020) | full_text | error (statement attributed to it) | unsupported | The review said [C-002] reports attenuation only, "the opposite sign" to the paper. It also reports transmission peaks near FMR at θ = 60° ("These peaks indicate that the SAW transmission intensity increases near the FMR field"), modelled with a phonon-generation term. Statements in ref_12, E-04, E-05, E-06, F-01, I-1, I-4 and the summary were rewritten; E-06 lowered; F-01 reasoning strengthened. Source status: confirmed (the source exists and now supports the statements as written). |
| C-001 | Weiler et al., Phys. Rev. Lett. 106, 117601 (2011) | full_text | minor error | other | ref_1 said fields "to 100 mT"; the sweep is to ±150 mT. Fixed. Everything else the review says about it checked: Fig. 3 caption "In resonance, the SAW transmission is attenuated", the angle-dependence "fingerprint" quotation, the time window against "electromagnetic crosstalk and triple transit interference", the 850 µm line and 172 MHz fundamental. |
| C-003 to C-006 | the paper's [16], [27], [28], [23]/[29] | metadata | could not open (content not read) | n/a | Record lookup by `verify_citations.py` matched author, year and title for all four. Kept unverified; the review draws no negative verdict from them. |

Valid: C-001, C-002 after the corrections above (2 sources opened). `verify_citations.py`: all six records match. For C-001 and C-002 the DOI was used as the identifier, because the arXiv records carry the preprint year (2010, 2019) and failed the year match against the journal reference; this is a record-form matter, not an error in the review. No correction or retraction notice was reported for any of the six.

## 2. Numbers

Kittel field from f = γ·√(H(H+4πMeff)), γ = 2.8 GHz/kOe, 4πMeff = 6.9 kOe, so H = [−6.9 + √(6.9² + 4(f/γ)²)]/2 kOe.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-3: 7th harmonic | 92 ± 4 Oe (f = 2.25 ± 0.05 GHz) | 92.3 Oe; 88.3–96.4 Oe for 2.20–2.30 GHz | f/γ = 0.8036; (f/γ)² = 0.6458; √(47.61 + 2.583) = 7.0846; H = 0.1846/2 = 0.0923 kOe | yes |
| D-03, I-3: 9th harmonic | 152 ± 5 Oe (f = 2.90 ± 0.05 GHz) | 152.1 Oe; 147.0–157.3 Oe for 2.85–2.95 GHz | f/γ = 1.0357; squared 1.0727; √(47.61 + 4.291) = 7.2042; H = 0.3042/2 = 0.1521 kOe | yes |
| D-03: windows and arrows of Fig. 4 | windows ≈30–120 and 120–175 Oe; arrows at 92 and 150 Oe | Axis ticks measured in the image: 100 Oe at x = 254 px, 200 Oe at 447 px, 300 Oe at 639 px (1.925 px/Oe). 7th arrow at x ≈ 239 px → 92 Oe; 9th arrow at x = 351 px → 150 Oe. The orange trace spans ≈30–120 Oe and the blue ≈120–175 Oe. | read from img-003.png | yes: both Kittel fields lie inside their windows |
| B-03, C-01, D-02: Kittel field at 3.52 GHz | 221.6 Oe | 221.9 Oe | f/γ = 1.2571; squared 1.5804; √(47.61 + 6.3216) = 7.3438; H = 0.4438/2 = 0.2219 kOe. Inverse check: 0.22 kOe gives 3.504 GHz. | 0.3 Oe off; corrected to 221.9 everywhere. The conclusion (coincides with the 220 ± 2 Oe peak within reading uncertainty) is unchanged. |
| B-03: five Fig. 2b points | within 0.1 GHz | 3.504, 5.092, 6.099, 7.045, 8.046 GHz at 0.22, 0.45, 0.63, 0.82, 1.04 kOe, against 3.5, 5, 6, 7, 8 | direct evaluation | yes (largest difference 0.099 GHz) |
| A-05, I-2: acoustic delay of the stated line, v = 5.12 km/s | 820 ns | 820 ns | t = 4.2e-3 m / 5.12e3 m/s = 8.203e-7 s | yes |
| A-05: delay at v = 3.912 km/s ([C-002]) | 1.07 µs | 1074 ns | 4.2e-3 / 3.912e3 = 1.0736e-6 s | yes |
| A-05: path inside the gate | 0.57 mm (0.48–0.66 mm) | 0.567 mm (0.479–0.655 mm) | gate 145 ± 22.5 ns × 3.912 km/s | yes |
| A-05: velocity needed to cross 4.2 mm in 145 ns | 29 km/s, about 7.5 × 3.912 | 28.97 km/s; ratio 7.40 | 4.2e-3 / 145e-9 = 2.897e4 m/s; /3912 = 7.40 | yes (7.4, the review says "about 7.5") |
| A-04: implied SAW velocity | 5.1 km/s | 5.12 km/s | v = λ·f1 = 16 µm × 0.32 GHz; also 16 µm × 3.52 GHz / 11 = 5.12 km/s. Harmonic comb f/n = 0.320, 0.317, 0.320, 0.321, 0.322, 0.320 GHz | yes |
| A-04: what 3.912 km/s would give | f1 = 0.245 GHz, 11th = 2.69 GHz | 0.2445 and 2.690 GHz | 3912 / 16e-6 = 244.5 MHz; × 11 = 2.689 GHz | yes |
| A-03: required IDT-to-IDT distance | ≈6 mm | 6 mm | 4 mm film + 2 × 1 mm gaps | yes |
| E-05, I-2: width of the FMR dip (Fig. 2a) | 130 ± 30 Oe (extraction says 120 ± 30) | 121 Oe | Image analysis of img-001.png: ticks 0, 180, 360 Oe at x = 99, 225, 351 px (0.70 px/Oe); trace centre at the baseline y = 92 px, at the minimum y = 273 px, half depth y = 182.5 px; crossings at x = 213 px (163 Oe) and 298 px (284 Oe); width 85 px = 121 Oe; minimum at x = 250 px = 216 Oe | yes within the stated ±30 (the central value 130 is slightly high; 121 is inside the range and the ratio below is unaffected) |
| E-05, I-2: width of the Fig. 4 peak | 12 ± 3 Oe | 12.5 Oe on the outer edge of the line, about 11 Oe on its centre | Image analysis of img-003.png: ticks 100, 200, 300 Oe at x = 254, 447, 639 px (1.925 px/Oe); solid trace top y = 238 px, 0 dB at y = 441 px (ticks: 4 dB at 229, 2 dB at 335), so half height y = 340 px; red pixels at that row span x = 474–497 px = 24 px = 12.5 Oe (line thickness about 3 px, so about 11 Oe at the centre of the line) | yes within ±3 |
| E-05, I-2: width ratio | ≈10 (6–17) | 9.7 (121/12.5) to 11.1 (121/10.9); 10.1 (121/12) | ratios | yes |
| E-05 (added in Phase 7): [C-002] SAW-driven width against conventional FMR | n/a (new) | 325/185.3 = 1.75 and 500/290.6 = 1.72 | from [C-002] text | new supporting value: a SAW-driven dip is about 1.7 times broader than the conventional linewidth in [C-002], not narrower |
| Fig. 4 peak height (E-06, D-02) | 3.8 ± 0.1 dB | 3.84 dB | solid trace top y = 238 px; 0 dB at y = 441 px; 52.9 px/dB (4 dB tick at 229 px): (441 − 238)/52.9 = 3.84 dB | yes |

All values the Major findings rest on agree, apart from the 0.3 Oe correction above.

## 3. Quotations

`build_claims.py --paper` matched all 28 claim texts exactly in the paper text (0 not found). A script also compared every double-quoted string of at least 25 characters in the phase files (except `prompt.md` and this file) with the paper text and the two source texts; every genuine quotation matched after whitespace and hyphenation normalization. The strings that did not match were not quotations (quote-pairing artifacts), apart from two ellipsised quotations ("electrical control ... in paramagnetic/ferromagnetic heterostructures", "Beyond its fundamental significance... may enable new functionalities..."), which are verbatim fragments with an ellipsis. Quotations from [C-001] and [C-002] used in the review (Fig. 3 caption "In resonance, the SAW transmission is attenuated"; "field-symmetric absorption dips shift to higher magnetic fields, as expected for FMR"; the fingerprint sentence; "centered at 145 ns and spanning over 45 ns"; the abstract sentences) were found in the texts opened in this pass.

## 4. Consistency

After the corrections, `build_claims.py --write` reports 0 problems. Verdict, severity and confidence of every claim agree between the scrutiny block, the synthesis Appendix A and `claims.json` (the synthesis table was edited by hand for E-06, F-01 and D-05 in this phase and rechecked). The Group E and F summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (headline, was Critical) | "The positive peak at the Kittel field is the energy returned by the magnons to the SAW; [12] models the same process." | partly: the draft claimed the prior sign was opposite, which was wrong for [C-002] | severity lowered Critical → Major; verdict Unsupported → Partially Supported (the build script requires Critical for a headline judged Unsupported or Contradicted) | p. 7 and Fig. 4: a positive peak in gated S21 at 220 Oe coincides with the Kittel field; that much stands, and the paper's own text says the energy goes "back to the propagating acoustic wave". What does not stand is "efficient" and "energy transfer from magnons": there is no power balance, no efficiency number, no magnon source (p. 10, abstract), and [C-002]'s peaks do not quantify an efficiency either. |
| E-05 (headline, Major) | "The bare reference device shows no peak, so the effect needs Co and the SAW." | yes, E-02 and E-01 | none | Fig. 3b and p. 6 show the control is flat, which supports "needs Co"; it cannot separate acoustic from film-mediated electromagnetic coupling (Fig. 2a is itself a localized electromagnetic resonance at 220 Oe). |
| E-02 | "Time-gating removes crosstalk, so the control suffices." | yes, blocked by A-05 | none | p. 3 gate of 145 ns against an acoustic delay of 0.8–1.1 µs (A-05) leaves the gating claim unshown. |
| E-01 | "A localized peak at the Kittel field is the signature of resonant energy transfer." | yes | none | Fig. 2a: electromagnetic FMR of the same film is equally localized at the same field. |
| A-05 | "The 145 ns is a gate setting; the data were gated correctly, no time trace is needed." | yes ("Alternatives": value copied from another device) | none; kept Major because the paper states the numbers and the isolation of the acoustic signal underlies E-05 | p. 3 states a 4.2 mm line and a 145 ± 22.5 ns gate; the same numbers appear in [C-002] for a different device. |
| D-03 | "Only 11th lies in the accessible window." | yes | none | Fig. 4: the 7th and 9th traces cover 30–120 and 120–175 Oe, and the paper's own arrows are at 92 and 150 Oe (recomputed: 92.3 and 152.1 Oe). |
| D-04 | "Only the 11th shows a peak, so selectivity is shown." | yes (narrower form) | none | Fig. 4: observation stands; the explanation "FMR condition" is not what distinguishes them (D-03). |
| D-05 | "The selectivity shows it is not a trivial field dependence." | yes (D-05 block) | severity lowered Major → Minor | Fig. 3b / p. 6: the bare device is flat in field, so a trivial field dependence is excluded anyway; the conclusion stands, only the argument does not. |
| E-04 | "Back-conversion of precession into the SAW is the mechanism, as in [12]." | partly: the passivity argument assumes a linear passive film, which [C-002]'s model does not | text corrected (E-04 literature and strongest reading); verdict kept (Unsupported, Major) | p. 7, Fig. 3a, Fig. 4: only amplitude is shown, no phase, no power dependence, no angle dependence; [C-002] fits dips and peaks at θ = 60° and sees both vanish at θ = 90°, which this paper never tests. |
| F-01 (headline) | "Nobody had seen a resonant enhancement in Co; [12] is Ni and mostly absorption." | yes, now with evidence | verdict kept (Partially Supported, Major), reasoning corrected and strengthened | p. 2 asserts the effect "has not yet been experimentally established" while citing [12] only for spin pumping; [C-002] (opened) reports transmission peaks near FMR. "First" does not stand; the narrower form (a peak in a Co device) does, so Major rather than Critical. |
| F-02 | "The sentence names [23–30], not [1] or [12]." | yes (scope caveat in block) | none | p. 2: the contrast is stated against studies of "acoustic excitation of FMR", which [1] and [12] are. |
| F-03 | "Control is shown by the on/off at resonance." | yes | none | p. 10, Fig. 4: one field-dependent peak in one device; no tuning or switching figure of merit. |

Severity re-rated on the rubric's tests alone for A-05, D-03, D-04, E-01, E-02, E-04, E-05, F-01, F-02, F-03: all stay Major (each would, if right, force a headline claim or substantial conclusion to be narrowed, which the narrower statements in the blocks do). No Critical finding remains.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [C-002] was said to report attenuation only ("opposite sign"); it reports dips and peaks | Rewritten with the quotations and the θ = 60°/90° detail | 04_references/ref_12.md, 03_scrutiny/group_E.md, group_F.md, 06_synthesis.md (summary, I-1, I-4, refs, section 8) | E-04, E-05, E-06, F-01, F-03 | see 2 |
| 2 | Critical for E-06 rested on the wrong sign; a narrower form stands | E-06 severity Major, verdict Partially Supported; section 3.1 now states no Critical finding; I-1 moved to Major | group_E.md, 06_synthesis.md (3.1, 3.2, Appendix A, section 9) | E-06 | yes: Unsupported/Critical → Partially Supported/Major |
| 3 | F-01 text said enhancement elsewhere "was not searched" while [C-002] already reports peaks | Rewritten; Appendix C bullet updated | group_F.md, 06_synthesis.md | F-01 | no (Partially Supported, Major kept) |
| 4 | D-05 rated Major although the paper's bare-device control answers the conclusion | Severity Minor, with passage | group_D.md, 06_synthesis.md (I-3 heading, Minor list, Appendix A) | D-05 | severity only |
| 5 | Kittel field at 3.52 GHz given as 221.6 Oe | 221.9 Oe | group_C.md, group_D.md, 06_synthesis.md | C-01, D-02 | no |
| 6 | E-05 linewidth argument lacked the [C-002] benchmark | Added (SAW-driven dips about 1.7 × the conventional width) | group_E.md | E-05 | no |
| 7 | ref_1: "fields to 100 mT" | "±150 mT" | 04_references/ref_1.md | none | no |
| 8 | Checklist and registry wording ("[1] and [2] report attenuation", "the sign is opposite") | Reworded | 01_checklist_and_references.md, 02_claims_registry.md | E-05 (tier note) | no |
| 9 | Group E and F summary counts | Updated | group_E.md, group_F.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: no file still says that [C-002] reports attenuation only or that both sources report "the opposite sign" (searched "opposite", "attenuat", "absorb", "sign").

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (paper's [16], also [17]), C-004 ([27]), C-005 ([28]), C-006 ([23] and [29]), at record level only. The G-01 statement (these references are not measurements of the Co film and cannot be the source of 4πMeff) and the F-02 scope remark rest on their titles. No Critical, Contradicted-by-outside-source or Major verdict rests on an unverified source. The saturation induction of Co used in a Minor point (B-03) is recalled and not opened.
