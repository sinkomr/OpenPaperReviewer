# Review of "Asymmetric magnetoresistance in 3d-5d based La0.67Ca0.33MnO3/SrIrO3 bilayer: The role of unidirectional anisotropy"

| | |
|---|---|
| Paper | arXiv:2609.27642, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetisation, resistivity and magnetoresistance (MR) of one bilayer, about 5 nm La0.67Ca0.33MnO3 (LCMO) on about 5 nm SrIrO3 (SIO) on SrTiO3. It concludes that SIO orders magnetically near 42 K, couples antiferromagnetically to Mn, and that the resulting interfacial pinning makes the low-field positive MR unequal for the two field signs. The measured curves do show a positive-to-negative MR crossover below about 100 K and a difference between field signs below about 50 K. The interpretation is not established. The main reason is that the difference is an odd-in-field signal that persists to 40-50 kOe and was not separated from Hall voltage or drift, and there is no single-layer or substrate control for any interface attribution.

**In plain language.** A very thin two-layer oxide film conducts slightly differently when a magnet points up or down. The authors explain this by magnetism at the boundary between the layers. The difference between field directions could come from the way the measurement was made, which was not ruled out, and the layers were never measured separately.

## 2. What the paper establishes

- A film stack on SrTiO3 with no strong secondary phase along the growth direction and a smooth surface (A-08; A-01 and A-02 in part).
- A magnetic onset near 240 K, a ferromagnetic loop, a broad ZFC maximum near 40 K with ZFC-FC splitting (B-01, B-03, B-08).
- A resistivity maximum near 220 K and a small slope change near 47 K (C-01, C-02).
- Negative, symmetric MR at high temperature, about 62 % at 200 K and 50 kOe, close to H^1.8 at 300 K (D-01, D-02, D-04).
- A low-field positive MR turning negative at 5-100 K, symmetric at 100 K (D-06, D-07). The plotted curves are dense and, on refitting, reproduce the quoted exponents and peak values.

## 3. Main problems

### 3.1 Critical

#### I-1: The field-sign asymmetry is not shown to be magnetoresistance, and the pinning mechanism is not shown (E-05, D-08)

Marker positions taken from the vector graphics of Fig. 4 give an odd part [ΔR(+H) - ΔR(-H)]/2R(0) of about -0.4, -0.4, -0.6, -0.2 and -0.2 % at 10 kOe for 5, 10, 20, 40 and 50 K, largest about -1.1 % (20 K, 30 kOe), still -0.4 to -0.9 % at 40-50 kOe for 5-40 K, and zero within about 0.1 % at 100 K and above. Its size matches half the difference between the two peak heights in Fig. 5b. Longitudinal resistivity is even under reversal of field and magnetisation together [C-001], so an odd term needs Hall pickup at misaligned contacts, drift, or a magnetic state that does not reverse with the field. The last is the authors' pinning proposal, and in their favour the curves at 100 K and above, measured the same way, are even; but neither Hall pickup nor drift is excluded at low temperature. The paper reports no symmetrisation, contact exchange or sweep order. Separately, no unidirectional anisotropy is measured: the MR was taken after zero-field cooling, no loop shift is shown (the signature of exchange bias [C-002]), and the peak fields are nearly equal for both signs at 10-20 K where the height difference is largest. The title's mechanism is therefore a conjecture (E-05, Critical); the asymmetry itself stands only as a difference in the recorded four-probe resistance (D-08, Major). **Would resolve:** contact-exchange and ±field-cooled R(H), split into even and odd parts, with the M(H) loop shift.

#### I-2: SIO ordering and Mn-Ir coupling are not demonstrated (B-04, B-09)

The evidence is one M(T) curve pair of the whole chip in emu and one 5 K loop. SQUID does not resolve layers, and no single LCMO, single SIO or substrate measurement is shown. A broad ZFC maximum and ZFC-FC splitting arise from domain pinning in a ferromagnet, and substrate impurities can give low-temperature upturns [C-005] and substrate surfaces can be ferromagnetic [C-010]. The cited film study found order below about 20 K, not 42 K [C-007]. Antiparallel Ir-Mn moments are reported for related interfaces [C-006], so the picture is plausible, but nothing here is sensitive to it. **Would resolve:** Ir and Mn L-edge XMCD against temperature and field, plus the three controls.

#### I-3: The interface origin of the MR and the role of SIO ordering are asserted (E-02, E-03)

No measurement isolates the interface. Positive low-temperature MR in perpendicular field is known in La1-xCaxMnO3 films with no heavy metal, from anisotropic MR as the magnetisation rotates out of plane [C-003]; an estimate with an assumed Ms of 400-600 emu/cm³ gives 4πMs = 5-7.5 kOe, comparable to the observed peak fields (6.5-10.5 kOe). The asymmetry is already clear at 50 K, above the 42 K anomaly (though below the 55 K where the paper says ZFC-FC splitting sets in), with no data between 50 and 100 K, so its onset cannot be timed. **Would resolve:** the same MR protocol, with field rotation, on an LCMO film without SIO, and finer temperature steps.

### 3.2 Major

#### I-4: Extrinsic magnetic sources are not excluded, and the slow 5 K rise is unassigned (E-04, B-07)

XRD, AFM and SEM of the film are not sensitive to trace magnetic impurities; SrTiO3 substrate surfaces can carry ferromagnetism that XRD and EDX do not reveal [C-010]. The substrate correction is a linear high-field slope, which cannot remove a paramagnetic term. The slow part of the 5 K loop (about 4 × 10⁻⁵ emu) is far more than a small Ir moment [C-006] can supply, and nothing separates Mn, Ir and substrate contributions. **Would resolve:** M(H, T) of a processed bare substrate and of a single LCMO film.

#### I-5: No spin texture is observed (E-01)

The DM-stabilised chiral texture rests on a schematic; no Hall analysis, imaging or scattering is given.

## 4. Minor and cosmetic points

- Strain signs are reversed: with the paper's constants LCMO is in about 1 % tension and SIO in about 1 % compression (A-05, Contradicted).
- XRD features 1 and 2 are used both as two LCMO Bragg peaks and as thickness fringes; the "fringe" thickness of 10.7 nm is attributed to a 5 nm layer (A-03, A-04).
- (110) growth is drawn, not measured (A-06); a 10 nm film cannot be measured on an image with a 5 µm bar (A-07); epitaxy and purity rest on θ-2θ (A-01, A-02).
- χ⁻¹ above 240 K implies θ of order -700 K and a moment far above that expected, so it does not show Curie-Weiss behaviour (B-02).
- M at 200 K is about 82 % saturated at 2.5 kOe (B-05). The Fig. 2b upper inset holding the coercive fields is absent (B-06). The Arrott axis reads 10⁻⁸ where 10⁸ is meant.
- ρ0 = 7.5 mΩ cm from Eq. 2 exceeds the measured 5 mΩ cm at 5 K (C-04); 250-300 K is too narrow to identify a power law (C-05).
- n(T) shows no feature at 47 K (D-05); at 5 K the peak fields are 8.5 and 6.45 kOe, off the T^-0.2 trend (D-09).
- The 47 K resistive anomaly is linked to SrIrO3 ordering only by a nearby temperature, with no control film (C-03); no abstract or conclusion statement rests on it.
- "Intriguing" negative MR above Tc is given no reason (D-03, cosmetic).
- The ~150 K ordering value comes from superlattices, not a film (F-02). UMR is a current-odd nonlinear effect [C-009], not tested here (E-06). No tuning is demonstrated (F-03).
- References: per its record, [32] starts at page 914 [C-012]; [9] has a published erratum (record only, not read) [C-011]; [16] title is garbled.

## 5. Concerns raised at intake

None; standard review.

## 6. References

[34] supports its use (it grew on STO(111), unmentioned). [26] and [35] support in part: weak order in SrIrO3, at about 20 K in a 40 nm film and near 140 K in superlattices. [37] supports what UMR is but not its extension to these data. Other references were checked at most by bibliographic record; [1-8], [10-17], [19-23], [29-31], [46], [47] were not checked.

## 7. Methods

Sound: standard growth, several characterisation tools, dense MR curves over 5-300 K with both field signs, fit ranges mostly given. Gaps: no Hall separation or sweep protocol; magnetometry without measured substrate background or volume normalisation; no control films; out-of-plane XRD only; one sample, no uncertainties, no data statement.

## 8. What would settle the open questions

1. Even and odd parts of R(H) with contact exchange and both sweep directions (smallest set for I-1, with 2).
2. ±field-cooled R(H) and M(H) loop shift.
3. LCMO-only, SIO-only and bare-substrate controls (with 4, resolves I-2 and I-3).
4. Ir and Mn XMCD against temperature and field.
5. Field-angle dependence of the low-field MR.
6. Reflectivity, reciprocal-space map and STEM.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: SIO orders near 42 K | not established |
| B-09: Mn-Ir antiferromagnetic coupling | not established |
| D-01: negative MR at high temperature | established |
| D-06: positive-to-negative crossover | established |
| D-08: low-temperature asymmetry | established in part |
| E-02: interface spin scattering explains the MR | not established |
| E-03: asymmetry implies role of SIO ordering | not established |
| E-05: interfacial pinning causes the asymmetry | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial bilayer | 1 | Partially Supported | Minor | Medium |
| A-02 | No impurity phases | 1 | Partially Supported | Minor | High |
| A-03 | Lattice parameters close to bulk | 1 | Unsupported | Minor | Medium |
| A-04 | Thickness from fringes | 1 | Unsupported | Minor | High |
| A-05 | Strain signs | 1 | Contradicted | Minor | High |
| A-06 | (110) growth | 1 | Unsupported | Minor | High |
| A-07 | FE-SEM thickness | 1 | Unsupported | Minor | High |
| A-08 | Surface roughness | 1 | Supported | none | Medium |
| B-01 | FM onset near 240 K | 1 | Supported | none | High |
| B-02 | Curie-like paramagnet | 1 | Unsupported | Minor | Medium |
| B-03 | ZFC peak and bifurcation | 1 | Supported | none | High |
| B-04 | SrIrO3 ordering at 42 K | 2 | Unsupported | Critical | Medium |
| B-05 | Saturation field at 200 K | 1 | Partially Supported | Minor | High |
| B-06 | Coercive fields | 1 | Cannot Evaluate | Minor | High |
| B-07 | Slow rise at 5 K | 2 | Unsupported | Major | Medium |
| B-08 | Ferromagnetic exchange dominates | 1 | Supported | none | Medium |
| B-09 | Mn-Ir antiferromagnetic coupling | 2 | Unsupported | Critical | Medium |
| C-01 | Metal-insulator transition | 1 | Supported | none | High |
| C-02 | 47 K anomaly | 1 | Supported | none | Medium |
| C-03 | 47 K anomaly from SIO ordering | 2 | Unsupported | Minor | Medium |
| C-04 | Metallic-regime fit | 1 | Partially Supported | Minor | High |
| C-05 | Insulating-regime power law | 1 | Partially Supported | Minor | Medium |
| D-01 | Negative MR at high temperature | 1 | Supported | none | High |
| D-02 | H^1.8 at 300 K | 1 | Supported | none | High |
| D-03 | Negative PM-state MR 'intriguing' | 1 | Unsupported | Cosmetic | Medium |
| D-04 | About 60 % maximum MR | 1 | Supported | none | High |
| D-05 | Three regions in n(T) | 1 | Partially Supported | Minor | Medium |
| D-06 | Positive-to-negative crossover | 2 | Supported | none | High |
| D-07 | Symmetry at 100 K | 1 | Supported | none | High |
| D-08 | Low-temperature asymmetry | 2 | Partially Supported | Major | Medium |
| D-09 | Peak field and power law | 1 | Partially Supported | Minor | High |
| D-10 | MR slope change at saturation | 1 | Supported | none | Medium |
| E-01 | DM-stabilised chiral texture | 2 | Unsupported | Major | High |
| E-02 | Spin scattering as origin of MR | 2 | Unsupported | Critical | Medium |
| E-03 | Asymmetry implies role of SIO ordering | 2 | Unsupported | Critical | High |
| E-04 | Extrinsic phases unlikely | 2 | Unsupported | Major | Medium |
| E-05 | Interfacial pinning causes asymmetry | 3 | Unsupported | Critical | High |
| E-06 | Analogy to unidirectional MR | 2 | Unsupported | Minor | High |
| F-01 | Reference [34] shows only negative MR | 1 | Supported | none | Medium |
| F-02 | Ordering up to 150 K in SIO | 1 | Partially Supported | Minor | Medium |
| F-03 | Demonstrated tuning of resistance | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Badura et al., Even-in-magnetic-field part of transverse resistivity as a probe of magnetic transitions, arXiv:2311.14498 (2023) | full_text | corrected |
| C-002 | M. Kiwi, Exchange bias theory, J. Magn. Magn. Mater. 234, 584 (2001) | full_text | confirmed |
| C-003 | B. I. Belevtsev et al., Transport and magnetic anisotropy in CMR thin film La1-xCaxMnO3 (x ≃ 1/3) induced by a film-substrate interaction, arXiv:cond-mat/0103493 (2001) | full_text | confirmed |
| C-004 | M. A. Garcia et al., Sources of experimental errors in the observation of nanoscale magnetism, arXiv:0811.1127 (2008) | full_text | confirmed |
| C-005 | J. Matsuno et al., Engineering a Spin-Orbital Magnetic Insulator by Tailoring Superlattices, Phys. Rev. Lett. 114, 247209 (2015) | full_text | confirmed |
| C-006 | L. Bergmann et al., Growth-sequence-dependent interface magnetism of SrIrO3 - La0.7Sr0.3MnO3 bilayers, arXiv:2001.02083 (2020) | full_text | confirmed |
| C-007 | R. Chaurasia et al., Low-temperature ferromagnetism in perovskite SrIrO3 films, Phys. Rev. B 103, 064418 (2021) | full_text | confirmed |
| C-008 | P. Roy et al., Escalated Phase Separation Driven Enhanced Magnetoresistance in Manganite/Iridate Epitaxial Heterostructures, Adv. Phys. Res. 3, 2300087 (2023) | full_text | confirmed |
| C-009 | C. O. Avci et al., Origins of the unidirectional spin Hall magnetoresistance in metallic bilayers, Phys. Rev. Lett. 121, 087207 (2018) | full_text | confirmed |
| C-010 | D. A. Crandles, B. DesRoches, F. S. Razavi, A search for defect related ferromagnetism in SrTiO3, arXiv:1008.0299 (2010) | full_text | corrected |
| C-011 | J. Yin et al., Erratum: Chiral magnetoresistance in Pt/Co/Pt zigzag wires, Appl. Phys. Lett. 112, 249901 (2018) | metadata | unverified |
| C-012 | H. Y. Hwang et al., Lattice effects on the magnetoresistance in doped LaMnO3, Phys. Rev. Lett. 75, 914 (1995) | metadata | unverified |

## Appendix C: Limits of this review

No raw data were available; the odd-part analysis uses marker positions from the figure, with precision of about 0.1 % of R(0), and assumes each curve is plotted as measured. Contact geometry and sweep protocol are unknown, so Hall pickup is a candidate and not a finding. Several of the paper's references were not opened, and three hosts holding sources (www3.aps.anl.gov, nucssp.rmki.kfki.hu, europepmc.org) were blocked by the network. The two reference-list remarks citing C-011 and C-012 rest on bibliographic records only. Statements marked "recalled" (manganite behaviour above Tc, activated transport, magnet remanence, oxygen in magnetometers) are unverified and no Critical or Major severity rests on them; assumed values (Ms, the Mn moment, a Curie constant) are stated where used. Nature of the XRD shoulders was judged from the printed figure.
