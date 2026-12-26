# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning behind them)
Web access: yes (arXiv, export.arxiv.org and Crossref; publisher sites return HTTP 403)

## 1. Sources

Sources cited in phases 1 to 6 were collected by searching the files for citation ids, DOIs, arXiv identifiers and URLs. The draft table held seven (C-001 to C-007). Four more are cited by the review only through their bibliographic records (Phase 1 record checks whose result the review states); they had no entry and were added as C-008 to C-011.

All seven sources in the draft table were downloaded again in this run from arXiv and read as full text; every quotation the review attributes to them was matched against the downloaded text (33 quotations, all found). `verify_citations.py` reports 11 matches for the 11 records.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Privorotskii et al., J. Appl. Phys. 50, 7732 (1979), the paper's ref. [25] | metadata | could not open | — | kept as unverified; only the remark on the printed title ("thin" for "thick") rests on it, and the Crossref record read in this run has "thick" |
| C-009 | Azovtsev and Pertsev, Phys. Rev. B 94, 184401 (2016), the paper's ref. [8] | metadata | could not open (not opened: only a spelling remark rests on it) | — | kept as unverified; the Crossref record and the arXiv listing 1512.09051 both give "Azovtsev" |
| C-010 | Mendes et al., Phys. Rev. B 104, 014408 (2021), the paper's ref. [20] | metadata | could not open (publisher 403; no arXiv version found by title search) | — | kept as unverified; F-04 already says the article was not opened and is Cosmetic with confidence Low |
| C-011 | Cunha et al., Appl. Phys. Lett. 106, 192403 (2015), the paper's refs [16] and [17] | metadata | could not open (not attempted beyond the record) | — | kept as unverified; no finding rests on it beyond the title printed in the paper |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources, all full text, read as arXiv preprints).

Points checked in the full texts because a Critical or Major finding or a Contradicted verdict rests on them:

- C-004 (Zhao et al.): 127.86° Y-X LiNbO3; wavelength 12 μm; delay line 438 μm; f0 = 325 MHz; velocity 3912 m/s; gate "centered at 145 ns and spanning over 45 ns"; harmonics 3rd to 13th launched, 3rd, 5th, 7th and 11th studied; "peaks for transmission power near the FMR field are also observed"; "both attenuation and amplification of the phonon transport is possible"; features present at 60° and absent at 90°; SAW-driven linewidths "approximately 1.7 times larger than" the waveguide values in the text and "very similar" in the abstract. All as the review states (A-03, A-06, D-04, F-01, F-02, I-2, I-3, I-6).
- C-001 (Weiler et al.): "In resonance, the SAW transmission is attenuated"; absorption dips that "shift to higher magnetic fields" with frequency; a time-domain window against crosstalk; linewidths "considerably higher" than in conventional FMR. As stated (E-01, F-02, D-04).
- C-002, C-003: the quoted sentences are present and say what F-02, E-03 and E-04 use them for.
- C-005, C-006: "Spin-pumping leads to enhanced Gilbert damping" and "The enhanced damping due to the loss of energy and angular momentum" are present (F-03, Contradicted).
- C-007: Ms = 1333 emu/cm³ (sputtered) and 1400 emu/cm³ (bulk fcc Co) are present.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, D-06, I-1: Kittel field of the 7th harmonic | 92 Oe | 91.5 Oe | H = [−6.9 + √(6.9² + 4(2.24/2.8)²)]/2 kOe | yes |
| D-04, D-06, I-1: Kittel field of the 9th harmonic | 150 Oe | 150.1 Oe | same with 2.88 GHz | yes |
| C-04, D-03, D-05: Kittel field at 3.52 GHz | 222 Oe | 221.9 Oe | same with 3.52 GHz | yes |
| D-04: harmonic frequencies read from Fig. 1(b) | 2.24, 2.88, 3.52 GHz | 2.24, 2.87, 3.51 GHz | image looked at again; peak positions scaled between the 0 and 4 GHz ticks | yes |
| D-04, D-06: sweep ranges and arrows in Fig. 4 | 7th 30 to 121 Oe; 9th 121 to 201 Oe; arrows at 92 and 150 Oe; peak 3.8 dB at 221 Oe, feet 212 and 228 Oe | 7th about 30 to 121; 9th about 121 to 200; arrows at 92 and 150; peak 3.8 dB at 221, feet 213 and 228; the 11th trace starts near 172 Oe | image looked at again; positions scaled between the 100 and 200 Oe ticks | yes |
| D-04: uncertainty of the Kittel fields | ± 3 Oe | ± 2.5 Oe | dH = 2 f df /(γ² · 4πMeff) with df = 0.03 GHz at 2.24 GHz | yes |
| D-04: frequency with resonance field 1200 Oe | about 8.7 GHz | 8.73 GHz | 2.8 √(1.2 × 8.1) | yes |
| A-06, I-3: acoustic transit of 4.2 mm | 1.07 μs | 1.074 μs | 4.2 × 10⁻³ / 3912 | yes |
| A-06: transit at 5120 m/s | 0.82 μs | 0.820 μs | 4.2 × 10⁻³ / 5120 | yes |
| A-06: velocity needed to arrive at 145 ns | 29 km/s | 28.97 km/s | 4.2 × 10⁻³ / 145 × 10⁻⁹ | yes |
| A-06: distance covered in the gate window | 0.48 to 0.66 mm | 0.479 to 0.655 mm | 3912 × 122.5 ns; 3912 × 167.5 ns | yes |
| A-06: delay of the 438 μm line of C-004 | 112 ns | 112 ns | 438 × 10⁻⁶ / 3912 | yes |
| I-3 (new wording): gap between gate end and arrival | about 0.9 μs | 0.906 μs | 1.074 − 0.1675 | yes |
| A-03, I-3: velocity implied by 0.32 GHz and 16 μm | 5120 m/s | 5120 m/s | 0.32 × 10⁹ × 16 × 10⁻⁶ | yes |
| A-03, I-3: fundamental for 16 μm at 3912 m/s; its 11th harmonic | 245 MHz; 2.69 GHz | 244.5 MHz; 2.69 GHz | 3912 / 16 × 10⁻⁶; × 11 | yes |
| A-03: wavelength for 0.32 GHz at 3912 m/s | 12.2 μm | 12.2 μm | 3912 / 0.32 × 10⁹ | yes |
| E-01, E-04, I-5: 3.8 dB as a power factor | 2.4 | 2.40 | 10^0.38 | yes |
| C-04, D-03, D-05: width ratio | about 13 | 13 | 130 Oe / 10 Oe; the 130 Oe was read again from Fig. 2(a) (half-depth points near 137 and 274 Oe) | yes |
| C-04: Kittel field from 3.4 to 3.7 GHz (other) | 207 to 244 Oe | 207.5 to 244.4 Oe | Kittel formula | yes |
| B-03: five FMR points on the Kittel curve (other) | reproduced | 3.50, 5.09, 6.10, 7.02, 8.02 GHz at 220, 450, 630, 815, 1035 Oe | 2.8 √(H(H + 6.9)) with fields read from Fig. 2(b) | yes |
| B-03: 4πMeff against Co (other) | about 40% of about 17 kG | 39% of 17.6 kG (bulk); 41% of 16.8 kG (sputtered) | 4π × 1400 and 4π × 1333 emu/cm³ | yes |
| A-04: gap needed for the film (other) | about 6 mm | 6 mm | 4 + 1 + 1 | yes |

One statement that follows from these numbers was wrong: the synthesis (I-3) and the C-09 block said the gated window "is where electromagnetic signals arrive". Direct crosstalk arrives near zero delay, as the review's own Topic 1 says, so the stated window (122.5 to 167.5 ns) contains neither the crosstalk nor the surface wave. Corrected (section 6, correction 1).

## 3. Quotations

All 38 claim texts were matched against the paper's plain text by `build_claims.py`: 36 exact, 1 as words only (F-04) and 1 not found (F-06). Both were checked by hand and are verbatim; the mismatch comes from words hyphenated across a line break in the extracted text ("magnon–\nphonon", "lowpower"). Neither belongs to a Critical or Major finding.

Every other quotation from the paper in the registry, the scrutiny blocks, the reference files, the methods file and the synthesis was matched against the paper's text by a whitespace- and hyphen-insensitive search. All were found except quotations that the review marks as abridged with an ellipsis (the abstract and conclusion sentences listed in the registry header, and four in `ref_1.md`, `ref_12.md` and the synthesis), and three figure labels that are not in the text layer ("FMR Signal (a. u.)", "3th", "Phononic Pumping"); the labels were confirmed on the images of Figs. 1(b), 2 and 4. No misquotation or wrong location was found.

## 4. Consistency

`build_claims.py --write` built `claims.json` from the registry and the blocks; `validate_review.py` finds no difference between the blocks, the table in Appendix A and `claims.json`. No verdict, severity or confidence differed.

One inconsistency in the draft: `run.json` had citation verification `partial` and the synthesis header had `all`. Both are now `partial`, which is what `citations.json` gives after C-008 to C-011 were added (correction 2).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (I-1) | The Kittel fit has data only from 3.5 GHz up; at 92 and 150 Oe the film may be unsaturated or anisotropic, so the 7th and 9th harmonics need not be on resonance; and the magnetoelastic drive is weaker at lower frequency. | yes, in the block (Alternatives) and in I-1: the paper does not argue this, calls the Kittel curve "the fundamental reference" and draws it from the origin (Fig. 2b), and its Fig. 4 marks 92 and 150 Oe with arrows. | none. Re-rated: a headline claim (Abstract, sentence 5) whose stated criterion fails on the paper's own fit; the only narrower form is the bare observation D-01 to D-03, which is not a statement about the FMR condition. Critical. | — |
| D-06 (I-1) | "Experimentally accessible window" means the field range swept for each harmonic, chosen away from resonance. | yes: each sweep shown (30 to 121 and 121 to 201 Oe) contains its Kittel field. Ranges and arrows re-read from Fig. 4 in this phase. | none. Re-rated: if right, the headline claim D-04 does not stand. Critical. | — |
| E-01 (I-2) | The feature needs the Co film, sits at the independently measured FMR field, and transmission peaks near FMR have precedent [C-004]; a misprinted gate value does not change the data. | yes, in the block: the observation is granted (strongest reading), the precedent is cited, and the three additions (acoustic, FMR-driven, net gain) are each tied to a missing measurement. | none. Re-rated: the headline is a statement about phonon transport and its cause; what the evidence supports is a transmission feature of unidentified nature, which is not a narrower form of that statement. Critical. | — |
| E-02 (I-2) | Magnetoelastic excitation of FMR by SAWs is established for Ni/LiNbO3 (refs [1], [2]); coincidence with the Kittel field is the standard signature. | yes: the block grants the precedent and names what identifies it there (absorption, angle dependence, tracking), none of which is shown; θ is not stated. | none. Re-rated: headline, no narrower form about SAW or magnetoelastic drive is shown. Critical. | — |
| E-03 (I-2) | A 3.8 dB rise is large, so "efficient" is fair. | yes: no efficiency, power or energy balance is given, and the magnons have no source other than the SAW. | none. Re-rated: headline, no narrower form keeps the direction of transfer or "efficient". Critical. | — |
| A-06 (I-3) | "4.2 mm" may be the chip or film size and the true IDT separation shorter; or the gate values are a misprint. | yes, in the block (Alternatives): a line of about 0.5 mm would fit the gate but not the 4 × 4 mm² film; Fig. 1(a) labels the gap 4.2 mm (image checked). Either reply leaves the acoustic nature unshown. | none on verdict or severity. Wording about what the window contains corrected (correction 1). Re-rated: the headline needs evidence it lacks (time-domain data) and could survive with it. Major. | — |
| C-07 (I-4) | The gate removes electromagnetic crosstalk, and the reference was measured "under identical experimental conditions". | yes: the reference has no film, so it cannot test film-mediated coupling; the gate as stated cannot be relied on (A-06). | none. Re-rated: headline that survives in a narrower form (the feature needs the Co film). Major. | — |
| C-09 (I-4) | Same as C-07. | yes, after correction 1 (the draft's reason, that the window "is where electromagnetic signals arrive", was wrong; the corrected reason is that what the window contained is not identified). | answered with evidence (block reworded); verdict and severity unchanged. Re-rated: a substantial conclusion narrowed to "the substrate is excluded". Major. | — |
| D-05 (I-4) | The enhancement is seen only at the Kittel field; that is what "exclusively" says. | yes: the block grants this reading and shows the condition is also met at two harmonics without enhancement. | none. Re-rated: headline surviving in a narrower form. Major. | — |
| E-04 (I-5) | Zhao et al. [C-004] model peaks as phonon generation, so energy return has precedent. | yes: the block and I-5 cite that precedent and say a positive feature is not excluded in principle; the paper offers no model. Appendix C states that the bound is a first-principles argument, not a device calculation. | none. Re-rated: the mechanism conclusion needs evidence it lacks. Major. | — |
| E-05 (I-4) | Crosstalk is broadband and would not be localized in field. | yes: coupling to the film's FMR is localized at the same field, as the paper's own Fig. 2(a) shows. | none. Major. | — |
| E-06 (I-5) | The mechanism follows from the resonance matching shown. | yes: it is the sum of E-01 to E-05; the term is not defined and no alternative is tested. | none. Major. | — |
| F-01 (I-6) | Ref. [12] is on Ni, shows peaks beside dips and speaks of phonon generation, not "magnon pumping"; this is the first report for Co. | yes: the block gives the Co-only reading and notes the paper does not make it. The quotations from [12] were re-read in full text in this phase. | none. Re-rated: the priority claim must be narrowed. Major. | — |
| F-02 (I-6) | Earlier work showed attenuation, not enhancement. | yes: the sentence says "influence ... on coherent phonon transport", which refs [1], [2] and [12] measure; [12] also reports increases. | none. Major. | — |
| F-05 (I-5) | An outlook sentence may be generous. | yes: it asserts "direct experimental evidence" of efficient conversion, which is E-03. | none. Major. | — |

No verdict, severity or confidence was changed by the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The synthesis (I-3) and the C-09 block said the gated window "is where electromagnetic (and early spurious) signals arrive". Direct crosstalk arrives near zero delay, so the stated window (122.5 to 167.5 ns) contains neither it nor the surface wave (1.07 μs). The C-07 block's sentence on the gate used the same loose reasoning. | Reworded: the window closes about 0.9 μs before the surface wave arrives and is later than direct crosstalk; what it contained is not identified, so the gate cannot be relied on to have removed crosstalk. | `06_synthesis.md` (I-3), `03_scrutiny/group_C.md` (C-07 Alternatives, C-09 Internal evidence) | A-06, C-07, C-09 | no |
| 2 | Four of the paper's references whose Crossref records the review states facts from ([25], [8], [20], [16]) had no entry in the citations table, and the synthesis header said citation verification `all` while `run.json` said `partial`. | Added C-008 to C-011 with access `metadata` and status `unverified`; tagged the statements that rest on them; set citation verification to `partial` in the synthesis header; added rows to Appendix B, a line to section 6 and a line to Appendix C; added C-010 to the basis of F-04. | `citations.json`, `06_synthesis.md`, `01_checklist_and_references.md`, `03_scrutiny/group_F.md`, `05_methods.md`, `claims.json` (rebuilt) | F-04 (basis only) | no |
| 3 | The note of C-004 did not record the linewidth statement the review takes from it (C-04, D-03, I-2). | Added the quotation "approximately 1.7 times larger than" to the note. | `citations.json` | C-04, D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found to be in error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-008 (the paper's ref. [25]): the remark that the paper prints "thin" where the record's title has "thick" (synthesis section 4; Phase 1).
- C-009 (ref. [8]): the remark that the first author's name is printed "Azovtesev" (synthesis section 4; Phase 1).
- C-010 (ref. [20]): F-04, Partially Supported, Cosmetic, confidence Low; the block says the article was not opened.
- C-011 (refs [16], [17]): no finding; cited in Phase 1 as a record that matches.

No Contradicted verdict and no Critical or Major finding rests on an unverified source. The seven sources those findings use were read in full text, as arXiv preprints, in this phase.
