# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced the review; same model)
Web access: yes

## 1. Sources

No source had a result of error or could not open.

Valid: C-001 to C-008 and C-010 to C-017 (16 sources). Record lookup: 15 matched at first; C-003 showed a year mismatch because the reference gave the journal year (2026) with the arXiv identifier (2025). The reference now names the arXiv version, with the journal citation in the note; second lookup: 16 matches. Quotations for all 16 were matched against the downloaded text (C-004, C-006 and C-007 needed a non-layout extraction because of two-column pages). The sources behind Major findings and Contradicted verdicts (C-001 to C-004, C-006, C-007) were opened at the passages relied on. Several were read as arXiv versions, as the notes say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 filling, limits −50, −52, −56 meV | 5.1, 7.2·10¹² (and 1.5·10¹³ at −57) | 4.7, 6.8·10¹², 1.3·10¹³ cm⁻² | Fig. 3b bar heights measured by pixel, 2 meV bars, × 2.135·10¹⁴ cm⁻² per state per cell | no; corrected |
| D-02 Fig. 3c energies | k1 −56, minimum −58.5, k2 −50 meV; rise about 4 meV | −56.2, −58.6, −50.5 meV; rise 3.6 meV | dot centroids, 1.81 px per meV | yes |
| E-04 wave vector | Qx 0.18 Å⁻¹; window ±0.08 Å⁻¹ "measured" | 0.183 Å⁻¹; fitted band about ±0.08 to ±0.09; raw data reach ±0.15 | 0.11 × 2π/3.770 | vector yes; "measured window" corrected to fitted band |
| E-02 map | strongest intensity at Qx ≈ 0 | same | Fig. 3d read | yes |
| F-02 total widths | 80–120 meV | about 70–110 meV | inset MDC width 0.03–0.035 Å⁻¹ × 2.5–3.5 eV Å | approximately; range widened |
| D-05 splitting | 17 meV | 17.3 meV | Fig. S3 peaks at 98.8 and 116.1 meV | yes |
| E-05 density | 1.32·10¹³ cm⁻² | 1.32·10¹³ | 0.062 × 2.135·10¹⁴ | yes |
| E-04 supercell area | 62 nm² | 61.8 nm² | 9.3 × 3.770 Å × 14.2 × 12.421 Å | yes |
| G-04 15a filling | 2.85·10¹³ cm⁻² | 2.85·10¹³ | 2 / (15 × 46.8·10⁻¹⁶ cm²) | yes |
| A-06 states in 7 meV | 0.002 per cell | 0.0019 | 0.27 × 0.007 | yes |
| C-08 splitting | 57 meV | 57 | 7 + 50 | yes |

The Fig. 3a momentum extent was judged from the 3D projection and is the least precise of these.

## 3. Quotations

All 50 claim texts were compared with the paper's text by script: 44 exact; F-04, G-02 and G-08 match as words (citation numbers and spacing); E-02, E-04 and G-04 were not found and were checked by hand (symbols in Q*, an ellipsis, and a hyphen split across lines) and are correct. C-01's claim text had dropped the opening words "Together with DFT calculations," which change its strength; restored, and it now matches exactly.

## 4. Consistency

claims.json was built from the registry and the blocks; the script reports no problems. The synthesis table was updated for every changed claim.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The sentence says "together with DFT", p. 7 states the conduction edge is unseen, p. 12 says "strong evidence" | no (qualifier had been cut) | quote restored, answered; confidence High to Medium; stays Major (headline, narrower form) | p. 4 still says "unambiguously confirm" |
| D-02 | Maxima at Γ and near Λ with lower states between force a saddle; p. 8 states the fragility | no | verdict lowered to Supported; severity removed | Fig. 2a, 2c, 3a, 3c and p. 8: the existence of the singularity, which is what is claimed, survives; its position and energy are the weak part, carried in D-03 |
| D-03 | −52 meV is the histogram peak; a 5 meV device shift would move the whole histogram | partly | numbers corrected; device figure no longer used to move the limit; stays Major | Fig. 3c's −50 and −56 meV still leave the filling open |
| E-02 | Q* is the largest peak along the chain direction | yes, in the block | severity lowered to Minor | Fig. S4 and p. 9: nesting assignment and density argument stand |
| E-04 | A side remark; deep states make the response small; no conclusion uses it | no | severity lowered to Minor; confidence Medium | p. 10 and the summary on p. 12 rest on Q* and other arguments, not on this vector |
| E-05 | The summary's mismatch uses the transport density, not the VHS filling | no | severity lowered to Minor | p. 12: the mismatch survives any VHS filling |
| F-02 | The claim is only that the maps show no crossover; the constant is defect scattering | no | verdict lowered to Supported; severity removed | Fig. 4b caption and Fig. 1d, 2: bands remain defined, no growth in width |
| F-03 | Hedged "suggest"; p. 12 notes filling sensitivity | yes | none; stays Major | the abstract carries no such limit |
| G-01 | Pages 9–10 mean VHS-scattering anomalies and assign the signal to the superlattice phase | partly | answered; preprint features now described as belonging to the superlattice state; stays Major | the abstract says "no anomalies" without the limit |
| G-02 | p. 9 and p. 12 say the conduction band may differ and needs gated ARPES | yes | none; stays Major | the abstract and p. 10 draw the conclusion for the whole phase diagram anyway |
| G-05 | Hedged "may"; gated devices and the superlattice phase may break inversion; ref. 24's preprint says the lattice permits a Berry curvature dipole | partly | severity lowered to Minor; confidence Medium; verdict stays Contradicted | p. 11 wording and the summary on p. 12, which does not use it: every conclusion stands once the symmetry breaking is named |
| G-06 | Hedged "broadly support"; the summary asks for gated ARPES | no | severity lowered to Minor | p. 12 states the limitation |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Bar integration of Fig. 3b about 5–10 % high; a −57 meV limit with no source in the paper; device shift used as a limit | recomputed; range 5·10¹² to 1.3·10¹³ | group_D, group_E, synthesis | D-03, E-05 | no |
| 2 | C-01 quotation omitted its DFT qualifier | restored | registry, group_C, synthesis | C-01 | no (confidence Medium) |
| 3 | Ref. 24 jump and peak not identified as superlattice-state features; no peak in its first device | stated | group_G, ref_24, synthesis | G-01, G-02 | no |
| 4 | Ref. 24's statement that the lattice permits a Berry curvature dipole was missing | added | group_A, group_G, ref_24, citations | A-04, G-05 | no (A-04 confidence Medium) |
| 5 | "±0.08 Å⁻¹ measured window" | fitted-band window | group_E, synthesis | E-04 | no |
| 6 | Defence pass results (section 5) | verdicts and severities changed; issues renumbered; Fig. 3c crop removed with its issue | group_D to G, synthesis, figures | D-02, E-02, E-04, E-05, F-02, G-05, G-06 | D-02 and F-02 yes |
| 7 | C-003 reference mixed journal year with arXiv identifier | cites the arXiv version | citations, synthesis | G-01, G-04, G-10 | no |
| 8 | Verification recorded as partial although every source relied on is confirmed | set to all | run.json, synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Statements about refs. 22, 24 and 26 rest on their arXiv versions; the published versions may word them differently.

Final counts: 25 Supported, 20 Partially Supported, 3 Contradicted, 2 Unsupported, 0 Cannot Evaluate; 0 Critical, 5 Major, 20 Minor.
