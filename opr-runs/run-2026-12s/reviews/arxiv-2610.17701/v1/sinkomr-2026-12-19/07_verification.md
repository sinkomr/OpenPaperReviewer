# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the skill's phase files and the review folder, and had not seen how the review was produced. The sources behind the Major findings were fetched and read again (arXiv PDFs of C-001, C-002, C-003, C-006, C-007, C-009; the open-access article page of C-008; C-004 and C-005 re-checked for their quotations). Figure values were re-measured from new 300 dpi crops of PDF pages 14-17 (embedded images are at 200 ppi, so the crops are enlarged; the reading uncertainties below include that).

## 1. Sources

Step 1 (collect): the files of phases 1-6 were searched for every outside source. Five sources the review relies on or discusses had no entry: refs 31 and 32 (A-02), 54 (E-02), 55 (E-03, E-05) and 47 (B-03, F-02). They were added as C-019 to C-023, record-checked by DOI (Crossref), status unverified. `verify_citations.py` matched all records (one transient lookup failure for C-022 on one run, matched on retry); `build_claims.py --paper` matched 33 of 33 claim texts exactly.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Li et al. 2010 (ref 48) | full text (arXiv) | error in the review's use of it, not in the source | other | The review compared the printed k_F = 0.3 nm^-1, E_F = 300 meV (v_F = 1.5 x 10^6 m/s) with the thick-film surface-state velocity (3.32 x 10^5 m/s, from the text) and said "4.6 times". The relevant value is the 1 QL Fermi velocity, plotted in Fig. 4 of the source at about 4.6 x 10^5 m/s (+/-0.1), so the factor is 3.3. B-05, the synthesis, 05_methods and the ref 48 note were corrected; the status is corrected; B-05 stays Partially Supported, Minor, Low. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources, read in this phase; every recorded quotation was found in the source text, 10-24 words each). Specific checks:

- C-001 (Kong): "ZBCP alone is not enough to prove it", the list of tunnelling-barrier, field and temperature evidence, "intrinsic inhomogeneity ... reducing the number of vortices that host MZM" and "0 : 1 : 2 : 3" are all in the text. Imprecision fixed: the levels 0, 0.65, 1.37, 1.93 meV are for one vortex (Extended Data Fig. 1d); the ratios are summarised for seven vortices (C-03 block, I-2, ref 51 note).
- C-002 (Machida): about 80% and 40% of vortices host the zero-energy state at 1 T and 3 T; "chemical and electronic quenched disorders are apparently unrelated to the ZVBS"; correlations below 0.1. The review's description of the (absent) correlation with disorder is correct.
- C-008 (Chen 2018, ref 50): confirmed that it reports a half-odd sequence: peaks at +0.45, +1.2, +1.9 meV (ratio 1:2.7:4.2) assigned to mu = 1/2, 3/2, 5/2 ("not so far from the ideal case of 1:3:5"), nearest peaks at +0.5 and -0.6 meV, and "none of them shows the peak position exactly at zero". So ref 50 does not support "integer quantized"; the review is right.
- C-003 (Yan): interstitial Fe disrupts "the ideal 1:1 stoichiometry"; Te annealing gives superconducting stoichiometric FeTe, Tc about 13.5 K; "a Te-rich atmosphere may play a crucial role". The main text says nothing on topology; the review's use is correct.
- C-006 (Zhu): the 2e^2/h plateau against tunnel coupling is called "a hallmark of an MZM". C-007 (Xu): 1-3 QL films show zero-distance (conventional) splitting; 4-6 QL show finite-distance splitting; Fig. 2A is a 1QL film and the splitting grows linearly with r. Both as described.
- C-004 (Yi): the quotation is in the text (a footnote digit sits in the middle of it in the PDF extraction). It describes (Bi,Sb)2Te3/FeTe, so it supports A-02 in the family, not for Bi2Te3 alone. C-005 (Shao): thulium iron garnet/Pt skyrmions; no Bi2Te3/FeTe content; E-04 stands.

Not opened (record only, unverified): C-010 to C-018 and C-019 to C-023 (14 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-3: flux through the 68 nm window | 2.2, 3.3, 4.5 at 1.0, 1.5, 2.0 T | 2.23, 3.35, 4.47 | (68e-9 m)^2 x B / 2.07e-15 Wb = 4.624e-15 m^2 x B / 2.07e-15 = 2.234 B | yes; 2.2 per tesla; scale bars in Fig. 4B-D read 13.8 nm against the caption's 13.6 nm (68/5) |
| D-02: island flux (area from Fig. 3A scale bar) | area about 7000 nm^2, 3.4 flux quanta (1 T) | area about 1.1 x 10^4 nm^2, 5.3 flux quanta (3.7-6.9 for +/-30%) | scale bar 93 px = 20 nm, so 4.65 px/nm; traced outline (15 vertices, shoelace) 2.37e5 px^2 = 1.10e4 nm^2; x 1e-18 m^2/nm^2 x 1 T / 2.07e-15 Wb = 5.3. Island about 140 nm x 105 nm; the frame is about 160 nm x 115 nm, not the caption's 100 nm x 100 nm | no: review's area was too small. Corrected in D-02, 00_extraction, synthesis (I-3). The conclusion (one vortex in a few-flux-quanta island) is stronger. |
| C-03: |L-2|/|L-1| from text | 2.26 +/- 0.37 | 2.26 +/- 0.37 | 2.1/0.93; sigma = 2.26 x sqrt((0.13/2.1)^2 + (0.14/0.93)^2) = 0.37 | yes |
| C-03: L2/L1 from text | 2.48 +/- 0.60 | 2.48 +/- 0.60 | 1.96/0.79; 2.48 x sqrt((0.22/1.96)^2 + (0.17/0.79)^2) = 0.60 | yes |
| C-03: closeness to 2 and 3 | "within 1-2 sigma of both" | negative side 0.7 sigma from 2, 2.0 sigma from 3; positive side 0.8 and 0.9 sigma | (2.26-2)/0.37, (3-2.26)/0.37; (2.48-2)/0.60, (3-2.48)/0.60 | partly: worded more precisely now (ratios mildly favour integer; the zero level is the discriminator) |
| C-03: spacings from text | not stated | 1.17, 0.93, 0.79, 1.17 meV (+/-0.19, 0.18, 0.20, 0.28); mean |L+-1| 0.86, mean |L+-2| 2.03 | differences of adjacent levels | consistent with equal spacing within 1.4 sigma |
| C-03 / methods: Delta^2/E_F | 0.97, 0.43, 0.17 meV | 0.968, 0.426, 0.171 meV | 4.4^2/20, 2.92^2/20, 1.85^2/20 | yes |
| C-03: L-2 in Fig. 3G | about -2.45 meV, 0.35 meV (2.7 sigma) from text | mean -2.35, median -2.39 (21 marker centres), guide line near -2.37; difference 0.25-0.3 meV, 1.9-2.2 sigma | axis calibrated on the tick labels (172 px per mV at 3x enlargement, 0 at x = 644); marker centres by colour segmentation. Markers touch the left limit (-2.51 meV), so clipping is possible. Other levels: L-1 -0.98, L+1 +0.80 (median 0.73), L0 0.00, L+2 about +2.0 | partly: the discrepancy is real but smaller (reading uncertainty +/-0.05 meV); corrected in C-03, I-2, methods, extraction |
| C-01 / Fig. 2I ZBCP | FWHM about 1.0 meV; height about 1.5 times the outside-gap conductance | peak at -0.19 +/- 0.05 meV, height 1.14; FWHM 1.0-1.1 meV above the neighbouring in-gap minima (0.33, 0.44), 1.5 meV above zero; outside the gap (|V| 6-10 mV) 0.64-0.79, mean 0.70, so the ratio is 1.6 (1.4-1.8) | digitised black curve from a 3x enlarged 300 dpi crop (56.5 px/mV, 786 px per unit); conductance +/-0.03 | yes (within the stated uncertainties); "twice" is not met by 1.4-1.8 |
| A-04: inner coherence peak, Fig. 2I (red) | about -2.2 meV | -2.21 (outer -3.12, +2.96; dips -4.45, +4.52) | same digitisation | yes |
| B-05: hbar v_F | 1.0 eV nm; v_F 1.5 x 10^6 m/s | 1.0 eV nm; 1.52 x 10^6 m/s | 0.300 eV / 0.3 nm^-1 = 1.0 eV nm; / 6.582e-16 eV s | yes |
| B-05: comparison | "4.6 times the ARPES value" | 3.3 times the 1 QL value (4.6 x 10^5 m/s); 6.5 times if a parabolic band is assumed (2E_F/(hbar k_F) = 3.0 x 10^6 m/s) | 1.52e6 / 4.6e5 | no: corrected (see section 1) |
| B-05: effective mass | 1.14 m_e for k_F = 3 nm^-1; 0.011 m_e for 0.3 nm^-1 | 1.14 and 0.0114 | hbar^2/2m_e = 0.03810 eV nm^2; 0.0381 x 9 / 0.3 and 0.0381 x 0.09 / 0.3 | yes |
| B-05: QPI ring radius, Fig. 2F | 0.31 +/- 0.03 Angstrom^-1 (ten times k_F) | 0.28 +/- 0.02 Angstrom^-1 (2.8 nm^-1, 9.4 times k_F) | ring diameter 392 px against a 211 px bar of 0.3 Angstrom^-1 in the 3x crop | yes, within the uncertainties; left as 0.31 +/- 0.03 |
| Fig. 1I modulation | about 12% (0.2 meV peak to peak) | 12.5% | 0.21 / 1.675 | yes |
| C-04: decay lengths | 6% difference | 5.8% | (11.32-10.68)/11.0 | yes |

Reading uncertainties: energies in Fig. 3G +/-0.05 meV; conductance in Fig. 2I +/-0.03; the island area +/-30% (outline tracing); the QPI radius +/-0.02-0.03 Angstrom^-1.

## 3. Quotations

All 33 claim texts were matched against the paper's text by `build_claims.py --paper` (33 exact, 0 not found). All double-quoted strings of four words or more in the scrutiny blocks, the synthesis and the Phase 4 notes were matched against the paper and the opened sources by script: the unmatched ones were quote-pairing artefacts, labels or paraphrases in quotation marks (for example "FeTe is not superconducting", "number tuned by island size", "similar along two directions"), or quotations broken by a footnote digit or symbol in the PDF text (C-004, the Kong and Machida passages); the passages behind them were then read by hand in the sources and found correct. The nine recorded citation quotations of C-001 to C-009 were found in the sources. The first-draft quotation list contains no misquotation and no mislocation that I could find. Not verified word by word: the Phase 4 notes' paraphrases of sources not behind a Major finding (refs 25, 33, 56, 57 apart from the points above).

Paper details that matter to the Major findings were re-read: the abstract does say "discrete integer-quantized Caroli-de Gennes-Matricon states" without hedging (so C-03 remains a headline claim), "MZMs are observed in all measured vortices", and the caption of Fig. 3 gives no field (the text gives 1.0 T for the island, p. 4). Also noticed: the text says the two pairs of low-energy peaks have a spacing "about 0.7 meV", while the text values give 0.8-1.2 meV (not used in a finding).

## 4. Consistency

Compared: the verdict, severity, confidence and headline flag in each scrutiny block against `claims.json`, and the same with Appendix A of the synthesis (33 rows). No differences before this phase. After the change to F-01 (section 5), the block, claims.json (rebuilt) and Appendix A agree again. `claims.json` was rebuilt with `build_claims.py --paper ... --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 (stoichiometric) | "Stoichiometric" means non-alloyed binary compounds as against Fe(Te,Se) (intro p. 2 "Other stoichiometric candidates", Summary p. 7), and p. 6 gives a Te-rich growth mechanism | yes, A-07 block (narrow sense holds; interstitial-Fe-free FeTe not measured, and the paper's own p. 6 calls the film as-grown Fe1+yTe) | none | -- |
| C-03 (levels, integer) | Fig. 3G shows a zero level with near-equal spacing about it, which a half-odd sequence lacks; the text says only "approximately"; the spacing matches Delta^2/E_F (p. 5, Fig. 3H-I) | yes: C-03 block names the zero level as the discriminator; wording sharpened here (ratios mildly favour integer: 0.7 and 0.8 sigma from 2) | none; severity stays Major because the abstract states "discrete integer-quantized" levels without the hedge and the claim is headline and Partially Supported | -- |
| C-05 (compelling evidence) | Unsplit ZBCP (Fig. 3B-E), integer-like levels, ZBCP profile against a theory curve (Fig. 3H-I), and the intro calls the signatures "consistent with" MZMs | yes (tests missing: tunnel coupling, temperature, field, absolute conductance, other vortices) | none | -- |
| C-06 (FeTe origin of branch 2) | The text says "a natural assignment" (p. 6), a hedge | yes: the paper then writes "consistent with their distinct layer origins" (p. 6) and "originating from the Bi2Te3 and FeTe layers" (p. 7) and the abstract says "layer-derived", so the hedge is not carried through | none | -- |
| C-07 (stacked core) | Fig. 3 shows both families at one in-plane position and Fig. 4A is offered as a schematic | yes | none | -- |
| C-08 (all measured vortices) | Fig. 4B-D show zero-energy features at each vortex at 1.0-2.0 T | yes (maps are not spectra; the number measured is never given) | none | -- |
| D-01 (one, two, three Majorana vortices) | The counts follow flux quantisation (about 2 per tesla) and each feature is a zero-energy peak | yes (the counts agree with flux quantisation; Majorana character is not shown) | none | -- |
| D-02 (island size and field) | The island of Fig. 3A holds one vortex at 1.0 T and Fig. 4 shows the field dependence | yes; the new area estimate (5 flux quanta, not 3) strengthens it | none (numbers corrected) | -- |
| D-03 (controlled platform) | Islands confine vortices and the number rises with field (Fig. 3A, 4B-D) | yes (narrower statement stated) | none | -- |
| E-02 (Dirac cone in Te-annealed FeTe) | Figs. S6, S7 show it | yes (not supplied; Cannot Evaluate) | none | -- |
| E-03 (FeTe topological origin) | The text says only that the observations "support a scenario" and that the origin "is puzzling" (p. 6): a stated hypothesis | yes in part: the title, abstract and summary then speak of Majorana modes and of an FeTe origin without that hedge, so the conclusions go on to ignore it | none | -- |
| F-01 (advantage over Fe(Te,Se)) | The sentence (p. 7) says the route is "distinct from" alloyed systems in which inhomogeneity "can obscure" signatures: a contrast, not a measured advantage; the intro (p. 2) has the same motivation with refs 24, 25 | no | severity lowered Major to Minor; verdict stays Unsupported | p. 7, "Our results further establish a stoichiometric heterostructure route to Majorana physics, distinct from alloyed Fe(Te,Se) systems in which chemical inhomogeneity can obscure ..."; the contrast is hedged, no other claim depends on F-01 (D-03 and C-05 carry the Majorana evidence and are Major), so softening "establish" leaves every conclusion standing |

Verdicts were not changed. Section 3 of the synthesis lost its issue I-6 (F-01), which moved to the minor points in section 4; Appendix A and `claims.json` show F-01 as Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Island area for Fig. 3A estimated at 7000 nm^2 (3.4 flux quanta); the 20 nm scale bar gives about 1.1 x 10^4 nm^2 (5.3 flux quanta, 3.7-6.9). The Fig. 3 caption's 100 nm frame and the field are not stated consistently | Corrected; frame/caption mismatch and missing field noted | 03_scrutiny/group_D.md, 00_extraction.md, 06_synthesis.md | D-02 | no |
| 2 | L-2 in Fig. 3G read as -2.45 meV (0.35 meV, 2.7 sigma from text) | Re-measured: -2.35 (median -2.39); 0.25-0.3 meV, about 2 sigma | 03_scrutiny/group_C.md, 06_synthesis.md, 05_methods.md, 00_extraction.md | C-03 | no |
| 3 | Ratio statement "within 1-2 sigma of both" | Gave the sigma distances per side; zero level is the discriminator | 03_scrutiny/group_C.md, 06_synthesis.md | C-03 | no |
| 4 | v_F comparison used the thick-film Fermi velocity (3.32 x 10^5 m/s) and gave "4.6 times" | Compared with the 1 QL value from Fig. 4 of ref 48 (4.6 x 10^5 m/s): 3.3 times | 03_scrutiny/group_B.md, 06_synthesis.md, 05_methods.md, 04_references/ref_48.md, citations.json (C-009 corrected), claims.json | B-05 | no |
| 5 | Kong's levels "in seven vortices" | Levels are for one vortex; ratios summarised for seven | 03_scrutiny/group_C.md, 06_synthesis.md, 04_references/ref_51.md | C-03, C-05 | no |
| 6 | Five sources discussed in the review had no citations entry (refs 31, 32, 54, 55, 47); A-02 listed refs 31-33 as consistent with its statement with only ref 33 opened | Added C-019 to C-023 (unverified, metadata); A-02 block and synthesis say refs 31, 32 were not opened; synthesis counts, Appendix B and C updated | citations.json, 03_scrutiny/group_A.md, 06_synthesis.md | A-02 | no |
| 7 | F-01 rated Major | Lowered to Minor (section 5) | 03_scrutiny/group_F.md, 06_synthesis.md (I-6 removed, minor bullet added, Appendix A), claims.json | F-01 | severity only |
| 8 | Synthesis Appendix B showed C-009 as confirmed | Now corrected | 06_synthesis.md | -- | no |

Final sweep: after corrections, a search of every phase file for the superseded values (2.45 meV, 2.7 sigma, 7000 nm^2, 3.4 flux quanta, 4.6 times the ARPES value) found none in use, and no source marked as an error (C-009, in its first use) is still used with the erroneous comparison.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref 42; F-02, B-02), C-011 (F-03), C-012 (E-04), C-013 and C-014 (C-07), C-015 (A-05), C-016 (B-02), C-017 and C-018 (C-05; refs 34 and 35, judged from titles only), C-019 and C-020 (A-02), C-021 (E-02), C-022 (E-03, E-05), C-023 (F-02). None of the Major findings rests on an unverified source alone; the Major findings that cite outside literature (C-03, C-05, C-08, A-07, E-03, F-01) rest on C-001, C-002, C-003, C-006, C-008, all read in full. No finding is Critical or Contradicted.
