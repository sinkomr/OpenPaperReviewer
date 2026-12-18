# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning behind the review; it re-read the paper text and the page images itself)
Web access: yes

Mechanical checks run first: `verify_citations.py citations.json` (7 of 7 records match; C-002 first reported a year mismatch because the arXiv posting is 2019 and the journal paper 2020, so its identifier was changed to the journal DOI, which matches), then `build_claims.py --paper paper_raw.txt --write` (29 of 30 claim texts exact, 0 problems, 1 warning: A-01, checked by hand below).

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Each was downloaded and read as text in this phase, and the supporting quotation in `citations.json` was found in it:

- C-001 ([24], arXiv:2603.23400): "−3 dB cutoff around 180 MHz, set by the RC time constant of the junction" (abstract); "For a junction area of 1 µm2, we assume a tunnel resistance RT = 100 Ω and capacitance CT = 50 fF" (Sec. II); gap ratio 0.5, GV = |rd|/(|rd| − RL), RL = 1800 Ω, |rd| ≃ 2000 Ω, f−3dB = (|rd| − RL)/(2π CT RL |rd|), 20 dB gain. All as the review describes them (simulated 1 µm² junction). Supports in part: the cutoff does not carry over to 50 µm².
- C-002 ([14]): "the conditions are met only if the hot superconductor has the larger gap" is verbatim (theory, absolute negative conductance in a junction with unequal gaps). Supports.
- C-003 ([17]): "The S1 IS2 system shows optimal performance when the gap ratio fulfills the condition ∆0,2 /∆0,1 = 0.2 - 0.5"; in [17] ∆0,1 > ∆0,2 and S2 is the Cu/Al bilayer, so the ratio is smaller over larger gap, as in the paper (0.47). Supports.
- C-004 ([25]): abstract says tunnel-coupling the normal-metal side of the cold bilayer to the hot superconductor is more advantageous; consistent with Cu facing the barrier. Supports.
- C-005 ([19]): "A tunnel-coupled Cu quasiparticle trap therefore drains this heat and keeps the bilayer cold"; Ic ≃ 4.1 µA and B* ≃ 13.6 mT as in the review's note. Supports the general role of the trap only; A-10 correctly stays Unsupported.
- C-006 ([1]) and C-007 ([10]) were recorded in Phases 1 to 6 as metadata and unverified. I opened both as arXiv preprints (arXiv:1901.04570 and arXiv:2505.21341) and checked the journal records in Crossref (Sci. Rep. 9, 16976, 2019; Phys. Rev. Applied 25, 034087, 2026, the arXiv record of [10] carries that DOI). [1] says "since the mixing chamber stage has a cooling power of around 100 µW at 100 mK, the HBT circuits must operate with powers similar or less in order to avoid heating", which supports D-06. [10] is a numerical proposal of a quasiparticle-injection SINIS transconductance amplifier, a different mechanism, as D-02 says. Both set to confirmed, access full_text (of the preprint; the journal versions were not opened). D-06's confidence is raised from Low to Medium for this reason; D-07 stays Low because it rests on a limited literature search.
- Other records: of the 24 references with an identifier, I re-queried 23 (Crossref for [2]–[6], [8], [9], [12], [13], [15], [18], [20]–[23]; arXiv for [16]; `verify_citations.py` for [1], [10], [14], [17], [19], [24], [25]); all match author, year (±1 for online versus print), title and venue. [11] was not re-queried (rate limit). [20] and [26] are not relied on by the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | VH 1.09 mV; Ptot 136 pW (paper 137); PH 68 pW | 1.09 mV; 136.25 pW; 68.1 pW | VH = 0.19 mV + 7.2 kΩ × 125 nA = 1.09 mV; P = 125 nA × 1.09 mV | yes |
| D-04 / D-03 / I-1 | bias resistor dissipates 15.6 nW | 15.625 nW | (125×10⁻⁹ A)² × 10⁶ Ω | yes |
| D-04 | 230 times PH; 115 times Ptot; source ≈ 15.8 nW; 68 pW is 0.4 % of it | 229.8; 114 (115 with the source power 15.76 nW / 137 pW); 15.76 nW; 0.43 % | VB = 125 nA × 1 MΩ + 1.09 mV = 126.1 mV; P = 125 nA × VB; 15.625 nW / 68 pW; 15.76 nW / 137 pW; 68 pW / 15.76 nW | yes |
| D-04 | load dissipation ≈ 0.02 pW | 0.020 pW | (1.3 nA)² × 12 kΩ | yes |
| D-05, [24] check | 177 MHz with Req = 18 kΩ | 176.8 MHz | Req = 1/(1/1800 − 1/2000) = 18 000 Ω; f = 1/(2π × 18 000 × 50×10⁻¹⁵); the closed form (|rd| − RL)/(2π C RL |rd|) in [24] gives the same | yes |
| D-05, I-1 | C = 2.5 pF; Req 30–63 kΩ; f ≈ 2.1 to 1.0 MHz | 2.5 pF; 29.95, 42.2, 62.7 kΩ; 2.13, 1.51, 1.02 MHz | C = 50 fF/µm² × 50 µm²; Req = 1/(1/RL,eff − 1/19.2 kΩ) for RL,eff = 11.7, 13.2, 14.7 kΩ; f = 1/(2π Req C) | yes |
| D-05 | with C half as large, 2–4 MHz, "about 50 times below 100 MHz" | 2.03–4.25 MHz; 24 to 49 times below | 2 × f from the line above; 100/4.25 and 100/2.03 | **no, corrected** to "about 25 to 50 times" (the 2–4 MHz is right) |
| B-03 | G = 11.4 dB gives \|gV\| = 3.73 and term −2.73 | 3.715 and 2.715 | 10^(11.4/20) = 3.715; term = \|gV\| − 1 | rounding error, corrected to 3.72 and −2.72 |
| B-03 | 5 % error in the term gives 11.1 to 11.7 dB | 11.08 to 11.71 dB | 20 log10(1 + 2.715 × 0.95) and (1 + 2.715 × 1.05) | yes |
| B-03, C-04 | 10 dB crossed only if the term is 20 % too large | needs 2.162 = 79.6 % of 2.715, i.e. 20.4 % of the measured term | 10^(10/20) − 1 = 2.162 | yes |
| B-03 | Rseries error of 0.1 kΩ shifts the term by 0.7 % (0.04 dB) | 0.68 %; 11.443 dB | 14.8/14.7 × 2.715 = 2.734; 20 log10(3.734) | yes |
| C-04 | 14 kΩ gain exceeds 10 dB by 1.4 dB = 1.75 s.d. | 1.75 | 1.4 / 0.8 | yes |
| C-01 | Eq. 1 gives 8.16, 10.10, 12.60 dB at x = 0.609, 0.688, 0.766 | 8.165, 10.103, 12.602 | x = (RL + 0.70 kΩ)/19.2 kΩ; G = −20 log10(1 − x) | yes |
| C-02 | 20 log10(4.90/2) = 7.78 dB | 7.783 dB | direct | yes |
| A-02 | 87.4/185.0 = 0.472; Tc,2 = 1.217 K | 0.4724; 1.2170 K | 185.0 / (1.764 × 86.173 µeV/K) | yes (paper: 1.22 K) |
| A-05 | the difference from 68 pW is 47 % | 47.1 % | 100/68 − 1 | yes |
| C-04 | LTHD 23 dB is 7 % amplitude | 0.0708 | 10^(−23/20) | yes |
| A-08 | Ic ≈ 3.4 µA | 3.385 µA | k = (185 − 87.4)/(185 + 87.4) = 0.3583; K(k) = 1.6252 (AGM); Ic RN = 2 × 87.4 × 185/272.4 µV × K = 192.9 µV; /57 Ω | yes |
| A-06 | Eq. B1 at T2 = 0.4 K gives −0.23, −0.60, −1.13, −1.98, −4.06 nA at 10, 25, 42, 60, 80 µV; −0.16 nA at 42 µV for 0.3 K; −3.6 nA for 0.5 K | −0.229, −0.601, −1.128, −1.981, −4.058; −0.156; −3.578 nA | numerical integral of Eq. B1, Δ1 = 87.4, Δ2 = 185.0 µeV, RT = 57 Ω, Dynes 10⁻⁴Δ, T1 = 25 mK | yes |
| A-01 | 57 Ω × 50 µm² = 2.85 × 10³ Ω µm² | 2.85 × 10³ (2.98 × 10³ with 15.4 × 3.4 = 52.4 µm²) | direct | yes within the "approximately" stated; the paper's 2.9 × 10³ uses the rounded area |

The Major finding (D-03/I-1) and the Contradicted verdict (A-05) rest on text locations and on these numbers, not on values read from plots; the quantities used (|rd| ≃ 19.2 kΩ, Rseries = 0.70 kΩ, 68 pW, 100 pW, 125 nA, 1 MΩ, 7.2 kΩ, 0.19 mV) are stated in the paper's text. Plot values were re-read only for C-04 (a headline Supported claim): Fig. 5(a) at 300 dpi shows 25 mK points up to ≈ 15.3 dB (x ≈ 0.775) and ≈ 14.7 dB (x ≈ 0.865) and one 100 mK point at ≈ 11.3 dB at x ≈ 0.88 against 18.4 dB predicted, as the review says; Fig. 8 gives (c) 12.8 dB and (d) 14.2 dB at 15 kΩ and 1 µV, as C-04 says. Fig. 8 also contains 3.5 dB at 17 kΩ (panel f), which C-08 had omitted from its range (corrected).

## 3. Quotations

All 30 claim texts were matched against the paper text mechanically: 29 exact. A-01 was not found only because the text has "normal-" at the end of a line and "state" at the start of the next (p. 2, left column, checked in the layout text of the PDF); the registry's "normal-state" is verbatim. Locations: D-03's sentence appears only in the abstract (the Conclusions say "These results demonstrate that bipolar superconducting thermoelectricity can support signal amplification"), so the registry location was corrected. I also checked by hand every paper quotation used in the D-03, D-04, A-05 and B-03 blocks and in I-1 ("both the external load and the heater-bias series resistor were at room temperature"; "The present measurements establish quasi-static amplification, and the electrical bandwidth and input-referred noise remain to be measured"; "does not represent the total amplifier power consumption or the thermal budget of an integrated device"; "that includes dissipation in the local load and heater-bias circuitry"; "Operation at 25 mK, low local heating power, and compatibility with established superconducting fabrication techniques"; "approximately 68 pW"; "approximately 70 pW"; "current-reconstructed"; "Electrode electronic temperatures were not measured directly" (the review gives it as "were not measured directly"); "changes little between 22 and 73 pW"; "filtered ... DC–3 Hz"): all verbatim and correctly located. Not matched mechanically: none other.

## 4. Consistency

After rebuilding `claims.json`, verdict, severity, confidence and tier of all 30 claims are identical in the scrutiny blocks, in Appendix A of `06_synthesis.md` and in `claims.json` (checked by script). Differences found: Group C's summary line said 6 Supported and 3 Partially Supported; the blocks and the table give 7 and 2 (corrected). The other group summaries (A 8/1/1/1/0, B 2/1/0/0/0, D 3/3/0/0/1) agree. Totals: 20 Supported, 7 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate; severities: 1 Major, 9 Minor, 20 none; 6 headline claims (A-06, B-01, C-04, C-05, D-01, D-03). The headline rule holds (D-03, Partially Supported, is Major). After the changes below, D-06's confidence is Medium in all three places.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 / I-1 (Major) | "The abstract says 'quasi-static' two sentences earlier and Sec. I restricts the aim to 'slowly varying signals'; p. 5 states that bandwidth and noise remain to be measured and that load and bias resistor were at room temperature; the Conclusions only say the approach 'suggests' and 'could enable' mixing-chamber amplification; 'mechanism' is shown by load-dependent gain following Eq. 1 on two devices. A limitation the paper states is at most Minor." | partly: the review gave what stands and what is missing but did not answer the self-stated-limitation rule | answered with evidence (block and I-1 extended); severity kept Major | The limitations are stated (p. 5), but the abstract's last sentence repeats "establish" without the qualifier and Sec. I, p. 2 says "establishing its viability for direct voltage-to-voltage amplification at mixing-chamber temperatures"; viability of an amplifier needs the bandwidth, noise and cold-load operation that p. 5 says are not measured. So the headline wording goes on beyond the stated limit and the rubric's cap at Minor does not apply. The conclusion survives in the narrower form (quasi-static gain, warm load; Fig. 3, Fig. 5(a), App. A4), which is why it is Major and not Critical. The call is close: the reply is strong for the word "mechanism", weak for "direct voltage-to-voltage amplification at mixing-chamber temperatures". |
| A-05 (Contradicted, Minor) | "100 pW is a rounded estimate of the heater-power scale." | yes (A-05: rounding 68 pW gives 70 pW, and no section mentions 100 pW) | none | Abstract versus p. 3, Fig. 1(c) caption, Fig. 6 legend and Sec. II p. 4 ("approximately 70 pW"): a location anyone can check; Minor because no conclusion depends on it. |
| D-04 (Minor) | "The paper states on p. 5 that 68 pW is not the total consumption and that integration needs a heat budget including the bias circuit." | yes | none (already Minor) | p. 5, same paragraph. |
| D-05 (Minor) | "The paper gives 100 MHz only for 'representative circuit parameters [24]'." | yes | none (already Minor) | p. 5; the review states that the paper does not claim it for its own devices. |
| A-10 (Minor, Unsupported) | "'Consistent with' is a hedged statement and [19] supports the trap's role." | yes (A-10 says so and that the flat current is not explained) | none (already Minor) | p. 3 text, [19]. |

No other severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 said that with a capacitance half as large the cutoff (2–4 MHz) is "about 50 times below 100 MHz"; it is 24 to 49 times | "about 25 to 50 times" | 03_scrutiny/group_D.md | D-05 | no |
| 2 | B-03 sensitivity used \|gV\| = 3.73 and term −2.73 for 11.4 dB; the values are 3.715 and −2.715 | 3.72 and −2.72 (the conclusions 11.1–11.7 dB and "20 %" are unchanged) | 03_scrutiny/group_B.md | B-03 | no |
| 3 | C-08 gave the Device B waveform gains as 6.4 to 14.2 dB; Fig. 8(f) shows 3.5 dB; the (e),(f) pair (17 kΩ, 1 µV, 12.9 and 3.5 dB) is also different operating points | range 3.5 to 14.2 dB and the note on (e),(f) | 03_scrutiny/group_C.md | C-08 | no |
| 4 | C-03 described points only below the line at high x; a few 25 mK points at x ≈ 0.75–0.8 lie 1–2.5 dB above it | sentence added | 03_scrutiny/group_C.md | C-03 | no |
| 5 | Group C summary counts (6/3) disagreed with the blocks (7/2) | corrected | 03_scrutiny/group_C.md | none | no |
| 6 | "11–17 kΩ" as the load range of the measurements: Device A uses 10–14 kΩ (11–14 kΩ for the 7.7–11.4 dB of Fig. 3) and Device B 10–17 kΩ | summary now says 11–14 kΩ for Fig. 3; I-1 and D-03 say 10–17 kΩ | 06_synthesis.md, 03_scrutiny/group_D.md | D-03 text only | no |
| 7 | C-006 ([1]) and C-007 ([10]) were recorded as metadata and unverified; both can be opened | both opened and confirmed; citations table, Appendix B and C, section 6, header line (partial → all) and registry reading list updated; ref_1.md and ref_10.md added; D-04, D-06, D-07 texts updated; D-06 gets Basis C-006 and confidence Low → Medium | 06_synthesis.md, 02_claims_registry.md, 03_scrutiny/group_D.md, 04_references/ref_1.md, ref_10.md, citations.json | D-06 (confidence), D-04, D-07 | no (confidence of D-06 only) |
| 8 | The D-03 block and I-1 did not answer the objection that the limits are stated by the paper | defence and the Sec. I "establishing its viability" passage added to the block, its Basis and I-1 | 03_scrutiny/group_D.md, 06_synthesis.md | D-03 | no |
| 9 | D-03 location said "Abstract; Conclusions", but the quoted sentence is only in the abstract | location corrected | 02_claims_registry.md | D-03 | no |
| 10 | Section 6 said all 24 references with an identifier match, a Phase 1 statement | now states that 23 were re-checked in Phase 7 | 06_synthesis.md | none | no |
| 11 | The Appendix C line said a fresh Phase 7 check "was run"; made specific | "by a separate agent" | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was an error), and no remaining statement that [1] or [10] was unopened or unverified, except the registry's historical note that they were not read in Phases 1 to 6.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on (C-001 to C-007 were all opened and confirmed). C-006 and C-007 were read as arXiv preprints; their journal versions were not opened. The paper's references [20] and [26], and its other background references, were not opened; the review does not rely on them. D-02 and D-07 rest on a limited literature search (Low confidence).
