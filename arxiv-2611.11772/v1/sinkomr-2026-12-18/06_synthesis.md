# Review of "Frustrated Magnetism from Dimerized S = 1/2 Co2+ in Rose-Phase Na2CoP2O7"

| | |
|---|---|
| Paper | arXiv:2611.11772v1 (9 Nov 2026), cond-mat.str-el; "Submitted to Physical Review Materials" |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no correction, expression of concern or retraction; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6); Phase 7 in a separate sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5), effort: high, as reported by the tool (see `run.json` and `07_verification.md`) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material (Laue pattern, Table S1, Fig. S2) is bound into the arXiv PDF and was read. Citation verification is partial: two cited works (Refs. [22] and [31]) were reached by bibliographic record only, and one other ([28]) at the level of the abstract.

## 1. Summary

The paper reports single-crystal magnetization, heat capacity and capacitance measurements on rose-phase Na2CoP2O7 and concludes that it is a strongly frustrated, short-range-correlated effective S = 1/2 Co2+ magnet with a magnetodielectric coupling that "closely follows" the magnetization. What holds: the sample behaves as an anisotropic antiferromagnet at low temperature, a Co2+ valence from XPS, an effective-doublet description at low temperature, a field-dependent suppression of the 2–3 K anomalies, and a small field-dependent capacitance (−0.12 % at 9 T). What does not: the data end at 2 K, which is within 0.2–1 K of the heat-capacity and susceptibility maxima, so short-range correlations cannot be told from an ordering transition at 2.2–3 K, and the 4 K scale quoted throughout is not the position of any maximum. Strong frustration is inferred from a Curie–Weiss temperature fitted at 100–300 K, where Co2+ crystal-field levels contribute, against that edge-of-range scale. The field-induced entropy decrease is read as frustration enhancement but is what polarization gives, and the magnetodielectric coupling is not separated from contact effects, and the claimed dominance of the off-diagonal channel is not shown: the paper's own Fig. S2c has a larger diagonal response. The single most important reason is that no measurement below 2 K or of the correlation length exists, while the paper's title and conclusions rest on the absence of order.

**In plain language.** The authors grew crystals of a cobalt compound and measured how it responds to magnetic fields, heat and electric fields down to 2 K. The magnetic response peaks at about 2.2–3 K, which they take as a sign that the magnetic moments are strongly correlated but not ordered, and therefore "frustrated". The measurements stop at 2 K, just where the peaks are, so they cannot say whether the moments order at slightly lower temperatures. The small change of the electrical response in a magnetic field is real in their data, but they do not rule out simple measurement effects. The compound may well be interesting, but these data do not yet show that it is frustrated.

## 2. What the paper establishes

- **Material and valence.** A Co2+ phosphate with a triclinic cell (a, b, c, α, β, γ given with uncertainties) was grown and oriented (A-01, A-02 in part); XPS shows Co2+ (A-05, Supported).
- **Anisotropic antiferromagnetic response at low temperature** (B-01, Supported): M(9 T, 2 K) = 3.12, 2.50 and 2.10 µB/Co for H∥a, H⊥a,c and H∥c (±0.05); χ(T) maxima at 2.4–3.0 K at 0.1 T with strongly orientation-dependent drops (30 %, 18 %, 5 %) below them; dM/dH anomalies at 1–2 T for H∥a and H∥c only (B-07, Supported).
- **A low-temperature effective doublet** (B-02, Supported): saturation moments of 2.1–3.1 µB correspond to g_eff = 4.2–6.2 for S = 1/2, and the entropy between 2 and 9.57 K is 84 % of R ln 2 (C-02, Supported).
- **Methods done well.** Three orientations and fields to 9 T; a lattice fit that contributes only 0.17 J mol-1 K-1 to the entropy used (C-01, Supported); the entropy limits (integration from 2 K without extrapolation, a lower bound) and the open origin of the 2.22 K anomaly are stated in the paper; the supplement shows measurements in two further dielectric configurations, which are what allow the off-diagonal claim to be tested.
- **Field effects** (C-04, Supported): field suppresses the χ and Cmag/T maxima and lowers ΔSmag; the Cmag/T curves cross at about 4 K.
- **The size of the capacitance change** (E-03, Supported): −0.118 ± 0.005 % at ±9 T for E∥c, H∥a.

## 3. Main problems

### 3.1 Critical

None. No headline claim was found not to stand in every form its evidence supports.

### 3.2 Major

#### I-1: Short-range correlations are not distinguished from the onset of order, and the 4 K scale is not a maximum (D-01, D-02)

All the evidence for short-range correlations is curve shape at the edge of the measured range. The heat-capacity maximum is at 2.2 K with three points below it (lowest 2.0 K); the χ(T) maxima at 0.1 T are at 3.0, 2.9 and 2.4 K and fall by 30 %, 18 % and 5 % within 1 K (Fig. 2d–f, Fig. 3a inset). The anisotropy of that fall (largest for the field along a, which the paper itself calls the easy axis in Sec. III.E) and the dM/dH minimum at zero field with peaks at 1–2 T (Fig. 2b; up and down sweeps separate near 1 T) are what an antiferromagnet with an easy axis gives; the paper's own statement that the 2.22 K anomaly's "microscopic origin remains to be clarified" is not compatible with excluding order. The "approximately 4 K" of the abstract is where Cmag/T curves cross (Fig. 3c) and the dielectric curves separate (Fig. 4b); it is not a maximum of χ or C (D-03 is Contradicted: the paper says the crossover "coincides" with the χ maximum, but the χ maxima are 1–1.5 K lower). The only precedent cited, [29], established short-range order by neutron diffraction. What stands: correlations grow below about 4 K and anomalies occur at 2.2–3.0 K. What would resolve it: χ and C below 1 K and a neutron or muon probe.

#### I-2: Frustration and its mechanism are inferred, not shown (D-05, D-07, F-01)

The ratio of |θCW| (21–46 K) to a "characteristic correlation temperature" is the only quantitative support for "strong frustration". θCW comes from 100–300 K, where excited crystal-field levels of Co2+ are populated (the paper attributes μeff to orbital contributions; the fitted Curie constants are 1.4–2.0 times those the low-temperature saturation moments imply; the orientation-averaged μeff is 5.87 µB, above the 5.20 µB of unquenched L = 3, S = 3/2). The correlation scale is the edge of the data (see I-1), and with the actual maxima the ratio is 7–19, while an ordering magnet, CaCoV2O7 [32], has |Θ|/TN = 6.5 with ferromagnetic dimers. No exchange constants, dimer-model fit or bond table are given, the supplied atomic coordinates do not reproduce the structure drawn (A-03: density 1.63 g cm-3, no CoO6 or PO4 polyhedra), and the statement that interdimer coupling on a triangular network is the origin is asserted (D-07). The conclusion that the compound is a "platform" for frustrated quantum magnetism (F-01) rests on these and on I-4. What would resolve it: θCW from a window below the crystal-field gap or a single-ion analysis, exchange constants from neutron spectroscopy or calculation, and a measurement below the ordering scale.

#### I-3: Reduced entropy under field is read as enhanced frustration (C-05)

Fig. 3d shows that less entropy is recovered between 2 K and T in field. A field of 4.5 T gives a Zeeman splitting of about 13 K for g_eff ≈ 4.2 and M = 1.7 of 2.1 µB for H∥c; polarization lowers the entropy of any doublet system and is the expected explanation. Enhanced frustration would show up as retained entropy or increased Cmag/T at low temperature, whereas Cmag/T falls with field below about 4 K (Fig. 3c). The cited precedent, [30], reports the same decrease in an ordered magnet and reads it as persistent fluctuations. What would resolve it: the entropy against magnetization compared with the independent-doublet expectation.

#### I-4: The magnetodielectric response does not "closely follow" the magnetization and its origin is untested (E-01, E-02, E-06)

For E∥c, H∥a, Δε(H) is non-monotonic (+0.015 % at 2–3 T, −0.118 % at 9 T), whereas M(H) is monotonic and its square is too; structure near 1–3 T coincides with dM/dH features and the plateau near 8–9 T with the saturation, but no overlay or M² scaling is shown (Fig. 4a against Fig. 2a,b). The effect is 0.1–0.35 % at 44 kHz with silver-epoxy contacts and no loss tangent, frequency dependence, geometry or contact check (Sec. II.C), so extrinsic magnetocapacitance is not excluded; the zero-field ε(T) has no anomaly. That the effect arises from short-range correlations and is "sizable" is not tested: the onset below about 4 K is also what a polarized paramagnet gives (speculation, stated as such in E-06), and [28] attributes a paramagnetic-regime magnetoelectric effect to magnetoelastic and piezoelectric coupling. What would resolve it: loss and frequency dependence, a second crystal, Δε against M² at several temperatures.

#### I-5: The dominance of the off-diagonal channel is not shown, and Fig. S2c points the other way (E-05)

The text compares E∥c with H∥a (−0.12 %) and with H∥c (−0.03 %) and calls the first "dominant off-diagonal". Fig. S2c (E∥H∥a, a diagonal configuration) reaches about −0.25 to −0.35 % at ±8–9 T (smoothed trace; the last points spike to −0.5 %), two to three times as large, though noisier (about 0.1 % peak to peak after smoothing), measured with E along a and at an unstated temperature; Fig. S2a (E∥a, H⊥a,c) reaches −0.1 to −0.15 %. What would resolve it: all configurations at one temperature in one table with noise levels.

## 4. Minor and cosmetic points

- A-01, A-02: "high-quality" is not quantified; no composition analysis or agreement factors (Rwp, GOF); the first reflection has a visible difference-curve excursion.
- A-04: the space group is printed "P1 (No. 1)" while Table S1 lists "2i" sites; the group of the published structure is probably P-1 (not verified); "exceptionally low-symmetry" would then not apply. A-03: Table S1 does not reproduce a structure (computed density 1.63 g cm-3).
- B-03: "θCW = −21.22(14) K" in the text and "−21.2(14) K" in Fig. 2c disagree on the size of the uncertainty; no window dependence or χ0 is shown.
- B-04, B-05, B-06: the 6.45 µB value (H∥a) lies at the free-ion limit; crystal masses are not given; "close to the expected spin-only saturation moment" is not defined for an effective S = 1/2.
- B-08, B-09, D-04, D-06: the "broad maximum" is sampled over 0.4–1 K on its low-temperature side; the 2.22 K anomaly is called broad, weak and additional in different places; easy-axis assignment for "short-range" correlations is not determinable from bulk data.
- C-03: the entropy below 2 K is not counted and could take the total to 100–117 % of R ln 2.
- D-03: Fig. 4b dashed line is labelled as the susceptibility maximum; Fig. 2 shows none at 4 K. D-08: an absent isolated-dimer response is not evidence for interdimer coupling, especially for ferromagnetic dimers.
- E-04, E-07, F-02: hysteresis cannot be judged from a single unlabelled trace; spin–orbit origin and low-symmetry statements are asserted.
- F-03 to F-06: the precedents [27], [28], [30], [32] are cited for statements that are broader than the sources (see section 6).
- Presentation: the text cites a nonexistent "Fig. S3"; Fig. 3b y-axis label lacks the −1 exponent; Fig. 3a inset runs to −3 J mol-1 K-1; Methods list three dielectric configurations while Fig. 4a shows E∥c, H∥c as well; no data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

Seven references were examined; the rest are background and their records were not checked (no identifiers).

- [29] Nair et al. (C-001, full text): Supports in part. The short-range order in γ-BaCo2(PO4)2 was established by neutron powder diffraction.
- [32] Murasaki et al. (C-002, full text, arXiv v1): Supports in part. The ferromagnetic-dimer description is there; no heat capacity and no broad maxima above TN are reported. Used in I-2 for |Θ|/TN = 6.5.
- [30] Yao and Li (C-003, full text): Supports in part. Field-decreased entropy is reported in an ordered magnet and read as fluctuations.
- [27] Saha et al. (C-004, full text, corrected in Phase 7): Supports in part. A dielectric anomaly near 155 K, tied to short-range correlations and lattice changes, and a very small 9 T/0 T capacitance difference there, in a magnet that orders at TN = 50 K; not an effect without order.
- [28] Xu et al. (C-005, abstract): Supports in part. A paramagnetic-regime magnetoelectric response above an ordering near 0.6 K, attributed to magnetoelastic and piezoelectric coupling.
- [22] Avdeev et al. (C-006): could not be read (record only). [31] Xu et al. (C-007): could not be read (record only).

## 7. Methods

Sample preparation and orientation are described in useful detail and the XPS assignment is sound; the refinement lacks agreement factors and the supplied structure table does not reproduce the structure. The magnetometry covers three orientations and fields to 9 T, but masses, χ0, fit-window dependence and orientation accuracy are missing and the fitted moments are at or above free-ion limits. In the heat capacity, the lattice subtraction is low-sensitivity and the entropy limits are stated honestly; the region below 2 K is missing. The dielectric measurement has no loss, frequency, geometry or contact controls, and some traces lack sweep direction or temperature. There is no data or code statement.

## 8. What would settle the open questions

1. Heat capacity, χ and a probe of the correlation length (neutron diffraction or muon spin relaxation) below 2 K, down to 0.1 K. This is the smallest set that would resolve I-1 and the frustration claim in I-2.
2. The CIF with Co–O and Co–Co distances and exchange paths, and an exchange model or neutron spectroscopy; θCW from a window below the crystal-field gap (I-2).
3. The entropy against magnetization compared with the independent-doublet expectation (I-3).
4. Δε against M(H) and M(H)² at several temperatures; loss tangent and several frequencies; a second crystal and electrode set; all configurations at one temperature in one table (I-4, I-5).
5. Sample masses, χ0, and window-dependent Curie–Weiss fits (B-03, B-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: corner-sharing Co2+ dimers form an approximately triangular network | not established (could not be checked; the supplied coordinates do not reproduce the structure) |
| B-01: dominant antiferromagnetic interactions and pronounced anisotropy | established |
| B-02: effective S = 1/2 Co2+ moments | established (at low temperature) |
| D-01: broad maxima suggest short-range correlations below approximately 4 K | established in part |
| D-05: large |θCW|/T* indicates strong magnetic frustration | established in part |
| E-01: magnetodielectric response closely follows the magnetization | established in part |
| E-02: coupling between magnetic and dielectric degrees of freedom | established in part |
| F-01: a platform for frustrated quantum magnetism and coupled functionalities | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | We report the growth of high-quality single crystals | 1 | Partially Supported | Minor | Medium |
| A-02 | the observed diffraction pattern can be successfully refined using the previously reported… | 1 | Partially Supported | Minor | Medium |
| A-03 | corner-sharing Co2+ dimers form an approximately triangular network | 1 | Cannot Evaluate | Minor | Low |
| A-04 | the crystal adopts the exceptionally low-symmetry space group P 1, resulting in… | 1 | Partially Supported | Minor | Medium |
| A-05 | These features indicate that cobalt is predominantly present in the divalent state | 1 | Supported | — | High |
| B-01 | Magnetic measurements reveal dominant antiferromagnetic interactions and pronounced anisotropy | 1 | Supported | — | Medium |
| B-02 | pronounced anisotropy among effective S = 1/2 Co2+ moments | 2 | Supported | — | Medium |
| B-03 | The resulting Curie–Weiss temperatures are θCW = −21.22(14) K, −39.4(3) K, and… | 1 | Partially Supported | Minor | Medium |
| B-04 | The corresponding effective magnetic moments are µeff = 6.45(1)µB , 5.15(2)µB ,… | 1 | Partially Supported | Minor | Medium |
| B-05 | the detectable orientation dependence of both θCW and µeff indicates an anisotropic… | 1 | Partially Supported | Minor | Medium |
| B-06 | approaches saturation near 9 T to 2 - 3 muB , close… | 1 | Partially Supported | Minor | Medium |
| B-07 | pronounced symmetric low-field anomalies are observed for H ∥ a and H… | 1 | Supported | — | Medium |
| B-08 | the susceptibility increases upon cooling and exhibits a broad maximum at low… | 1 | Partially Supported | Minor | Medium |
| B-09 | Such behavior is associated with antiferromagnetic short range correlations, which is further… | 2 | Partially Supported | Minor | Medium |
| C-01 | The high-temperature data between 30 and 200 K can be well fitted… | 1 | Supported | — | Medium |
| C-02 | At zero field, the recovered magnetic entropy reaches 4.848 J mol−1 K−1… | 1 | Supported | — | Medium |
| C-03 | The recovered entropy approaching R ln 2 suggests that the low-temperature magnetic… | 2 | Partially Supported | Minor | Medium |
| C-04 | Applied magnetic fields suppress these anomalies and reduce the recovered magnetic entropy | 1 | Supported | — | High |
| C-05 | suggesting further enhancement of frustration under field | 2 | Unsupported | Major | Medium |
| D-01 | Broad low-temperature maxima in the magnetic susceptibility and heat capacity suggest the… | 2 | Partially Supported | Major | Medium |
| D-02 | This broad feature therefore more likely reflects the development of short-range magnetic… | 2 | Unsupported | Major | Medium |
| D-03 | This crossover temperature coincides with the temperature at which the magnetic susceptibility… | 1 | Contradicted | Minor | High |
| D-04 | a weak heat-capacity anomaly near 2.22 K whose microscopic origin remains to… | 1 | Partially Supported | Minor | Medium |
| D-05 | The large separation between the absolute Curie–Weiss temperatures and the characteristic correlation… | 2 | Partially Supported | Major | Medium |
| D-06 | the susceptibility anomaly is strongest for H ∥ a, indicating that the… | 2 | Partially Supported | Minor | Medium |
| D-07 | Antiferromagnetic interdimer interactions on the nearly triangular network then provide a natural… | 2 | Unsupported | Major | Medium |
| D-08 | The absence of a clear isolated-dimer-like magnetic response suggests that the interdimer… | 2 | Unsupported | Minor | Medium |
| E-01 | A systematic magnetodielectric response closely follows the field dependence of the magnetization | 2 | Partially Supported | Major | Medium |
| E-02 | indicating coupling between magnetic and dielectric degrees of freedom | 2 | Partially Supported | Major | Medium |
| E-03 | the relative dielectric change initially increases with field, then decreases and becomes… | 1 | Supported | — | High |
| E-04 | The response is approximately symmetric with respect to field reversal, with no… | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | the response for a field applied along the a axis is much… | 2 | Partially Supported | Major | Medium |
| E-06 | These short-range magnetic correlations further induce a sizable magnetodielectric coupling | 2 | Unsupported | Major | Medium |
| E-07 | which may originate from the strong spin–orbit coupling of Co2+ | 2 | Unsupported | Minor | Medium |
| F-01 | These results establish rose-phase Na2 CoP2 O7 as a platform for exploring… | 2 | Partially Supported | Major | Medium |
| F-02 | The low lattice symmetry enables multiple inequivalent exchange pathways and anisotropic interactions… | 1 | Unsupported | Minor | Medium |
| F-03 | A similar short-range-correlated magnetic ground state, characterized by comparable susceptibility and heat-capacity… | 1 | Partially Supported | Minor | High |
| F-04 | Magnetodielectric effects in the absence of long-range magnetic order have also been… | 1 | Partially Supported | Minor | Medium |
| F-05 | Similar behavior has been reported in the field-induced quantum spin liquid candidates… | 1 | Partially Supported | Minor | Medium |
| F-06 | Broad maxima in both the magnetic susceptibility and heat capacity occur above… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nair et al., Phys. Rev. B 97, 134409 (2018), arXiv:1712.06208 [29] | full text | confirmed |
| C-002 | Murasaki et al., arXiv:2108.00715 (2021) [32] | full text | confirmed |
| C-003 | Yao and Li, Phys. Rev. B 101, 085120 (2020), arXiv:1908.09427 [30] | full text | confirmed |
| C-004 | Saha et al., Phys. Rev. B 107, 155105 (2023), arXiv:2107.00262 [27] | full text | corrected |
| C-005 | Xu et al., Adv. Electron. Mater. 11, 2400308 (2025) [28] | abstract | confirmed |
| C-006 | Avdeev et al., Inorg. Chem. 58, 16823 (2019) [22] | metadata | unverified |
| C-007 | Xu et al., Phys. Rev. B 108, 174432 (2023) [31] | metadata | unverified |

## Appendix C: Limits of this review

- References [22] (the structure on which the dimer description rests) and [31] could not be opened; the statements that depend on them (A-03, A-04, F-05 in part) are marked as such. [28] was read at abstract level (Crossref record); [32] only in its arXiv version v1.
- The raw data of the paper are not available; values were read off plots cropped at 300 dpi and carry the reading uncertainty stated with each. The magnetization, heat capacity and dielectric traces were not re-analysed.
- The calculations of the entropy bound, the moments and the structure-table geometry use values read from the figures (±0.05 J mol-1 K-2 for Cmag/T at 2 K) and the paper's tables; the power-law extrapolation below 2 K is an assumption, shown as a sweep over exponents.
- Statements about crystal-field effects of Co2+ rest on the paper's own text and on [32]; no further external source on crystal-field theory or on magnetocapacitance artefacts was opened (P-22, P-25 marked as judgement where no source was opened).
- Phase 7 was done by a separate agent; its log is `07_verification.md`.
