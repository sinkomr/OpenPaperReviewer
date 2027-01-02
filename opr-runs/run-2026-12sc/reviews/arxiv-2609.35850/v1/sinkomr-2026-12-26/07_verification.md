# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004 (4 sources). Records matched by `verify_citations.py`; recorded quotations found in the copies read. C-002's comparison (1/592 s against 1/574 s) was re-read in the published full text. C-001 was upgraded from the preprint to the published article (OSTI copy; the Springer page returned HTTP 503). C-001 does not state the "approximately 100 keV" that the paper attributes to it (B-02); this is noted in the block, and no Critical or Major finding rests on it.

## 2. Numbers

Fig. S2 (p.11) and Fig. 4 (p.5) were converted with `pdftocairo -svg`; axes were calibrated from the grid lines and ticks, and each 10 keV bin summed. The calibration places the drawn threshold lines of Fig. 4 at 70.0, 320.0 and 400.0 keV.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Fig. S2 total | 0.405 s⁻¹ | 0.391 s⁻¹ | sum of bins | no, corrected |
| D-01, Fig. 4 top total | 0.245 s⁻¹ (extraction) | 0.230 s⁻¹ | sum of bins | no, corrected |
| D-01, fraction above 70 keV | 0.91 | 0.908 (both figures) | cumulative / total | yes |
| D-02, above 320 keV | 0.72–0.73 | 0.727 | same | yes |
| D-01, above 3 MeV | 0.62 | 0.619 | same | yes |
| D-01, energy for 0.51 | 5.5 MeV | 5.6 MeV | inversion | corrected |
| D-02, energy for 0.39 | 6 MeV | 6.2 MeV | inversion | yes |
| D-01, cumulative rate at 70 keV (Fig. 4) | 0.222 s⁻¹ | 0.209 s⁻¹ | 0.908×0.230 | no, corrected |
| D-02, at 320 keV | 0.177 s⁻¹ | 0.167 s⁻¹ | 0.727×0.230 | no, corrected |
| D-04, Th energy for 23%; above 400 keV | 270 keV; 14% | 290 keV; 16% | Fig. 4 bottom, total 0.242 s⁻¹ | no, corrected |
| D-04, Ra efficiency for 270–400 keV | 70–75% | 70–75% | 0.703–0.747 | yes |
| D-01, hits above 3 MeV vs detected | 0.25 vs 0.20 s⁻¹ | 0.248 vs 0.204 | 0.619×0.40; 0.51×0.40 | yes |
| C-03, bound on Q2 triggers | 0.37–0.42 | 0.370–0.424 | 0.34/0.92; 0.39/0.92 | yes |
| C-03, combined/Q2 at day 0.3 | 1.5 | 1.47 | 0.258/0.176 | yes |
| B-04, C / lab rate | 6–15 | 6.2–14.5 | 0.033/0.0053; 0.077/0.0053 | yes |
| C-02, p values | 0.002, 0.01 (8 d.o.f.) | 0.003, 0.012 (7 d.o.f.) | 3.13×7, 2.58×7 | no, corrected |
| D-06, chip threshold | 675 eV | 675 eV | source text | yes |

D-01 tested against the text alone: Sec. V gives about 60% α particles of 5–9 MeV among the source's emissions, not among chip hits, and the text gives no NTD rate above 3 MeV. The text therefore supports but does not by itself prove the finding; it rests on the two plotted spectra, which agree. The review's sentence that the conclusion did not depend on the plot was removed.

C-03: Supp. G states that Q1 windows are taken for each Q2 trigger and that events without a Q1 coincidence are rejected, so the combined sample is a subset of Q2 triggers. Fig. 3 does not say that the three rates use a common live time; both qubits' trace cuts may give a different subset. The bound also assumes the 92% survival applies to all source triggers. Both are now stated, and confidence is Medium.

## 3. Quotations

All 23 claim texts were matched by `build_claims.py` against the paper text. Two failed at first and were checked by hand. B-02 differed only by the citation marker "[13]" before the final period; the period was removed. D-02 was a linearised rendering of a typeset formula and was replaced by a verbatim span, "the same procedure to Q2 alone gives … 320 ± 20 (stat)"; the +60/−90 (syst) keV is given in the block.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Verdicts, severities and confidences agree with the synthesis table.

## 5. Defence pass

Severities were re-rated on the rubric's tests; none changed. The headline rule is applied correctly: the only headline claim Contradicted or Unsupported is D-01 (Critical); C-03, C-04, D-03, E-03 and F-01 are Partially Supported (Major).

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | It is only an upper limit on an effective threshold, under a stated conservative assumption | partly: the block said no limit follows | answered with evidence: under that assumption the limit is about 5.6 MeV, so 70 keV does not follow | — |
| D-02 | Another run or normalisation was used | yes: fractions do not depend on normalisation | none | — |
| D-04 | The two printed values overlap | yes | none | — |
| C-03 | Summing recovers events Q2's own cut rejects (Supp. G), or live times differ | partly | answered; confidence High to Medium | — |
| C-04 | Harrington et al. had no co-mounted calorimeter and studied only muons | yes: the narrower priority claim stands | none | — |
| D-03 | A 23% against 39% gap is large and physically expected | yes: no uncertainty or run data for 23% | none | — |
| B-04 | Fig. S5 shows clean separation | yes: triggered events only | added the paper's own two-qubit gain as further evidence | — |
| E-01 | The burst analysis (Fig. 5) also shows a null | yes: it does not supply the population data | none | — |
| E-03 | With slow heat loss a 15 ms pulse reaches nearly the same peak temperature | no | added to the block; confidence High to Medium | — |
| F-01 | A framework can be an apparatus without event matching | yes: the strongest reading says so | confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Integrated totals and derived rates were off by 4–6% | recomputed values | 00, group_A, group_D, 05, 06 | A-02, D-01, D-02 | no |
| 2 | α fraction of emissions was presented as a fraction of hits, independent of the figures | reworded; rests on spectra | group_D, 05, 06 | D-01 | no |
| 3 | "No threshold limit results" | a sharp-threshold limit of about 5.6 MeV results | group_D, 06 | D-01 | no |
| 4 | Spectrum said to change steeply near 70 keV | it changes slowly there | group_D | D-01 | no |
| 5 | Th values 270 keV and 14% | 290 keV and 16% | group_D | D-04 | no |
| 6 | Goodness-of-fit degrees of freedom | 7, not 8 | group_C | C-02 | no |
| 7 | Reply from Supp. G and live time understated; no narrower statement given | added | group_C, 06 | C-03 | no (confidence to Medium) |
| 8 | Heat-leak reply missing | added | group_E | E-03 | no (confidence to Medium) |
| 9 | Confidence High on a judgement experts might weigh differently | Medium | group_F, 06 | F-01 | no |
| 10 | Earlier work's 19% efficiency omitted; 100 keV not verified; published version not read | added; published version read | group_B, ref_13, citations.json, 06 | B-02 | no |
| 11 | D-02 and B-02 claim texts not verbatim | replaced | 02, group_D | B-02, D-02 | no |
| 12 | Citation verification marked partial with all sources confirmed | all | run.json, 06 | — | no |

Final sweep: after corrections, no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources relied on. References checked only as records, and the content of the correction to Ref. [8], support no finding.
