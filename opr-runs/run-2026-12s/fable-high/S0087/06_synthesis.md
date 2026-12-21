# Review of "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity in the iron substituted 4d transition-metal sulfides"

| | |
|---|---|
| Paper | arXiv:2609.12351, version v1 (11 Sep 2026); journal version listed as Advanced Science, doi:10.1002/advs.77431, not reviewed |
| Notices on the paper | none found on the arXiv abstract page or in the Crossref record of the journal DOI; the publisher's page could not be opened |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supporting Information of the paper (Experimental Section and Figs. S1 to S18) was not available. Seven claims whose evidence is only there are marked Cannot Evaluate, and the limits this sets are listed in Appendix C.

## 1. Summary

The paper studies single crystals of the superconductor Rh17S15 with up to 3.9% of the Rh replaced by Fe (Rh17-xFexS15, x ≤ 0.67). It claims an intrinsic weak ferromagnetism in the undoped compound that Fe turns into a spin glass, a Fe-driven growth of the Sommerfeld coefficient to 312 mJ mol^-1 K^-2 with heavy effective masses and Kondo-lattice behaviour, superconductivity that re-enters above 80 GPa, and, from these, pairing by spin fluctuations. The measurements themselves are mostly sound and several stand: bulk superconductivity at 5.3 and 4.7 K for x = 0 and 0.10, suppression of Tc by Fe, glassy freezing of the Fe moments at 2.7 to 7 K, a weak hysteresis at 300 K in undoped crystals, and zero-resistance superconductivity at 4 to 5 K above about 80 GPa in two doped crystals. The interpretations built on them mostly do not: of 60 claims, 16 are Supported, 30 Partially Supported, 6 Unsupported, 1 Contradicted and 7 Cannot Evaluate. The single most important reason is that the quantities called electronic and intrinsic are not separated from what a dilute set of magnetic Fe atoms, or parts per million of a ferromagnetic impurity, would give: the 300 K moment is 10^-4 μ_B per formula unit (the signal of about 1 ppm of iron), the extra specific heat scales with the number of Fe atoms and sits inside their spin entropy, and the effective masses and Fermi temperatures are a single-band Hall number combined with that specific heat in a compound the paper itself describes as a semimetal with two bands at the Fermi level and a Hall coefficient that changes sign.

**In plain language.** The authors add a little iron to a rhodium-sulfur superconductor and measure how it conducts, stores heat and responds to magnets, also under very high pressure. The measurements look careful, and they show that iron weakens the superconductivity, that the iron atoms' magnetism freezes at low temperature, and that superconductivity appears again at enormous pressure. What is not shown is that the electrons themselves become "heavy", that the pure material is a ferromagnet (the magnetic signal is as small as a millionth part of iron contamination would give), or that magnetism is what causes the superconductivity. Those conclusions need measurements the paper does not contain.

## 2. What the paper establishes

- **Samples.** Crystals with the Rh17S15-type structure and an Fe content that rises along the series; no second phase at the sensitivity of powder XRD and EDX mapping (A-03; A-01, A-02 and A-05 in their narrower forms).
- **Superconductivity at ambient pressure.** For x = 0 and 0.10, resistive, magnetic and thermodynamic transitions agree (C-01 in part, D-01); the diamagnetic signal is of the size full screening gives. Fe lowers Tc, consistent with an earlier report [C-003]. The Hall resistivity is negative and nearly linear at 10 K for all samples (C-03).
- **Thermodynamics of the undoped compound.** γ = 113 mJ mol^-1 K^-2 and Θ_D = 472 K agree with two earlier determinations that were opened and read (D-02, D-07). The calculated band structure has flat segments and density-of-states peaks within tens of meV of the Fermi level (B-01).
- **Spin freezing in the doped samples.** ZFC/FC bifurcation with maxima at 2.7, 2.9, 3.2 and 7.0 K (E-01), a frequency-dependent ac peak for x = 0.67 (E-02 in part), and hysteresis at 2 K (E-04).
- **A weak hysteretic signal at 300 K in undoped crystals,** seen in magnetometry (E-06) and in Kerr loops (E-07 in part), as reported before for this compound (E-05).
- **Pressure.** Metallic R(T) for x = 0.27 throughout (F-01); zero-resistance superconductivity above 80 GPa with onsets up to 5 K for x = 0.27 (F-03) and from 85.57 GPa, rising to 4.5 K at 130.90 GPa, for x = 0.67 (F-06), with a critical current and a field-dependent transition; characteristic pressures near 19 and 86 GPa in the Hall slope and magnetoresistance (F-09).
- **Cited background** on miassite and on the earlier pressure work is reported accurately (G-06, G-07).
- **Reproducible arithmetic.** The Hall numbers, the McMillan λ values, the Pauli field, the Fermi temperatures and the positions of the points in the Uemura plot all recompute from the values the paper gives (C-04, D-08, D-09, F-08).

## 3. Main problems

### 3.1 Critical

#### I-1: No measurement bears on the pairing mechanism (G-03)

The abstract concludes that superconductivity "is likely mediated by the intrinsic spin fluctuations and may thus be unconventional". The paper contains no probe of spin fluctuations and none of the gap. The conclusion is drawn from the normal-state magnetism (not shown to be intrinsic, I-2), the Uemura plot (single-band estimates, I-3), a critical field above the Pauli limit (an extrapolation: the data reach 6 T, the limit is 8.3 T, F-08) and superconductivity under pressure (silent on mechanism, I-7). The suppression of Tc by magnetic Fe is what ordinary pair breaking gives, and the paper's own McMillan analysis treats Tc as phononic with λ = 0.57. Two of the paper's references measured the gap and disagree, nodal [C-006] against nodeless [C-007]; the paper discusses neither result. The earlier ambient-pressure features its Introduction lists (a heat-capacity jump of twice γTc, a critical field of twice the Pauli limit) indicate strong coupling, and their source states that the critical field cannot be assigned to one cause on the available data [C-002]. The verdict is Unsupported: this is a statement about the evidence offered, not about whether the pairing is in fact unconventional. Resolving it needs NMR or neutron data on the undoped crystals and a gap measurement.

### 3.2 Major

#### I-2: The room-temperature ferromagnetism is not shown to be a property of Rh17S15 (E-09, E-10, B-07)

The saturating moment in Fig. 3e is 2.5 ± 0.7 × 10^-4 emu/g, which is 1.0 × 10^-4 μ_B per formula unit and equals the signal of 1.1 ppm by mass of iron (217.6 emu/g [C-009]). EDX, EPMA and powder XRD do not reach that level, and no trace analysis or control sample is reported. The argument offered for an intrinsic origin is that the loop fades with Fe doping, but Fig. 3f shows curves normalised to M(2000 Oe), in which a growing paramagnetic signal from Fe shrinks any fixed ferromagnetic part; and a fading loop would not in any case discriminate between the two origins. The Curie-Weiss moments invoked alongside (0.1 μ_B scale, antiferromagnetic Weiss temperature in the source [C-001]) are four orders of magnitude larger than the hysteretic moment per Rh and cannot be the same moments as ones ordered above 300 K. The source's own estimate that impurities would need more than 27 μ_B each recomputes to 2.1 μ_B from its Curie constant. The DFT+U support tunes U to about 6 eV to reproduce the moment (B-07). What stands is a weak hysteretic signal of undetermined origin. Trace analysis and a bulk local probe (μSR, NMR) would decide.

#### I-3: The "heavy electron" quantities rest on a single-band Hall number and an unseparated specific heat (C-04, D-03, D-04, D-05, D-06, D-09)

Three steps fail together. (a) n_e = 1/(eR_H) is used in a compound described by the paper and by its references [C-002], [C-007] as having electron and hole carriers and a sign-changing Hall coefficient; the resulting step between x = 0.10 and 0.27 amounts to about six electrons per added Fe atom (C-04). (b) The T-linear coefficient for the doped samples comes from a fit with no magnetic term in samples that freeze magnetically; for x = 0.67 the fit lies above the data below about 8 K with Tf = 7 K, the excess over the parent is 230 to 320 mJ per mole of Fe per K^2 at every composition, and for x = 0.67 it carries, up to 10 K, 20 to 52% of the Fe spin entropy, for spin 5/2 to spin 1/2 (D-03). An earlier Fe-substituted sample showed the same and was read as spin freezing [C-003]. (c) m* and T_F are free-electron conversions of (a) and (b): T_F = π^2 k_B n/(2γ_V). For the parent, m* = 28 m0 reflects a carrier number of 0.23 per 32-atom formula unit; against the band calculation the enhancement is 2 to 3 (D-05). The ranking "second only to" LiV2O4 holds only per mole of formula units: per transition-metal atom the value is 18 mJ K^-2 against 210 for LiV2O4 [C-004] and 140 for YMn2Zn20 [C-005] (D-06). The Uemura placement inherits all of this and includes a composition that is not superconducting (D-09). Heat capacity in field to below 1 K and a direct mass or carrier measurement would resolve it.

#### I-4: The band-structure arguments: size of the enhancement and the topological indices (B-03, B-04, G-01)

The measured γ is 3.2 times the authors' band value but 1.8 times a published LDA value [C-002], and the paper's own λ = 0.57 accounts for a factor 1.57; "strong electron correlations" is therefore not shown for the parent (B-03). The reported Z2 indices (1; 011), with different values on the kx = π plane and on the ky, kz = π planes, cannot belong to the cubic Pm-3m structure the paper states, because those planes are related by the threefold axis; and the compound is also called an enforced semimetal whose crossings cannot be gapped, for which such indices are not defined without specifying a gapped manifold (B-04, definition from [C-008]). The abstract's attribution of the enhanced γ to a "flat topological band and many-body correlations" is thus untested (G-01). The calculation settings and Wannier-charge-centre data would settle B-04.

#### I-5: Kondo scattering and Kondo coherence are not separated from disorder and spin freezing (C-07, C-09, C-10, G-02)

The Kondo reading rests on a 1.7% resistivity upturn below 33 K that follows a logarithm over a factor 2.5 in temperature, a negative magnetoresistance of about 0.1%, and a 0.13% drop below 7 K in a sample with Fe on 1.6% of the Rh sites that also freezes at 2.7 K and has a superconducting onset at 1.95 K. The upturn is absent in the two samples with the most Fe. The exclusion of electron-electron interaction and weak localisation is argued only in the unavailable Supporting Information (C-07), while an uncited earlier study found the same kind of minimum in this compound with non-magnetic dopants [C-003]. The "possible heavy-fermion features" of the abstract (G-02) are these observations plus I-3. A non-magnetically doped control and ρ(T, H) below 40 K for all compositions would resolve it.

#### I-6: The link between the host's ferromagnetism and the Fe spin glass is asserted (E-03)

Glassy freezing of Fe moments is shown. That it is the host ferromagnetism "tuned", that Fe occupies Rh sites, and that competing ferromagnetic and antiferromagnetic exchange causes the freezing are stated in the abstract and Introduction without a measurement behind any of the three. Curie-Weiss analyses and absolute M(H) of the doped samples, and a refinement of the Fe site, would address it.

#### I-7: Under pressure: re-entrance, phase identity and bulk character (F-04, F-07, F-10)

Zero-resistance superconductivity above about 80 GPa in two doped crystals is established. "First suppressed" is not: the pressure runs stop at 2 K and the ambient Tc of x = 0.27 is 1.95 K, while x = 0.67 does not superconduct at ambient pressure, so its high-pressure state is induced, not re-entrant. No pressure data for the undoped compound appear in the main text (they are in [C-001]). R(300 K) falls two-fold between about 80 and 90 GPa in both samples, the kind of step a first-order transition gives, and the diffraction evidence against a structural change is in an unavailable figure described for the parent only (F-04). A critical field and I-V curves show a connected superconducting path, not a superconducting volume (F-07). Diffraction and ac susceptibility under pressure on the doped crystals would resolve these.

## 4. Minor and cosmetic points

- Compositions carry no uncertainty; Fig. 3f labels a sample 0.09 that is 0.10 elsewhere (A-01). EPMA agreement is asserted without data (A-02). "No impurity phases" holds at XRD sensitivity only (A-05).
- The calculated γ = 35.2 mJ mol^-1 K^-2 has no stated sensitivity although E_F lies on a DOS peak (B-02); the symmetry analysis behind "enforced semimetal" is not shown (B-05).
- Tc is flat (1.85 to 1.95 K) from x = 0.27 to 0.48, with the curves in supplementary figures and no second probe (C-01).
- "Clear-cut logarithmic" describes a fit over a factor 2.5 in temperature (C-05). In Fig. 2d only x = 0.27 crosses to positive magnetoresistance within 9 T, x = 0.48 is plotted but not mentioned, no separate x = 0 curve is visible, and the "×10" scaling is not explained in the caption (C-08).
- λ_e-p is obtained by inverting McMillan's formula for the measured Tc, so its tracking of Tc is by construction (D-08).
- The spin-glass identification rests on ac data for one composition with an unanalysed shift of about 0.036 per decade (E-02); the Kerr loops are in arbitrary units without a control (E-07); the fading of the 300 K loop is shown only in normalised form (E-08).
- For x = 0.27 the initial suppression of superconductivity under pressure cannot be seen with a 2 K floor (F-02); "insulating" describes a 5 to 14% rise of resistance on cooling (F-05); Hc2(0) = 9.9 T is an extrapolation from 6 T (F-08).
- An earlier Fe-substitution study of Rh17S15 [C-003] is not cited, against the statement of what is "not evident from previous studies" (G-04). The "3-5 times" band enhancement quoted in the Introduction is 1.7 in the cited source's LDA calculation (G-05). The outlook on topological-Kondo semimetals is too vague to test (G-08).
- For x = 0.48 the plotted m* (38) is above what the plotted γ and n give with the relation that reproduces the other compositions (35, against 34 for x = 0.34, plotted at 30) (D-04).
- Cosmetic: the Fig. 3 caption labels panel d as "f"; the Fig. 4f caption gives 85.75 GPa for 85.57 GPa; the Fig. 4d legend gives 121.91 GPa for 121.92 GPa; the scale bar of Fig. 2g has the unit of C/T; Fig. 2j labels "CeCu2Si3"; "Fig. S17" is cited for two different contents; the text says "x ≤ 0.67" for the Uemura plot where x ≤ 0.48 is meant; references [43] and [56] have given and family names interchanged; a stray full stop follows "(x = 0.48)." on p. 6.

## 5. Concerns raised at intake

None: this is a standard review.

## 6. References

Sixty-one of the 64 references have a DOI; 59 records match as cited, and two ([43], [56]) differ only in the first author's name being inverted. No notice was found on any record. Deep-dives:

- [19] (read as its arXiv preprint): supports the paper's statements that weak ferromagnetism and a second superconducting dome were reported for undoped Rh17S15. Its argument against impurities concerns the Curie-Weiss term and overstates the moment required per impurity (27 μ_B stated; 2.1 μ_B recomputed from its Curie constant). The preprint contains no diffraction under pressure.
- [22] (arXiv preprint): supports the measured γ and critical field; supports only in part the "3-5 times" band enhancement (1.7 with LDA, 4 with LDA+U); describes the compound as multiband with both carrier types.
- [46] (abstract): supports γ ≈ 0.42 J/mol K2 for LiV2O4.
- [8] (abstract): supports its use as a d-electron comparison; 280 mJ K^-2 per mole of a formula unit with two Mn atoms.
- [17] (arXiv preprint): supports the mineral background; reports a nodal gap.
- [45] (arXiv preprint): supports γ; reports a nodeless gap. The paper discusses neither gap result.
- Not cited by the paper and brought in by this review: an earlier chemical-substitution study of Rh17S15 [C-003], and the definition of the Z2 indices [C-008].
- Not read: [18], [23], [24], [29], [30] to [44], [47] to [50] and the remaining background references; statements that would need them are marked in the claim blocks.

## 7. Methods

- Sample characterisation is adequate for phase identity, not for two-digit compositions or for excluding ppm-level magnetic impurities (Topic 1).
- The Hall data are clean; reading them with a single-band formula is the gap (Topic 2).
- The heat-capacity analysis is sound for x = 0 and 0.10 and agrees with earlier work; for the samples that freeze magnetically no magnetic term is modelled and the fit ranges are not given (Topic 3).
- The resistivity data are of good quality; the analysis that would separate Kondo scattering from disorder is not in the main text and no control sample is shown (Topic 4).
- Magnetometry establishes superconducting screening and spin freezing; the 300 K ferromagnetism lacks a stated moment, absolute doping dependence, control and trace analysis (Topic 5).
- The high-pressure transport shows zero resistance, a critical current and a field-suppressed transition in two samples; medium, gauge, diffraction on the doped samples and a volume probe are missing from the main text (Topic 6).
- The calculations are plausible at the band-structure level; the topological indices conflict with the stated symmetry and the DFT+U argument is circular (Topic 7).
- Derived quantities recompute from their inputs, with one exception at x = 0.48; their meaning is limited by the inputs (Topic 8).
- No data statement; the methods and 18 supplementary figures are not with the preprint (Topic 9).

## 8. What would settle the open questions

Most decisive first. The first item is the smallest set that would resolve the Critical finding.

1. **For I-1:** Rh NMR (Knight shift and 1/T1 through Tc) or inelastic neutron scattering on undoped crystals, with a gap measurement that reconciles the nodal and nodeless reports.
2. For I-2: trace-element analysis (ICP-MS) of the crystals and starting materials; absolute M(H) at 300 K for all compositions; zero-field μSR on undoped crystals.
3. For I-3: C/T against T^2 down to 0.4 K in zero field and in several tesla for every composition, with the magnetic entropy; two-carrier Hall analysis; quantum-oscillation or optical masses; γ per transition-metal atom.
4. For I-5: ρ(T, H) below 40 K for all compositions and for a crystal doped with a non-magnetic element to similar residual resistivity.
5. For I-7: diffraction and ac susceptibility under pressure on the doped crystals from 60 to 130 GPa; a low-pressure run to below 1 K for x = 0.27.
6. For I-4: calculation settings, Wannier-charge-centre evolution on all six planes for a stated gapped manifold, and the DOS at E_F with its sensitivity.
7. For I-6: Curie-Weiss analysis of each doped composition and a structural refinement of the Fe site.
8. The Supporting Information, which would allow the seven Cannot Evaluate claims to be judged.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-10: novel ferromagnetism in the Rh17S15 superconductor | established in part: a weak hysteretic signal at 300 K is observed; that it is intrinsic is not shown |
| G-01: enhanced γ arising from the flat topological band and many-body correlations | established in part: γ is 2 to 3 times band values; the attribution is not tested |
| E-03: ferromagnetism tuned by Fe at the Rh sites into a spin glass from competing interactions | established in part: glassy freezing of Fe moments only |
| D-04: Fe doping enhances γ and the electron effective masses | established in part: the fitted T-linear coefficient rises; the masses are not established |
| D-03: γ reaches 312 mJ mol^-1 K^-2 at x = 0.67 | established in part: a fit coefficient, not shown to be electronic |
| D-06: second only to LiV2O4 among d-electron heavy fermions | established in part: only per mole of 32-atom formula units |
| F-10: superconductivity first suppressed, then reentrant, in pristine and Fe-doped samples | established in part: zero-resistance superconductivity above about 80 GPa in two doped crystals |
| G-02: unusual magnetic states and possible heavy-fermion features | established in part: spin freezing; the heavy-fermion features have ordinary alternatives |
| G-03: superconductivity likely mediated by intrinsic spin fluctuations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Compositions from EDX, x = 0 to 0.67 | 1 | Partially Supported | Minor | Medium |
| A-02 | EPMA consistent, distribution homogeneous | 1 | Partially Supported | Minor | Medium |
| A-03 | No extra diffraction peaks | 1 | Supported | — | Medium |
| A-04 | Peak shift to lower angle, lattice expansion | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Structure retained, no impurity phases | 1 | Partially Supported | Minor | High |
| B-01 | Flat band segments and van Hove singularities near E_F | 1 | Supported | — | Medium |
| B-02 | Calculated γ = 35.2 mJ mol^-1 K^-2 | 1 | Partially Supported | Minor | Medium |
| B-03 | Measured γ three times the calculated value, hence strong correlations | 2 | Partially Supported | Major | Medium |
| B-04 | Strong topological phase, Z2 = (1; 011) | 2 | Contradicted | Major | High |
| B-05 | Enforced semimetal by symmetry analysis | 2 | Partially Supported | Minor | Medium |
| B-06 | A Rh moment appears only for U ≥ 5 eV | 2 | Cannot Evaluate | Minor | Medium |
| B-07 | The DFT+U result supports correlation-driven local moments | 2 | Unsupported | Major | Medium |
| B-08 | Correlations flatten the bands and enhance the DOS | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | Tc suppressed from 5.3 K to 1.85 K by Fe | 1 | Partially Supported | Minor | Medium |
| C-02 | No superconductivity at x = 0.67 down to 0.4 K | 1 | Cannot Evaluate | Minor | High |
| C-03 | Negative, quasi-linear Hall resistivity at 10 K | 1 | Supported | — | High |
| C-04 | Carrier density from 1/(eR_H), rising then constant with x | 2 | Partially Supported | Major | High |
| C-05 | Logarithmic upturn of the resistivity at x = 0.27 | 2 | Partially Supported | Minor | Medium |
| C-06 | Field suppresses the upturn, reflecting Kondo-resonance splitting | 2 | Cannot Evaluate | Minor | Medium |
| C-07 | Electron-electron interaction and weak localisation excluded | 2 | Cannot Evaluate | Major | Medium |
| C-08 | Negative MR at low field crossing to positive | 1 | Partially Supported | Minor | High |
| C-09 | The 33 K minimum marks the onset of Kondo scattering | 2 | Partially Supported | Major | Medium |
| C-10 | T* = 7 K is a Kondo coherence temperature | 3 | Unsupported | Major | Medium |
| D-01 | Heat-capacity jump at Tc for x = 0 and 0.1 | 1 | Supported | — | High |
| D-02 | γ = 113 mJ mol^-1 K^-2 for Rh17S15, consistent with earlier values | 1 | Supported | — | High |
| D-03 | At x = 0.67, γ = 312 mJ mol^-1 K^-2 and m* = 45 m0 | 2 | Partially Supported | Major | High |
| D-04 | Fe doping enhances γ and the electron effective mass | 2 | Partially Supported | Major | High |
| D-05 | m* = 28 m0 for Rh17S15 | 2 | Partially Supported | Major | Medium |
| D-06 | γ second only to LiV2O4 among d-electron heavy fermions | 3 | Partially Supported | Major | High |
| D-07 | Debye temperature 472 K, falling to 420 K at x = 0.67 | 1 | Supported | — | Medium |
| D-08 | λ_e-p decreases with x, mirroring Tc | 1 | Partially Supported | Minor | High |
| D-09 | The samples lie in the unconventional region of the Uemura plot | 2 | Partially Supported | Major | Medium |
| E-01 | ZFC/FC bifurcation and a ZFC peak for x ≥ 0.27 | 1 | Supported | — | High |
| E-02 | Frequency-dependent ac peak as the hallmark of a spin glass | 2 | Partially Supported | Minor | Medium |
| E-03 | Ferromagnetism tuned by Fe into a spin glass from competing interactions | 2 | Partially Supported | Major | High |
| E-04 | Coercive fields at 2 K | 1 | Supported | — | High |
| E-05 | Weak ferromagnetism of the parent reported previously | 2 | Supported | — | High |
| E-06 | Hysteresis loop at 300 K with Hc = 75 Oe | 1 | Supported | — | High |
| E-07 | MOKE loops corroborate the weak ferromagnetism | 2 | Partially Supported | Minor | Medium |
| E-08 | Room-temperature ferromagnetism weakens and disappears with x | 1 | Partially Supported | Minor | High |
| E-09 | Disappearance with doping confirms the ferromagnetism is intrinsic | 3 | Unsupported | Major | High |
| E-10 | Novel ferromagnetism in the Rh17S15 superconductor | 3 | Partially Supported | Major | High |
| F-01 | Metallic R(T) at all pressures for x = 0.27 | 1 | Supported | — | High |
| F-02 | Superconductivity of x = 0.27 rapidly suppressed by pressure at first | 1 | Partially Supported | Minor | High |
| F-03 | Superconductivity reappears above 80 GPa with higher Tc (x = 0.27) | 2 | Supported | — | High |
| F-04 | A structural transition is ruled out by synchrotron XRD | 2 | Cannot Evaluate | Major | Medium |
| F-05 | Insulating behaviour between P1 and P2 (x = 0.67) | 1 | Partially Supported | Minor | High |
| F-06 | Superconductivity from 85.57 GPa, Tc rising to 4.5 K at 130.90 GPa (x = 0.67) | 2 | Supported | — | High |
| F-07 | Bulk superconductivity confirmed by Hc2 and I-V curves | 2 | Unsupported | Major | High |
| F-08 | Hc2(0) = 9.9 T exceeds the Pauli limit, signifying unusual superconductivity | 2 | Partially Supported | Minor | High |
| F-09 | P1 and P2 appear in the Hall slope and the magnetoresistance | 1 | Supported | — | Medium |
| F-10 | Superconductivity first suppressed, then reentrant, in pristine and Fe-doped samples | 2 | Partially Supported | Major | High |
| G-01 | Enhanced γ arising from the flat topological band and many-body correlations | 2 | Partially Supported | Major | Medium |
| G-02 | Unusual magnetic states and possible heavy-fermion features | 2 | Partially Supported | Major | Medium |
| G-03 | Superconductivity likely mediated by intrinsic spin fluctuations | 3 | Unsupported | Critical | Medium |
| G-04 | Effect of magnetic doping not evident from previous studies | 1 | Partially Supported | Minor | High |
| G-05 | γ = 105 mJ/mol K^2, 3 to 5 times the band value | 1 | Partially Supported | Minor | Medium |
| G-06 | Highest Tc among naturally occurring superconductors | 1 | Supported | — | Medium |
| G-07 | Second superconducting dome under pressure reported earlier | 1 | Supported | — | High |
| G-08 | A pathway to topological-Kondo semimetals in d-electron materials | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., Phys. Rev. B 111, L161113 (2025), read as arXiv:2502.12416v1 (paper's ref. [19]) | full text | confirmed |
| C-002 | Naren et al., Supercond. Sci. Technol. 24, 105015 (2011), read as arXiv:1011.4809v2 (paper's ref. [22]) | full text | confirmed |
| C-003 | Naren, Thamizhavel and Ramakrishnan, Effect of chemical substitution in Rh17S15, arXiv:1011.4746v2 (not cited by the paper) | full text | confirmed |
| C-004 | Kondo et al., Phys. Rev. Lett. 78, 3729 (1997) (paper's ref. [46]) | abstract | confirmed |
| C-005 | Okamoto et al., J. Phys. Soc. Jpn. 79, 093712 (2010) (paper's ref. [8]) | abstract | confirmed |
| C-006 | Kim et al., Commun. Mater. 5, 17 (2024), read as arXiv:2306.00261v1 (paper's ref. [17]) | full text | confirmed |
| C-007 | Nie et al., Phys. Rev. B 111, 174505 (2025), read as arXiv:2405.08633v1 (paper's ref. [45]) | full text | confirmed |
| C-008 | Fu, Kane and Mele, Phys. Rev. Lett. 98, 106803 (2007), read as arXiv:cond-mat/0607699v2 (not cited by the paper) | full text | confirmed |
| C-009 | Crangle and Goodman, Proc. R. Soc. Lond. A 321, 477 (1971) (not cited by the paper) | abstract | confirmed |
| C-010 | Werthamer, Helfand and Hohenberg, Phys. Rev. 147, 295 (1966) (not cited by the paper) | abstract | confirmed |
| C-011 | Mydosh, Rep. Prog. Phys. 78, 052501 (2015) (not cited by the paper) | abstract | confirmed |

## Appendix C: Limits of this review

- **Supplementary material not available.** The Supporting Information (Experimental Section; Figs. S1 to S18; the discussion of electron-electron interaction and weak localisation; the heat-capacity fit ranges) is not posted with the arXiv preprint, and the publisher's page for the journal version could not be reached from the review environment. Claims A-04, B-06, B-08, C-02, C-06, C-07 and F-04 are Cannot Evaluate for this reason, and several Partially Supported verdicts (for example C-01, C-05, D-03) could change with it.
- **Version.** The arXiv v1 preprint was reviewed. The journal version (Advanced Science, doi:10.1002/advs.77431) was not read and may differ.
- **Sources read as preprints or abstracts.** [19], [22], [17] and [45] were read as arXiv preprints, not as the journal versions; [46], [8] and three sources brought in by the review ([C-009], [C-010], [C-011]) were read as abstracts only. The supplementary notes of [19] were not read.
- **References not read.** [18], [23], [24], [29], [30] to [44], [47] to [50] and the background references were checked as bibliographic records only. Statements that depend on them are marked in the claim blocks; no negative verdict rests on them.
- **Statements from recollection.** The customary ranges of the spin-glass frequency-shift parameter (E-02), the dirty-limit orbital formula for Hc2 (F-08), the expectation that magnetic impurities suppress Tc in a conventional superconductor (G-03), and the usual sensitivity of EDX (Topic 1) were not checked against a source in this run. Each is flagged where it appears and none is the basis of a verdict.
- **Values read from figures.** The figures are embedded as 200 ppi images; values read from them carry the uncertainties stated in `00_extraction.md`. The saturating moment in Fig. 3e (2.5 ± 0.7 × 10^-4 emu/g) depends on how the high-field slope is removed.
- **Not examined.** The authors were not contacted; no data files were available; the calculations were not repeated.
