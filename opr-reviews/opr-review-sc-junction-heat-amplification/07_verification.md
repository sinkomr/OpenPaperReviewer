# Verification log

Done in a fresh context: no (this run had no sub-agent tool, so the whole method, including Phase 7, was run by one agent. To limit the effect, every source quotation was re-found by a text search of the downloaded source files, every claim text was matched by script against the paper's extracted text, and the verdict fields were compared by script across the scrutiny files, the synthesis table and claims.json.)
Web access: yes

## 1. Sources

No source returned an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). C-001 to C-004 were read in full as arXiv PDFs (for C-002, C-003, C-004 the arXiv versions of the published papers, same titles and authors); each quotation in citations.json was found verbatim (after whitespace and punctuation normalization) in the downloaded text. C-005 was read as the abstract in its OpenAlex record (the publisher's page was not reachable through the proxy); the quotation is verbatim from that abstract. Records agree with `scripts/verify_citations.py`, which was run in Phase 1 on the paper's 24 references with identifiers: 24 matches, no correction, expression of concern or retraction.

Each source supports the statement the review attaches to it: C-001 the gain formula, 0.5 gap ratio, figures of merit and ~180 MHz cutoff; C-002 the 0.2-0.5 ratio range and the practice of fitting I-V curves to deduce the temperature bias; C-003 ANC and thermoelectric power at finite bias; C-004 the S/I/NS configuration; C-005 µW-level dissipation of mixing-chamber transistor amplifiers.

The arXiv keyword search used for E-03 is recorded as a search, not a citation.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 52.4 µm²; RT·A ≈ 2.85 × 10³ Ω µm² | 52.36; 2850 | 15.4 × 3.4; 57 × 50 | yes |
| A-02 | Tc,2 = 1.217 K | 1.217 K | 185.0 µeV / (1.764 × 86.17 µeV/K) = 185.0/152.0 | yes |
| A-02 | Δ1 + Δ2 = 272.4, Δ2 − Δ1 = 97.6 µeV | same | 87.4 + 185.0; 185.0 − 87.4 | yes |
| A-02 | Δ1(0)/kBTc,1 ≈ 1.53 | 1.525 | 87.4 / (86.17 × 0.665) | yes |
| A-03 | ratio 0.472 | 0.4724 | 87.4/185.0 | yes |
| A-05 | IcRT ≈ 194 µV measured; ≈ 193 µV Ambegaokar-Baratoff | 193.8; 192.9 | 3.4 µA × 57 Ω; (2/e)·(87.4 × 185.0/272.4)·K(0.358) = 2 × 59.36 × 1.6246 (K(k) ≈ (π/2)(1 + k²/4 + 9k⁴/64)) | yes |
| B-02 | IT VT ≈ −55 fW | −54.6 fW | 42 µV × (−1.3 nA) | yes |
| B-04 | PH ≈ 68.5 pW; VH ≈ 1.10 mV | 68.5; 1.096 mV | 137/2; 137 pW / 125 nA; heater line 0.19 mV + 125 nA × 7.2 kΩ = 1.09 mV | yes |
| C-02 | Gdiff 8.2, 10.1, 12.6 dB | 8.15, 10.10, 12.60 | x = 11.7/19.2, 13.2/19.2, 14.7/19.2; −20 log10(1 − x) | yes |
| C-02 | Fig. 3 amplitudes 2.4, 3.1, 3.7 µV → 7.6, 9.8, 11.4 dB | 7.60, 9.83, 11.36 | 20 log10 of the read amplitudes | yes |
| C-03 | \|rd\| ≈ 19 kΩ | 18.75 kΩ | 60 µV / 3.2 nA read from Fig. 6(a) | yes |
| C-04 | 7.78 dB | 7.78 | 20 log10(4.90/2.00) | yes |
| C-10 | ±0.3 dB for 5 % RL,eff error at 11.4 dB | ±0.14 in gV → 11.09-11.72 dB | gV = 10^(11.4/20) = 3.72; 0.05 × 2.72 = 0.136 | yes |
| C-11 | Vin ≈ 26.8 µV; intercept 2.29 nA | 26.8; 2.29 | 42 − 11.7 kΩ × 1.3 nA; 26.8/11.7 kΩ | yes |
| C-07 | Gdiff(0.85) = 16.5, Gdiff(0.88) = 18.4 dB | 16.48; 18.42 | −20 log10(0.15); −20 log10(0.12) | yes |
| C-08 | Gdiff(0.76) ≈ 12.4 dB | 12.40 | −20 log10(0.24) | yes |
| C-01 | Fig. 8(c) ≈ 12.9 dB | 12.97 | 20 log10(4.45) | yes |
| D-01 | harmonic content 2 % and 7 % | 2.24 %, 7.08 % | 10^(−33/20), 10^(−23/20) | yes |
| E-05 | output impedance ≈ 63 kΩ | 62.7 kΩ | 14.7 × 19.2 / (19.2 − 14.7) | yes |

## 3. Quotations

All 36 claim texts in claims.json were compared by script with the paper's text (pdftotext in reading order, normalized for whitespace and punctuation); every one, including the two-part D-01 quotation, was found. Locations were checked by hand against the PDF pages. Quotations from the paper inside scrutiny blocks (e.g. "Electrode electronic temperatures were not measured directly"; "the electrical bandwidth and input-referred noise remain to be measured") were checked the same way.

## 4. Consistency

Verdict, severity and confidence agree for every claim between the scrutiny files, the synthesis Appendix A table and claims.json (checked by script). One change was made in this phase before the check (see §6, item 1).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-05 (Partially Supported, Major) | The paper already states that the demonstration is quasi-static and that bandwidth, noise and heat budget remain to be measured, so "viability" refers to the physical mechanism working at mixing-chamber temperature, which the data show. | yes, in the E-05 block: the claim as worded goes beyond the mechanism (E-04, judged Supported) to practical viability, which the paper's own caveats leave open. | none; the Supported verdict on E-04 already credits the mechanism reading |
| B-05 (Contradicted, Minor) | "100 pW" was meant as an order of magnitude. | yes: the abstract states it as an estimated value, and no characteristic at that power is shown. | none |
| B-08 (Unsupported, Minor) | The anchoring explanation is offered only as "consistent with". | yes: "consistent with" still makes a causal suggestion that no measurement tests, and alternatives are equally consistent. Severity kept Minor. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 had been marked headline; the validator requires a Contradicted headline claim to be Critical. On review, the abstract's conclusions do not depend on the exact heating-power value (the headline content of that sentence is the NDR, B-01). | B-05 marked headline: no | 02_claims_registry.md, claims.json, 06_synthesis.md (removed from headline table) | B-05 | no (Contradicted, Minor kept) |
| 2 | C-11 stability argument was phrased loosely | Rewritten as the linearized RC stability condition 1/RL,eff + 1/rd > 0 | 03_scrutiny/group_C.md | C-11 | no |
| 3 | E-08 contained a recalled figure for mixing-chamber cooling power not backed by an opened source | Removed; statement now rests on C-005 only | 03_scrutiny/group_E.md | E-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. (References of the paper that the review did not open, [7], [15], [16], [19], [26], are not cited by the review.)
