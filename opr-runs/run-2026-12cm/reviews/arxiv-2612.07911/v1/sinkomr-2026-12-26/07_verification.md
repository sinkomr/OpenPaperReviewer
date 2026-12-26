# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kaitila 2007 (ref. 44) | abstract | could not open (full text) | — | stays unverified; no finding rests on it |
| C-011 | Mao et al. 2020 (record at ref. 35) | metadata | could not open (record only) | — | stays unverified; used only for the reference-list note |
| C-012 | McCord 2015 (record at ref. 38) | metadata | could not open (record only) | — | stays unverified; used only for the reference-list note |

Record lookup (`verify_citations.py`): 12 of 12 match. The recorded quotations of C-001, C-005 and C-010 were matched mechanically against the saved full texts. Abstract-level quotations (C-002 to C-004, C-006 to C-008) were taken as recorded in Phase 4 and not reopened; no Critical or Major finding or Contradicted verdict rests on them after the change to E-02.

Valid: C-001 to C-008, C-010 (9 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 geometric C0 | 5.0–5.8 pF | 5.0–5.8 pF | ε0·(9–10.5)·π(100 µm)²/500 nm | yes |
| D-01 kt², EB 60 µm | 17.5 % | 17.49 % | (π²/8)(2.5737² − 2.4086²)/2.4086² | yes |
| D-01 kt²/C0 | 0.41–0.50, 0.18–0.26 %/pF | same | Tables S1, S2 | yes |
| D-01 series-inductance circuit | 0.62 nH, kt² 2.2 %, within 1.2 Ω | same; minimum S11 −8.9 dB for both circuits; 13.8 against 29 Ω at 1 GHz | rerun of the review's fit, plus a wider span | yes |
| D-01 "no feature at fs" | used as evidence | the fitted circuit itself predicts 0.1 Ω there | Z with and without the motional branch at 2.421 GHz | no: not evidence against the fit |
| D-02 Rm scaling | 50–400× | 49–400× | square of C0 ratio 7–20 | yes |
| E-01 sixfold | 6.0 | 5.95 | 75 / (0.0135 × 930) | yes |
| C-06 Chu bound | −36 dBi; radius ≥ 0.4 mm | −36.4 dBi; 0.42 mm | ka = 5.45e-3, Q_Chu = 6.2e6, η ≤ 944/Q_Chu, G = 1.5η | yes |
| B-05 canting angle | about 3° | 3.2° | asin(28.2/(534 − 33)) | yes |
| B-05 stress for a large angle | ten times smaller | about seven times for 45° | H_σ = 28.2/sin 45° + 33 = 73 Oe | no: corrected |
| C-03 released-film FMR | 6.5 and 7.9 GHz | same | Kittel, H_σ − H_u | yes |
| C-03 "tenfold smaller stress gives 2–2.5 GHz" | 2–2.5 GHz | holds for a tenfold smaller H_σ − H_u, not for tenfold smaller stress | 6.5/√10, 7.9/√10 | no: wording corrected |
| B-01 neutral axis and stress | −75.5, −57.6 nm; 208, 259 MPa | same | Eqs. S3, S1–S2 | yes |
| D-04 mean Q | 866, 441 | 866.4, 440.8 | weighted means, Tables S1, S2 | yes |
| A-06 common-range ratio | about 1.11 | about 1.08 | end points 4–12 GHz, each slope times its own γ/2 (γ had been left out) | no: corrected, verdict changed |

Figure values checked at 300 dpi: Fig. 1a steps, Fig. 1d, e linewidths, Fig. 4b–f loops, Fig. 5a–d. The Fig. 5 values agree with the review (S11 minimum about −19 dB, S21 peaks about −38 and −35 dB, |Z| peaks about 70 and 106 Ω), so the disagreement with the §2.4 text stands.

## 3. Quotations

All 40 claim texts were matched mechanically against a plain-text extraction: 38 exact, 1 (A-02) only when numbers and symbols are ignored, 1 (B-05) not found. B-05 was checked by hand: the sentence is in §2.3, p. 9, broken by the degree sign and a line-end hyphen. A-02 was compared by eye with §2.1 and agrees. The §2.4 values quoted in C-01 and C-02 are verbatim.

## 4. Consistency

`build_claims.py` reports no difference between blocks, registry and `claims.json` after the rebuild. The synthesis table and headline table were updated for A-06 and E-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01, C-04 (Critical, Major) | Fits have R² above 99 %; §2.7 rebuilds complex impedance and reproduces minimum \|S11\| within 1 dB | partly | answered with evidence: a circuit with geometric C0 gives the same minimum; verdicts kept | — |
| D-01, hypothesis only | Both sets share a design, so a series inductance would show in unbiased devices too | no | answered: stated as a weak point of the hypothesis; the capacitance finding does not depend on it | — |
| D-02, D-03 | Q independently shows lower loss; ΔE is offered only as an explanation | yes (D-04) | none: neither the Rm reading nor ΔE follows from Q | — |
| E-01 | The product is computed by the stated definition | yes | none | — |
| E-04 | Q rises with anchor width only in EB devices, and Kerr contrast differs | yes | none: an association between two different stacks does not show that domain state governs | — |
| A-06 | The stated fits give 7 %, and §2.1 and Fig. 1 report 7–29 % | no | verdict raised to Supported: the ratio is 1.05–1.12 over common ranges; only the uncertainty is missing | §2.1, Fig. 1d, e: both fits shown; the damping penalty stays small |
| B-04 | No walls seen, shifted loop along the anchor | yes | none | — |
| B-05 | §2.3: stress relaxes differently along and across the anchor, so the average overstates the anisotropy | no | added to the block and synthesis; verdict kept, as the net stress is not given | — |
| B-07 | Magnetostatic coupling is stated as expectation | yes | none: §2.5 and §3 rely on the configuration | — |
| C-03 | §2.1 says FMR was on unpatterned stacks; §3 lists device FMR as next | yes | none: §2.4 and §3 ignore the limitation | — |
| C-06, C-08 | §4.5: same bench for both sets; §2.7: mismatch ruled out | yes | none: neither shows what radiates | — |
| D-06 | Anchor-independent Q in NEB points to another loss | yes | none | — |
| E-02 | §4.5 claims comparison under identical conditions only for this work's two sets; cross-paper numbers are not in abstract or §3 | no | severity lowered Major → Minor | §4.5 and §3: conclusions rest on the internal 2–4 dB, so a caveat on §2.7 leaves them standing |
| E-05 | §3 names matched controls as next steps | yes | none: §3 still states the conclusion as established | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 end-point ratio left out the two films' γ (1.11 instead of 1.08), and the finding was rated Major | Supported, no severity; uncertainty noted as a minor point | group_A, synthesis, claims.json | A-06 | yes: Partially Supported, Major → Supported |
| 2 | Missing fs feature presented as evidence against the fit | Replaced: fs is not observable and rests on the model | group_D, synthesis | D-01 | no |
| 3 | Series-inductance hypothesis did not say that unbiased devices of the same design show no such effect; §2.7 check not addressed | Both added; unbiased 10 µm C0 below geometry noted | group_C, group_D, 05_methods, synthesis | C-04, D-01 | no |
| 4 | Stress factor for a large canting angle and the FMR sensitivity wording | Corrected | group_B, group_C, synthesis | B-05, C-03 | no |
| 5 | E-02 rated Major although no conclusion rests on it | Minor; moved to minor points | group_E, synthesis, claims.json | E-02 | severity only |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the 14 % stack-design figure the paper cites, in D-01's background only); C-011 and C-012 (the two reference-list notes).
