# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper but not the reasoning that produced them)
Web access: yes

## 1. Sources

Sources whose result is error or could not open. No source was found to be misattributed, unsupported or nonexistent. Two could not be opened beyond the record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Peterson et al., NIM A 803, 24 (2015) (paper's ref. [5]) | metadata | could not open (publisher and OSTI hosts not reachable; Semantic Scholar elides the abstract) | none | kept, status unverified; B-02 does not rest on it alone (event-mode filtering by laser timing is in C-004) |
| C-008 | ORNL Orange cryostat page (about 1.5 K base) | none | could not open (host not reachable) | none | kept, status unverified; A-01 stays Supported because the 1.6 K figure is the paper's own no-load specification, and the review marks the outside value as unchecked |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Record check by `scripts/verify_citations.py`: C-001 to C-007 match their records (C-003: the Crossref title carries MathML, compared by hand with the arXiv title); C-008 has no identifier. No correction or retraction was reported.

Checks of content, made against the source text in the work folder:
- C-002 (paper's ref. [2]): searched for fibre, laser, photoexcit-, pump and time-resolved. The only fibre mention is "highly efficient high-power crystal and fiber lasers" as background; no laser excitation or platform. The review's finding on C-02 stands. It does contain the Kramers-doublet pseudo-spin-1/2 statement used for E-02 and the "optical gap of approximately 5 eV" for YbAlO3.
- C-001 and C-004: the quotations used (detailed balance and "thermodynamic temperature becomes ill-defined"; neutron pulse "around 60 µs depending on the instrument setting"; "to prevent sample overheating"; TTL synchronisation with the 60 Hz pulses; laser pulse sequences filtered by event data; "conventional INS spectrometers currently only perform steady-state measurements") were found in the text.
- C-003: TSR = 7.6 K, "gapped broad spinon-like continuum" above it, sharp single-magnon mode below, continuum near 0.6 meV: found.
- C-005: the Phase 4 text said the abstract of Awschalom et al. does not mention rare-earth ions. That was wrong: the abstract names "rare-earth ions in solids", "long-lived quantum memory" and "quantum networks". Corrected (see section 6).
- C-006: the Phase 4 file kept no verbatim quotation. A quotation was taken from the abstract on the arXiv record of the same paper.
- C-004 record: the arXiv title ("... capability at HYSPEC") differs from the journal title ("... for inelastic neutron scattering"); the journal record (RSI 95, 033902, 2024) matches the authors and year in Crossref. The review already says it read the preprint.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | about 15 W/cm² mean irradiance, 3 W, 2.5 mm radius | 15.3 W/cm² | 3 W / (pi x 0.25² cm²) = 3 / 0.196 | yes |
| A-03 | about 61 W/cm², 2.5 mm diameter | 61.1 W/cm² | 3 W / (pi x 0.125² cm²) = 3 / 0.0491 | yes |
| A-03 | Gaussian peak about twice the mean | 2 | peak 2P/(pi w²) against mean P/(pi w²) over a disc of radius w | yes |
| C-06, Topic 3 | 8 pulses span 133 ms; 7 intervals 116.7 ms | 133.3 ms; 116.7 ms | 8 / 60 s; 7 / 60 s | yes |
| C-06 | 112 ms label against 116.7 ms, 4 percent | 4.0 percent (4.7 ms) | (116.7 - 112) / 116.7 | yes |
| B-03 | 16 ms is 300 to 800 times the 20~50 microsecond pulse width | 320 to 800 | 16 ms / 50 µs; 16 ms / 20 µs | yes |
| C-05 | 7.6 K against "near 8K", about 5 percent | 5.3 percent | (8 - 7.6) / 7.6 | yes |
| D-01 (5) | about 0.4 meV per 4 K; lobe spacing 0.15-0.2 meV gives 1.5-2 K if linear | 1.5-2 K | 0.4 meV / 4 K = 0.1 meV/K; 0.15 / 0.1 and 0.2 / 0.1 | yes (the review marks linearity as an assumption, and the two maps straddle the 7.6 K transition) |

Figure readings were repeated from the embedded image (1772 x 373 px) enlarged 2 to 3 times: Fig. 2B bands at about 0.85-1.05 meV and -0.9 to -1.05 meV, L to about 1.7-2.0; Fig. 2C L to about 2.8; Fig. 2D: 112 ms trace zero with error bars at about 0 and 0.55-0.95 meV; negative lobe about 0.6 meV and positive lobe about 0.75-0.85 meV at 32-64 ms; at 80 ms a positive bump at about 0.4-0.6 meV and a negative dip at about 0.65 meV; 0 ms and 96 ms near zero. All agree with the review within the stated +/-0.05 meV.

## 3. Quotations

All 29 claim texts matched the paper text exactly (`build_claims.py --paper`: 29 exact, 0 not found). Every other quotation of three or more words in files 00 to 06 was matched mechanically against the paper text and the source texts in the work folder (after removing line-break hyphens and normalising quotes). The matches that failed were reviewed by hand: all were text between two quotations or labels read off the schematic (for example "Orange He Cryostat"), except one. In `03_scrutiny/group_C.md` (C-06), the phrase "the difference over" was not verbatim (the paper has "a difference over the last neutron pulse"). Corrected. Locations of the claims were checked against the paper (Sec. I, II.A, II.B, II.C, caption of Fig. 2); no mislocation found.

## 4. Consistency

The verdict, severity and confidence of every claim were built from the scrutiny blocks into `claims.json` and compared with the synthesis table: no difference before Phase 7 changes. One change made in Phase 7: E-01 confidence Low to Medium, applied in the block, the synthesis table and `claims.json` (section 6). The Phase 0 list of headline claims (file 00, section 7) is wider than the registry, which marks as headline only the three claims that the title and abstract depend on (F-01, F-02, F-04), as Phase 2 says; D-01, C-01 and C-02/E-05 are in the Phase 0 list but not marked headline in the registry. The registry governs. The choice was checked on the merits and kept: the abstract does not state the cooling reading (it speaks of thermalization dynamics, F-04), and D-01 is a tier-3 interpretation in Sec. II.C. No severity depends on it as written; were D-01 marked headline, the rubric's headline rule would need it to be Critical or Partially Supported, a change of verdict or severity that the evidence does not call for.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Unsupported, Major) | The text hedges ("indicates", "could be a sign"), is a two-page proceedings, and defers details to the accompanying presentation (Sec. II.C: "More details about our initial results ... will be discussed in the accompanying presentation"). The reference frame is the last frame before the next laser firing, and the first frame (0 ms) and the 96 ms frame return to zero, so the pattern is transient and laser-linked. The 6 K and 10 K maps give the temperature scale (higher mode energy means colder), and at 32-64 ms the mode is higher than at the reference. | yes: I-1 and D-01 block (reference unstated, sign reversal at 80 ms, no sample temperature or laser timing, no laser-off run, heating and non-thermal alternatives; the deferral is noted). A sentence on the hedging and the deferral was added to I-1 in Phase 7. | none (Major kept) | Sec. II.C p. 2 ("Counterintuitively, the nature of the spectral shift indicates a cooling of the Yb spins by each laser pulse") and Fig. 2D: the claim is stated as an indication, the traces reverse sign at 80 ms, and no laser-off cycle or sample temperature is shown. Re-rated on the rubric's tests alone: the cooling reading is the paper's only physical conclusion, so if the finding is right the conclusion must be weakened or given the missing control, and the observation (a delay-dependent shift) survives; that is Major, not Minor. The paper's own hedge covers the mechanism of D-02, not the cooling reading, and so does not reduce it to Minor. |
| F-01 (Partially Supported, Major, headline) | A method report need not show every output; HYSPEC data are momentum-resolved by construction (Fig. 2B, C; Fig. 2D says "integrated along the wave-vector direction"); the paper says the first measurements and platform details are in the presentation and ref. [6]. | yes: I-2, B-05, A-05, C-01, F-01 block | none | The headline rule (Partially Supported headline gives Major) applies: "momentum- and frequency-resolved magneto-optical measurements" is established only for frequency-resolved, frame-resolved data and static momentum-resolved maps (Fig. 2B-D), with no optical signal and no momentum-resolved time slice. A narrower statement stands, so Major and not Critical. |
| F-04 (Partially Supported, Major, headline) | Fig. 2D shows the spectrum evolving after a laser pulse and returning to the reference by about 96-112 ms, which is nonequilibrium relaxation; the demonstration is of the method. | yes: I-1, F-04 block (no extracted time constant, no heating separation, one material for "magnets", "We demonstrate" against the text's deferral of "the first measurements") | none | Abstract 3 and Sec. I p. 1 ("The accompanying presentation will demonstrate the first measurements employing this platform"), Fig. 2D. A delay-dependent change stands; thermalization and plural "magnets" are not shown, so Major (headline, narrower form stands). The paper's own deferral is a stated limitation, but the abstract goes on to say "We demonstrate", so the Minor ceiling for stated limitations does not apply. |

No Critical findings. No severity or verdict was lowered or raised.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase 3 and 4 said the abstract of Awschalom et al. (ref. [1]) does not mention rare-earth ions; it does ("rare-earth ions in solids", "long-lived quantum memory", "quantum networks") | Text rewritten; C-005 set to confirmed at abstract level; E-01 confidence raised from Low to Medium | `03_scrutiny/group_E.md`, `04_references/ref_1.md`, `06_synthesis.md` (table, Appendix B and C, section 2 and 6) | E-01 | no (Supported; confidence Low to Medium) |
| 2 | `ref_3.md` held no verbatim quotation (a summary only) | Quotation from the abstract of the arXiv record of the same paper added, with its URL | `04_references/ref_3.md` | B-05 | no |
| 3 | "the difference over" was not a verbatim quotation (C-06 block) | Replaced with the paper's words, "a difference over the last neutron pulse" | `03_scrutiny/group_C.md` | C-06 | no |
| 4 | Synthesis header said citation verification was pending; Appendix B said "provisional"; Appendix C said Phase 7 had not been run | Set to partial, final, and a note that Phase 7 was run separately | `06_synthesis.md` | none | no |
| 5 | Sentence on the paper's hedging and the deferral of details missing from I-1 (defence pass) | Added to I-1 | `06_synthesis.md` | D-01 | no |
| 6 | Model line of the synthesis did not mention Phase 7 | Added | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there were none), and no remaining statement that the abstract of [1] omits rare-earth ions.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Peterson et al.; record only), behind part of B-02, which is also supported by C-004 and is marked Medium; C-008 (ORNL cryostat page; not opened), behind a side remark in A-01, which rests on the paper's own no-load figure. In addition, the Yb3+ pump-wavelength statement in A-04 rests on recollection (no source id, Low confidence, marked in the synthesis). Sources C-003 and C-004 were read as arXiv preprints, not as published versions.
