# Review of "Cs3V9Te13: A Correlated Electron System with Topological Flat Bands"

| | |
|---|---|
| Paper | arXiv:2603.27682v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single crystals of a new vanadium telluride, Cs3V9Te13, with structure, magnetisation, transport, specific heat, pressure transport and nonmagnetic DFT. The compound, its structure, a bulk transition near 47 K, a strongly anisotropic and highly resistive metallic state, a very large low-temperature C/T and a strong response to pressure are established, and other groups' preprints reproduce the ambient-pressure core. The interpretive layer goes further than the data: spin-density-wave order, a non-Fermi-liquid ground state, quantum critical points and correlated behaviour caused by topological flat bands are not demonstrated. The single most important reason is that the key diagnostics for these readings are fit parameters or model resemblances that do not isolate them: the A' peak used for quantum criticality is not resolved when the data are compared on a common scale, and the quoted Sommerfeld coefficient is an extrapolation from a window below which C/T leaves the fitted line.

**In plain language.** The authors made a new layered metal containing vanadium and showed that something changes in it at about 47 degrees above absolute zero. Its electrons behave as if unusually heavy, and squeezing the crystal changes its behaviour a lot. The proposed explanations (a particular magnetic wave, a special kind of tipping point, and "flat" electron energy bands) are possibilities that still need direct tests.

## 2. What the paper establishes

- A new P-62m compound of composition Cs3V9Te13 with two inequivalent V triangle sets (A-01, A-02, A-03, A-04, A-06). The single-crystal refinement is sound; two uncited reports find the same phase.
- A bulk transition at 47 K seen in susceptibility, resistivity derivative and heat capacity (B-01, C-03).
- Negative Weiss temperatures and field-linear magnetisation to 2 T (B-08, B-10).
- A highly resistive, quasi-2D metal (C-01, C-02) with multiband-like Hall behaviour (C-07).
- Magnetism and sizeable correlations, with C/T per V3 unit well above CsV3Sb5 (D-05, D-07); a small transition entropy (D-02).
- Under pressure: suppression of the resistive transition by about 2.5 GPa, no superconductivity to 2 K up to 9 GPa, an exponent minimum near 0.4 GPa, and much weaker low-temperature scattering at high pressure (E-01, E-02, E-03, E-09). The dense pressure series is a strength.
- Nonmagnetic DFT: V-3d, mainly V2, states near E_F with narrow features, and a correct bare coefficient (F-01, F-02, F-08).

## 3. Main problems

### 3.1 Critical

None. Each headline statement that fails as written survives in a narrower form.

### 3.2 Major

#### I-1: The Sommerfeld coefficient is a window-dependent extrapolation (D-03)

246 mJ/(mol K^2) is the intercept of a line fitted from 2.8 to 4.5 K (Fig. 3b). Below that window the data leave the line and C/T flattens near 480 at 1.8-2.1 K, about 70-100 above the line. The stated explanation, a nuclear Schottky term, is too small by about a factor of 65 even for a 100 MHz V hyperfine frequency (D-04, Minor). An independent preprint measures similar low-temperature C/T and obtains about 256 from the same kind of linear fit but about 425 from a Debye-Einstein fit [C-001]. The heat capacity is clearly very large; the value 246 and its quoted 0.5 precision are not a determination of the T to 0 electronic coefficient. Resolution: C(T,H) below 1 K and a stated model dependence.

#### I-2: Quantum criticality is not demonstrated (E-04, E-05, E-06)

The A' maximum at 0.38 GPa compares coefficients whose units change with alpha (microOhm cm/K^alpha; the axis says K^-2). Using the paper's own A' and alpha, the fitted rise rho(10 K) - rho(2 K) = A'(10^alpha - 2^alpha) is:

| P (GPa) | 0 | 0.26 | 0.38 | 0.64 | 0.90 | 1.15 | 1.41 | 2.0 | 2.5 |
|---|---|---|---|---|---|---|---|---|---|
| rise (microOhm cm, up to about +/-20%) | 62 | 65 | 67 | 68 | 65 | 59 | 53 | 23 | 14 |

No enhancement at P_c1 is resolved, T_N is still about 45 K there, so no observed order ends at this pressure. Ref. 4 also uses an A' peak, but backs it with fixed-T^2 fits [C-005]. Near 2.5 GPa the endpoint of T_N is a dashed extrapolation and rests on one exponent value (E-07, E-08, Minor). What stands: pressure suppresses the transition and changes the effective exponent strongly. Resolution: a thermodynamic or NMR probe under pressure, lower temperatures, and coefficients compared at fixed exponent.

#### I-3: The flat-band origin is a plausible picture, not a result (F-03, F-04, F-05, G-02)

Fig. 5b shows bands nearly flat along parts of the zone, dispersing by about 0.2 eV elsewhere. No invariant or Wilson-loop analysis supports "topological", and SOC is not mentioned. The calculation is nonmagnetic although the material has moments. The bipartite-kagome mapping is visual, without fitted hoppings, and leaves out V1, which is closer to V2 (3.054 A) than V2's nearest V2 (3.126 A). Magnetic-state calculations elsewhere give different states near E_F: a DOS dip [C-002], or a nearly flat band about 200 meV below E_F in a state whose authors still describe flat bands as near E_F [C-003]. Idealised diatomic kagome lattices do host topological flat bands [C-006], but that does not establish it here. The material and its tunability stand; the link to topological flat bands is a hypothesis. Resolution: ARPES, and magnetic or correlated calculations with a Wannier and topological analysis. It would be falsified if ARPES found no narrow band within some tens of meV of E_F.

#### I-4: The kinds of magnetic order are inferred (B-02, B-04)

The 47 K transition is real, but no measurement gives an ordered moment, wave vector or local field, and the summary itself calls for neutron diffraction and NMR. Other groups leave it as charge- or spin-related [C-001] [C-002]. The 350 K "short-range ordering" rests on a 1.3% maximum in chi_c only, absent in chi_ab, with no background, impurity or second-crystal check; the paper itself calls the ordering "possible". Resolution: NMR, muSR or neutrons; chi(T) to 400 K on several crystals.

#### I-5: Non-Fermi-liquid behaviour rests on under a decade of temperature (C-05)

rho(T) is sub-quadratic from 2 K to 10-20 K with exponent 1.1-1.3, independently reproduced [C-001]. This is inside an ordered phase and over less than a decade, where an effective exponent need not reflect a ground state [C-009]. Resolution: measurements to mK with the local exponent.

## 4. Minor and cosmetic points

Points that affect numbers a reader may reuse:

- **Hall coefficient (C-06, Contradicted):** Fig. 2d is 2.0 times the slope of Fig. 2c at every temperature checked from 1.8 to 220 K (e.g. 50 K: -10.8e-9 from Fig. 2c against -21.5e-9 m^3/C in Fig. 2d). One panel needs correction.
- **Exponents (C-04, Contradicted):** the text assigns alpha 1.1 to rho_ab and 1.3 to rho_c; the Fig. 2b labels say the reverse.
- **Curie-Weiss stability (B-06, Contradicted):** Table S2 has theta_ab from -64 to -120 K.
- **Magnetisation units (B-07):** Fig. S3 (per V) implies a susceptibility 3.0 times Fig. 2a.
- **Kadowaki-Woods (D-06):** A is not reported and no T^2 regime exists.
- **Paramagnetic state under pressure (F-07):** called "observed experimentally", but no magnetic measurement under pressure is reported.
- **Frustration (B-09):** f of 1.7 does not indicate strong frustration [C-008].
- **MR (C-09, C-10, C-11):** abrupt step between 130 and 140 K for H//c; the factor-of-ten anisotropy holds only at low T.

Others:

- V2-V2 distance argument is incomplete (A-05); bond-table multiplicities are wrong (A-07, Cosmetic).
- Moment direction (B-03), V1 attribution of the 350 K feature (B-05), heat capacity as proof of magnetic order (D-01), mass ratio 2.9 against a nonmagnetic DOS (D-08).
- Sign change as confirmation of multiple sheets (C-08).
- NFL-to-FL labelling (E-10), V1/V2 assignment of the critical points, with Fig. 4c labelling T_N as V1 against the text's V2 (E-11), explanation for absent superconductivity (E-12), insight claim (G-03).
- V1 "full delocalisation" at 10 GPa (F-06); "remain rare" holds for verified rather than predicted materials (G-01, Cosmetic).
- Not tied to a claim: T_N is about 50 K in Fig. 4 and 47 K elsewhere; P_c1 is drawn near 0.5 GPa in Fig. 4c and given as 0.38 in the text; Fig. 5's caption letters do not match its panels; DFT calls the ambient structure room-temperature while the refinement is at 220 K; gamma0 formula prints pi for pi^2; Te1 U33 is about 13 times U11.

## 5. Concerns raised at intake

None: standard review (the run was automated and the intake question was not asked).

## 6. References

All 32 references with identifiers matched their records, with no notices. CsCr3Sb5 [C-005], CsV3Sb5 [C-010, C-011] values are as cited. The Ni3In comparison [C-004] and the diatomic-kagome model [C-006] support part of their use. Jacko et al. [C-007] show that the bare Kadowaki-Woods ratio depends on material parameters. Ref. 28 supports the known spin-density-wave order in iron-pnictide parents, not its identification here [C-013]. Three preprints on the same compound are not cited (two experimental ones posted before this paper, on 9 and 17 March 2026, and one later theory paper) [C-001, C-002, C-003].

## 7. Methods

Sound: average crystal structure; derivative analysis of the transition; dense pressure series. Gaps: no crystal counts or data deposition; R_H, magnetisation units and exponent labels inconsistent; Curie-Weiss range dependence not carried into uncertainties; gamma window; power laws over under a decade and A' compared across exponents; nonmagnetic DFT without stated SOC or topological analysis.

## 8. What would settle the open questions

1. C(T,H) from 0.1 K, with model comparison (smallest set for I-1).
2. NMR, muSR or neutron diffraction (I-4).
3. Thermodynamic or NMR measurements under pressure, and resistivity to mK (I-2, I-5).
4. ARPES, and magnetic DFT or DMFT with topological analysis (I-3).
5. Raw Hall data and crystal dimensions; corrected Fig. S3 units; exponent labels; repeated MR across 100-180 K.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: New compound, magnetic | established |
| A-02: Space group P-62m | established |
| A-04: Two sets of V triangles | established |
| B-01: Anomaly at 47 K | established |
| B-02: AFM spin-density wave | established in part |
| B-04: Short-range order near 350 K | established in part |
| C-01: Quasi-2D bad metal | established |
| C-05: Non-Fermi-liquid behaviour | established in part |
| D-03: Sommerfeld coefficient 246 | established in part |
| D-07: Magnetism and significant correlations | established |
| E-01: Suppression of hump and T_N | established |
| E-05: Pressure-induced quantum criticality | established in part |
| F-03: Topological flat bands at E_F | established in part |
| F-04: Bipartite kagome model | established in part |
| F-05: Correlated behaviour due to flat bands | established in part |
| G-02: Synergy of flat bands and tunability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | New compound, magnetic | 2 | Supported | none | High |
| A-02 | Space group P-62m | 2 | Supported | none | High |
| A-03 | EDS composition | 1 | Supported | none | Medium |
| A-04 | Two sets of V triangles | 1 | Supported | none | High |
| A-05 | Wide V2-V2 spacing and narrow bands | 2 | Partially Supported | Minor | Medium |
| A-06 | V coordination | 1 | Supported | none | High |
| A-07 | Bond-list multiplicities | 1 | Contradicted | Cosmetic | High |
| B-01 | Anomaly at 47 K | 1 | Supported | none | High |
| B-02 | AFM spin-density wave | 2 | Partially Supported | Major | Medium |
| B-03 | Moments in the ab plane | 2 | Partially Supported | Minor | Medium |
| B-04 | Short-range order near 350 K | 2 | Partially Supported | Major | Medium |
| B-05 | Attribution to V1 | 2 | Unsupported | Minor | Medium |
| B-06 | Fits consistent across ranges | 1 | Contradicted | Minor | High |
| B-07 | Small moment, itinerant magnetism | 2 | Partially Supported | Minor | Medium |
| B-08 | Negative theta | 1 | Supported | none | High |
| B-09 | Frustration index 1.7 | 2 | Unsupported | Minor | Medium |
| B-10 | Linear M(H) | 1 | Supported | none | High |
| C-01 | Quasi-2D bad metal | 1 | Supported | none | Medium |
| C-02 | Anisotropy ratio | 1 | Supported | none | Medium |
| C-03 | Resistive signature of T_N | 1 | Supported | none | High |
| C-04 | Fitted exponents | 1 | Contradicted | Minor | High |
| C-05 | Non-Fermi-liquid behaviour | 2 | Partially Supported | Major | Medium |
| C-06 | Hall coefficient from linear fits | 1 | Contradicted | Minor | High |
| C-07 | R_H and multiple sheets | 2 | Supported | none | Medium |
| C-08 | Sign change confirms multiple sheets | 2 | Partially Supported | Minor | Medium |
| C-09 | Positive MR from field scattering | 2 | Unsupported | Minor | Medium |
| C-10 | Negative MR and magnetism | 2 | Unsupported | Minor | Medium |
| C-11 | In-plane MR and in-plane magnetism | 1 | Partially Supported | Minor | High |
| D-01 | Specific heat confirms magnetic order | 2 | Partially Supported | Minor | Medium |
| D-02 | Small entropy | 2 | Supported | none | Medium |
| D-03 | Sommerfeld coefficient 246 | 2 | Partially Supported | Major | High |
| D-04 | Nuclear Schottky upturn | 2 | Unsupported | Minor | Medium |
| D-05 | Gamma compared with other kagome metals | 1 | Supported | none | Medium |
| D-06 | Kadowaki-Woods placement | 2 | Unsupported | Minor | High |
| D-07 | Magnetism and significant correlations | 2 | Supported | none | Medium |
| D-08 | Mass renormalisation 2.9 | 2 | Partially Supported | Minor | Medium |
| E-01 | Suppression of hump and T_N | 2 | Supported | none | Medium |
| E-02 | No superconductivity | 1 | Supported | none | High |
| E-03 | Exponent minimum | 2 | Supported | none | Medium |
| E-04 | Maximum of A prime | 2 | Partially Supported | Major | High |
| E-05 | Pressure-induced quantum criticality | 3 | Partially Supported | Major | Medium |
| E-06 | QCP at 0.38 GPa | 3 | Unsupported | Major | Medium |
| E-07 | QCP at 2.5 GPa | 3 | Unsupported | Minor | Medium |
| E-08 | alpha 1.6 as non-Fermi liquid | 2 | Unsupported | Minor | Medium |
| E-09 | Weakened correlations at high pressure | 2 | Supported | none | Medium |
| E-10 | NFL-to-FL crossovers | 2 | Partially Supported | Minor | High |
| E-11 | Two QCPs tied to V1 and V2 | 3 | Unsupported | Minor | High |
| E-12 | Why no superconductivity | 2 | Unsupported | Minor | High |
| F-01 | Quasi-2D bands | 1 | Supported | none | Medium |
| F-02 | Orbital character | 1 | Supported | none | Medium |
| F-03 | Topological flat bands at E_F | 3 | Partially Supported | Major | Medium |
| F-04 | Bipartite kagome model | 2 | Partially Supported | Major | Medium |
| F-05 | Correlated behaviour due to flat bands | 3 | Partially Supported | Major | Medium |
| F-06 | V1 delocalisation at 10 GPa | 2 | Partially Supported | Minor | Medium |
| F-07 | Agreement with Pauli paramagnetism | 2 | Unsupported | Minor | High |
| F-08 | Bare Sommerfeld coefficient | 1 | Supported | none | High |
| G-01 | Flat-band crystals are rare | 1 | Partially Supported | Cosmetic | Medium |
| G-02 | Synergy of flat bands and tunability | 2 | Partially Supported | Major | Medium |
| G-03 | Insight on superconductivity | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xiao et al., arXiv:2603.08565 | full_text | confirmed |
| C-002 | Zhao et al., Chin. Phys. Lett. 43, 060703 (2026), doi:10.1088/0256-307X/43/6/060703, read as arXiv:2603.16625 | full_text | confirmed |
| C-003 | Li et al., arXiv:2610.21854 | full_text | confirmed |
| C-004 | Ye et al., doi:10.1038/s41567-023-02360-5, read as arXiv:2106.10824 | full_text | confirmed |
| C-005 | Liu et al., doi:10.1038/s41586-024-07761-x, read as arXiv:2309.13514 | full_text | confirmed |
| C-006 | Sethi et al., doi:10.1103/PhysRevLett.126.196403, read as arXiv:2102.08593 | full_text | confirmed |
| C-007 | Jacko et al., doi:10.1038/nphys1249, read as arXiv:0805.4275 | full_text | confirmed |
| C-008 | Ramirez and Syzranov, arXiv:2408.16054 | full_text | confirmed |
| C-009 | v. Loehneysen et al., arXiv:cond-mat/0606317 | full_text | confirmed |
| C-010 | Duan et al., doi:10.1007/s11433-021-1747-7, read as arXiv:2103.11796 | full_text | confirmed |
| C-011 | Ortiz et al., doi:10.1103/PhysRevLett.125.247002, read as arXiv:2011.06745 | full_text | confirmed |
| C-012 | Regnault et al., arXiv:2106.05287 | full_text | confirmed |
| C-013 | Dai, doi:10.1103/RevModPhys.87.855, read as arXiv:1503.02340 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data, CIF or analysis files; values read from figures carry the reading uncertainties given in 00_extraction.md.
- Journal versions were not opened where an arXiv copy was read; long sources were read in the relevant sections.
- Refs. 5, 7, 8, 9, 11, 16, 18 were not record-checked. Ref. 26 (Zhou et al.) had no open copy by OpenAlex or arXiv title search and was not read.
- The nuclear-Schottky, Mott-Ioffe-Regel and resistivity-rise estimates are this review's own calculations.
- All work by one AI model apart from the separate verification pass; no person has checked it.
