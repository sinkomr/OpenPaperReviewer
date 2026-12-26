# Review of "Understanding the superconducting proximity effect in semiconductors through quantum oscillations"

| | |
|---|---|
| Paper | arXiv:2609.01593v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses Shubnikov–de Haas oscillations to measure an InAs quantum well under six superconducting metals, without patterning. The central observations stand: every film adds a second two-dimensional frequency, the buried-well mass is within about 10% of the uncapped value, the shunt changes the amplitude envelope in a calculable way, and the lifetimes cap the interface hybridization at a few meV. Several stronger statements need narrowing. One film (1-nm Re) falls between the "two classes". The g-factor under Nb is not shown. The lifetime comparisons and coupling ceilings depend on two uncapped references that differ from each other by about as much as the effects being discussed. The validation of the lifetime analysis is in supplementary material that was not supplied. No finding is rated Critical.

**In plain language.** The authors look through a thin metal film at the electrons in the semiconductor underneath by watching how its resistance wiggles in a magnetic field. The wiggles clearly show a new layer of electrons appearing at the metal boundary. Claims about which metal makes the buried electrons "live longer" or couple more weakly are less secure, because the two comparison samples without metal do not agree closely with each other.

## 2. What the paper establishes

- A second frequency appears with every film and is absent from both uncapped wells (B-01). Al and Sn give densities near 1.25×10^12 cm^-2 (B-03).
- The new branch is neither an excited state of the well nor a harmonic (B-05, B-06).
- The tabulated work function does not sort the metals into the observed groups (C-01). Film strain does not account for the difference, to order of magnitude (C-05).
- The buried-well mass agrees with the uncapped wells to about 10% (D-01). The spin zero near 78° is identified as the first, with a model-free inversion check, for B2 and five films (D-03, D-04, D-06).
- The shunt prefactor in Eq. (1) follows correctly from the two-channel tensor (E-01).
- Interface hybridization is at most about 4 meV for seven interface branches in the escape picture, which excludes only a few per cent below Δ0 (F-01, F-03, F-06).
- The measurements provide density and mass that tunnelling spectroscopy does not (G-02). A disordered film adds no oscillation of its own (A-02), and the T_c values argue against a superconducting cap (A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One sample falls between the two occupation classes (B-02)

1-nm Re shows the interface branch at 18.3 T (8.8×10^11 cm^-2; about 64 meV below E_F by the paper's Eq. (2), reviewer's calculation), between 33–40 and 85–99 meV. The paper reports the value and suggests that a 1-nm film feels a boundary condition above it (p. 2), but its class statements, the Fig. 2 caption ("11–13.4 T beneath the d-band metals") and the conclusion do not allow for it. What holds: the thicker films of the six metals form two groups. Repeats of 1-nm Re and intermediate thicknesses would show whether occupation is continuous. Hypothesis, not tested: the 1-nm film is discontinuous or the oxidized Al cap reaches the interface. The related statement of two pinning levels (C-02, Minor) needs the same qualifier.

#### I-2: No g-factor measurement under Nb (D-02)

The paper says mass and g-factor are unchanged beneath all six metals. Tilt data in Fig. 3a and 3e cover B2, Al, Sn, Ta, V and 1-nm Re only. The statement holds for those; tilt data for Nb would close it.

#### I-3: Lifetime comparisons and coupling ceilings are within the spread of the references (E-05, E-06, F-04)

µ_q is 9.9×10^3 cm²/Vs for B1 and 12.1×10^3 for B2.

- "No film shortens" holds against B1 but not B2: the whole 6-nm Re interval (8.1–10.8) is below B2.
- "Al and Sn lengthen it": Al (10.9–16.0) straddles B2; the Sn lower end exceeds B2 by 0.8%, less than the 1–10% reproducibility the paper quotes.
- The Γ_QW ceilings use B2. The reference disorder rates differ by the equivalent of about 0.32 meV, as large as the Al, V and Nb ceilings (0.18–0.31 meV). With B1 as reference those three differences are negative.

What holds: no film's interval lies entirely below the range of the two references, and Γ_QW is at most of order 0.5–0.9 meV (reviewer's estimate). Replicated pieces cut from one wafer, with and without film, would settle it.

#### I-4: The validation of the lifetime analysis is not available (E-03)

The 2–6 K reproducibility of 1–10%, against factors of 1.5–4 for a conventional Dingle plot, is the main evidence that the corrected analysis works. It is cited to an SI that is not supplied. Releasing it would settle this.

#### I-5: Two upper limits cannot rank two couplings (F-05)

"The buried quantum well couples to the metal far more weakly than the interface subband" compares a conditional ceiling with another ceiling. The interface coupling has no lower bound. A weaker coupling of the deeper state is expected physically (speculation) but is not measured.

## 4. Minor and cosmetic points

- The reason given for the invariances assumes a wide-band metal (D-07). The paper says corrections beyond that limit could shift mass and g (p. 4). Its reference [17] finds large shifts and renormalization for thin Al layers in strong coupling [C-002] (arXiv v2; theory for a wire geometry). The observed invariance is also expected for weak coupling through a 10-nm barrier, so it does not test Eq. (5).
- The quantum-well frequency does change with Re thickness (5.1, 4.9, 5.4 T), against "does not move at all" (B-09).
- The interface range "1.9–3.2 meV" omits Sn at 3.8 meV in Table I (F-02).
- The intervals in the paper stop at τ_t/τ_q = 2, although the Methods say µ_q is reported down to a ratio of about 1; the sweep to 1 is said to be in the SI (E-04).
- The Al and Sn interface values are withheld because their nulls (74.6°, 75.3°) are near the edge of the measured tilt range, but the range of the interface data is not shown (D-05). Fundamental branches extend past 80° (Fig. 3a).
- "Six" interface branches in tilt, but Fig. 3e has five, and no F(θ) data are shown (B-07).
- 3-nm Re: Fig. 2d shows an interface mass near 0.032 m_e, the caption says no mass, Table I assumes 0.042; normal above 7 K (Methods) or 10 K (caption).
- The 33–40 meV refractory range omits 1-nm Re (B-04). The Re series shows sensitivity to the film, not a depth (B-08).
- The lower-bound comparison omits Nb (10.2), close to Al (10.9) (E-07). The screening explanation is untested (E-08).
- Non-monotonic envelopes are mostly, not entirely, explained by the prefactor (E-02). The sp/d split is a correlation (C-03); thickness matters at 1 nm (C-04).
- The Rashba bound is about 4.4 rather than 3 meV nm for films with 0.75 T windows (G-01, reviewer's calculation).
- "One to three decades" more resistive holds at high field; near low field the ratio is about 3–5 for some films (A-03, read from Fig. 2a).
- Raw traces behind the quantum Hall minima are not shown (A-04); TEM is in a manuscript in preparation (A-06).
- Prior SdH under Al [C-001] makes "rules out conventional characterization" too strong (A-01). No script deposit is identified (G-04).
- m*_sub is about 0.075 m_e, not 0.08 (F-07, cosmetic).
- "Does not by itself broaden the well" applies to subgap states only (G-03).

## 6. References

- [26] Zimmerman et al. [C-001]: supports the two-channel SdH approach; its lifetime shortening is shown mainly through transport lifetime in stacks with a top barrier, not for a well "in direct contact" with Al.
- [17] Reeg et al. [C-002]: supports the integrating-out construction only in part (see D-07 under section 4).
- [5] Shabani et al. [C-003]: no 0.5 Δ0 induced-gap value found. [21] Aghaee et al. [C-004] gives a design range that includes it.
- [27] Yuan et al. [C-005]: supports the nonparabolic mass (abstract).
- [46] Candido et al. [C-006]: abstract only; the specific construction could not be judged.
- [32] Schuwalow et al. [C-007]: abstract only; InAs/Al band bending.
- [29] Michaelson [C-008] (work functions) had no open copy found and was not verified.

## 7. Methods

Sound: an unpatterned four-probe SdH geometry used before [C-001]; frequency, mass and spin-zero results that do not depend on the amplitude model; the waveform inversion across spin zeros; the full two-channel tensor in the lifetime fit. Gaps: no uncertainties on F, m*, θ_z or µ_q beyond the µ_t interval; one sample per condition; no cap-only control; references that differ by 22%; no raw traces, SI, code or data.

## 8. What would settle the open questions

1. Several uncapped and metallized pieces from one wafer, several cooldowns (I-3). Smallest set for the lifetime conclusions, with item 2.
2. Release the SI, raw R(B) and script (I-4).
3. Tilt data under Nb (I-2).
4. Repeat 1-nm Re and add intermediate thicknesses (I-1).
5. A measured interface coupling (tunnelling on the same stack) (I-5).
6. Thinner barrier or thickness-resolved self-energy calculation (D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: every metal adds an interface subband | established |
| B-02: occupation falls into two classes | established in part |
| C-01: work function does not predict the class | established |
| D-01: well mass within 10% | established |
| D-02: mass and g unchanged under all six metals | established in part |
| E-01: amplitude needs the shunt correction | established |
| E-05: no film shortens the lifetime | established in part |
| E-06: Al and Sn lengthen it | established in part |
| F-01: interface hybridization bounded to 2–4 meV | established |
| G-02: supplies parameters tunnelling cannot | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Shunt and prior knowledge | 1 | Partially Supported | Minor | Medium |
| A-02 | Oscillation originates in the semiconductor | 1 | Supported | none | High |
| A-03 | Resistance ratio of uncapped to metallized samples | 1 | Partially Supported | Minor | High |
| A-04 | R proportional to ρ_xx | 2 | Cannot Evaluate | Minor | Medium |
| A-05 | Al cap is not superconducting | 1 | Supported | none | Medium |
| A-06 | TEM shows abrupt interfaces | 2 | Cannot Evaluate | Minor | High |
| B-01 | A second frequency appears with each metal | 1 | Supported | none | High |
| B-02 | Two occupation classes | 2 | Partially Supported | Major | Medium |
| B-03 | Al and Sn densities | 1 | Supported | none | High |
| B-04 | Occupation energies | 1 | Partially Supported | Minor | High |
| B-05 | Not an excited orbital | 2 | Supported | none | High |
| B-06 | Not a harmonic | 2 | Supported | none | High |
| B-07 | Two-dimensionality of the interface branches | 2 | Cannot Evaluate | Minor | High |
| B-08 | Re thickness series and location | 2 | Partially Supported | Minor | Medium |
| B-09 | Well frequency under thickness change | 1 | Contradicted | Minor | Medium |
| C-01 | Work function does not predict the class | 2 | Supported | none | Medium |
| C-02 | Pinned at two levels | 2 | Partially Supported | Minor | Medium |
| C-03 | Orbital character | 2 | Partially Supported | Minor | Medium |
| C-04 | Thickness and phase | 2 | Partially Supported | Minor | High |
| C-05 | Relaxation strain | 2 | Supported | none | Medium |
| D-01 | Buried-well mass | 1 | Supported | none | Medium |
| D-02 | Mass and g-factor under all six metals | 2 | Partially Supported | Major | High |
| D-03 | Spin zeros of the well | 1 | Supported | none | High |
| D-04 | Interface g-factors | 1 | Supported | none | Medium |
| D-05 | Why the Al and Sn interface values are withheld | 1 | Cannot Evaluate | Minor | Medium |
| D-06 | Metal weight bound | 1 | Supported | none | High |
| D-07 | Invariance from the self-energy | 2 | Partially Supported | Minor | Medium |
| E-01 | Shunt-corrected Dingle analysis | 2 | Supported | none | High |
| E-02 | Origin of non-monotonic envelopes | 2 | Partially Supported | Minor | Medium |
| E-03 | Temperature reproducibility | 2 | Cannot Evaluate | Major | High |
| E-04 | Range of τ_t/τ_q used | 1 | Partially Supported | Minor | Medium |
| E-05 | No film shortens the well lifetime | 2 | Partially Supported | Major | High |
| E-06 | Al and Sn lengthen the lifetime | 2 | Partially Supported | Major | High |
| E-07 | Ordering of lower bounds by class | 2 | Partially Supported | Minor | High |
| E-08 | Screening explanation | 2 | Unsupported | Minor | Medium |
| F-01 | Interface hybridization bound | 2 | Supported | none | Medium |
| F-02 | Range quoted in the text | 1 | Contradicted | Minor | High |
| F-03 | Induced gap of the interface subband | 1 | Supported | none | High |
| F-04 | Buried-well coupling ceilings | 2 | Partially Supported | Major | Medium |
| F-05 | Well couples far more weakly than interface | 2 | Unsupported | Major | High |
| F-06 | Range of Z | 1 | Supported | none | High |
| F-07 | Worked example | 1 | Partially Supported | Cosmetic | High |
| G-01 | Rashba bound | 1 | Partially Supported | Minor | Medium |
| G-02 | Parameters for tunnelling studies | 1 | Supported | none | Medium |
| G-03 | Pairing reservoir does not broaden | 2 | Partially Supported | Minor | Medium |
| G-04 | Script availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zimmerman et al., arXiv:2605.13722 | full_text | confirmed |
| C-002 | Reeg et al., PRB 97, 165425 | full_text | confirmed |
| C-003 | Shabani et al., PRB 93, 155402 | full_text | confirmed |
| C-004 | Aghaee et al., PRB 107, 245423 | full_text | confirmed |
| C-005 | Yuan et al., PRB 101, 205310 | abstract | confirmed |
| C-006 | Candido et al., PRResearch 5, 043297 | abstract | unverified |
| C-007 | Schuwalow et al., Adv. Sci. 8, 2003087 | abstract | confirmed |
| C-008 | Michaelson, J. Appl. Phys. 48, 4729 | metadata | unverified |

## Appendix C: Limits of this review

- The SI cited by the paper, the TEM manuscript [41], raw data and code were not available.
- References were read as arXiv versions; published versions were not opened. [29], [30], [31], [33]–[37] and others were not read; records only, and [36], [37] not checked.
- Values read from figures carry the stated reading uncertainty; recomputed numbers use the rounded values of Table I.
- No person checked this review.
