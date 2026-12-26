# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 12 matches, 1 without an identifier. Quotations of C-001 to C-008 were matched against the arXiv copies (all found). Sources under Critical and Major findings (C-001, C-002, C-003, C-006, C-007) were checked in the text or figures; C-004, C-005 and C-008 against their recorded quotations and passages.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Coissard et al. (2023) | none | could not open (not attempted) | — | mention kept, marked unverified |
| C-010 | Yu et al. (2025) | none | could not open (not attempted; no identifier) | — | mention kept, marked unverified |
| C-011 | Silvestrov and Efetov (2008) | none | could not open (not attempted) | — | mention kept, marked unverified |
| C-012 | Mast et al. (1985) | none | could not open (not attempted) | — | mention kept, marked unverified |
| C-013 | Glattli et al. (1985) | none | could not open (not attempted) | — | mention kept, marked unverified |

Valid: C-001 to C-008 (8 sources). C-009 to C-013 were mentioned in claim blocks but had no table entry; entries were added. No verdict rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-1: μ(+3) − μ(−3) | 0.97 ± 0.06 eV | about 0.97–0.99 eV | Fig. 2f at 600 dpi: about −0.50 and +0.48 to +0.49 eV | yes |
| B-02, I-1: allowed rise | about 0.30 eV "plus small widths and splittings" | 0.30 eV (Δ±2 = ℏω_B); 0.41 eV adding all integer gaps | 2×150; 149+149+60+32+21 = 411 meV | no: the splittings are 113 meV, not small; corrected |
| B-02: origin of excess | the 0.15 eV/V background | background gives 0.40 eV only | 0.15 × 2.69 V (ν = −3 to +3) | no: corrected |
| I-1: windows | 0.21, 0.09, 0.04, 0.03 V | 0.205–0.21, 0.085, 0.045, 0.03 V | Fig. 2e, Fig. S4; × 0.71 = 149, 60, 32, 21 meV | ν = 0 and −1 rows corrected |
| I-1: c_q from background | 0.58 µF/cm², 85 % | 0.58; 0.85 | 0.103 × (1/0.15 − 1); 1 − 0.15 | yes |
| S4 flat top | 0.86 eV/V | 0.846 | 0.103/(0.103+0.019); 2 % difference | yes, within rounding |
| New in I-1: c_b needed for physical μ | about 0.08 µF/cm² | 0.072–0.081 | eΔn/(ΔV_G − Δμ), Δn for ν −2 to +2 at 8 T = 7.74×10¹⁵ m⁻², ΔV_G = 1.73 V, Δμ = 0–0.2 V | added |
| B-01: c_q for under 2 % reduction | above about 5 µF/cm² | 5.0 | 49 × 0.103 | yes |
| B-02: √2ħv_F/l_B | 115 meV | 115 meV | v_F = 1.12×10⁶ m/s, l_B = 9.07 nm | yes |
| B-03: ν = 0 activation gap | about 11 meV | 10.7 meV | 23 × µ_B × 8 T | yes |
| C-02: ν = ±2 excess | 4 ± 1.5 %, 2.7 bars | 3.7 and 4.1 ± 1.5 % | Fig. 3a at 350 dpi | yes |
| C-03: α with Δ = 108 meV | 53 nm; 66 nm total; about two bars | 53.3; 66.5; 2.1 | e/(πε0Δ); ×1.247; (66 − 34.5)/15 | yes |
| C-05: α at ν = 0, ±1; inset offsets | 61 ± 17, 106–114 ± 20 nm; 0.04, 0.07, 0.11 V | as stated | Fig. 3a | yes |
| D-07: screened EMP | about 8 GHz from 30 GHz | 7.6 GHz | 29.8 × 1.89/7.47 | yes |
| C-001 values at 8 T | Δ±2 100–110; Δ0 8–15; Δ±1 4–15 meV | about 98–110; 8–16; 2–14 meV | Fig. 4b at 450 dpi | Δ±1 range corrected |

## 3. Quotations

All 27 claim texts were matched against the paper's text: 25 exactly; C-01 and D-07 failed only through broken letters and a line break and were confirmed by eye (p. 6, p. 10). Quoted phrases in the synthesis ("phenomenologically", the F-01 capability phrase, "independently measured", "lower than the full theoretical estimate") are verbatim.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before the defence pass. After it, C-03, C-05 and E-02 were changed in all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Critical) | Gaps plus level widths make up μ; broadening accounts for the slope between steps. Charge conservation with the stated c_b and the observed plateau positions forces a large μ rise. S4 states the background subtraction and uncertainty. | no | answered with evidence; verdict and severity kept. Widths cannot move N = ±1 level centres away from ±ℏω_B, which the paper sets to Δ±2; capacitance μ stays within about ±0.2 eV at 12 T; charge conservation with a physical μ requires c_b ≈ 0.08 rather than 0.103 µF/cm², so one of the two inputs is wrong | — |
| B-01 (Major) | Other devices, higher fields, other frequencies; the paper says values are unreliable only in the shaded regions | partly | answered: the Landau-level spacing bounds the μ rise independently of capacitance data; kept | — |
| B-03 (Major) | ν = 0 agrees with 53 meV in Ref. 37; activation gaps are lower bounds | yes, block B-03 | kept: the 53 meV is at higher field, and no cited source gives Δ±2 | — |
| C-02 (Major) | Excess seen in bulk sweeps, line cuts and ten fields; an insulator must be polarizable | yes | kept. "The stack seen by the tip differs" was not shown by the paper and was reworded | — |
| C-03 (Major) | 36 ± 15 nm is within one bar of 39 and 48.8 nm; S6 states the shortfall | partly | kept Major (headline); confidence High → Medium, as experts could weigh it differently. The abstract and p. 2 carry no qualification | — |
| C-05 (Major) | A hedged suggestion ("such as"), not a finding of the paper | no | severity Major → Minor; verdict kept | p. 2 (four main findings) and Sec. IV, p. 12, do not include collective modes, so a caveat leaves every conclusion standing |
| E-01 (Major) | Boundary-interrupted Hall current is established physics; FEA with bulk parameters reproduces width and Re | yes | kept: no Hall-off run isolates it | — |
| E-02 (Major) | An incompressible strip is expected between edge and bulk (Fig. S10d); S9.3 says openly it is modelled phenomenologically | no | verdict Contradicted → Partially Supported; severity Major → Minor; confidence High → Medium | S9.3 and Fig. S10d–f, pp. S25–S26: the interval is motivated and disclosed; nothing shows the double peak to be inconsistent with strip plus bulk, and the main text needs only to state the interval |
| E-03 (Major) | Widths agree (100 vs 90 nm, 250 vs about 300 nm) and the sign of Re | yes | kept: "account quantitatively" must be narrowed to widths and shape | — |
| F-01 (Major) | Three devices; edge and bulk capabilities are shown | yes | kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Allowed μ rise given as 0.30 eV plus small splittings; excess wholly ascribed to the background | 0.30–0.41 eV; background 0.40 eV, flanks the rest; charge-conservation reply added | group_B, 06 | B-02 | no |
| 2 | Plateau widths for ν = 0 and −1 misread; Δ±1 benchmark range | 0.085, 0.045 V; 2–15 meV | group_B, ref_35, 06 | B-02 | no |
| 3 | Unshown statement about the reference stack | reworded | group_C | C-02 | no |
| 4 | Capacitance comparison did not state its field | 12 T stated | 06 | B-01 | no |
| 5 | Defence pass, C-03, C-05, E-02 | see section 5 | group_C, group_E, 06 | C-03, C-05, E-02 | E-02 |
| 6 | c_b note missing from methods | added | 05 | B-01, B-02 | no |
| 7 | Five mentioned sources had no table entry; doubled "et al." | added as unverified; fixed | citations.json, 06 | D-05, E-01 | no |
| 8 | Figure crop carried a fragment of panel (c) | recropped from the paper | figures/fig2efg.png | B-02 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009, C-010 (the STM literature note in the D-05 block; the paper's Refs. 50, 51), C-011 (the fringing-field alternative in E-01, which is the paper's Ref. 56 and is raised on physical grounds), C-012, C-013 (the note that Hall-driven edge charging is classical, E-01). No verdict or severity rests on them. All outside sources that were opened were read as arXiv versions.
