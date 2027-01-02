# Verification log

Done in a fresh context: yes
Web access: yes

Done by a separate agent that had the phase files, the paper, its figure images and the sources read in Phase 4, not the reasoning behind them. Date (`date -u +%F`): 2027-01-02.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Ref. 19, Hatano and Nelson | full_text | error | other (quotation not in the version read) | patched with the v1 abstract sentence; finding unchanged |
| C-007 | Ref. 28, Barra-Burillo et al. | full_text | error | other (quotation garbled by text extraction) | patched; finding unchanged |
| C-010 | Keysight N5182B frequency range | none | could not open | — | stays unverified; only C-09 (Cannot Evaluate) rests on it |
| C-011 | Ref. 20, Wiersig | metadata | could not open | — | unverified; no verdict rests on it |
| C-012 | Ref. 21, Chen et al. | metadata | could not open | — | unverified; no verdict rests on it |
| C-013 | Ref. 22, Liu et al. | metadata | not read | — | unverified; no verdict rests on it |
| C-014 | Ref. 26, Hodaei et al. | metadata | could not open | — | unverified; no verdict rests on it |
| C-015 | Erratum to Ref. 26 | metadata | not read | — | unverified; only its existence is reported |

Valid: C-001, C-002, C-003, C-005, C-006, C-008, C-009 (7 sources). For C-001, C-002 and C-003 the statements attached to them were also checked against the source text, not only the quotation.

Records: `verify_citations.py` returned 14 matches and 1 entry without an identifier (C-010). C-011 to C-015 were added in this phase; they had been named in Phases 1, 3, 4 and 6 without entries. Papers from the reference list that the triage only record-checked, and nothing else uses, have no entry.

## 2. Numbers

Fig. 5 was digitized again from the native image with a separate script (axes from tick pixels, colour masks, line fits per segment). Values are as plotted; 6 dB is added to the 642.3 MHz values for linear units.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-2: dB change 551.5 MHz | 8.5–14.4 | 8.5–14.5 | e.g. 9 GHz: −5.5 − (−20.0) | yes |
| E-02, I-2: dB change 642.3 MHz | 21–38 | 21.1–38.1 | 3 GHz: −24.2 − (−45.3); 9 GHz: −20.0 − (−58.1) | yes |
| E-02, I-2: ratio in dB | 2.0–3.2 | 2.0–3.3 | 5 GHz 22.6/11.2; 6 GHz 27.7/8.5 | yes, within reading error |
| E-02: ratio, low-power-mean reference | 2.2–2.7 | 2.2–2.7 | 6 GHz: (47.8 − 25.4)/8.5 = 2.6 | yes |
| I-2: linear change 551.5 / 642.3 MHz | 0.17–0.43 / 0.10–0.20 | same | 9 GHz: 10^(−5.5/20) − 0.1 = 0.43; 10^(−14.0/20) − 10^(−52.1/20) = 0.197 | yes |
| I-2: linear ratio | 0.46–0.57 | 0.46–0.62 | 6 GHz: 0.103/0.166 = 0.62 | no, corrected |
| I-2: power ratio | 0.15–0.18 | 0.15–0.19 | 6 GHz: 0.0115/0.061 = 0.19; 9 GHz: 0.040/0.272 = 0.15 | no, corrected |
| E-01, E-03: low-power scatter at 642.3 MHz | 1–3 dB, mean 2 | 1.2–3.7, mean about 2.6 | standard deviation of six points, −80 to −55 dBm | no, corrected |
| E-03: change over scatter | about 10 vs 40 | about 10 vs 40 | 26/2.6; 11/0.3 | yes |
| D-01: shifts at −17, −14, −11 dB | 13.5/12.0/11.3; 16.5/16.0/15.7; 14.5/14.1/13.6 | 13.7/12.1/11.3; 16.4/15.9/15.7; 14.4/14.1/13.6 | crossing power minus the 9 GHz crossing | yes |
| I-3: range of shifts | 12–19 dB | 11–19 dB | 1 GHz 11.3; 6 GHz 18.8 | no, corrected |
| D-01: 4 and 7 GHz suppression | 35 dB or more | about 35 | flat to 0.5 dB at −15 dBm, where 9 GHz departs by that at about −50 dBm | yes |
| C-02: 7 GHz notch | about −48 to −53, −57 | −47, −53, −57 | read from the image; linear change 10^(−41/20) − 10^(−51/20) = 0.006 | yes |
| B-02: splitting at −68 dBm | 96 MHz | 96.4 MHz | √((3.694 × 14.81)² + 79.32²) | yes |
| B-02: against the linewidth | more than twice 46 MHz | about twice | at 646 MHz, 646/13 = 50 MHz | no, corrected |
| A-06: threshold and C | 16.3 MHz; 6.5; 5.4 | same | (22.9 + 42.3)/4; 4 × 39.66²/(22.9 × 42.3) | yes |
| A-05: factor over Ref. 5 | 6 to 8 | 5.7 to 7.5 | 39.66/6.9; 39.66/5.3 | no, corrected |

Readings checked by eye: the claim that the Fig. 3 branches coincide with |S32| minima holds (Fig. 2e: a shallow dip near 550 MHz, a deep one near 646 MHz; |S31| is one broad resonance). The claim that pump-frequency traces are shifted copies holds for the 551.5 MHz traces as stated. The redrawn figure in `figures/` agrees with the recomputation.

## 3. Quotations

All 30 claim texts were matched against the paper. 24 matched the raw-layout extraction exactly; A-02, A-03, D-02, D-04 and E-04 matched a second extraction; A-04 is split by a page break and was checked by hand. All are verbatim. The two quotations from the paper in B-02 and C-02 are verbatim. Two source quotations were not (Section 1).

## 4. Consistency

Before the changes below, no verdict, severity or confidence differed between blocks and synthesis table. `claims.json` was built from the registry and blocks with `build_claims.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The text says only that the system "approaches" an EP; the fit drops losses and cannot exclude a directional zero | partly | answered with evidence (even with G12 = 0 the paper's detuning and unequal linewidths keep the eigenvalues apart); confidence High → Medium, because Contradicted against Unsupported is a judgement | — |
| B-03 | The two frequencies are the two branches, and one sits at a far weaker notch | yes | none | — |
| E-03 | The paper says dB, and says noise was not analysed | yes | none: the inference to enhanced susceptibility near an EP goes beyond both caveats | — |
| A-05 | The dashed curves follow the points well | yes | none; added that no upper-branch point lies below P0 | — |
| A-06 | Coupling is over twice the threshold; Ref. 5 has Q = 21 | yes | none | — |
| B-01 | Equal diagonals are implied by the tuning described in Sec. I | no | answered with evidence (no equality is stated; Table I linewidths differ) | — |
| C-02 | "Nearly unchanged", "within our experimental sensitivity"; 7.0 GHz only "comparatively insensitive" | no | verdict lowered to Supported, severity Major → none | Sec. IV and Supp. IV: the wording already allows a small change, and the 7 GHz notch movement is a few per cent of the responding changes in linear amplitude, so the conclusion stands |
| D-01 | Sec. IV names coupling to the "device and its electromagnetic environment"; 35 dB losses only at 4 and 7 GHz are implausible | partly | answered with evidence; kept Major, since neither is tested by a measurement | — |
| D-02 | Neighbouring frequencies differ too sharply for heating | yes | none | — |
| D-03 | The sentence is hedged ("simple", "alone") | yes | none | — |
| D-06 | Same as D-01 | yes | none | — |
| E-02 | The claim says "Using this measure", and the text says the factor is not one in linear amplitude | no | verdict lowered to Supported, severity Major → none | Sec. IV, the two sentences at and after the claim: the claim is about dB and holds; the inference is judged in E-03 |
| F-01 | "Potential", and noise analysis is declared open | yes | none: the abstract still says "enhanced" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 held a stated "nearly" against the paper | Supported; synthesis item on 7 GHz removed | group_C, synthesis | C-02 | yes: Partially Supported/Major → Supported |
| 2 | E-02 faulted a claim for a limit its own wording states | Supported | group_E, synthesis | E-02 | yes: Partially Supported/Major → Supported |
| 3 | C-05: prominent changes above −40 dBm are above "−50 to −40 dBm" as claimed | Supported | group_C, synthesis | C-05 | yes: Partially Supported/Minor → Supported |
| 4 | E-01 counted noise as dependence on the pump | Supported | group_E, synthesis | E-01 | yes: Partially Supported/Minor → Supported |
| 5 | Mounting called described two ways; Supp. I says mixing-chamber flange, facing the still stage | Statement removed; P-11 answer changed | group_C, 00, 05, synthesis | C-04 | no |
| 6 | Linear and power ratio ranges, scatter, shift range, linewidth comparison, factor over Ref. 5 | Values in Section 2 | group_A, B, D, E, ref_5, synthesis | A-05, B-02, D-01, E-01, E-03 | no |
| 7 | Upper branch has no points below about −82 dBm; not noticed | Added | group_A, synthesis | A-05, A-06 | no |
| 8 | Blocked-by listed for claims that also fail on their own | Removed for B-02, B-03, E-03, F-01 | group_B, E, F | same | no |
| 9 | Pump power called generator-side; the paper gives no reference plane | Reworded | group_D, synthesis | D-01 | no |
| 10 | Unread sources (Refs. 14, 15, 20–22, 26) described as if read | Reworded to titles, or dropped | group_A, E, ref_20_21_26 | A-02, E-03 | no |
| 11 | Refs. 3 and 17 tied to claim D-05, which cites Ref. 24 | Marked as background | ref_3, ref_17 | none | no |
| 12 | Two source quotations not verbatim | Replaced | ref_19, ref_28, citations.json | A-02, A-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; C-004 and C-007 are used with their corrected quotations.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the N5182B frequency limit: C-09, Cannot Evaluate, Minor); C-011 to C-014 (only that these works concern sensing near exceptional or transition points, by title: E-03 literature note); C-015 (only that an erratum is listed). No Critical or Major finding rests on an unverified source. Published versions of the sources read as arXiv texts were not opened.
