# Verification log

Done in a fresh context: yes
Web access: yes (through a restricted proxy; some hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kole et al., arXiv:2508.13844 (as used in E-01) | full_text | error | unsupported | The source was cited for the BGO/GAGG ordering being notable. It also says BGO gains about 5 times on cooling to 10 K, so the inference was wrong. Statement rewritten; source kept (corrected use; its other uses hold). |
| C-006 | [11], IEEE TAS 2026 | none | could not open | — | stays unverified |
| C-007 | [16], JINST 2026 | none | could not open | — | stays unverified |

The error on C-004 was in one inference in the E-01 block, not in the record or in the quoted statement, so its table status stays confirmed.

Valid: C-001, C-002, C-003, C-004 (other uses), C-005, C-008 (6 sources). C-009 (arXiv:2510.17682, mentioned in ref_16.md, not used as evidence) added to the table as removed.

Record lookup: all six entries with identifiers match after C-002, C-003 and C-005 were given their published DOIs (the first run flagged year differences between preprint and journal for C-002 and C-005). Quotations were compared with the downloaded texts; C-003 and C-008 match once the two-column layout is allowed for. C-001's quotation did not bear on what it is used for and was replaced by the one naming the three scenarios. Fig. 2 of C-001 was re-read from a rendering.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, curves at 1 GeV (50 eV; 200 eV 0.01; 200 eV 1) | 3e-43; 4e-42; 1e-40 cm² | 4e-43; 4e-42; 6e-41 | read from C-001 Fig. 2 | third value corrected |
| C-02 | 12.93 % | 12.93 % | 2.355×6.863/124.98 | yes |
| C-02, refits | 11.9–14.1 % | 11.9–14.1 % | re-run of the digitized fit | yes |
| C-04, refit table | 60, 55, 39, 30, 28, 24 % | 60.1, 54.9, 39.1, 30.4, 27.9, 24.4 % | re-run; drawn window 58–73 checked on the image | yes |
| C-05 | ratio 0.49–0.53 | 0.490–0.534 | 61.28/124.98; 66.7/124.98 | yes |
| C-06 | 162 keV; 148–160; up to 9 % | 162.0; 148.2–160.2; 8.5 % | 15×662/μ | yes |
| C-07 | 129.6 keV | 129.6 keV | 12×662/61.28 | yes |
| C-10 | ring time 12–64 µs | 11.9–63.7 µs | Q/(πf0), Fig. 5 values | yes |
| D-06 | 23–27 % subtracted; 27–34 % source | 22.9–26.9; 27.1–34.4 % | re-run | yes |
| A-03 | 0.79 kg | 0.788 kg | 2320×0.146 cm³×2.33 g/cm³ | yes |
| B-04 | 78–89 % at 122 keV | 77.9–88.8 % | linear interpolation of Table I | yes |
| E-02 | factor about 2–3 from 50 keV | 1.8–3.2 | 90/50, 162/50 | restated as 1.8–3.2 |

## 3. Quotations

All 31 claim texts were compared mechanically: 24 exact after the D-04 fix, 5 match as words only (superscripts and formulas: A-01, A-05, B-01, C-02, D-08), 2 not found. C-07 is a figure label, checked on the Fig. 3 image; D-05 is split by a page break and figure captions, checked by hand. D-04 had dropped "the" before "prototype scale"; corrected in the registry. Quoted phrases behind the Major findings were checked by hand in Secs. IV–VI.

## 4. Consistency

No disagreement found before repairs. After repairs claims.json was rebuilt from the registry and blocks, and the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Major) | The Gaussian fit and its ±4.7 are labelled preliminary; a continuum model could give the same width; BGO is still better | partly | answered with evidence: upper-edge check (13 % BGO, 23–28 % GAGG) and a response-model fit (13–32 %), both below 49.5 %. Severity kept: it is one of the two crystal measurements the paper reports, and the paper's caveats do not state the fit dependence | — |
| C-05 (Major) | "Detected" yield, "approximately"; one detector design; intrinsic yield explicitly left to later work | partly | review text corrected (Sec. IV does say which detector design was used); verdict and severity kept: the pulse-shape effect on the amplitude is not addressed and the headline ratio must be read as an amplitude ratio | — (Sec. IV answers only the device-design and intrinsic-yield points) |
| E-01 (Major) | Factor of two with the same design, so the ordering is safe | partly | kept, blocked by C-05; the resolution half is stated to hold; an incorrect literature remark removed | — |
| D-08 (was Major) | The restriction to the best channel is stated three times | yes | verdict lowered to Supported, severity removed, confidence Medium; kept as a note | Sec. V ("best-performing light detector"), Fig. 6 caption, Table III caption. "The prototype reconstructs" the peak is true through that channel, and Sec. VI's next sentence claims only feasibility |
| B-02 (was Major) | The factors are attributed to an earlier paper | yes | severity lowered to Minor | Sec. III ("As previously reported in Ref. [11]"); Sec. VI states no simulation result, so every conclusion stands |
| B-03 (was Major) | The setup is stated and the claim is only qualitative | partly | severity lowered to Minor; verdict kept; "no geometry" corrected | Sec. III gives shield dimensions, region of interest and veto threshold (statistics still missing); Sec. VI draws nothing from the muon factors |
| C-10 (was Major) | The sentence only reports what the fits returned; errors are labelled statistical | partly | severity lowered to Minor; verdict kept | Table II caption (method, statistical only); the abstract and Sec. VI do not use the constants |

No finding is Critical. The Contradicted verdicts (A-01, C-07) were checked against C-001 Fig. 2 and the Fig. 3 image and hold; the paper does not attach [7] to the A-01 sentence itself, and the wording now says so.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01: GAGG/BGO ordering called notable from room-temperature yields | Cooling behaviour of both added; ordering plausible | group_E | E-01 | no |
| 2 | "The paper does not say whether one light detector served both" without noting that Sec. IV names the design; Q spread of other designs used as evidence | Restated; Q argument reduced to recalled, noted in limits | group_C, synthesis | C-05 | no |
| 3 | A-01: 200 eV, 1 DRU curve given as 1e-40; range 1e-42–1e-40; "one to three orders" | 6e-41; 4e-42–6e-41; about one to two orders | group_A, ref_7, synthesis | A-01 | no |
| 4 | D-04 quote not verbatim | "at the prototype scale" | registry | D-04 | no |
| 5 | B-03: "no geometry" although Sec. III gives the reference shield | Restated | group_B, synthesis | B-03 | no |
| 6 | D-06: digitized comparison stated as showing the curve's make-up | "agrees with"; free Gaussian nearly as good | group_D, synthesis | D-06 | no |
| 7 | [C-008] cited for a requirement it does not state | Reworded as judgement plus what the source offers | 05_methods | C-05 | no |
| 8 | Added upper-edge and response-model checks | Scripts v_edge.py and v_compton.py in the work folder | group_C, group_E, synthesis | C-04, C-05, C-06, E-01 | no |
| 9 | Defence pass | See section 5 | group_B, group_C, group_D, synthesis, ref_uncited_kole | B-02, B-03, C-10, D-08 | D-08 yes |
| 10 | Citation table details | DOIs, access of C-002, quotes of C-001 and C-005, used_for, C-009 | citations.json, ref_4, ref_16, synthesis | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the withdrawn inference or of the old values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 ([11]): the crystal selection (B-01), the γ and neutron factors (B-02) and the 1.5 mrad noise figure (C-08, arithmetic only).
- C-007 ([16]): the 750–950 MHz readout bandwidth (D-02).
- Not verified and marked as recall: the sea-level muon flux (A-04) and the dependence of KID responsivity on quality factor (C-05).
