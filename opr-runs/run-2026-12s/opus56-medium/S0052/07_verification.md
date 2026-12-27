# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the sources, but not the reasoning behind the review)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Mendes et al., Phys. Rev. B 104, 014408 (2021) | metadata | could not open (record confirmed; text not read) | none | keep as unverified; carries only cosmetic point E-05 |
| C-010 | Holanda et al., J. Alloys Compd. 617, 639 (2014) | metadata | could not open (record confirmed; text not read) | none | keep as unverified; carries only cosmetic point E-05 |
| C-011 | McCurrie, Nature 216, 149 (1967) | metadata | could not open (record confirmed; text not read) | none | keep as unverified; carries only cosmetic point B-05 |

Valid: C-001 to C-008 (8 sources). All 11 records matched on lookup (first author, year, title; C-007's title was compared by hand because the record holds markup).

The passages that carry Critical, Major or Contradicted findings were read in the downloaded texts of C-001, C-002, C-003, C-005, C-007 and C-008. In C-001, Fig. 3 was viewed as an image: panel (a) shows maxima in the as-grown device at 60°, absent at 90° in panel (c). One description of C-004 (angle dependence for Co) was imprecise and was corrected in A-06; the citation itself is sound.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-06, C-08 | 92, 150, 222 Oe | 92.3, 150.1, 221.9 Oe | [−6900 + √(6900² + 4(f/2.8×10⁻³)²)]/2 at 2.25, 2.88, 3.52 GHz | yes |
| C-08 | fields move by less than 25 Oe | 7th: 80 to 106 Oe; 9th: 130 to 171 Oe | same, 4πMeff = 8000 and 6000 G | yes, both stay in the sweeps |
| I-1 (read from Fig. 4) | sweeps 30 to 120 and 120 to 200 Oe; arrows 92 and 150 Oe | 30 to 121; 120 to 199; 92.2; 150.0 Oe | pixel positions against the axis ticks | yes |
| I-2, C-03 (read from Fig. 4) | peak 3.8 dB | 3.83 dB at the upper edge of the line | pixel positions | yes |
| I-2 | 2.4 times | 2.40 | 10^(3.8/10) | yes |
| I-5 (read from Fig. 4) | 9.6 ± 1 Oe | outer edges 11.9 Oe apart, less a line about 2 to 3 Oe wide: about 9.5 Oe | pixel positions at 1.9 dB | yes |
| I-5 (read from Fig. 3(a)) | 72 ± 15 Oe; rise 3.4 ± 0.6 dB | about 80 Oe | ridge outline less the line joining its ends; 59 of 152 px over about 205 Oe, perspective ignored | yes, within the error |
| I-5 (read from Fig. 2(a)) | about 120 Oe | about 124 Oe | half depth crossed near 163 and 287 Oe | yes |
| C-03 | 0.35 dB at 15 Oe | 0.35 dB | 3.8/[1 + (15/4.8)²] | yes |
| I-4, A-03 | 1.05 μs; 25 to 34 km/s; 0.49 to 0.67 mm | 1051 ns; 25.1 to 34.3 km/s; 0.490 to 0.669 mm | 4.2 mm/3996 m/s; 4.2 mm/(167.5, 122.5 ns); 3996 m/s × gate | yes |
| I-4, A-02 | 0.25 GHz; 0.32 GHz; 12.5 μm; 5120 m/s | 0.2498; 0.320; 12.49; 5120 | v/λ; 3.52/11; v/f; fλ | yes |
| A-03 | 112 ns in [12] | 112 ns | 438 μm/3912 m/s | yes |
| A-01 (other) | 6 mm | 6 mm | 4 + 2 × 1 | yes |
| B-04 (other) | 19 kG | 18.98 kG | 4π × 1510 | yes |
| B-03 (other) | 5.10, 6.11 GHz | 5.09, 6.11 GHz | Kittel equation at 450 and 632 Oe | yes |

## 3. Quotations

All 30 claim texts and all quotations in phases 0 to 6 were compared with the paper's text by program. 29 claim texts matched exactly; E-04 differs only by a hyphen lost at a line break ("low-power") and was confirmed by hand. Every claim text was also searched page by page: D-05 is on p. 9, not p. 8 (corrected). The one quotation that is not in the text, "FMR Signal (a. u.)", is the axis label of Fig. 2 and was confirmed in the image. The words "…in thick Ni films" in phase 1 come from the Crossref record of [25], not from the paper, and match that record. All source quotations were found in the source texts; those of C-003, C-004 and C-008 needed a check by hand because of line breaks and column layout.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (I-1) | Coupling is weaker at lower frequency and the film may not be saturated at 92 Oe, so the nulls do not count against resonance. | in the blocks, not in the synthesis | answered with evidence: the paper gives another reason, that resonance is not reached (p. 9), and its own fit refutes that; severity re-rated Critical | — |
| C-08 (I-1) | The accessible window is narrower than the plotted sweep. | yes: Fig. 4 plots data on both sides of both fields | none; Major | — |
| C-07 (I-1) | At 3.52 GHz the enhancement does vanish away from the FMR field, so "exclusively" holds. | no: the block said nothing was tested away from resonance | text corrected; remains Partially Supported, Major, because only one frequency shows an enhancement | — |
| D-05 (I-1) | The 11th-harmonic field sweep is itself the off-resonance test, and Fig. 3(a) shows the acoustic condition. | no | verdict changed from Unsupported to Partially Supported; severity stays Major | Fig. 4, p. 9, 11th-harmonic trace, and Fig. 3(a), p. 7: at 3.52 GHz the need for both conditions is shown, so this narrower form survives |
| D-02 (I-2) | [12] also reported peaks and ascribed them to phonon generation. | yes: a normalized peak is not net gain, and the SAW is the only drive | none; Critical, since no form of net energy return is shown | — |
| D-04 (I-2) | "Efficient" is qualitative. | yes: no measure of conversion is given and it rests on D-02 | none; Critical | — |
| E-01 (I-3) | [12] used Ni and stressed absorption; ours is the first in Co. | in part | answered with evidence: the claim is for any ferromagnetic/piezoelectric bilayer, [12] states that transmission increases near FMR, and the paper offers no evidence for priority in Co; Critical | — |
| E-02 (I-3) | We meant enhancement only. | yes, in the block | none; Major | — |
| A-03 (I-4) | The gate or the path length is a misprint. | yes: "Some of the stated values must be wrong" | none; Major, because the identity of the signal needs evidence the paper lacks | — |
| A-02 (I-4) | The wavelength is nominal; all conclusions use only frequency. | yes | none; Major kept: a misprint alone would be Minor, but no passage of the paper settles whether the wavelength or the mode is wrong | — |
| D-01 (I-4) | Crosstalk would be broadband, and the effect sits on the acoustic resonance. | in part | none; Major. Interference of crosstalk with the acoustic signal is also confined to the acoustic band, and no angle dependence is shown | — |
| D-03 (I-4) | The bare device was measured identically. | yes: it holds no Co to alter the crosstalk | none; Major | — |
| C-03 (I-5) | Subtraction of the reference removes the broad part. | in part | answered with evidence: Fig. 3(c), already differential, is broad too; Major | — |
| E-03 (I-5) | Enhancement rather than attenuation is what is new. | yes, through [12] | none; Major | — |

The Contradicted verdicts on Minor claims (A-01, C-02) follow from the paper's own text and figures and stand.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the need for FMR was never tested off resonance; the 11th-harmonic field sweep is such a test. | D-05 re-judged and its blocked-by entry removed; C-07 and issue I-1 reworded | 03_scrutiny/group_C.md, group_D.md, 06, claims.json | D-05, C-07 | D-05: Unsupported to Partially Supported, confidence High to Medium |
| 2 | [12] was said to be cited only for spin pumping; it is also within [1-12] on p. 6. | Statement corrected | 01, 03_scrutiny/group_E.md, 04_references/ref_12.md, 06 | E-01 | no |
| 3 | The resolution of I-3 implied that a priority claim for Co would stand. | Reworded: it would need its own comparison | 03_scrutiny/group_E.md, 06 | E-01 | no |
| 4 | The angle dependence reported in C-004 was given as the same for Co and Ni. | Stated separately: Ni near 45°, Co near 30° | 03_scrutiny/group_A.md | A-06 | no |
| 5 | The summary said peaks "at" FMR for [12]; the source says "near". | Changed to "near" | 06 | E-01 | no |
| 6 | D-05 was located on p. 8, and the exclusivity statement on p. 7 in the extraction. | p. 9 and p. 8 | 00, 02, 03_scrutiny/group_D.md, claims.json | D-05, C-07 | no |
| 7 | The width argument did not mention Fig. 3(c). | Added | 03_scrutiny/group_C.md, 06, claims.json | C-03 | no |

No severity changed, so the order of issues in the synthesis is unchanged.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was), and no remaining copy of the corrected statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 and C-010 (E-05, the remark that [20] and [18] do not fit their sentences) and C-011 (B-05, the remark on [27]). All three remarks rest on titles only and are cosmetic. No Contradicted verdict or Critical severity rests on them.
