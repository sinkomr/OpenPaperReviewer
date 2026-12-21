# Verification log

Done in a fresh context: yes
Web access: yes

Scope. The synthesis, the citations table, the registry and the scrutiny blocks of the fourteen claims that carried a Major finding were read in full; the rest was reached by search. There were no Critical findings and no Contradicted verdicts. Scratch files and downloads are outside the review folder.

## 1. Sources

Every source with a citation id in phases 1 to 6 has an entry in `citations.json` (13 entries), and the claims and sections recorded for each entry match where it is cited. The paper's own references that Phase 1 only record-checked (for example refs. 27, 40, 42) are not cited by the review for any statement and have no entry. The record lookup matched all 13 entries (first author, year, title; the title of C-013 was compared by hand). It reports a correction notice on C-008, which the review already states.

Opened again in this phase, with every recorded quotation searched for in the source: C-001 and C-006 (publisher full text), C-002, C-003, C-004, C-005, C-007, C-008 (arXiv full text), C-009, C-010, C-011, C-013 (arXiv abstracts). All recorded quotations were found. Three are interrupted in the text extraction by a line break, a hyphen or a citation superscript (C-003, C-004, C-005) and were confirmed by reading the passage.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Priessnitz et al., arXiv:2603.19107 | full_text | error | unsupported | Patch in place. B-06 and the synthesis said that collinear BiFeO3 has spin-split bands; the source speaks of the "d-wave altermagnetic order" of the ultrathin variant. Statement narrowed. Its uses in A-01 and F-01 are valid as written. |
| C-010 | Husain et al., arXiv:2601.04578 | abstract | error | unsupported | Patch in place, same statement. The abstract ties the spin-split bands to "lower crystal symmetric and suppression of the spin cycloid in ultrathin BiFeO3". |
| C-012 | Kurz et al., Phys. Rev. B 69, 024415 (2004) | metadata | could not open | — | Stays unverified. The publisher refused automated access and an open repository copy was on a host this environment cannot reach. |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-013 (10 sources).

One statement attached to a valid source was tightened. E-06 and the reference file said that C-001 reports a photovoltaic response that "reverses with ferroelectric switching". The article says the effect is "switchable ... as electric fields above the coercive field were applied", in its section on linear light. The wording now says that, and marks the reversal of the circular term as the review's inference from the derived direction.

Points checked in the sources because Major findings rest on them:

- C-001: the circular current is zero along x (normal to the domain walls, the net polarization) and reverses with helicity along y; for the variant with P along [111] it flows along [1̄10] or [11̄0]. This is what D-01, D-05 and issue I-1 take from it. Film thickness 200 nm, 405 nm light, DyScO3 (110), as recorded.
- C-002: NiI2 is "an incommensurate, proper-screw spin helix", its polarization "protected by U2⊥ T"; the CPGE jump between helicities "vanishes at the transition temperature"; the measurement is "within a single spin helix domain". As used in A-01, F-01 and I-1.
- C-005: the cycloid-state sentence and "the cycloid's fully compensated Néel order suppresses such splitting" are in the main text; 40 nm film, electrodes at 45° to the polarization, I_CPGE = I(135°) − I(45°). As used in D-06, E-06, F-03, F-04.
- C-006: k changes "from [110] to [1̄10] and back to [110] under successive switching events"; switching at −30/+40 V; the words handedness and chirality do not occur in the article body; the out-of-plane "spin-density wave" is described. As used in E-02, E-03, F-02.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-2: P × q, left domain | [1̄12] | [1̄12] | [1,−1,1] × [1,1,0] = (−1·0 − 1·1, 1·1 − 1·0, 1·1 − (−1)·1) = (−1, 1, 2) | yes |
| C-04, I-2: P × q, right domain | [1̄1̄2], opposite to the label [112̄] | [1̄1̄2] | [1,1,1] × [−1,1,0] = (1·0 − 1·1, 1·(−1) − 1·0, 1·1 − 1·(−1)) = (−1, −1, 2) | yes |
| C-04: in-plane sums | labels give [010]; one rule with the labelled q gives [1̄00] | same | [1̄10] + [110] = [020]; [1̄10] + [1̄1̄0] = [2̄00] | yes, but see section 5: the two labels are mirror images, which the review had not noted |
| C-04, new in this phase: mirror image of the left label | — | [112̄] | mirror normal to [010]: polar [1,−1,1] → [1,1,1]; axial (−1,1,2) → −(−1,−1,2) = (1,1,−2) | equals the right label |
| C-04, Fig. 2b labels (figure re-read at 600 dpi) | P ∥ [11̄1], q ∥ [110], σ⊥ ∥ [1̄12]; P ∥ [111], q ∥ [1̄10], σ⊥ ∥ [112̄] | same; the figure writes them in angle brackets | read from the crop | yes |
| E-03, Fig. 3a arrows (figure re-read at 450 dpi) | per-domain σ⊥ rotate by 90°, the sum reverses; panel 2 is panel 1 rotated by 180° with the domains exchanged | same; panel 3 equals panel 1 | read from the crops | yes |
| D-01: lattice CPGE direction | perpendicular to the in-plane polarization | [11̄0] for P ∥ [111] | c × κ = [1,1,1] × [0,0,1] = (1, −1, 0); two variants: (1,−1,0) + (−1,−1,0) = (0,−2,0) | yes; agrees with C-001 |
| B-06, I-3: band slope (Fig. 1e re-read at 900 dpi) | ≈ 0.35 eV over ≈ 0.18 Å⁻¹ ≈ 2 eV Å | ≈ 2.1 eV Å for ΓB = 0.7 Å⁻¹; ≈ 1.7 eV Å for 0.88 Å⁻¹ | steepest part 0.243 eV over 0.162 ΓB; 0.243 / (0.162 × 0.7) = 2.1 | yes for the assumed ΓB; the zone corners of Fig. 1c are at 0.88 Å⁻¹ (√(0.57² + 0.67²)) |
| B-06: wave vector of the cycloid | ≈ 0.010 Å⁻¹ | 0.0100 to 0.0101 Å⁻¹ | a = 5.632 Å, α = 60° (59.35°): b = 1.366 (1.378) Å⁻¹; b2 − b1 = 2.231 (2.253) Å⁻¹; × 0.0045 | yes |
| B-06, I-3: ħvq | ≈ 20 meV | 15 to 21 meV | 2.1 × 0.0100 = 21 meV; 1.5 to 1.7 × 0.0101 = 15 to 17 meV | yes; restated as 15 to 20 meV |
| B-05, I-3: band separations (Fig. 1e re-read) | two highest bands 0.04 ± 0.015 eV apart at their maxima; next pair up to 0.10 ± 0.02 eV | maxima at −0.081 and −0.115 eV (0.034 eV apart); −0.300 and −0.316 eV at ±B; lower pair maxima −0.401 and −0.463 eV, ≈ 0.09 to 0.10 eV apart near 0.8 B | 0.4 eV = 427.5 px in the crop | yes |
| A-05, A-07 (random) | period 62.6 nm, ≈ 63 nm | 62.6 nm (α = 60°), 62.0 nm (α = 59.35°) | 2π / 0.01004 Å⁻¹ = 626 Å | yes |
| D-02 (random) | differences ≈ −225 and ≈ +165 pA | −225, +165 | −40 − 185; 5 − (−160) | yes |
| E-04 (random) | differences ≈ +75 and ≈ −85 pA; helicity-dependent part ≈ 10 to 15 % | +75, −85; 11 % and 8 % | 340 − 265; 425 − 510; 37.5 / 340; 42.5 / 540 | differences yes; the percentage only roughly, reworded to "roughly 10 %" |
| Topic 1, E-07 (random): factor of two in I_CPGE | Fig. 2e ≈ 2 × amplitude, Fig. 3d ≈ amplitude | same | Fig. 2e extrema −215, +175 against Fig. 2d differences −225, +165; Fig. 3d ±40 against Fig. 3c differences +75, −85 | yes |
| B-07 (random) | SOC shifts ≈ 0.01 to 0.02 eV at ±B | 0.010, 0.010 eV | −0.290 − (−0.300); −0.315 − (−0.325) | yes |

For the five random rows only the arithmetic was redone, from the values the review read off the figures. Figures were looked at again only for Fig. 1e, Fig. 2b and Fig. 3a, on which Major findings rest.

## 3. Quotations

All 41 claim texts were matched against the paper's text mechanically: 32 exact, 2 as words only, 7 not found. All nine that were not exact were checked by hand against the text around the passage, including the two that belong to Major findings (F-02, F-05). All nine are verbatim; each is broken in the extraction by a hyphen at a line end, a page break or a citation superscript:

- A-02: "cryo-" / "genic" across the page break, with the footnote between.
- A-03: superscript 8 after "(CPGE)". E-01: the page number 4 before "P".
- A-06: "direc-" / "tion", with superscript 30. B-01: "per-" / "pendicular" across the page break, superscripts 2, 24.
- E-08: "well-" / "correlated". F-02: "p-" / "wave". F-05: "room-" / "temperature". F-06: "symmetry-" / "engineered".

Every other quotation in the phase files (double-quoted, three words or more) was matched against the paper and the fetched sources. Those not matched mechanically were read by hand: the source quotations named in section 1, the abstract's last sentence quoted in F-05 ("room-" / "temperature"), and the two arXiv titles in the Phase 1 triage, which were not rechecked.

Two statements about the paper's text were wrong or incomplete, neither in a quotation:

- B-03 and Topic 6 said that the band mapped in Fig. 1c is not identified. The paper says the map is of "the two spin-split top-most valence bands" (p. 2). Corrected.
- The registry entry of C-03 said "asserted without evidence". The paper states its basis, the locking of chirality to P, on p. 4 with refs. 25 to 27. The entry now says so; the block already did.

## 4. Consistency

Before the corrections: no claim differed in verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json` as built from the blocks; the counts in the synthesis and in the group summaries agreed.

After the corrections `claims.json` was rebuilt and the comparison repeated: 41 rows, no differences. Counts are now 16 Supported, 19 Partially Supported, 6 Unsupported; 13 Major, 12 Minor. The synthesis text, its counts, the three group summaries and the Major-issue headings were updated to match.

## 5. Defence pass

Each row states the severity as re-rated on the rubric's tests. For the six headline claims the rubric fixes it: a headline claim of which a narrower form stands is Major.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The bands of Fig. 1e are computed for the cycloid with SOC off and carry an odd-parity ⟨Sz⟩, so the splitting is nonrelativistic and belongs to the cycloid state; "associated with" claims no more. | In part: the block separates "in the cycloid state" from "caused by the cycloid". | Answered with evidence: the paper's summary says the splitting "originated from chiral cycloid exchange interactions" (p. 5), so the causal reading is the paper's own; and a first-order shift from the spiral vanishes at the band maxima, where the 40 meV is read. Re-rated Major (headline). | — |
| C-03 | The chirality is locked to P by the inverse DM interaction (p. 4, refs. 25 to 27); P is known from PFM and q from NV, so the rotation sense follows. | Yes, in the block: the assignment is an inference through A-08, no measurement, no convention. | None; the registry entry now records the stated basis. Re-rated Major: the headline F-04 names the chirality as the controlled quantity, and nothing in the paper measures it. | — |
| C-04 | The two labelled σ⊥ in Fig. 2b are mirror images of each other under the mirror that exchanges the two domains; a sum of such a pair must lie along the mirror normal, [010]. The choice of signs is the symmetric one, not an arbitrary one. | No. The block held that one consistent rule gives [1̄00] and treated the signs as inconsistent. | Verdict lowered from Unsupported to Partially Supported; severity lowered from Major to Minor. What remains: no signed net spin splitting exists for a polarization odd in k (p. 3), and relative to the labelled q the two labels follow opposite rules. | Fig. 2b, p. 7: P ∥ [11̄1], σ⊥ ∥ [1̄12] and P ∥ [111], σ⊥ ∥ [112̄] are related by the mirror normal to [010] (section 2). The conclusion survives because ±[010] is the axis any derivation must give for this pattern, so the comparison with the measured direction stands; only the name and sign of the quantity need correcting. |
| D-01 | The sentence says the tensor is sensitive to parity-breaking magnetic order, which is true; it does not say the lattice contributes nothing, and p. 2 states that R3c is polar. | Yes, in the block: the tensor is allowed by the lattice alone and the paper nowhere separates the two. | None. Re-rated Major: the experimental conclusions use the tensor as a probe of the magnetic order. | — |
| D-05 | The match is real: the predicted axis is [010] and the peaks are at 90° and 270°. | In part. The block gave two reasons for Unsupported: the prediction does not stand (C-04), and the match cannot discriminate. The first is answered by the row above; the second concerns what the match proves, which is D-06. | Verdict lowered from Unsupported to Partially Supported; Blocked by C-04 removed. Severity re-rated Major and kept: the match is required by symmetry for every mechanism, so the conclusion drawn from it must be weakened. | Fig. 2b and Fig. 2e, p. 7. The match survives as a statement of fact, to the 15° step, because a p-wave current of this pattern must lie along ±[010]. |
| D-06 | A CPGE exists, along the predicted axis, and reverses with the cycloid; the same probe was accepted for NiI2 in ref. [8]. | Yes, in the block and in I-1: the lattice gives all three; in NiI2 the signal was followed through the magnetic transition. | None. Re-rated Major. | — |
| E-03 | "Effective spin-splitting" means the net quantity: the next sentence speaks of "the net effective spin-splitting direction", and Fig. 3a draws σ⊥total up, down, up. There is no conflict with the figure. The handedness follows P by the locking of p. 4, and Fig. 3a shows q rotating and returning. | No for the first part: the block said the sentence contradicts Fig. 3a. Yes for the second: handedness is inferred, not measured. | Verdict lowered from Unsupported to Partially Supported; confidence from High to Medium; Blocked by C-04 removed, C-03 kept. Severity re-rated Major and kept: F-04 rests on a flip of handedness that is not measured. | p. 5, the sentence after the claim, and the σ⊥total arrows of Fig. 3a, p. 8. The reversal of the net axis survives because the poled state drawn is the original rotated by 180° about the film normal, under which every in-plane axis reverses. |
| E-06 | The CPGE reversed when the cycloid was reversed, as a current linear in the spin polarization must. | Yes: the 180° rotation reverses every structure-linked in-plane current, and the premise has no derivation. | None on the verdict; the sentence on C-001 tightened (section 1). Re-rated Major. | — |
| E-09 | The hysteresis shows that the control is reversible and non-volatile. | Yes: it shows control of a photocurrent; the attribution is E-06. | None. Re-rated Major. | — |
| F-01 | The body says T t is "present in archetypal commensurate p-wave magnets" (p. 2) and calls the earlier reports spin-helix materials (pp. 1 to 2); "distinct" is meant against the commensurate route. | Yes, under Alternatives: the abstract draws the contrast with "previously reported" magnets and cites [8], which describes an incommensurate helix protected by the same symmetry. The body passages support the narrower reading, not the abstract's. | None. Major (headline). | — |
| F-02 | Symmetry and DFT establish the p-wave character; the CPGE confirms it. | Yes: the first holds, the second is D-06. | None. Major (headline). | — |
| F-03 | The response has the predicted direction and switching, which is what "characteristic" means. | Yes: both features follow from symmetry for the lattice term as well. | None. Major (headline). | — |
| F-04 | The chirality is locked to P, P is switched, so the chirality is controlled and the CPGE follows it. | Yes: the chirality is not measured, and the photocurrent may follow P itself. | None. Major (headline). | — |
| F-05 | The three results together are the demonstration. | Yes: no experiment connects the prediction with the photocurrent. | None. Major (headline). | — |

A point found while writing the replies, which is not a reply for the authors. The review recommended a single ferroelectric domain, or electrodes along the domain diagonals, as a geometry that would discriminate between the two origins. Within one domain the plane that contains P and the film normal is a mirror plane of the lattice and of the cycloid, so at normal incidence both currents lie along ±q; C-001 finds this axis for the lattice term and C-002 for a helix. Such a geometry removes the domain average and does not separate the mechanisms by direction. The recommendation was corrected wherever it appeared. This is the checker's own derivation and has not been checked by a specialist.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 treated the paper's sign choices as inconsistent and gave [1̄00] as the result of a consistent rule; it missed that the two labels are mirror images, which makes [010] the symmetric result. | Block rewritten: what holds (the axis) and what does not (a signed net vector). | `03_scrutiny/group_C.md`, `06_synthesis.md` (I-2, section 4, section 7, Appendix A and C), `05_methods.md` (Topic 3) | C-04 | Yes: Unsupported, Major → Partially Supported, Minor |
| 2 | D-05 was Unsupported partly because C-04 "does not stand". | Re-judged: the match holds as to the axis and carries no evidential weight. | `03_scrutiny/group_D.md`, `06_synthesis.md` | D-05 | Yes: Unsupported → Partially Supported; Major kept; Blocked by C-04 removed |
| 3 | E-03 said the "180° reversal" contradicts the 90° rotations drawn in Fig. 3a; the paper's next sentence and the drawn totals show the net quantity is meant. | Block rewritten; the unmeasured handedness kept as the finding. | `03_scrutiny/group_E.md`, `06_synthesis.md` (I-2, Appendix A) | E-03 | Yes: Unsupported → Partially Supported; Major kept; confidence High → Medium; Blocked by C-04 removed |
| 4 | Issue I-2 was built on corrections 1 and 3. | Rewritten around the unmeasured handedness (C-03, E-03, F-04); C-04 moved to the Minor points; "Fourteen" → "Thirteen" Major findings; counts 16 / 19 / 6. | `06_synthesis.md` | — | No |
| 5 | A single-domain or diagonal-electrode geometry was recommended as discriminating. | Replaced by a derived tensor for a geometry in which the mechanisms differ; the per-domain mirror argument added to I-1 and D-05. | `03_scrutiny/group_D.md` (D-05, D-06), `05_methods.md` (Topic 2), `06_synthesis.md` (I-1, sections 7 and 8), `01_checklist_and_references.md` (P-25) | D-05, D-06 | No |
| 6 | B-06 and I-3 attached to C-003 and C-010 a statement about collinear BiFeO3 in general. | Narrowed to ultrathin BiFeO3; the paper's own statement that the Fe sublattices "break T t symmetry" (p. 2) added. | `03_scrutiny/group_B.md`, `06_synthesis.md` (I-3, Appendix B), `04_references/ref_10.md`, `citations.json` | B-06 | No: the alternative remains not excluded |
| 7 | The ≈ 20 meV estimate assumed ΓB ≈ 0.7 Å⁻¹; the zone corners of Fig. 1c are at ≈ 0.88 Å⁻¹. | Stated as 15 to 20 meV; range in the limits widened to 0.6 to 0.9 Å⁻¹; the vanishing of the shift at band maxima added. | `03_scrutiny/group_B.md`, `06_synthesis.md` (I-3, Appendix C) | B-06 | No |
| 8 | B-06 did not answer the reading of "associated with" as non-causal. | The paper's "originated from chiral cycloid exchange interactions" (p. 5) cited. | `03_scrutiny/group_B.md` | B-06 | No |
| 9 | B-03 and Topic 6 said the band mapped in Fig. 1c is not identified. | Corrected to what the paper says (p. 2). | `03_scrutiny/group_B.md`, `05_methods.md` | B-03 | No |
| 10 | E-06 and the reference file had C-001 reporting a response that "reverses with ferroelectric switching". | Reworded to "switchable by fields above the coercive field (shown for linear light)". | `03_scrutiny/group_E.md`, `04_references/ref_new1.md` | E-06 | No |
| 11 | E-04 gave the helicity-dependent part as ≈ 10 to 15 % of the total. | "roughly 10 %", with the amplitudes. | `03_scrutiny/group_E.md` | E-04 | No |
| 12 | The registry entry of C-03 said "asserted without evidence". | The basis stated on p. 4 added. | `02_claims_registry.md` | C-03 | No |
| 13 | Records to finalize. | `citations.json`: C-003 and C-010 corrected, notes on what was re-opened, C-012 note. `claims.json` built from the registry and blocks. `run.json`: finished date from the system clock, citation verification, verification context. Group summaries and the Phase 5 close-out carry a line on the Phase 7 changes. | `citations.json`, `claims.json`, `run.json`, `03_scrutiny/group_C.md`, `group_D.md`, `group_E.md`, `05_methods.md` | — | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The two corrected sources are cited only for the narrowed statement (B-06, I-3) and for the uses confirmed as written; no phase file still says that collinear BiFeO3 in general has spin-split bands, that C-001 reports a reversal with ferroelectric switching, that the signs of Fig. 2b give [1̄00] as the consistent result, or that the text contradicts Fig. 3a.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-012 (ref. 41 of the paper): named as the benchmark for checklist item P-30 and for the standard stated in methods Topic 6 (functional, Hubbard U and a q = 0 reference for a spin-spiral calculation). Both are marked as unverified judgement where they appear. No verdict, and no part of a Major finding, rests on it.

Read as abstracts only, and so stated in the synthesis: C-009, C-010, C-011, C-013. The confidence of the claims that lean on C-013 for the locking of handedness to polarization (A-06, A-08, E-03) is Medium.

Validator. `validate_review.py` passes with no errors and no warnings (output in the hand-over). `build_claims.py` gives nine warnings, all for claim texts the mechanical match cannot find; section 3 lists the hand check of each.

Not done: the Author Correction to ref. [9] and ref. [27] were not opened, as the synthesis already states; neither bears on a Major finding.
