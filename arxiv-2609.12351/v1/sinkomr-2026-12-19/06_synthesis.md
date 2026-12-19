# Review of "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity in the iron substituted 4d transition-metal sulfides"

| | |
|---|---|
| Paper | arXiv:2609.12351, version v1 (11 Sep 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-19); the publisher page of the listed journal version could not be reached |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 sub-agent: claude-sonnet-5-5; effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's Supporting Information (Experimental Section, Figs. S1-S18) was not available: claims whose evidence is only there are marked Cannot Evaluate or carry that limit.

## 1. Summary

The paper reports transport, heat-capacity, magnetization and diamond-anvil-cell measurements on Fe-substituted Rh17S15 (x = 0 to 0.67). Established: a small hysteretic M(H) signal in pristine crystals, spin-glass-like freezing for x = 0.67 and weaker signs of it for x = 0.27-0.48, a suppression of the resistive onset Tc with Fe, and pressure-induced zero-resistance superconductivity with Tc of about 4-4.5 K above roughly 80-86 GPa in two Fe-doped crystals. Not established: that the room-temperature ferromagnetism is intrinsic (the one Critical finding, I-1: the argument rests on a normalised loop of about 10^-4 emu/g, equivalent to roughly 0.3-2 ppm of iron metal), that the increase of γ to 312 mJ mol-1 K-2 is an electronic mass enhancement (a spin-glass term of the same size is expected in the fit window; the effective mass uses a one-band Hall carrier density that implies about +1.9 electrons per cell for 0.27 Fe), that the resistivity upturn is Kondo-lattice coherence, that the high-pressure superconductivity is bulk and the same phase, and that superconductivity is mediated by spin fluctuations.

**In plain language.** The authors substituted iron for rhodium in a natural mineral superconductor and measured how it conducts electricity, stores heat and responds to magnets, with and without squeezing it to over a million atmospheres. The iron makes the magnetic moments freeze into a disordered pattern, and pressure brings superconductivity back near 4 kelvin. The paper's larger claims (an intrinsic magnet, "heavy electrons" like those of rare-earth metals, and pairing by magnetic fluctuations) are suggestions that its data do not yet test; the tiny magnetic signal could come from a part-per-million contaminant, and the large heat-capacity number could be magnetic freezing rather than heavy electrons.

## 2. What the paper establishes

- **Pristine ferromagnetic-like hysteresis (E-03; G-03).** Pristine crystals show a small hysteretic loop at 300 K (Hc = 75 Oe, about 10^-4 emu/g), consistent with an earlier report by the same group [C-001]. Its origin is I-1.
- **Spin-glass-like freezing (E-01 in part).** For x = 0.67 the ZFC/FC bifurcation, a frequency-dependent ac peak at 7 K (relative shift about 0.03 per decade) and a coercive field of 1800 Oe at 2 K show freezing; weaker ZFC cusps appear near 2.7-3.2 K for x = 0.27-0.48. An earlier Fe-substituted sample showed the same signatures [C-002].
- **Heat capacity of the pristine compound (D-01; B-02).** γ = 113 mJ mol-1 K-2 agrees with three earlier values (105-117) to within about 8 %, and is 3.2 times the DFT value (about 2 times after the electron-phonon factor 1 + λ = 1.57 that the paper's own λ implies).
- **Superconductivity under pressure (F-02, F-05).** In x = 0.27 the resistance drops and the onset Tc is about 3.9 K at 80 GPa and rises to about 5 K at 100-120 GPa (Fig. 4c); in x = 0.67 zero-resistance superconductivity appears at 85.57 GPa and the onset Tc rises to about 4.5 K at 130.9 GPa, with field-sensitive transitions and critical-current steps.
- **Derived quantities (D-07; F-07).** The arithmetic of Θ_D, λ_e-p, T_F and the Pauli estimate (8.28 T) is reproduced from the paper's inputs; the printed m* is reproduced within about 10-15 % (Phase 7 log).
- **Methods done well.** Low-temperature transport in a 3He cryostat, a field-dependent critical-current series, ZFC/FC plus ac susceptibility and large-field loops for the glass, a plain statement that the Fe site is not determined (A-05), and a Fe-free reference series in the same figures.

## 3. Main problems

### 3.1 Critical

#### I-1: The ferromagnetism is not shown to be intrinsic (E-05)

The claim that the weak ferromagnetism is "intrinsic rather than arising from magnetic impurities" rests on the observation that the 300 K loop weakens with Fe (E-04, p. 9). That cannot decide the question. The loops are normalised to M(2000 Oe) (Fig. 3f), so the absolute size of the component for x > 0 is not shown; the direction of the bias depends on the Fe-dependent background (an earlier Fe-substituted sample had a lower 300 K susceptibility [C-002]). Each composition is a separate growth with one crystal batch reported, so a trace contaminant would not be the same in each. Nor does the added Fe test a ppm-level inclusion: it is substituted into the lattice while the contaminant comes from the flux, tools or holder, and the normalisation dilutes a constant loop by up to about a factor 1.4 (x = 0.27) to 1.9 (x = 0.67) through the added paramagnetic Fe (Phase 7 estimate with the 1.25 µB per Fe of [C-002]); a real fall of the loop with Fe is plausible, and it shows that Fe changes the component, not where the pristine component comes from. The pristine loop itself is small: M(2.5 kOe) ≈ 4 × 10^-4 emu/g and remanence ≈ 0.6 × 10^-4 emu/g (Fig. 3e), which is about 1.6 × 10^-4 µB per formula unit, or an iron-metal equivalent of about 0.3-2 ppm by mass (1.8-2 ppm if all of M(2.5 kOe) were saturated iron, 0.3 ppm from the remanence even if the remanence equalled the saturation value; using 218 emu/g for Fe). That is far below the sensitivity of the XRD and EDX evidence in A-02 and A-03. The earlier impurity argument [C-001] (Tc not suppressed, no extra phases, "unphysical" moment per impurity, reproducibility over 4 crystals, and the Fe-doping result "data not shown") does not exclude a ppm-level inclusion. MOKE (Fig. 3g) is for x = 0 only and does not discriminate. The 0.16 µB per Rh moment is a paramagnetic Curie-Weiss moment, not the ordered one. The claim may still be true; it has not been shown. What would settle it: absolute M(H) loops for all compositions over several crystals and batches, a contamination control, and a volume-sensitive probe (µSR or NMR).

### 3.2 Major

#### I-2: The Fe-driven increase of γ and m* is not shown to be electronic (D-02, D-03, C-03)

γ is a linear coefficient from a three-term fit over about 2-10 K (2-15 K for x = 0.67), and the fit window contains the freezing of the Fe moments (Tf = 7.0 K at x = 0.67; the data at 2-6 K lie below the fit, Fig. 2g). A spin-glass heat capacity is linear in T below Tf: 0.67 Fe per formula unit of spin 1/2 carries 3.9 J mol-1 K-1 of entropy, which spread over 14-21 K is C/T of 0.18-0.28 J mol-1 K-2, the same as the excess of 0.199 over the parent (assumptions uncertain by a factor 2-3; same size). The earlier Fe-substituted sample [C-002] attributed a "rapid reduction of entropy below 6 K" to spin-glass order and found lower γ for non-magnetic substituents. The mass m* = 45 m0 follows from γ and a one-band n_e (m* ∝ γ/n^(1/3); I reproduce 31, 31, 49 m0 against the printed 28, 31, 45). That n_e jumps from 0.5 to 2.4 × 10^27 m^-3 between x = 0.10 and 0.27, which is +1.9 electrons per cell for 0.27 Fe per formula unit (+0.54 holes expected from valence counting), in a two-band system whose pristine R_H changes sign at 60 K, so it is not a carrier count ([C-001] bounds the multiband error on n at a factor 10, which matters little for m* ∝ n^(-1/3) in absolute value but not for its trend with x). What would settle it: C/T to 0.3 K with field dependence and a non-magnetic comparison, quantum-oscillation masses, a two-band Hall analysis.

#### I-3: "Second only to LiV2O4" depends on the unit of comparison (D-04)

The value of 420 mJ mol-1 K-2 for LiV2O4 is correct [C-004], but it is per formula unit of 7 atoms (2 V); 312 is per formula unit of 32 atoms (17 Rh). Per atom: 9.8 against 60 mJ mol-1 K-2; per transition-metal atom: 18 against 210. No survey supports "among all d-electron heavy fermions", and the fit value carries I-2. What would settle it: a table per metal atom with sources.

#### I-4: The topological band is not shown to cause the γ enhancement (B-03)

The calculated flat segments and van Hove peaks are real in the DFT bands, but nothing connects their topology to γ. The excess over DFT (3.2; about 2 after electron-phonon) is assigned to correlations without a calculation or a spectroscopic measurement. The classification itself is of the uncorrelated, non-magnetic bands (B-01, Minor). What would settle it: ARPES or quantum oscillations and a correlated calculation.

#### I-5: Kondo-lattice coherence is not demonstrated (C-06)

The evidence is one weak resistivity maximum at 7 K (a 1.6 % rise from the 33 K minimum, 3.7 µΩ cm of about 225 µΩ cm) for x = 0.27. The same system shows minima for non-magnetic substituents attributed to disorder at a residual resistivity of about 260 µΩ cm [C-002]; the paper's argument against that is in the SI. The sample with the largest γ (x = 0.67) has neither an upturn nor T*. Iron is 0.27 per 32-atom unit, so a coherent lattice of scatterers is not obvious, and the Kondo-active moments are not identified. The abstract hedges ("possible heavy-fermion features"), but the Results state the identification of T* = 7 K as the coherence temperature (p. 7) and the title says "heavy electrons". What would settle it: a non-magnetic substituent at matched ρ0, wider T and field ranges with scaling, and a hybridization signature.

#### I-6: The mechanisms offered for the magnetism are asserted, not tested (E-02, E-07)

The spin glass is shown at x = 0.67 (E-01) but its attribution to competing ferromagnetic and antiferromagnetic exchange is untested: no Curie-Weiss temperature for any doped sample, and random-RKKY frustration explains it equally [C-002]. The DFT+U argument tunes U (5-6 eV, large for a 4d metal, as far as I know) to reproduce "0.1 µB", which is a paramagnetic effective moment [C-001], while the moment seen in M(H) is about 10^-5 µB per Rh; of the three references bundled with it, [62] concerns a cuprate model [C-006] and is not a DFT+U study, and [61] and [63] are NiO DFT+U method papers. What would settle it: Curie-Weiss fits versus x and a µSR or neutron study; an independently derived U and a like-for-like comparison.

#### I-7: High-pressure superconductivity: phase, volume fraction and "reentrant" (F-01, F-03, F-06)

Pressure-induced superconductivity with zero resistance is shown. "Reentrant" applies to x = 0.27 only, where the ambient Tc (about 2 K) equals the 2 K lowest temperature, and x = 0.67 has no ambient superconductivity; the pristine statement is from earlier work [C-001]. The synchrotron XRD said to rule out a structural change is in a supplementary figure that was not available (and the main text of v1 of [C-001] reports none; its supplementary notes were not seen), while the resistance at 300 K falls by about a factor 2 near the pressure where superconductivity starts (Fig. 4c,k). "Bulk" is asserted from Hc2(T) and I-V curves, which are resistive and measure a path, not a volume fraction. Tc at 100-130 GPa is nearly independent of Fe content (pristine 5.3 K at 117.7 GPa [C-001]), which is not discussed. What would settle it: the XRD, a DAC susceptibility measurement and transport below 2 K.

#### I-8: The pairing mechanism is not tested (G-01)

No spin-fluctuation, gap-symmetry or magnetic-state-under-pressure measurement exists in the paper. The sentence is hedged ("suggest", "likely", "may"), but "likely" is not supported by any measurement. The Fe series is what magnetic pair breaking gives (Tc falls where moments freeze). Non-magnetic disorder also suppresses Tc [C-005], and the gap structure is contested (nodal [C-005], nodeless multigap [C-003], whose results the paper does not mention). What would settle it: NMR 1/T1T, a neutron resonance and a gap-symmetry measurement.

#### I-9: "Frustration-free" is asserted from cubic symmetry (G-02)

The paper's own comparison compounds (spinel LiV2O4, pyrochlore CaNi2) are cubic and frustrated, so cubic symmetry does not exclude frustration; the paper itself invokes competing exchange (E-02) and the pristine Curie-Weiss temperature is -41.8 K [C-001]. What would settle it: an exchange-network analysis.

## 4. Minor and cosmetic points

- A-01, A-02, A-03: uncertainty on x not given (x = 0.10 is 0.3 at% Fe); XRD for end members only, with no detection limit; homogeneity shown at the micrometre scale only.
- A-04, C-02, F-03: lattice parameters, the 0.4 K data (Fig. S14) and the pressure XRD are not supplied.
- B-01, B-02: "conclusively" for a non-magnetic DFT classification; correlation enhancement half of the stated factor 3.
- C-01: Tc falls in a step and a plateau (not progressively); doped samples have onset-resistance evidence only; Tc ≤ 2 K is at the edge of the heat-capacity and magnetization data (D-06).
- C-04, C-05: the ln T upturn and the MR do not discriminate Kondo from disorder; the text omits x = 0.48 in the negative-MR sentence.
- D-05, D-07, D-08: "comparable to that of f-electron heavy-fermion materials" is not quantified; λ_e-p is computed from Tc so its fall mirrors Tc by construction and is a step; x = 0.67 is not plotted in the Uemura plot.
- E-01, E-04, E-06: ac data for x = 0.27-0.48 absent; normalised loops only (Fig. 3f); the Curie-Weiss-like rise can be a temperature-dependent Pauli term.
- F-04, F-07: the "insulating" rise is 10-20 %; Hc2(0) = 9.9 T is 1.2 times the Pauli estimate with an onset-based extrapolation.
- G-03, G-04: the pristine weak ferromagnetism was already reported [19]; "topological-Kondo" is a prospect with two untested premises.
- Not cited: earlier work on Fe-substituted Rh17S15 with spin-glass, resistivity-minimum and γ results [C-002].
- Cosmetic: Fig. 3 caption panel letters; 85.57 vs 85.75 GPa; x = 0.09 vs 0.10; "Fig. S17" used for two things; author names in [43] and [56]; units on Fig. 3a insets.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [19] supports the pristine weak ferromagnetism, the Curie-Weiss numbers and the pristine high-pressure phase, in the sense of "Supports in part"; its impurity exclusion does not reach ppm-level inclusions (ref_19).
- [46] supports the LiV2O4 number (ref_46). [45] supports the γ value (ref_45). [9] supports that a d-electron heavy-mass system exists; [18] supports in part (ref_9, ref_18).
- [17] supports that miassite is a natural mineral and adds nodal superconductivity and disorder suppression (ref_17).
- [62] does not support the DFT+U statement it is bundled for (ref_62). [61] (method only) and [63] were not opened beyond their records.
- Record check of 60 DOIs: 58 match, 2 differ in author-name form ([43], [56]); no notices found.
- Missing from the reference list: the earlier Fe-substitution work (arXiv:1011.4746) [C-002].
- Not opened: refs. [1]-[8], [10]-[16], [20]-[44], [47]-[61], [63]-[64] beyond their records.

## 7. Methods

Sample characterization is sound for the main phase and gaps remain for uncertainty on x, XRD of intermediate compositions and crystal counts (Topic 1). Hall analysis is one-band in a two-band system (Topic 2). The resistivity upturn is not compared with a non-magnetic control (Topic 3). The γ fit window includes the freezing region and has no stated uncertainty, but its arithmetic is reproduced (Topic 4). Magnetometry establishes the glass at x = 0.67 and cannot decide the origin of a 10^-4 emu/g loop (Topic 5). DAC transport shows zero resistance, field dependence and critical-current steps; calibration, medium, bulk probe and XRD are missing from the main text (Topic 6). DFT is plausible; DFT+U and topology are not tied to experiment (Topic 7). Derived quantities follow from their inputs (Topic 8). No data statement (Topic 9).

## 8. What would settle the open questions

1. Smallest set to resolve I-1: absolute M(H) loops for every composition on several crystals from several batches, with a contamination control, plus µSR or NMR.
2. Smallest set to resolve the Major findings on γ and m*: C/T to 0.3 K with field dependence, a non-magnetic substituent comparison, a two-band Hall analysis or quantum-oscillation masses.
3. DAC: the supplementary XRD, ac susceptibility, transport below 2 K, stated pressure scale and medium.
4. Pairing: NMR relaxation, neutron resonance and gap symmetry in the pristine and Fe-doped crystals.
5. Kondo: a non-magnetic substituent at matched ρ0, wider T and field ranges, hybridization probes.
6. Disclosures: uncertainty on x, crystals per composition, DFT settings, fit windows with uncertainties, a per-atom γ table.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: enhanced γ arising from the flat topological band and many-body correlations | established in part (an enhancement over DFT; no link to topology) |
| C-06: Kondo coherence and a large quasiparticle mass at T* = 7 K | established in part (a resistivity maximum compatible with it) |
| D-02: γ reaches 312 mJ mol-1 K-2 | established in part (apparent fit coefficient; magnetic part not separated) |
| D-03: m* enhanced to 45 m0 | established in part (nominal one-band mass) |
| D-04: second only to LiV2O4 | established in part (per formula unit only) |
| E-02: spin glass induced by competing FM and AFM exchange | established in part (glass shown; mechanism untested) |
| E-03: hysteresis at 300 K in pristine Rh17S15 | established |
| E-05: the weak ferromagnetism is intrinsic | not established |
| F-01: reentrant superconductivity in pristine and Fe-doped samples | established in part |
| G-01: superconductivity likely mediated by spin fluctuations | established in part (magnetism nearby; mechanism untested) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Their chemical compositions were determined by energy-dispersive X-ray… | 1 | Supported | none | Medium |
| A-02 | the crystal structure of Rh17-xFexS15 is essentially retained upon Fe… | 1 | Partially Supported | Minor | High |
| A-03 | The results show a consistent doping level with EDX and homogeneous el… | 1 | Partially Supported | Minor | Medium |
| A-04 | The diffraction peaks of Rh17-xFexS15 (x = 0.67) are marginally shifte… | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | as Rh occupies four distinct crystallographic sites, the specific Rh s… | 1 | Supported | none | High |
| B-01 | conclusively identifies Rh17S15 as an enforced semimetal wherein the F… | 2 | Partially Supported | Minor | Medium |
| B-02 | The electronic specific heat coefficient is estimated to be γ = 35.2 m… | 1 | Partially Supported | Minor | High |
| B-03 | characterized by an enhanced Sommerfeld coefficient γ arising from the… | 3 | Partially Supported | Major | Medium |
| C-01 | The superconducting transition temperature (Tc), defined as the onset… | 1 | Partially Supported | Minor | Medium |
| C-02 | For x = 0.67, no superconductivity is observed down to 0.4 K. | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | With increasing Fe content (x), superconductivity is gradually suppres… | 2 | Partially Supported | Major | Medium |
| C-04 | revealing a clear-cut logarithmic increase in resistivity with decreas… | 2 | Partially Supported | Minor | Medium |
| C-05 | samples with x = 0.27, 0.34, and 0.67 display negative MR at low field… | 1 | Supported | none | High |
| C-06 | the Kondo screening becomes coherent, manifested by a renormalized Kon… | 3 | Partially Supported | Major | Medium |
| D-01 | The fitting yields γ = 113 mJ mol−1 K−2 for Rh17S15, consistent with p… | 1 | Supported | none | High |
| D-02 | γ reaches a maximum value of 312 mJ mol-1 K-2, nearly three times larg… | 2 | Partially Supported | Major | Medium |
| D-03 | At x = 0.67, m* is enhanced to 45 m0 | 2 | Partially Supported | Major | Medium |
| D-04 | γ reaches 312 mJ mol-1K-2, second only to the well-documented d-electr… | 3 | Partially Supported | Major | Medium |
| D-05 | This value is remarkably large among d-electron based materials and co… | 2 | Partially Supported | Minor | Low |
| D-06 | With increasing Fe content, this jump vanishes within the measured tem… | 1 | Supported | none | High |
| D-07 | As x increases, λe-p decreases gradually, mirroring the suppression tr… | 1 | Partially Supported | Minor | High |
| D-08 | Notably, it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well… | 2 | Partially Supported | Minor | Medium |
| E-01 | Notably, for x ≥ 0.27, the ZFC and FC branches bifurcate at a finite t… | 2 | Partially Supported | Minor | Medium |
| E-02 | leading to a spin glass ground state induced by the competing ferromag… | 2 | Partially Supported | Major | Medium |
| E-03 | A clear hysteresis loop is seen for Rh17S15 at 300 K, with Hc = 75 Oe… | 2 | Supported | none | Medium |
| E-04 | With increasing x, the room-temperature WFM gradually weakens and even… | 2 | Partially Supported | Minor | Medium |
| E-05 | This observation also confirms that the WFM in Rh17S15 is intrinsic ra… | 3 | Unsupported | Critical | High |
| E-06 | the pronounced Curie-Weiss-like increase in susceptibility with decrea… | 2 | Partially Supported | Minor | Medium |
| E-07 | This finding strongly supports the notion that the local magnetic mome… | 2 | Unsupported | Major | Medium |
| F-01 | under high pressures, however, we observe the reentrant superconductiv… | 2 | Partially Supported | Major | Medium |
| F-02 | Above 80 GPa, resistivity drops sharply and superconductivity reemerge… | 2 | Supported | none | Medium |
| F-03 | a structural transition as the origin of high-pressure superconducting… | 2 | Cannot Evaluate | Major | Low |
| F-04 | Between P1 and P2, the curves switch to insulating behavior, i.e., it… | 1 | Partially Supported | Minor | Medium |
| F-05 | At higher pressures, zero-resistance superconductivity is observed, wi… | 2 | Supported | none | Medium |
| F-06 | The bulk nature of the observed superconductivity for x = 0.67 was con… | 2 | Unsupported | Major | Medium |
| F-07 | This value is marginally higher than the weak-coupling Pauli paramagne… | 2 | Partially Supported | Minor | Medium |
| G-01 | suggest that the superconductivity in this system is likely mediated b… | 3 | Partially Supported | Major | High |
| G-02 | Rh17S15 possesses a highly symmetric cubic structure, disfavoring any… | 2 | Unsupported | Major | Medium |
| G-03 | Here we report the emergence of novel ferromagnetism in the d-electron… | 2 | Partially Supported | Minor | High |
| G-04 | paving a pathway to realizing topological-Kondo semimetals in d-electr… | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., Phys. Rev. B 111, L161113 (2025); arXiv:2502.12416v1 | full_text | confirmed |
| C-002 | Naren, Thamizhavel, Ramakrishnan, Effect of chemical substitution in Rh17S15, arXiv:1011.4746 | full_text | confirmed |
| C-003 | Nie et al., Phys. Rev. B 111, 174505 (2025); arXiv:2405.08633v1 | full_text | confirmed |
| C-004 | Kondo et al., Phys. Rev. Lett. 78, 3729 (1997) | abstract | confirmed |
| C-005 | Kim et al., Commun. Mater. 5, 17 (2024) | abstract | confirmed |
| C-006 | Feiner, Grilli, Di Castro, Phys. Rev. B 45, 10647 (1992) | abstract | confirmed |
| C-007 | Nakatsuji et al., Phys. Rev. Lett. 90, 137202 (2003) | abstract | confirmed |
| C-008 | Naren et al., Phys. Rev. Lett. 100, 026404 (2008) | abstract | confirmed |
| C-009 | Binder and Young, Rev. Mod. Phys. 58, 801 (1986) | metadata | unverified |
| C-010 | Mao, Xu, Bell, J. Geophys. Res. 91, 4673 (1986) | metadata | unverified |
| C-011 | Akahama and Kawamura, J. Appl. Phys. 100, 043516 (2006) | metadata | unverified |
| C-012 | Dudarev et al., Phys. Rev. B 57, 1505 (1998) | metadata | unverified |
| C-013 | McMillan, Phys. Rev. 167, 331 (1968) | metadata | unverified |

C-009 to C-013 are benchmarks named for checklist items (and C-009 for the remark on spin-glass phenomenology in E-01); no Critical or Major finding rests on them.

## Appendix C: Limits of this review

- The Supporting Information (Experimental Section, Figs. S1-S18, Notes) was not supplied and could not be reached; claims whose evidence is there (C-02, A-04, F-03, E-06, E-07) are Cannot Evaluate or limited accordingly, and several verdicts could change when it is read (notably the heat-capacity fit ranges, the XRD under pressure and the absolute M(H) loops).
- Values read from plots have the reading uncertainties given in `00_extraction.md`; the arXiv v1 of the paper and v1 of ref. [19] were reviewed, and the published versions may differ.
- References were opened at abstract level only, except [19], [45] and the uncited [C-002], which were read in full. Ref. [46] and [9] were read through bibliographic abstracts that do not list all comparison values.
- Statements marked as my recollection (typical Rh 4d U values, Fe metallic radius, spin-glass shift ranges, f-electron γ values) were not verified in this run and carry no weight in any verdict; Critical and Major findings rest on locations in the paper or on opened sources.
- The Phase 7 check was done by a separate sub-agent.
