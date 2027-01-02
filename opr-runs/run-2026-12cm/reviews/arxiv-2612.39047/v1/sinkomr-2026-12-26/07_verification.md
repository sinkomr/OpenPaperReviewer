# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies read in the review (arXiv versions), matched by text search; record lookups were run live with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Biniskos et al., arXiv:2503.02533 | full_text | error | unsupported | Cited in methods as requiring a line-shape fit, which it does not do; statement moved to C-004 and the review's judgement. Other uses stand |
| C-004 | Singh et al., arXiv:2511.16086 | full_text | error | other | The review said no energy splitting is quoted; the source gives 27(2) meV. Authors missing. D-04 re-judged |
| C-012 | Udvardi et al. 2006 | metadata | could not open | — | Stays unverified; no finding rests on it. Phase 4 logged an open-copy search |
| C-013 | Herpin and Mériel 1961 | metadata | could not open | — | Stays unverified; no finding rests on it. No open-copy search: no Major finding rests on it |

Valid: C-002, C-003, C-005 to C-011, C-014, C-015 (11 sources). C-015 (Takegami et al., named in the Ref. [38] deep-dive) had no table entry and was added.

Records: 14 of 15 match. The one mismatch (C-007) is the year: the preprint is from 2025, the paper cites a 2026 journal version; both are now stated.

The record checks of the paper's background references and of two correction notices (`01_checklist_and_references.md`) are lookups, not sources a finding rests on, and have no table entries. The correction DOIs were looked up again and exist.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1: calculated maxima, θ = 8.8, 21.8, 31.7° | 32, 37, 40 meV | 32.2, 37.2, 39.9 | spin-wave recomputation from the listed constants | yes |
| C-05, I-1: measured maxima and gap | 43, 49, 50; gap 10–12 meV | raw maxima 43–45, 49, 50–51; elastic-subtracted Gaussian centres 41.0, 46.8, 46.3 | 41.0−32.2 = 8.8; 46.8−37.2 = 9.6; 46.3−39.9 = 6.4 | raw yes; definition dependence now stated |
| C-05, I-1: CD sign change, data and theory | 45 vs 26 meV at 8.8° | 46, 49, 44 vs 26, 33–34, 40 | zero between the lobes, data and plotted curves | yes |
| C-06: CD lobes, data and theory | as stated | as stated, within 1 meV | digitised points and curves | yes |
| C-06: amplitude at 8.8° against 31.7° | theory "comparable", data about a quarter | theory 0.20/0.29 = 0.7; data 0.046/0.159 = 0.3 | peak-to-peak, smoothed maximum | no, corrected |
| D-03, I-2: degeneracy | 2 to about 20 meV | same | two-Gaussian refit, θ = 21.8–40.1° | yes |
| D-03, I-2: floor without a model | 5–6 meV | about 4 (no line shape); 5–6 (Gaussians) | first moment / inelastic area: 73/20.5 = 3.6, 84/20.3 = 4.1; Gaussian: amplitude ≤ height 0.53, so 2.8/0.53 = 5.3, 3.2/0.53 = 6.1 | only with Gaussian shapes, corrected |
| D-03, I-2: floor with calculated contrast | about 10 meV, contrast at most 0.6 | contrast 0.68 at 31.7°, 0.61 at 40.1° (up to 0.94 at 8.8°); floors 5–7, Gaussian 8–10 | contrast from the polarization factors; floor divided by contrast | no, corrected |
| D-03: third-mode share (new) | — | about 12 meV | mode intensities: non-dichroic share 0.58 and 0.46; 5.3/0.42 = 12.6, 6.8/0.54 = 12.6 | added |
| D-03: calculated splitting | 14–18; 4 at L = −0.25 | 14.5–18.2; 4.4 | recomputation | yes |
| C-01: classical angle | 47° vs 51° | 47.3°; 360/7 = 51.4° | energy minimisation | yes |
| B-01: chirality-odd CD | +0.12, +0.15 | +0.122, +0.154 | (middle − bottom)/2, 28–45 meV | yes |
| B-03: null | −0.035 ± 0.024, +0.003 ± 0.022 | same | same method | yes |
| B-05: unpoled wire | −0.014, −0.011 | same | ED Fig. 6 extraction | yes |

The floors assume that the dichroism comes from two groups of opposite helicity with equal weight, that the fitted elastic line is right, and they ignore the data's error bars.

## 3. Quotations

All 38 claim texts were matched against the paper's text: 36 exactly. B-03 and C-02 are split by figures across pages and were checked by hand; both are verbatim. The paper phrases quoted in the synthesis were checked in the text. Source quotations in `citations.json` were all found in the copies read.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for the D-04 change; the validator compares the three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (Contradicted, Major) | Unfitted literature constants and broad peaks; only qualitative agreement is meant; a background shifts the apparent maxima | partly | answered with evidence: CD sign changes differ by 15–20 meV at 8.8 and 21.8°, whatever the background. Kept: the sentence claims peak energies | — |
| C-06 (Major) | The signal near 50 meV is reproduced | yes | none: holds for θ ≥ 40° only | — |
| C-07 (Major, headline) | "Simple description" signals qualitative agreement | yes | none: the sentence names the measured energy dependence, and no caveat is given | — |
| D-03 (Major) | The model reproduces the dichroism and gives 14–18 meV, and with its intensities the data imply more than 10 meV | partly | answered with evidence: the floor is about 4 meV without the model, and the model's energies are off at low θ (C-05). Severity kept: the number needs to be labelled as model-based or measured | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | CrSb splitting said not to be quoted | 27(2) meV; general statement contradicted | group_D, ref_U3, synthesis, citations | D-04 | yes: Partially Supported → Contradicted (Minor, Medium unchanged) |
| 2 | Floors of 5–6 and about 10 meV rested on unstated line-shape assumption and a wrong contrast | floors restated | group_D, methods, synthesis | D-03 | no |
| 3 | Line-shape requirement attributed to C-001 | attributed to C-004 and the review | checklist, methods, group_D | D-03 | no |
| 4 | Calculated CD amplitude at 8.8° called comparable | 0.7 against 0.3 | group_C, synthesis | C-06 | no |
| 5 | 10–12 meV gap given without its dependence on peak definition | 6–10 meV after elastic subtraction added; sign-change comparison added | group_C, synthesis | C-05 | no |
| 6 | "10–20 meV differences at low θ" | about 6–20 meV | group_C | C-07 | no |
| 7 | Lobe separation "about 20–29 meV" without angles | 18–29 meV at stated angles | group_D | D-03 | no |
| 8 | Haverkort cited for a null that comes from the paper's SI and for the layer-sum selection rule | wording narrowed | group_B, group_C | B-03, C-02 | no |
| 9 | Lattice constants said unchecked | checked, match | ref_47 | — | no |
| 10 | Missing authors, years, one table entry | added | citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Udvardi et al.) for the origin of the exchange constants, seen only second-hand through C-008 (C-01); C-013 (Herpin and Mériel) for the measured pitch, taken from the paper (C-01). No Major finding or Contradicted verdict rests on either.
