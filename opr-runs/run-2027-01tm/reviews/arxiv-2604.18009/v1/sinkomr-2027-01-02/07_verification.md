# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts read from the copies opened in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Feng et al., PRL 123, 116401 | full_text (arXiv v1) | error | unsupported | D-04 applied the "negligible" SOC gap to the crossing under study; the source says it of NL3 at E_F. Patched in D-04, synthesis I-1 and ref_37; the size argument rests on Fig. 1d |
| C-002 | Ormaza et al., Nano Lett. 16, 4230 | metadata | could not open | — | stays unverified |
| C-010 | Damascelli et al., RMP 75, 473 | full_text (arXiv) | error | unsupported | cited for final-state, resolution and overlap broadening of a two-dimensional state; the source places final-state broadening in 3D systems. Reworded in E-04, Topic 2 and synthesis I-3; the argument survives as the reviewer's judgement |
| C-011 | Chang et al., Science 340, 167 | full_text (arXiv v1) | error in the paper's reference | misattributed | already corrected in the review |

Valid: C-003, C-004, C-005, C-006, C-007, C-008, C-009 (7 sources). All 11 records match on lookup. The DOI of C-003, previously not checked, is doi:10.1039/c6nr06398e. The text of C-005 contains a stray "Secret Text!" after the author list; it is not addressed to a reviewer or AI system and was not acted on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06, I-1: DFT gap, Fig. 1d | 2.5 ± 0.3 meV | 2.4 meV | markers 24 px apart; 20 meV = 202 px | yes; V ≤ 1.25 meV |
| D-03, I-1: shifts, Fig. 4d | 25 meV at 0.21-0.28; 15 at 0.19; ~0 from 0.12 | 22-30; about 20; ≤ 10 | marker colour centres; 171 px per 0.1 eV | yes (0.19 value now "15-20") |
| D-04, I-1: repulsion V | 60-80 meV, 50-60 × DFT | 52-76 meV, 40-60 × | V = √(δ(δ+Δ)); δ = 0.015-0.02 eV; Δ = 5.6-9 × 0.03 Å^-1 (+ up to 0.02) = 0.17-0.29 eV | no: the stated Δ (0.23-0.37) corresponded to 0.04 Å^-1; corrected to 50-80 |
| D-04: sign | downward on both sides of 0.22 | same | Fig. 4d; steep band of Fig. 2d and the Fig. 4d map lies at 0.22-0.23 at the electron-band energy | yes; depends on the crossing being inside about 0.24 Å^-1 |
| I-2, E-03: Fig. 4f widths | 0.099 (20 K), 0.145-0.175 (30-100 K), 0.175 (60 K); hole 0.067-0.078 Å^-1 | same | 155 px per 0.1 eV; 137 px per 0.04 Å^-1 | yes; step 76 meV |
| E-04: δΓ | -(0.07-0.15) eV at 20 K, -(0.06-0.12) at 60 K | -(0.084-0.151), -(0.055-0.115) | Γ2 = 0.078 (0.0705) × 5.6-9 / 2; Γ1 = 0.099 (0.175) / 2; (Γ1-Γ2)/2 | lower bound at 20 K corrected to 0.08 |
| D-01: tracking, Fig. 4a | 100 K and 20 K within 0.009 Å^-1 | up to 0.015 (outer flank), 0.017 (ridge maximum) | independent colour-bar inversion, 397 px per Å^-1 | no: text softened, verdict kept |
| C-03: profile, Fig. 3c | 0.41, 0.59, 0.61, 0.92; no shoulder | 0.41, 0.59, 0.60, 0.97; flat from -0.16 to -0.20 | colour-bar inversion, 10-30 K median | values yes; "no shoulder" softened to "at most a slight flattening" |
| D-02: drop near E_F | about 0.1 | 0.06-0.12 | 130-150 K minus 10-30 K at -0.04 to -0.10 eV | yes |
| E-01: time scale | about 0.5 ps | 0.53 ps | ħ / 1.25 meV | yes |

## 3. Quotations

All 41 claim texts matched by script: 35 exact, A-04 as words only, B-05, D-05, E-01, E-05, F-01 not found. The six were checked by hand against the paper (line breaks, superscripts, column and page breaks) and are as printed and correctly located. The source quotations in citations.json for C-001, C-003 to C-009 and C-011 were matched against the opened texts; C-010's was read in the text.

## 4. Consistency

claims.json is built from the registry and blocks. The A-06 severity was changed in the block and the synthesis table together. The counts are 5 Critical, 8 Major, 12 Minor, 1 Cosmetic.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | Fig. 4b is p-polarized, where the electron band is said to vanish, so its new 0.25 eV peak cannot be that band narrowing; it is hybridized weight | no | answered with evidence: Fig. 4a maps show the electron-band edge at all temperatures; the size and sign arguments do not depend on it. Critical kept | — |
| D-06 | The changes all occur below T_C, so "formed below T_C" is true | yes (I-2): no gap is shown and nothing changes at 30-80 K | none | — |
| E-01 | Offered as an interpretation, with a schematic | yes: the abstract and conclusion state it as the explanation | none (Critical) | — |
| E-05 | Only a change in δΓ is needed to move past V_eff | partly: "closes at every temperature" did not follow from a change of 15 meV | argument reworded in E-05 and I-3; Critical kept, since δΓ itself is not determined | — |
| F-01 | An outlook based on the temperature dependence | yes: stated as "establish" in the abstract | none | — |
| A-06 | Gaps do open in Fig. 1d, their size is on the axis, and the paper says gapping depends on the magnetic configuration | no | severity lowered Major → Minor | p. 1, "inclusion of SOC and the magnetic configuration can lift these protections and open hybridization gaps"; p. 2, Fig. 1(d) shows the size. The statement stands once size and magnetization are given; the consequence of the small gap is carried by D-04 |
| C-06, C-07 | Local 4f moments make persistence above T_C expected | yes (I-5, narrower form stated) | none | — |
| D-01 | The bending is visible in Fig. 4a | partly | numbers softened; no dispersion is extracted; Major kept | — |
| D-05 | The maps in Fig. 4e differ visibly | yes | none | — |
| E-04 | The 15 meV is the stated change, arithmetically right | yes (Partially Supported) | none | — |
| E-06, F-04 | Framed as a platform and a regime that can be approached | yes | none | — |
| F-05 | Only claims a platform worth exploring | yes (Partially Supported) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [37]'s "negligible" gap applied to the crossing studied | Attributed to NL3 at E_F; the velocity 5.6 eV Å also labelled as NL3's | group_D, group_E, 06, ref_37, citations | D-04, E-04 | no |
| 2 | Level-separation and V estimate | Δ 0.17-0.29 eV; V 50-80 meV; 40-60 × DFT | group_D, group_E, 06 | D-04, E-05 | no |
| 3 | "Halves in width" | "falls by about a third" | group_D, 06 | D-04 | no |
| 4 | p-polarization objection not addressed | Added | group_D, 06 | D-04 | no |
| 5 | Tracking of Fig. 4a stated too precisely | Up to about 0.015 Å^-1, neither shows nor excludes bending | group_D, 06 | D-01 | no |
| 6 | Shoulder statement | "at most a slight flattening" | group_C, 06 | C-03 | no |
| 7 | "Any δΓ of order 15 meV closes the splitting at every temperature" | Holds only if \|δΓ\| itself exceeds V at low T; reworded | group_E, 06 | E-05 | no |
| 8 | δΓ lower bound at 20 K | 0.08 | group_E | E-04 | no |
| 9 | C-010 cited for broadening it does not ascribe to 2D states | Reworded | group_E, 05, 06, citations | E-04, E-05 | no |
| 10 | A-06 severity | Major → Minor | group_A, 06 | A-06 | severity only |
| 11 | blocked-by on claims that also fail on their own | Removed (dependencies kept) | group_E | E-01, E-05 | no |
| 12 | "Visible changes only below about 30 K" (the Γ width narrows below about 60 K) | Limited to the electron band, "mainly" | 06 | D-06 | no |
| 13 | C-003 DOI noted as not checked | Checked | ref_46, citations | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two misdescribed statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (ref. [44]): the source of T_C ≈ 85 K (A-04, repeated by C-001 and C-003) and of the proposed splitting above T_C (C-08, Cannot Evaluate). No Critical or Contradicted finding rests on it.
