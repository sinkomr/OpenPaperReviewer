# Verification log

Done in a fresh context: yes
Web access: yes (publisher pages may be blocked; OpenAlex, nature.com and local copies of the preprints were used)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kimbell et al., Commun. Mater. 3, 19 (2022) | abstract (text searched for demagnetization) | error | unsupported | the same-demagnetizing-field requirement in Phase 5 and P-10 no longer rests on it (now C-001); kept for the ambiguity of Hall residuals |
| C-010 | Hou et al., Adv. Mater. 29, 1701144 (2017) | abstract | error | unsupported | removed from F-10 (abstract gives room temperature only, no wide window); kept for F-05, G-02 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011, C-012 (10 sources). Record lookup: 10 matched; C-003 and C-004 returned HTTP 429 and were confirmed from the title pages of the opened preprints.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 residual / total at 300 K | 1.0 of 1.9 µΩ cm | 1.0 / 1.9 = 0.53 | Fig. S3c-d | yes |
| E-02 residual / anomalous, 300-150 K | 0.53, 0.52, 0.52, 0.45 | 0.53, 0.53, 0.53, 0.50 | S3d peaks over S2e points (1.0/1.9, 0.63/1.2, 0.32/0.60, 0.13/0.26) | yes, within reading |
| E-02 μ0 Ms | 1.38 T (135 emu/g) | 1.34 T | 4πe-7 x 131 x 8108; 131 emu/g is the plotted value | corrected |
| E-02 N = 0.42 saturation | 0.58 T | 0.56 T | 0.42 x 1.34 | yes |
| E-02 "Hall knee matches N near 1" | 1.4 T | knee about 1.5 T; linear extrapolation 1.55 T | S2d: 1.21 µΩ cm at 1.0 T, plateau 1.90 | partly; wording corrected |
| E-02 new: residual if N = 1 | about 0.1 at 0.6 T, at most about 0.3 | 0.72 - 1.9 x 0.6/1.34 = -0.13; 1.66 - 1.9 = -0.24 at 1.34 T (magnitudes) | linear M(H), S2d values | new estimate |
| B-03 sigma at 300 K | 460 | 460 | 1.90e-6 / (96e-6 x 43e-6) | yes |
| B-03 rho_zz rho_xx, 300 K | 4.13e3 vs 4.95e3 plotted | 4128 | 96 x 43 | yes |
| B-03 sigma at 200 K | 408 vs 340 | 408 | 0.60e-6 / (23e-6 x 64e-6) | yes |
| A-04 distances | 2.541, 2.640 Å | 2.541, 2.640 Å | 3 x 0.16347 x 5.1814; (1 - 0.49041) x 5.1814 | yes |
| D-08 demagnetization term | 2.1e5 J/m3 | 2.1e5 | (0.42 - 0.10)/2 x 4πe-7 x (1.03e6)^2 | yes |
| D-06 sign | opposite | opposite | easy c axis gives Hc < Hab, so the integral of Hc - Hab is negative | yes |
| G-02 widths | 540, 250, 240, 170, 160 K | same | Table S4, Fig. 5b | yes; conclusion drawn from them corrected |

## 3. Quotations

All 46 claim texts were matched against the paper's text by build_claims. B-03 was truncated mid-unit and B-01 mid-sentence; both were completed in the registry and block. E-01 is quoted from the supporting information, which the main-text match cannot find; checked by hand against SI p. 7 and verbatim. Source quotations in the citations table were checked against the sources.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | SI section 3 says transport and magnetization used samples of identical geometry; a cited study sees the same mismatch on the exact same crystal; the Hall knee (about 1.55 T) exceeds what any demagnetizing factor allows | partly (same-crystal study only) | answered with evidence: the SI sentence sits in the MR discussion (field along c) with no Hall dimensions; a shape mismatch could still produce most of the residual; any remainder is not shown to be noncoplanar. Critical and Medium confidence kept, argument narrowed | — |
| E-01 | The text only says "indicating", with neutron evidence near T_SR | yes | added that the residual is 0.65 of peak where M is 98 % of its 3 T value; Major kept | — |
| E-03 | The residual does grow with temperature as anisotropy falls | yes | none; Major kept, blocked by E-02 | — |
| E-04 | Offered as a natural account, not a calculation | yes | none; Major kept, blocked by E-02 | — |
| B-03 | The conductivity may come from the Hall specimens, not those of Fig. S2a; it is large either way | yes | none; the headline number still needs its inputs, Major | — |
| B-05 | Wording is "suggest"; scaling, side-jump estimate, calculation and prior reports agree | yes | added that C-002 finds skew scattering dominant at low temperature; Major kept, since the Abstract states the origin without hedge | — |
| F-10 | Fig. 5a markers at 420-570 K and ring arrays on heating under 700 mT (Fig. S13) | yes | none; frames carry no temperature. Removed C-010 from the block | — |
| G-01 | Fig. 5a is offered as an outline; vortices are imaged at 300 and 370 K | yes | none; in-field region still unimaged, Major kept | — |
| G-02 | At face value 275 K exceeds most listed hosts | no: the block said it did not | reasoning corrected; verdict and Major kept only through dependence on F-10 (blocked by it) | SI Table S4 and Fig. 5b answer the width objection |

No severity or verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The SI identical-geometry sentence was not quoted; its reach was understated | quoted and answered | group_E, 06 | E-02 | no |
| 2 | Hall knee said to match N near 1 | knee lies beyond the N = 1 limit; estimate of what shape can explain added | group_E, 05, 06 | E-02 | no |
| 3 | G-02 said "far exceeding" does not follow from the widths | 275 K exceeds most listed; finding rests on F-10 | group_G, 06 | G-02 | no |
| 4 | C-010 cited for wide windows | removed | group_F, citations | F-10 | no |
| 5 | Same-demagnetization practice attributed to C-009 | attributed to C-001 | 01, 05, citations | E-02 | no |
| 6 | G-04: abstracts said to give the Mn result with 126 K | 126 K is in the text of the McGuire article; access updated | group_G, ref_49, citations | G-04 | no |
| 7 | Truncated claim texts | completed | registry, group_B | B-01, B-03 | no |
| 8 | A-04 did not say where the quoted pair comes from | C-001 gives 2.672 and 2.497 Å; added | group_A, citations | A-04 | no |
| 9 | C-002's low-temperature skew dominance omitted | added | group_B | B-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error.

## 7. Outcome

Citation verification: partial. Changed from "all" after the Phase 7 agent reported: the Supported verdict on B-04 relies on cited works ([22], [34], [35]) that were not opened.
Sources still unverified and the statements that rest on them: C-013 to C-015 (refs [22], [34], [35]), added to the table as unverified; B-04 rests on recollection of them. The paper's other references were checked by record only and no finding rests on their content; B-04's comparison values rest on recollection and are marked Low confidence.
