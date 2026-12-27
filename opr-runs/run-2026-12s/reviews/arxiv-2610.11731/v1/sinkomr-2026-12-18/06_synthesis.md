# Review of "Interlayer ferromagnetic order revealed through pressure-enhanced interlayer exchange coupling in Fe3GaTe2"

| | |
|---|---|
| Paper | arXiv:2610.11731, version v1 (submitted 8 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-18; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary information (Secs. S1, S2, S4, Fig. S1) that the paper cites was not supplied and is not among the arXiv files. Of the outside sources the review relies on, three were opened in full text ([43], [28], [48]); three more ([39], [30], [31]), four benchmark sources and three references cited by the paper that the blocks mention ([49], [53], [42]) were reached only as bibliographic records. Statements that rest on those are marked as unverified; no verdict rests on them.

## 1. Summary

The paper measures the low-field magnetisation of Fe3GaTe2 bulk crystals under hydrostatic pressure up to 1.13 GPa and reports two broad features of the FC magnetisation, Tinf1 (about 160 K) and Tinf2 (about 250 K), that move in opposite directions (-41 K and +23 K) while TC changes by only about 4 K, and a DFT calculation in which the interlayer exchange energy per interface rises from 19.6 to 26.6 meV between 0 and 1.5 GPa. The measurements and the calculation are reported plausibly and the pressure shifts are large compared with any likely reading error (C-01, C-02, F-01). What is not established is the interpretation that carries the title and the abstract. Tinf2 is a shallow derivative feature of a low-field curve of a plate magnetised in its domain-limited regime; no independent probe of interlayer correlation is offered, ordinary domain and anisotropy explanations are not excluded, and the paper's own earlier work reports that pressure changes the anisotropy of this compound (D-03, E-01). The DFT comparison gives ΔE/kB of 227 K against a measured 251 K at 0 GPa, but its pressure slope is about three times the measured one and the identification kB Tinf2 = ΔE is asserted, not derived, so "predictive framework" is not shown (F-05, F-06, F-08). The most important reason: Tinf2 is assigned to an interlayer-order onset on circumstantial grounds, and the calculation does not independently test that assignment.

**In plain language.** The authors squeeze a layered magnet and watch two bumps in its magnetisation-versus-temperature curve move, one down and one up, while the main magnetic transition barely moves. They say the rising bump marks the temperature at which the layers lock together magnetically, and that a computer calculation predicts it. The measurements look sound as measurements, and the calculation gives a number of the right size. But the paper does not show that the rising bump is the layers locking together rather than a change in how magnetic domains behave, and the calculation's trend with pressure is about three times too steep.

## 2. What the paper establishes

- Two broad low-field FC magnetisation features, near 160 and 250 K, exist in these crystals, vanish at high field, and respond to field in different ways: Tinf1 falls by about 53 K between 0.05 and 0.15 T, Tinf2 changes by about 7 K (B-01, B-03).
- Under pressure up to 1.13 GPa Tinf1 decreases by about 41 K and Tinf2 increases by about 23 K, reversibly, while TC rises by about 4 K (1%); the FC-ZFC difference responds only below about 260 K, and the remanent magnetisation falls below about 100 K (C-01, C-02, C-04, C-05 in part). The intralayer exchange scale (TC, Ms) changes by about 1 to 2.5% (E-02, E-03).
- In the paper's DFT calculation the layered-FM state lies below the layered-AFM state by 2ΔE of about 39 meV at 0 GPa, and ΔE rises by about 36% at 1.5 GPa, about ten times larger than for Fe3GeTe2 in the same scheme (F-01, F-02, F-07).
- The calculated ΔE/kB (227 K at 0 GPa) is of the same order and increases in the same direction as the measured Tinf2 (F-05, narrower form).
- The paper's strengths: the pressure sweep includes decompression points; the same code, cutoff and k-mesh were used for both compounds in Table I; quoted numbers recompute (36%, 227 K, the ratios of Table I, Tinf shifts); the 1 T and 0.01 T curves are shown as comparisons, and the paper states that Tinf1 is hard to see at 0.01 T.

## 3. Main problems

### 3.1 Critical

No finding was rated Critical: for every headline claim a narrower form, stated in the blocks, is established.

### 3.2 Major

#### I-1: Tinf2 is not shown to be an interlayer-order onset (D-03)

The claim that Tinf2 "reflects the formation of interlayer ferromagnetic order" (abstract; Fig. 9b) rests on indirect correlations: the feature is present only at low field and in bulk, grows with pressure, leaves TC alone, and sits where the pressure response of MFC - MZFC ends (Figs. 3-5). The observed object is a shallow minimum of dM/dT (about 10% of the range, on noisy traces, no stated uncertainty) in an FC curve at 0.05 T. The paper's saturation field of 0.6 T equals μ0Ms = 0.62 T (0.62 to 0.65 T from its own Ms of 67 emu/g and a density of 7.4 to 7.7 g/cm3 depending on the c-axis value used, my calculation), so the 0.05 T curve is in the demagnetisation-limited, domain-controlled regime, and the quality factor is about 9 (8 to 9; Ku = 4.79e5 J/m3 and Ms = 40.1 emu/g from [48]; calculation), so the domain structure is strongly temperature- and anisotropy-dependent. A temperature-dependent domain pattern, or an anisotropy change (reported by the authors' own work to change under pressure, [43]), would produce a feature with the same field and pressure behaviour. Within the paper's own numbers, ΔE = 19.6 meV (227 K) is 65% of kB TC (30 meV; 22% if normalised per Fe atom, so this depends on the normalisation); an interlayer coupling that large would be expected to lock the layers closer to TC than 100 K below it (an indication from a calculation, not a test, with the in-plane correlation length unmeasured). The thickness evidence (43 nm film, S2) was not supplied and would not isolate interlayer coupling even if shown (D-06; [28] reports TC unchanged above about 15 layers). Resolution: an independent probe of interlayer correlation across Tinf2 (neutron or muSR, specific heat, temperature-resolved domain imaging), and M(H) loops and anisotropy fields at 200 to 300 K.

#### I-2: The DFT comparison does not establish prediction (F-05, F-06, F-08)

Fig. 9(a) plots ΔE/kB against the measured Tinf2. The identification kB Tinf2 ~ ΔE is asserted, not derived (F-06); the number it gives depends on the chosen normalisation (227 K per interface per cell; 76 K per Fe atom). At 0 GPa the calculation is 9% below the measurement; at 1.13 GPa 5% above; the slope is 54.8 K/GPa against 20.4 K/GPa measured (ratio 2.7; 3.0 in relative terms), so the comparison fails exactly on the quantity, the pressure dependence, that the abstract says is "reasonably reproduced". The comparison is after the fact, for one compound, with no free parameter and therefore no test beyond sign and order of magnitude (F-05); "predicted", "predictive framework", "quantitative link" and "direct connection" (abstract; p. 2, p. 10) go beyond that (F-08). Resolution: a derived mapping from the exchange constants (intralayer and interlayer) to an ordering temperature, with the uncertainty on both sides, and a test on a second compound or on the field dependence of Tinf2.

#### I-3: Tinf1 as "thermally activated domain-wall depinning" is untested (D-01)

Field and pressure dependences of Tinf1, with the hysteresis and Mr trends, fit a pinning feature (Figs. 3, 4b, 7). The "thermally activated" step (Eqs. 1-2) is not tested: no sweep-rate or relaxation-time dependence is shown, tau_m and tau_0 are not given, and with plausible values (ln(tau_m/tau_0) = 25 to 32) the barrier is 0.26 to 0.44 eV, a scale the paper does not link to the interlayer energy (≈ 20 meV per interface cell; not a contradiction, since a wall segment spans many cells). The field dependence of Tinf1 does not test the thermally activated step either: the crossing of the coercive field with the measuring field, which the paper itself relates to Tinf1 (p. 4), would give the same sign. The sign of the proposed mechanism (interlayer correlation lowers the barrier, D-02) is not derived. Anisotropy changes under pressure offer an alternative route to lower pinning. Resolution: the time dependence of Tinf1 at fixed field and domain imaging.

#### I-4: Pressure is not shown to act only on the interlayer coupling (E-01)

TC (+1%) and Ms (+0.6 to 2.5%) show that the intralayer exchange scale changes little. The paper's own text (p. 7: the nucleation field "is sensitive to the perpendicular magnetic anisotropy and interlayer exchange interaction, whose enhancement under pressure can increase Hn") and its reference [41] = [43], "Substantial enhancement of perpendicular magnetic anisotropy ... due to pressure application", show that the anisotropy changes under pressure in this compound; [43] attributes this to interlayer coupling without an independent test (C-001). Anisotropy and wall energy control pinning, remanence and the domain pattern, so Tinf1, Tinf2 and Mr cannot be assigned to interlayer exchange alone. Resolution: the anisotropy field and the in-plane and out-of-plane M(H) versus pressure, in the same crystal and cell.

## 4. Minor and cosmetic points

- A-02: EDX gives Fe : Ga : Te = 45.71 : 17.98 : 36.31, i.e. Fe about 2.54 per Ga (15% Fe-poor); "almost stoichiometric" is too strong; the DFT is for Fe3GaTe2; the paper's own [37] concerns non-stoichiometric Fe3-xGaTe2.
- B-02, B-04: the domain interpretation of the features is plausible but no domain imaging is shown; "not directly associated with domain-wall dynamics" for Tinf2 is not shown; the field shift of Tinf2 (7 K over 0.1 T) is near the reading error.
- C-03, C-05: reversibility is shown with two decompression points and excludes damage, not a reversible structural or anisotropy change; Mr decreases clearly only below about 100 K.
- D-04, D-02, D-05: the contrast with TC does not single out the interlayer exchange; the domain-wall averaging picture is a schematic with no calculation; the Fig. 9 caption (above Tinf2 "only short-range intralayer magnetic correlations remain") sits oddly with TC at 350 K being the intralayer ordering temperature.
- E-04, F-03, F-04: the TC-Ms relation fails at 1.13 GPa and the Stoner scaling is crude; "strong ... among van der Waals ferromagnets" is based on one comparison compound; the DOS difference is a restatement of the energy difference.
- G-01, G-02, G-03, G-04: the layer-number dependence of TC in [28] is attributed there to a thin-film scaling law, not to interlayer coupling (and [28] gives about 340 K for its bulk crystals against the paper's "nearly 350 K"); "potentially universal mechanism" and "vdW-gap engineering as a powerful route" exceed one compound; "remain unexplored" is an unsurveyed negative claim that sits next to the paper's own list of related experiments.
- G-06: the main text of [43] reports a TC increase of 6% over 1 GPa (about six times the 1.1% over 1.13 GPa here) and does not mention inflection points; its Fig. 5a was not viewed, so "consistent" is not checked for the inflection temperatures and is too strong for TC.
- Q-8 (Phase 0): T'inf1 in Fig. 3 is not defined. The ZFC magnetisation is negative at low temperature in Fig. 4(a).
- Reference list: [41] and [43] are the same publication, as are [28] and [56]; [39] is printed as Fe3GaTe2 but its record is Fe3GeTe2; [18] is printed with volume 12 (record: 18); [2] and [3] contain printing errors ("Nature 8", "C. Gon").

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Opened in full text: [43] (the authors' earlier pressure study) supports a pressure-enhanced anisotropy and a small TC change, does not mention inflection points in its text (its Fig. 5a, M(T) and dM/dT under pressure, was not viewed) and gives a TC coefficient about six times larger than here (Supports in part, C-001). [28] confirms the 240 K monolayer TC, attributes the thickness drop to "a universal scaling law of ultrathin magnetic films" and does not discuss interlayer coupling or the anomalies (Supports in part, C-002). [48] describes the ZFC/FC curves as "typical" and does not mention low-temperature anomalies in its text (Could not access: the figure was unreachable; C-003). Records only: [39] (record is Fe3GeTe2), [30] and [31] (VI3) (Could not access, C-004 to C-006); the other references were not read, and statements that depend on them are marked Cannot Evaluate (G-05, G-07). Nothing opened contradicts a claim.

## 7. Methods

Eight topics were examined (05_methods.md). Sound practice: the same DFT settings for both compounds; the sweep including decompression; the paper's recognition that the features need low field; internally consistent numbers. Gaps: pressure gauge, sample orientation, number of crystals, background and smoothing are not stated; the uncertainties on Tinf1 and Tinf2 are not given; the plate geometry and the demagnetising factor are not discussed; the DFT details (moments, U, spin-orbit, lattice parameters) are thin; the relation between ΔE and a temperature is not derived; no data or code statement; supplementary Secs. S1, S2, S4 were not supplied.

## 8. What would settle the open questions

Smallest set that would resolve I-1 and I-2 (no finding is Critical, but these four are the Major findings behind the headline claims): (1) an independent probe of interlayer correlation across Tinf2 (neutron scattering or muSR, or temperature-resolved domain imaging); (2) a derived ordering temperature from the DFT exchange constants, with uncertainties, compared with Tinf2 at several pressures and, ideally, a second compound. Then: (3) the anisotropy field versus pressure in the same crystal (I-4); (4) the sweep-rate or relaxation dependence of Tinf1 (I-3); (5) uncertainties and a second crystal for every point of Fig. 5; (6) the supplementary thin-film data (D-06), with M(T) at several thicknesses; (7) composition with uncertainty and a calculation with Fe vacancies (A-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two local minima of dM/dT near 160 K and 250 K | established |
| C-01: Tinf1 down about 40 K, Tinf2 up about 25 K under pressure | established |
| C-02: TC changes by only about 5 K | established |
| D-01: Tinf1 is thermally activated domain-wall depinning | established in part |
| D-03: Tinf2 reflects the formation of interlayer ferromagnetic order | established in part |
| E-01: pressure selectively tunes the interlayer coupling | established in part |
| E-02: TC nearly pressure independent, tied to intralayer order | established |
| F-01: a substantial pressure-induced enhancement of the calculated interlayer exchange | established |
| F-05: DFT reasonably reproduces Tinf2 and its pressure dependence | established in part |
| F-08: interlayer ordering can be predicted from the microscopic exchange | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | high-quality Fe3 GaTe2 single crystals | 1 | Supported |  | Medium |
| A-02 | indicating an almost stoichiometric composition of Fe3 GaTe2 | 1 | Partially Supported | Minor | Medium |
| A-03 | Fe3 GaTe2 crystallizes in a hexagonal structure with the space group P… | 1 | Supported |  | Medium |
| B-01 | local minima in the derivative signal dM/dT are identified at approxim… | 1 | Supported |  | Medium |
| B-02 | the observed inflection points are closely associated with changes in … | 2 | Partially Supported | Minor | Medium |
| B-03 | strongly shift toward lower temperatures with increasing magnetic fiel… | 1 | Supported |  | Medium |
| B-04 | Tinf2 increases with increasing magnetic field and exhibits negligible… | 2 | Partially Supported | Minor | Medium |
| C-01 | Tinf1 decreases by approximately 40 K, whereas Tinf2 increases by appr… | 2 | Supported |  | Medium |
| C-02 | exhibits only a slight increase of approximately 5 K | 1 | Supported |  | Medium |
| C-03 | these pressure-induced changes reversibly return to their original val… | 1 | Partially Supported | Minor | Medium |
| C-04 | Above Tinf2 , MFC − MZFC is relatively insensitive to pressure | 1 | Supported |  | Medium |
| C-05 | the remanent magnetization Mr decreases under pressure over the entire… | 1 | Partially Supported | Minor | Medium |
| D-01 | Tinf1 is associated with thermally activated domain-wall depinning | 2 | Partially Supported | Major | Medium |
| D-02 | the layer-dependent random pinning potentials are effectively averaged… | 2 | Unsupported | Minor | Medium |
| D-03 | Tinf2 reflects the formation of interlayer ferromagnetic order | 3 | Partially Supported | Major | Medium |
| D-04 | The pronounced pressure dependence of Tinf2 compared with the weak pre… | 2 | Partially Supported | Minor | Medium |
| D-05 | above Tinf2 , the magnetic domain structure is considered to become mo… | 2 | Unsupported | Minor | Medium |
| D-06 | which are clearly observed in the bulk crystals, disappear in the appr… | 2 | Cannot Evaluate | Minor | Low |
| E-01 | we employed relatively low hydrostatic pressures to selectively tune t… | 2 | Partially Supported | Major | Medium |
| E-02 | in sharp contrast to the nearly pressure-independent Curie temperature… | 2 | Supported |  | Medium |
| E-03 | the pressure-induced changes in both TC and Ms remain within approxima… | 1 | Supported |  | Medium |
| E-04 | TC indeed shows a small increase with pressure, broadly following the … | 1 | Partially Supported | Minor | Medium |
| E-05 | owing to its strong sensitivity to interlayer spacing, while leaving t… | 2 | Partially Supported | Minor | Medium |
| F-01 | a substantial pressure-induced enhancement of the interlayer exchange … | 2 | Supported |  | Medium |
| F-02 | approximately one order of magnitude larger than that of Fe3 GeTe2 | 2 | Supported |  | Medium |
| F-03 | strong interlayer magnetic coupling among van der Waals ferromagnets | 2 | Partially Supported | Minor | Medium |
| F-04 | the enhancement of ∆E is directly correlated with the pressure-induced… | 2 | Partially Supported | Minor | Medium |
| F-05 | reasonably reproduced Tinf2 and its pressure dependence | 3 | Partially Supported | Major | Medium |
| F-06 | using the relation kB Tinf2 ∼ ∆E | 2 | Unsupported | Major | Medium |
| F-07 | the density of states at the Fermi energy D(EF ) exhibits only weak pr… | 1 | Supported |  | Medium |
| F-08 | These results demonstrate that the emergence of interlayer magnetic or… | 3 | Partially Supported | Major | Medium |
| G-01 | The substantial enhancement of TC with increasing layer number is cons… | 2 | Partially Supported | Minor | Medium |
| G-02 | may provide an additional and potentially universal mechanism for gene… | 2 | Unsupported | Minor | Medium |
| G-03 | This finding establishes vdW-gap engineering as a powerful route for c… | 2 | Unsupported | Minor | High |
| G-04 | experimental studies of the onset temperature for interlayer magnetic … | 2 | Unsupported | Minor | Low |
| G-05 | similar anomalies below the Curie temperature in the temperature depen… | 1 | Cannot Evaluate | Minor | Low |
| G-06 | The pressure dependences of the inflection points and the Curie temper… | 2 | Partially Supported | Minor | Medium |
| G-07 | pressure-sensitive magnetic anomalies below TC have also been reported… | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Iimori et al., Commun. Mater. 5, 235 (2024), doi:10.1038/s43246-024-00665-3 | full_text | confirmed |
| C-002 | M. Wang et al., npj 2D Mater. Appl. 8, 22 (2024), doi:10.1038/s41699-024-00460-1 | full_text | confirmed |
| C-003 | G. Zhang et al., Nat. Commun. 13, 5067 (2022), doi:10.1038/s41467-022-32605-5 | full_text | confirmed (for the values used: TC, Ku, Ms; the anomalies it is cited for in G-05 are not described in its text, and its Fig. 2b was not reached) |
| C-004 | C.-K. Tian et al., Phys. Rev. B 99, 184428 (2019), doi:10.1103/PhysRevB.99.184428 | metadata | unverified |
| C-005 | E. Gati et al., Phys. Rev. B 100, 094408 (2019), doi:10.1103/PhysRevB.100.094408 | metadata | unverified |
| C-006 | J. Valenta et al., Phys. Rev. B 103, 054424 (2021), doi:10.1103/PhysRevB.103.054424 | metadata | unverified |
| C-007 | A. Aharoni, J. Appl. Phys. 83, 3432 (1998), doi:10.1063/1.367113 | metadata | unverified |
| C-008 | S. Bedanta and W. Kleemann, J. Phys. D 42, 013001 (2009), doi:10.1088/0022-3727/42/1/013001 | metadata | unverified |
| C-009 | H. J. Xiang et al., Dalton Trans. 42, 823 (2013), doi:10.1039/C2DT31662E | metadata | unverified |
| C-010 | C. Yasuda et al., Phys. Rev. Lett. 94, 217201 (2005), doi:10.1103/PhysRevLett.94.217201 | metadata | unverified |
| C-011 | A. Semwal and S. N. Kaul, Phys. Rev. B 68, 024410 (2003), doi:10.1103/PhysRevB.68.024410 | metadata | unverified |
| C-012 | J. Yi et al., 2D Mater. 4, 011005 (2017), doi:10.1088/2053-1583/4/1/011005 | metadata | unverified |
| C-013 | J. Kapeghian et al., Phys. Rev. B 109, 014403 (2024), doi:10.1103/PhysRevB.109.014403 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Secs. S1 (growth), S2 (43-nm films), S4 (charge and spin density) and Fig. S1(c) were not available; D-06 is Cannot Evaluate for that reason, and F-04 is judged without S4.
- Of the references the paper leans on, [43], [28] and [48] were opened in full text (the supplementary information of [43] and the figures of [48] were not); [39], [30], [31] and the four benchmark sources (C-007 to C-010) were reached only as records; [36]-[38], [42], [49], [50]-[55] were not read. G-05 and G-07 are Cannot Evaluate for that reason.
- No raw data were available; values were read from figures at 300 dpi with the uncertainties stated in 00_extraction.md.
- The DFT calculation could not be repeated; its results were taken as reported and recomputed only where they are derived (Fig. 9a, 36%).
- Several arguments (the quality factor of about 9, μ0Ms = 0.62 T, the energy-scale comparison ΔE / kB TC, the 76 K normalisation alternative) are my calculations from numbers in the paper and in [48]; the lattice and density values used (a = 3.97 Å, c = 16.19 Å, Z = 2) come from [43] and [28]. They are marked as calculations in the text.
- No systematic literature search was made, so G-04 is a statement about the paper's evidence, not a finding about the literature.
