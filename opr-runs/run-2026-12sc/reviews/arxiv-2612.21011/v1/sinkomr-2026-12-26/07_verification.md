# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Liu et al., arXiv:2611.27220 | full_text (relevant parts) | error | unsupported | "No resolved CDW kink, short-range correlations not excluded" concerns the 6R samples (Figs. S14-S16), not 2H-NbSe1.8Te0.2. Statement removed from B-02, B-03, synthesis I-4 and ref_30; the source's other uses (2H structure, Tc, RRR, nearly linear Bc2) hold |

Valid: C-001, C-003 to C-013 (12 sources). C-001 and C-008 quotations were matched against the OpenAlex abstract and C-012 against the arXiv abstract; C-013 against the arXiv PDF; the others against the copies of the preprints in the work folder. The record lookup flags C-001 for first author only, because the registry gives the name as "Hong-Tao". Journal references now carry the journal DOI, with the preprint as the URL read.

The published erratum to reference [45], mentioned in Phase 1, is a notice from the record lookup; no finding rests on it. Reference [37] (a book) was not checked; no finding rests on it. The "57 of 58" record count for the paper's reference list was not rerun.

## 2. Numbers

Recomputed with a separate script (own digitisation of Fig. 5(a); Hc2 points and superfluid-density values as read from Figs. 4 and 5(c)).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, H perp c | 1.0 T at t=0.69; 2.0 T at 0.4; 6.4 T at 0.01 | 1.01; 2.04; 6.41 | Eq. (5) solved for Hc2, x = hbar H D1/(2 Phi0 kB T), Tc 4.77 K | yes |
| C-04, H par c | 0.75 T near 0.67; 3.1 T at 0.01 | 0.75; 3.09 | same | yes |
| C-04, common factor | rms 0.21 T, H(0) 20.6 T; swapped couplings 41 T | 0.21, 20.5; 41.7 | best single factor on D1, D2 | yes |
| C-04, extra check | - | no relabelling of D or lambda gives H(0) 11.45 T with rms below 0.6 T (perp c) | all permutations, D rescaled to H(0) | supports C-04 |
| D-06, printed weights | rho_s 0.91, 0.84, 0.73, 0.57 at t=0.5-0.8 | 0.914, 0.839, 0.728, 0.568 | Eqs. (10)-(11) | yes |
| D-06, rms | 0.074 printed, 0.010 exchanged | 0.073, 0.012 | against read values at t=0.42-0.89 | yes |
| I-1 | gap to data "up to about 0.09" | 0.098 at t=0.8 | 0.568 - 0.47 | corrected to about 0.1 |
| D-10 single gap | 1.60, rms 0.006 (t<=0.65); 1.70, 0.017 | 1.58, 0.004; 1.67, 0.017 | free single gap | yes, within reading error |
| D-10 free weight | rms 0.008 | 0.009 | x free | yes |
| D-02 spans | 170-560 and 10-87 A | 173-559 and 10-87 A | Eq. (9), 525 nm, Tc 4.5 K | yes |
| D-02, D-03 rms | 20, 30, 17 A; 30, 20, 19, 18 A, n=2.60 | 19.6, 31.8, 16.6; 30.3, 20.2, 19.1, 18.1, n=2.59 | least squares with offset, 30 points | yes |
| D-05 | lambda(0) about 850 nm; rho_s 0.67 at 2.62 K | 844 nm (Tc 4.4), 933 (4.5); 0.67 | 961 A = lambda0 (rho2^-0.5 - rho1^-0.5) | yes |
| C-07 | Hp 8.87 T; 3.5 T is 39% | 8.87; 39% | 1.86 x 4.77 | yes |
| C-06 | (1-t)^1.5 form 21 T, rms 0.10 | 21.3 T, 0.099 | least squares | yes |
| C-09, C-10, C-11 | alpha 1.20, 0.51; lambda 525.6 nm; kappa 50 with 3.2 T, 61 with 4.4 T; gamma 2.6 | 1.20, 0.51; 525.6; 50.6, 61.1; 2.58 | Eqs. (6)-(8) | yes |
| E-04 (added) | 525 nm against 125 nm | Fletcher et al. give lambda_a(0) = 1250 A | source text | yes |

The Fig. 5(c) overlay was viewed; the exchanged-weight curve lies on the red fit and the printed-value curve above it.

## 3. Quotations

All 40 claim texts were matched by script: 38 exact, D-06 matched on words only, C-08 not found. Both were checked by hand (D-06 around the equation layout on p. 11; C-08 in the abstract, where "spin-orbit" breaks across a line) and are verbatim. Source quotation for C-012 was not exactly verbatim (comma and hyphen) and was fixed.

## 4. Consistency

Scrutiny blocks, synthesis table and claims.json agreed before the changes below. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | No signature is visible up to 300 K, which is all the sentence says | yes (strongest reading) | none; Major stands, since "completely absent" goes beyond one unprocessed curve | - |
| B-03 | No kink, and disorder is expected to destroy CDW order | yes (I-4) | misattributed support removed; Unsupported, Critical stand | - |
| C-01 | Points visibly curve upward | yes | none | - |
| C-04 | A transcription or units slip; the drawn curve is right | yes (I-2) | none; no common factor or relabelling regenerates the curve and H(0) | - |
| C-05 | Upward curvature in the two-band model needs unequal diffusivities | partly (strongest reading) | none: the inference is conditional on a model whose printed fit fails and whose alternatives are untested | - |
| C-06 | The value is stated as an extrapolation | yes | none | - |
| C-07 | The claim says "extrapolated", and the plotted curve exceeds Hp | yes (I-3, I-8) | none: the printed parameters give 6.4 T, below Hp, and nothing above 3.5 T is measured | - |
| C-08 | Wording is "points to", with heavy-element analogies | yes | none | - |
| D-01 | G is taken from a cited work | yes | none | - |
| D-02 | The offset of delta lambda is arbitrary, so only the temperature dependence matters, and there the 1.76 model is too weak | no | verdict lowered to Partially Supported; Major stands, because the step to "not single-band s-wave" still fails with a free gap | Fig. 5(a), p. 22: the rise of the data from 1.81 K exceeds that of the 1.76 curve, so the narrower statement holds |
| D-03 | The low-temperature flattening cannot be fitted by T or T^2 | partly | verdict lowered to Unsupported (the data do not decide; they are not inconsistent with the claim); Major stands | Fig. 5(b), p. 22: the fits miss the lowest points, so T^1 is disfavoured, but the quadratic fit is close elsewhere |
| D-05 | Another lambda(0) was used | yes | none | - |
| D-06 | The weights were exchanged in typing; gaps and two-gap picture survive | yes (I-1) | none; Critical kept. Exchanging weights gives a different statement, not a narrower one, and the data do not require the two gap values (D-10, D-11) | - |
| D-08 | ARPES shows sheet-dependent gaps | yes | none | - |
| D-10 | Fig. 5(c) shows s, p, d curves missing the data | yes (I-5) | none | - |
| D-11 | Two methods point to two bands | yes | none | - |
| E-01 | Tc and resistivity are changed by Te | yes | none | - |
| E-02 | Asymmetric diffusivities imply band-selective scattering | yes | none | - |
| E-03 | A single Tc with two bands implies coupling | partly | none: the claim's evidence is the fitted couplings, which fail C-04 | - |
| E-04 | "Enhancing" is meant qualitatively | no | answered with evidence (Tc and lambda against pristine values); Contradicted, Critical stand; confidence lowered to Medium, since the comparison is across laboratories | - |
| E-06 | It is an outlook statement | yes | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 was said to report no CDW kink in 2H-NbSe1.8Te0.2; that passage is about 6R samples | statement and basis removed; source marked corrected | group_B.md, 06_synthesis.md, ref_30.md, citations.json | B-02, B-03 | no |
| 2 | D-02 Contradicted although the narrower statement holds | Partially Supported (severity Major unchanged) | group_D.md, 06_synthesis.md (I-9, table) | D-02 | yes |
| 3 | D-03 Contradicted although the data only fail to decide | Unsupported (severity Major unchanged) | group_D.md, 06_synthesis.md | D-03 | yes |
| 4 | "lambda(0) comes from Hc1" omitted that xi from Hc2 enters Eq. (7) | reworded | group_D.md, 06_synthesis.md | D-05 | no |
| 5 | E-04 rested on Tc alone | penetration-depth comparison and C-006 added; confidence High to Medium | group_E.md, 06_synthesis.md | E-04 | no (confidence) |
| 6 | I-1 difference "up to about 0.09" | "about 0.1" | 06_synthesis.md | D-06 | no |
| 7 | C-012 quotation not exact; journal references carried preprint identifiers | fixed | citations.json | none | no |
| 8 | Verification line "partial" although every source relied on was opened | "all"; limits note added on CDW | 06_synthesis.md, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001, C-008 and C-012 were read as abstracts only.
