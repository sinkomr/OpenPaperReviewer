# Verification log

Done in a fresh context: yes
Web access: yes (the record lookup was run; source text was read from the open copies downloaded for this review)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Sato and Ishii 1989 | metadata | could not open | none | stays unverified; only a checklist item rests on it |
| C-014 | Rana et al. 2023 (ref. [9]) | metadata | could not open | none | stays unverified; only the title-based remark under F-06 rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-013 (12 sources). Record lookup: 14 of 14 match. C-011 and C-014 carry a correction notice whose content was not checked. C-004, C-008 and C-013 were checked against the recorded abstract quotation. For the sources behind Critical, Major or Contradicted findings (C-001, C-002, C-003, C-005), the statements attached to them were checked in the downloaded text.

## 2. Numbers

Plot values were read again from renders of Figs. 1, 3, 4 and 5.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 table | x = −0.13 … 0.80 … −2.6 | same | x = −MRc/(MRab − MRc), from Eqs. 7 and 8; e.g. 100 K: 4.45/5.55 = 0.80; 130 K: −1.08/0.42 = −2.6; 95 K: 1.9/−0.7 = −2.7 | yes |
| D-02 | inequality holds at 100 and 110 K only | same | Fig. 4b magnitudes: 95 K 2.6 > 1.9; 100 K 1.1 < 4.45; 120 K 1.9 > 0.9 | yes |
| C-06 | Fig. 3f −0.33 %, Fig. 3d −0.9 to −1.1 % at 0.5 T | same | the two yellow curves of Fig. 3d (95, 100 K) end near −0.92 and −1.06 | yes |
| E-03 | n off by 29–31 | same | 1 Ω cm/Oe = 10² m³/C, so R0 = 1.03×10⁻¹⁰ → 1.03×10⁻⁸ m³/C; n = 1/(eR0) = 6.1×10²⁰ cm⁻³ at 250 K against 0.2×10²⁰; 100 K: 52/1.82 = 29 | yes |
| E-01 MR slope | −0.65×10⁻¹⁰ at 100–110 K | −0.7 to −0.8 | ΔρA = 2ρA·ΔMR(1→5 T) ≈ 2 × 29 × (−0.05) µΩ cm over 4×10⁴ Oe | yes within reading error; range now stated. The inference drawn from it was corrected (section 6) |
| A-01 ceiling | 6.6–7.2 emu/g at 7.0 g/cm³ | 6.9–7.6 | density 3 × 551.2 g / (N_A × 412 Å³) = 6.7 g/cm³; H/(4πN) = 500/(4π × 0.857) = 46 emu/cm³ | corrected |
| A-07 | total 258–266 J/mol/K at 300 K | same | γT = 93; 3·7R = 174.6; Debye factor 0.94, Einstein 0.99 → 165–173 | yes |
| E-06 (new) | M and σA falls | — | M(5 T) from [19] Fig. 1c ≈ 81, 79, 48 emu/g at 100, 110, 250 K; σA 398, 317, 231 | added |
| A-09 | 7.5×10⁶ erg/cc = 0.75 J/cm³ | 0.75 | 10⁷ erg/cm³ = 1 J/cm³ | yes |
| E-07, E-08 | 405, 398, 320 Ω⁻¹cm⁻¹ | 400, 398, 320 | ρA/ρxx² | yes |

## 3. Quotations

All claim texts were matched mechanically. Those the script reported as not found or matched only as words (16) were compared again on letters only: all are verbatim apart from line breaks, symbols and column interleaving (D-03, E-07, E-08 leave a few unmatched characters, checked by eye against the extraction). No mislocated quotation was found.

## 4. Consistency

Before the corrections the blocks and `claims.json` showed no difference. After them, `claims.json` was rebuilt from the blocks and the synthesis table edited to match (A-07, C-06, E-03, E-06).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | A different formula or different ρ values were used, and the plotted x does change sharply near 100 K | partly | none: Eqs. 7, 8 are explicit, and no formula given reproduces Fig. 4c; Critical kept | — |
| F-02 (Critical) | The step in σA at 100–110 K is larger than the change in M, so the electronic structure changes; Sec. IV also cites direction-sensitive bands | no, for the step | answered with evidence in the block: M is held along c on both sides, so the step does not show that rotating the axis caused it; Critical kept | — |
| A-01 | Fig. S1 has M(H) at many temperatures; the literature places the reorientation at 110 K | yes | numbers corrected; Major kept under the headline rule | — |
| A-07 | D and E may be normalised differently; the fit curve follows the data; the SRT peak is visible without the fit | partly | verdict kept; severity lowered to Minor | Abstract and Sec. V use neither γ nor the correlation inference, and the raw Cp in Fig. 1d shows the peak near 97 K, so the SRT conclusions stand. The inference from γ itself is confined to Sec. III A (A-08, Minor) |
| B-03 | The abstract says "suggesting", Sec. III B allows scattering changes, and [29] computes band changes | yes | none; the Introduction states it as "indicating" | — |
| C-02 | The angular data show a magnetization-direction effect, as claimed | yes | none | — |
| C-06 | Runs may differ in temperature or history; the sign change is also in Fig. 3b against 3d | no | severity lowered to Minor | Fig. 3b and Fig. 3d at 100 K (positive for H∥ab, negative for H∥c at 0.5 T) show the sign change independently of Fig. 3f; only the value needs explaining |
| D-02 | The inequality was meant for the window around the SRT; in-plane alignment is reported elsewhere | yes | none; at 100–110 K Fig. 1e still has Keff > 0, so the MR argument needs support | — |
| E-01 | The sign change is plain in Fig. 5a, and [29] finds it with M(H) fitted; the MR term works against the reviewer's objection | no, the direction of the MR term was not stated | block and synthesis corrected; verdict and Major kept, since the M(H) term is unquantified | — |
| E-02 | Sec. IV allows a multiband origin | yes | none; Introduction and Sec. III E state the crossover without that caution | — |
| E-03 | A constant factor does not change the shape of n(T) | no | verdict changed from Contradicted to Unsupported; Major kept | Fig. 5b and 5c: the change of sign and the spike follow from R0 for any constant factor, so the data do not contradict an anomaly; they do not show a reconstruction |
| E-06 | M changes by only a few per cent at 100–110 K while σA falls 20 % | no | reasoning corrected, confidence lowered to Medium; Unsupported and Major kept | — |
| F-01 | Same as E-06 | partly | block wording corrected; Major kept | — |
| F-04 | The sentence is about SRTs in general, and the thermopower across the SRT is new | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Density 7.0 g/cm³ did not follow from the cited lattice constants | 6.7 g/cm³; ceiling 6.9–7.6 emu/g; c-axis M(H) slope of [19] added | group_A, synthesis | A-01 | no |
| 2 | The MR-slope estimate was presented as weakening the sign change, though removing that term makes R0 more positive | direction stated; M(H) term named as the open one | group_E, synthesis | E-01 | no |
| 3 | "The falling magnetization explains the breakdown" went beyond the evidence: it does not cover the 100–110 K step | reworded, with a rough M comparison; [29]'s side-jump reading added | group_E, group_F, synthesis | E-06, F-01, F-02 | no (E-06 confidence High → Medium) |
| 4 | E-03 was Contradicted, but the claim states no magnitude | Unsupported | group_E, synthesis | E-03 | yes |
| 5 | Blocked-by listed on claims that fail on their own | removed for C-07, E-02, E-03 | group_C, group_E | C-07, E-02, E-03 | no |
| 6 | Severity of C-06 and A-07 above what the rubric test supports | Major → Minor; synthesis items moved to minor points and renumbered | group_A, group_C, synthesis | A-07, C-06 | no |
| 7 | C-003 quotation gave a DFT value, not the 110 mJ mol⁻¹K⁻² attached to it | quotation replaced | citations.json | A-07 | no |
| 8 | Limits did not name C-014 as unverified | added | synthesis | F-06 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (demagnetizing-factor source for checklist item P-15); C-014 (the remark under F-06 that spin polarization of Fe4GeTe2 is the subject of ref. [9], going by its title). No Critical or Major finding and no Contradicted verdict rests on either.
