# Verification log

Done in a fresh context: yes
Web access: yes (records looked up with the method's script; sources re-read from the copies fetched in Phase 4)

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-011 (11 sources). The record lookup matched all 11 identifiers (authors and year; titles compared by hand where the script could not). The 11 quotations in the citations table were found in the text copies. All were read as arXiv preprints; published versions and the correction to C-004 were not opened. Statements behind Critical and Major findings were spot-checked in the source text (C-001, C-003, C-007, C-008, C-009, C-010).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | L changes Z by ≤0.002 Ω of 3.3 Ω at 45 K | 0.0023 Ω; −Z″ spans 0.8–3.3 Ω | R1 + CPE ∥ (R2 + jωL), Table II, ω = 2πν, ν0–40 kHz; ≤1.4% over 25–90 K, ≤4.1% below Tg | yes; range added to D-04 |
| D-04, D-05 | computed curves reproduce the plotted Z ranges | match at 13–55 K | same model against SI Fig. 10 axes | yes |
| D-06 | Z′ 100.4–101.3 and 95.3–96.1 Ω against plotted 122.2–123.2 and 112.5–113.5 Ω | 100.0–100.9 and 95.0–95.9 Ω | same model (R1 omitted in the recomputation) | yes; gap is 17–22 Ω, not "about 20"; at 9 K there is a 1 Ω offset |
| D-06 | plotted voltages several times smaller than spectra | about 3–4 times | SI Fig. 10(g), 10(b) against SI Fig. 8; Fig. 4(b) against Fig. 3(a) | yes |
| B-03 | 3×10⁴ to 5×10⁴ times smaller | 2.7×10⁴ to 5.4×10⁴ | 0.00229/8.55×10⁻⁸; 0.00801/1.49×10⁻⁷ | yes (rounded) |
| B-07 | 9.7 mA at 0.8 mV with Is = 1.8 mA; Is ≈ 0.6 mA | 9.7 mA; 0.59 mA; ln(Is/T²) point gives 0.60 mA | 1.8 (e^{0.8/0.4309} − 1) | yes |
| B-08 | 2.24 meV; Is = 0.39 A at 18 K | 2.16–2.28 meV; 0.39 A, ln = −6.73 | end points of Fig. 2(d); kT/(eR) | yes |
| B-04 | 0.5–60 K fit to <1.3×10⁻¹¹ Ω·cm | maximum residual 1.3×10⁻¹¹ at 60 K | independent least squares, s free (s = 4.3 to 1.3) | yes |
| C-01 | 27, 340, 2.0×10³, 2.1×10⁴ J/K/mol | 27.4, 340, 2008, 20817 | tabulated parameters at 30, 60, 100, 200 K | yes |
| C-03 | 5.5 J/K/mol against 0.08 at 2 K | 5.5 against 0.084 | 22.18/4; C/T³ ≈ 0.0105 × 8 (SI Fig. 4(a)) | yes |
| B-10 | 3.27 K; 0.28 meV; factor 7.9 | 3.27 K; 0.281 meV; 7.9 | (4×22.18/8.314)^½ | yes |
| C-02 | Einstein mode about 5 J/K/mol at 23 K | 5.4 | 3R x²eˣ/(eˣ−1)², x = 106/23 | yes |
| E-06 | 1.3×10⁻⁴; about 300 and 8 J K⁻² mol⁻¹ | 1.27×10⁻⁴; 308 and 7.7 | S/V from 1.2×0.85×0.23 mm | yes |
| D-08 | Λ/Lν ≈ 9×10⁻⁵ | 8.7×10⁻⁵ | D = 3.3×10⁻⁶ m²/s, 4 kHz | yes |

## 3. Quotations

All 36 claim texts were matched against the paper's text by the claim check: 34 exact, one as words only (E-06, across a page break) and one not found (E-04, a hyphenated line break in the abstract, "high-mobility"). Both were checked by hand and are verbatim.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding. Final counts: 5 Supported, 8 Partially Supported, 12 Unsupported, 11 Contradicted; 6 Critical, 18 Major, 7 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Only the temperature dependence at fixed ν is needed | yes | none (ν dependence is used in D-03, D-08) | — |
| B-03 | Fits and conclusions use only shape and ratios | no | severity lowered, Major to Minor | p. 4 fit (Teff, s) and Fig. 1(b) inset: no conclusion uses the absolute scale |
| B-04 | s is physically about 3 | no | answered with evidence | — |
| B-05 | 7 K also appears in C(T), ρ saturation and the length fit | no | answered with evidence | — |
| B-06 | The inset unit is not mV; in µV it agrees with ρ(T) | partly | severity lowered, Major to Minor; confidence Medium | Fig. 2(b) inset carries no unit; Fig. 2(a,b) shows the nonlinearity and its fading |
| B-07 | 1.8 mA is the current where data leave the fit | no | answered; verdict kept (law cannot describe negative bias) | — |
| B-08, B-09, B-10 | Order-of-magnitude agreement is all that is claimed | yes | none | — |
| C-01 | The log term is meant for low T only (β3 "high T saturation value", SI Table I) | no | answered with evidence | — |
| C-02 | Residual analysis identifies regimes | yes | none | — |
| C-03 | BT⁻² is a stand-alone window fit, not added at 2 K | no | answered with evidence | — |
| D-03, D-08 | The exponent and correction are indicative | yes | none | — |
| D-04 | L is needed to bend the curve | yes | added the all-temperature leverage | — |
| D-05 | V″ changes sign without any circuit | partly | answered; verdict and severity kept (that observation is D-02, not a form of the capacitive/inductive claim) | — |
| D-06 | Values are representative; only shapes are matched (p. 6) | no | answered with evidence | — |
| D-09 | ν0 left the frequency window, consistent with divergence; ν0 falls on cooling | no | verdict Contradicted to Partially Supported; severity Critical to Major | Fig. 4(f) and SI Fig. 7(b): ℒν0 rises from 90 to 13 K; that narrower statement survives, divergence below 7 K does not |
| E-01, E-02 | Consistent with Kondo-breakdown theory | yes | none | — |
| E-03 | An in-gap meV scale exists regardless of carrier identity | partly | verdict Unsupported to Partially Supported; severity Critical to Major | Fig. 2(d), p. 5: activation scale near 2 meV survives; Dirac-like carriers do not |
| E-04, E-08 | Parallel channels and a large γ show two kinds of carrier | yes | none (neither mass nor mobility measured) | — |
| E-05 | Circuit values are representative | yes (conclusions still interpret them) | none | — |
| E-06 | Only some of γ is surface | yes | none | — |
| E-07 | Tabulated L grows on cooling | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 rated Major though no conclusion uses the absolute scale | Minor; moved to minor points | group_B, synthesis, methods | B-03 | severity only |
| 2 | B-06 rested on reading an unlabelled inset in mV | Minor, Medium confidence; both unit readings stated | group_B, synthesis, methods | B-06 | severity, confidence |
| 3 | D-09 "Contradicted": absence of ν0 does not refute divergence, and a narrower form stands | Partially Supported, Major | group_D, synthesis | D-09 | yes |
| 4 | E-03 rated Critical though the meV in-gap scale stands | Partially Supported, Major | group_E, synthesis | E-03 | yes |
| 5 | "about 20 Ω"; "at 9–22 K the two agree" | 17–22 Ω; agreement at 13–22 K, 1 Ω offset at 9 K | group_D, synthesis | D-06 | no |
| 6 | "inductor does nothing" overstated below Tg | "no visible effect above Tg", at most 4% below | group_D, synthesis | D-04, D-05 | no |
| 7 | Authors' replies not addressed | Added to the blocks | group_B, group_C, group_D | B-04, B-05, B-07, C-01, C-03, D-05, D-06 | no |
| 8 | "The review's reading of [2]" was ambiguous | Reworded as the review article cited as [2] | synthesis | none | no |

Final sweep: no source was marked as an error, so none had to be removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not checked: published journal versions, the correction to Pirie et al., the SI Fig. 6 and Fig. 9 panel readings behind Minor findings, and the room-temperature resistivity of copper (textbook value).
