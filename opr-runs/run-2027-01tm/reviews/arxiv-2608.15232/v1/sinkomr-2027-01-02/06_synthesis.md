# Review of "Temperature-Dependent Spin-Orbit Torque Generation in Perpendicularly Magnetized Topological Insulator-Magnetic Multilayer Heterostructures"

| | |
|---|---|
| Paper | arXiv:2608.15232, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second-harmonic Hall measurements of the damping-like spin-orbit field in Pt/CoB/Ru multilayers with and without a Bi2Se3 underlayer. The measured signals support that the Bi2Se3 stacks give a larger damping-like slope than the controls, and that a 10 nm Ta spacer gives less than a 2 nm one. The pronounced low-temperature increase is not resolved (12 +/- 5 at 15 K against 8.7 +/- 1.4 at 25 K, mT per 1e12 A/m^2), and no measurement ties the torque to topological surface states. The most important reason for caution in the numbers is that the B_DL-against-J fits do not pass through the origin, and the explanation offered is for domain-wall depinning.

**In plain language.** The authors put a thin magnetic stack on a topological insulator and measured how strongly an electric current pushes on the magnetization. The push is stronger with the topological insulator underneath. The data do not show that it grows sharply when cooled, or that the special surface electrons of the insulator cause it.

## 2. What the paper establishes

- Bi2Se3-containing stacks show a larger damping-like slope than the controls, and the thin-Ta stack is the largest (C-03); the 10 nm Ta stack is lower (C-06).
- The Ta/Pt-capped stack gives about 2.5-3.5 mT per 1e12 A/m^2 (C-07), and the controls show no temperature trend beyond their errors (C-09).
- The Bi2Se3 stacks and the Pt-capped stack have opposite signs of B_DL (part of D-01).
- The current-splitting estimate is consistent with the measured sheet resistances (A-03, A-05), and the recipe gives perpendicular anisotropy with a Ta buffer (A-01).
- The thermal terms are separated through their field dependence (Fig. 3b-d), which is the necessary step for a Bi-based conductor [C-002], and a buffer-matched control without Bi2Se3 was measured.

## 3. Main problems

### 3.1 Critical

#### I-1: The low-temperature increase is inside the error bars (C-04, C-05, E-04)

Fig. 4(d): 5 K 10.6 +/- 4.8, 15 K 12.2 +/- 4.6, 25 K 8.7 +/- 1.4, 35 K 8.8 +/- 3.7, 100 K 8.2 +/- 0.4. The 15 K excess is 0.7-0.9 of the combined error bars (their meaning is not stated). The 15 K and 5 K current fits are not shown, and p. 12 describes measurements from 25 K. The argument that shunting cannot explain an onset below 20 K, and the attribution to emerging surface states, both need that rise; the shunting model also stops at 25 K (Fig. 2b). What would resolve it: torque values below 25 K with errors near 1 mT per 1e12 A/m^2 on more than one device.

![Crop of Fig. 4(d): damping-like field per current density against temperature](figures/fig4d.png)

*What to look at: the size of the error bars on the black points below 40 K. From Fig. 4(d) of Hait et al., arXiv:2608.15232v1; cropped.*

#### I-2: No evidence isolates topological surface states (E-01)

The data compare stacks with and without Bi2Se3. Bulk spin Hall conduction in Bi2Se3, interface Rashba states, Ta-Bi2Se3 reaction, changes in the multilayer grown on the terraced film and thermal signals are not excluded. The surface is covered by a metal buffer. Earlier work that argued for surface states used temperature dependence, torque direction, an out-of-plane torque and current-distribution analysis in direct-contact bilayers [C-005]. What would resolve it: a Bi2Se3 thickness series or a trivial underlayer of matched resistance.

### 3.2 Major

#### I-3: Torque per current rests on fits with unexplained offsets (B-03, B-04, C-01)

The lines in Fig. 4(a) reach zero at about 0.8-1.5 x 1e10 A/m^2. B_DL/J at 3e10 is 4.6 (25 K), 6.6 (200 K) and 4.8 (290 K) against slopes of 8.6, 9.0 and 7.6. The cited thresholds are for domain-wall depinning [C-006], [C-007]. The headline 12 mT is a single such slope, 12 +/- 5, on one stack. The order of the stacks survives; the absolute values do not yet. What would resolve it: data at lower current with temperature monitoring, and fits with and without intercept.

#### I-4: The fit equations carry twice the standard prefactors (B-01)

Eq. 2 and 3 give a = R_AHE B_DL/(B - B_K) + ... and b = 2 R_PHE B_FL/B. The standard form has R_AHE/2 and R_PHE [C-001], [C-002]. If the paper's definitions do not absorb the factor, every B_DL and B_FL is low by 2; ratios between stacks are unaffected. This is flagged with low confidence because the definitions are in the missing supplement; a rough refit of Fig. 3(b) depends too strongly on the unstated B_K to decide.

#### I-5: The factor of five mixes temperatures (C-02)

12 (15 K, Bi2Se3 stack) over 2.5 (controls, none measured at 15 K). At matched temperatures the resolved ratios are about 2-5 (the twin Ta(2)/MML gives about 5 at 100 K and 3 at 290 K), with large errors on the controls.

#### I-6: Attenuation, polarity and transmission through Ta are not separated (D-01, D-02, E-02)

The reference with the opposite sign has Pt on top and Ta below; those torques add and carry the sign of Ta below, so a Pt-like source under the film (Bi2Se3, or the Pt under each CoB layer) gives the other sign without further mechanism. Signs for the MML and Ta(2)/MML controls are not shown. A 10 nm Ta spacer is about five diffusion lengths, and the authors' own earlier preprint expects it to shield the multilayer [C-004]; yet the signal is still 60 % of the thin-buffer value, so its negative sign does not show transmitted TI spin current. The drop itself can also come from Ta's own torque [C-003] and the current split. What would resolve it: a Ta(10)/MML control and signed data for all controls.

#### I-7: Mechanism and application statements outrun the data (E-03, E-06)

Adding Bi2Se3 raises the signal, but 'spin-momentum-locked currents' is not tested. The torques are called exceptionally large; with M_s from [C-004] the estimated efficiency per total current is 0.06-0.10 (0.12-0.20 if I-4 applies; about twice that per current in Bi2Se3), below the 0.42 reported for Bi2Se3/CoFeB at low temperature [C-005]. The paper itself calls its values comparable to similar heterostructures (pp. 13-14). What would resolve it: measured M_s and a computed efficiency.

## 4. Minor and cosmetic points

- A-04: text gives 24-28 % of current in Bi2Se3 for the 10 nm Ta stack; Fig. 2b gives 19-24 % (Contradicted).
- A-02, A-06: Fig. 2 omits the MML-only sample (a-d) or the Ta/Pt sample (e,f).
- B-02: anisotropy fields are not shown.
- B-05, B-06: no field-like values; estimate from Fig. 3(a) is about 0.05-0.1 mT, below the Oersted estimate for a width near 16 um and comparable to B_DL at that current.
- C-08: reference torques are 'nearly 3' in the caption and '1-2' in the text.
- D-03, E-05, F-01: caveats as in the appendix. E-07: literature agreement given without numbers. F-03: data DOI is 'TBC'.
- Fig. 3(a): inset says 8 mA, caption 9 mA. Reference 45 lacks volume and page.

## 6. References

References 16 and 37 support their use. References 41 and 22 support it in part: 41 has prefactors differing from Eq. 2-3, and 22 expects 10 nm Ta to shield the multilayer. References 48 and 49 do not support the threshold explanation (48 abstract, 49 full text; both concern domain walls). Kim et al. (2013), not cited, bears on the Ta-thickness argument. Other references were not opened.

## 7. Methods

Sound: field-dependent thermal separation, a shunting model consistent with the sheet resistances, in-situ growth and a buffer-matched control. Gaps: offsets in B_DL(J), unstated conventions, widths, thicknesses, B_K and M_s, no replicate devices stated, missing supplement and data.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) resolved torque values below 25 K on two or more devices; (2) a Bi2Se3-thickness series or matched trivial underlayer. Then: (3) low-current B_DL(J) and fit conventions; (4) Ta(10)/MML and signed control data; (5) M_s, widths, thicknesses, the supplement and the data DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: about 12 mT at 15 K | established in part |
| C-02: about 5 times the reference | established in part |
| C-03: thin-Ta stack strongest | established |
| C-04: pronounced low-temperature increase | not established |
| C-06: 10 nm Ta lower | established |
| C-07: Ta/Pt stack about 2.5 | established |
| E-01: surface-state spin current | not established |
| E-02: partial attenuation | established in part |
| E-03: TI-derived currents dominate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | interfaces and PMA | 1 | Supported | none | Medium |
| A-02 | resistance of all samples | 1 | Partially Supported | Minor | High |
| A-03 | Bi2Se3 current fraction | 1 | Supported | none | Medium |
| A-04 | Ta(10) current split | 1 | Contradicted | Minor | High |
| A-05 | Ta(2) current split | 1 | Supported | none | Medium |
| A-06 | consistency of Hall resistances | 1 | Partially Supported | Minor | Medium |
| B-01 | harmonic fit equations | 1 | Partially Supported | Major | Low |
| B-02 | anisotropy field assumption | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | linearity of B_DL in J | 2 | Partially Supported | Major | High |
| B-04 | threshold current | 2 | Unsupported | Major | Medium |
| B-05 | field-like torque as Oersted field | 1 | Unsupported | Minor | Medium |
| B-06 | field-like much smaller | 1 | Partially Supported | Minor | Medium |
| C-01 | 12 mT at 15 K | 2 | Partially Supported | Major | High |
| C-02 | five times the reference | 2 | Partially Supported | Major | High |
| C-03 | thin Ta strongest | 1 | Supported | none | Medium |
| C-04 | low-temperature increase | 2 | Unsupported | Critical | High |
| C-05 | shunting cannot explain rise | 3 | Unsupported | Major | High |
| C-06 | thick Ta weaker | 1 | Supported | none | Medium |
| C-07 | Ta/Pt stack about 2.5 | 1 | Supported | none | Medium |
| C-08 | reference samples near 3 | 1 | Partially Supported | Minor | High |
| C-09 | flat elsewhere | 1 | Supported | none | Medium |
| D-01 | polarity reversal | 2 | Partially Supported | Major | High |
| D-02 | TI spin current through 10 nm Ta | 3 | Unsupported | Major | High |
| D-03 | competition of sources | 2 | Partially Supported | Minor | Medium |
| E-01 | spin current from surface states | 3 | Unsupported | Critical | High |
| E-02 | partial attenuation | 2 | Partially Supported | Major | Medium |
| E-03 | TI currents dominate | 3 | Partially Supported | Major | Medium |
| E-04 | origin of the rise | 3 | Unsupported | Major | High |
| E-05 | intrinsic efficiency larger | 2 | Partially Supported | Minor | Medium |
| E-06 | exceptionally large torques | 3 | Unsupported | Major | Medium |
| E-07 | agreement with literature | 1 | Unsupported | Minor | Medium |
| F-01 | chiral textures shown before | 1 | Partially Supported | Minor | Medium |
| F-02 | surface states change with temperature | 1 | Supported | none | Medium |
| F-03 | data availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hayashi et al., doi:10.1103/PhysRevB.89.144425 | full_text | confirmed |
| C-002 | Roschewsky et al., doi:10.1103/PhysRevB.99.195103 | full_text | confirmed |
| C-003 | Kim et al., doi:10.1038/nmat3522 | full_text | confirmed |
| C-004 | Brereton et al., doi:10.1103/hp66-tldh | full_text | confirmed |
| C-005 | Wang et al., doi:10.1103/PhysRevLett.114.257202 | full_text | corrected |
| C-006 | Heinen et al., doi:10.1063/1.3405712 | abstract | confirmed |
| C-007 | Fukami et al., doi:10.1038/ncomms3293 | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information was not available; arXiv lists no ancillary files.
- References 22, 37, 41, 16 and Kim et al. were read as arXiv preprints; published versions were not opened. Reference 48 was read as an abstract only: open copies are listed but their hosts were blocked. Reference 49 was read in full text.
- Other references in the paper were not opened.
- Values from figures were read by eye from 300 dpi renderings. The Hall-bar width is not stated: a micrograph gives about 16 um, while the current-density axes imply about 10 um.
- Raw data are not available, so no fit was repeated.
