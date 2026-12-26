# Verification log

Done in a fresh context: yes (an agent that had the phase files and the review, not the reasoning that produced it)
Web access: yes

## 1. Sources

No source has an error or could not be opened.

Valid: C-001 to C-007 (7 sources). All seven quotations were matched in the copies the review read. The record lookup matched six; for C-002 it flagged the year, because the entry gave the journal year with the arXiv identifier. The published record (Phys. Rev. B 114, 074435, 2026; doi:10.1103/h4xq-s7wp) was confirmed and the identifier changed to that DOI. The reference text was right, so the status stays confirmed.

## 2. Numbers

Recomputed with code written in this phase. The connectivity was derived from the Supplementary Table 1 coordinates and agrees with 05_methods.md up to the direction in which cells are counted along c.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | θ = −42.0 K | −42.0 K | −(1/4)·2ΣJ/6, ΣJ = 504.3 K | yes |
| E-11 | Hs = 133 T | 133.1 T (chain), 133.8 T (layer with J1, J6) | one-magnon minimum over k, g = 2 | yes |
| E-11 | Hs ≥ 110.6 T | 110.6 T | lower eigenvalue −148.6 K / 1.343 K/T | yes |
| E-10, Topic 3 | 1/3 at 40–72 T, 2/3 at 80–125 T | 1/3 51–71 T, 2/3 81–124 T (48-site DMRG); periodic ED 37/38/46–74/73/71 T | sector ground energies against field | upper edges yes; lower 1/3 edge is size-dependent: corrected |
| Fig. 4a readings | 1/3 33–46 T, 2/3 55–81 T, saturation 90 T | 34–46, 55–81, 90 T | 350 dpi crop | yes |
| E-05 | plot 4.4–4.9 times; converged above 18 K | 4.4–5.0 times at 30–103 K; C/T at 22 K 0.25–0.31; sizes differ by 30% at 18 K | ED and Lanczos, 12, 18, 24 sites | convergence statement wrong: corrected |
| E-05 | plotted entropy 80 J mol⁻¹ K⁻¹ | about 83 | integral of digitised curve | yes |
| E-08 | χ 1.08, 0.73, 0.33 (10⁻² emu/f.u.) | 1.04–1.09, 0.73, 0.33; Curie–Weiss at 295 K 0.33 | same calculations | yes |
| B-04 | entropy 44 J mol⁻¹ K⁻¹ | 39.8 (2–49 K), 42.0 (2–75 K); bound 17.29 | digitised Fig. 3c, 600 dpi | adjusted to 42; conclusion unchanged |
| B-04 | Clat(18 K) = 7.5 | 7.54 | Eq. S1 | yes |
| E-02 | −0.22, −0.49 vs −0.35, −0.44 | ED −0.224, −0.490, −0.348, −0.437; DMRG 72 sites −0.20, −0.49, −0.34, −0.43 | both chain terminations | yes, and converged: verdict raised |
| E-02 | isolated clusters −149.6, −149.3 K | −149.63, −149.29 K | exact | yes (no longer used) |
| E-04 | 4.2–4.3 %; quadratic 4.34 % | 4.23–4.30 %; 4.34 % | fits to the five plotted points | yes |
| B-01 | µeff = 1.74 µB | 1.744 | √(8 × 0.38) | yes |

Conventions tried in the authors' favour: per Ti against per formula unit, g, finite size, interchain J1 and J6, the U dependence and the H/√3 rescaling. None reconciles the plotted curves with Table I.

## 3. Quotations

All 37 claim texts were compared with the paper by script. Fractions garbled by text extraction (21, 13, 23, 31, 32) were restored to 1/2, 1/3, 2/3 in A-01, B-01, C-02, E-09, E-10, F-02 and F-04. Those not matched exactly are broken by column or page breaks or by restored fractions; A-01, A-03, F-01 and F-06 were checked by hand and are verbatim.

## 4. Consistency

None differed before the changes below. claims.json was built by build_claims.py from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The claim asserts synthesis and structure, not purity; a crystal from the product and the moment support it | no | verdict raised to Supported; purity kept as a minor point | p. 2 (crystal found in the polycrystalline sample; Supp. Table 1) and p. 3 (1.74 µB per Ti): the claim as written is shown |
| B-04 | The maximum is what the stated subtraction gives | yes: the entropy bound fails | none | — |
| E-02 | J7 is the largest connecting correlation | no | answered with evidence; verdict Unsupported to Contradicted, severity stays Major | — |
| E-05 | A different normalisation per mole | yes: none is stated and no single count of spins gives 4.4–5 | answered with evidence | — |
| E-06 | The paper says the anomaly is weaker in experiment | partly | severity lowered to Minor | p. 5, "In experiment, the anomaly appears weaker than in the calculation"; no headline or gap result rests on the flank comparison |
| E-10 | "Qualitatively" allows shifted fields | partly | answered with evidence: the plotted fields themselves differ from Table I by 1.5 | — |
| E-11 | g or couplings differ from those stated | yes: the paper's cMC states g = 2 and also gives about 130 T | answered with evidence | — |
| F-01 | The discussion gives the caveats | yes: the abstract does not | none | — |
| F-02 | The abstract speaks of calculations, and the model has the plateaus | yes | none | — |
| F-04 | Open questions are listed after the sentence | yes: the sentence itself is unqualified | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Purity gap lowered a claim that does not assert purity | Supported | group_A, synthesis | A-01 | yes: Partially Supported (Major) to Supported |
| 2 | Pairing finding understated; small-cluster basis | DMRG and Fig. 5b added | group_E, group_F, registry, synthesis | E-02, F-03 | yes: E-02 Unsupported to Contradicted |
| 3 | Severity of a side comparison | Minor | group_E, synthesis | E-06 | severity only: Major to Minor |
| 4 | Verdict did not match the block's own strongest reading | Supported | group_E, synthesis | E-08 | yes: Partially Supported (Minor) to Supported |
| 5 | Lower edge of the 1/3 plateau from small periodic clusters (40 T); "flat at 0.33 with 0.45 measured" at 50 T | 51–71 T; model is only reaching 1/3 at 50 T | group_E, methods, synthesis | E-10 | no |
| 6 | "Size-converged above 18 K" | ranges over sizes; converged from about 30 K | group_E, methods, synthesis | E-05 | no |
| 7 | Entropy 44, ratio 2.5 | 42 from 2 K, ratio 2.4 | group_B, synthesis | B-04 | no |
| 8 | Classical-curve argument gave no numbers | about 75 T on the H/√3 axis, about 130 T unscaled | group_E, synthesis | E-11 | no |
| 9 | Garbled fractions in claim texts | restored | registry, groups A, B, E, F | seven claims | no |
| 10 | [22] journal record marked not looked up | confirmed, DOI added | ref_22, checklist, citations.json | E-02, E-10 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. References of the paper that the review does not rely on ([13]–[15], [25] and others) were not read, as stated in the limits.
