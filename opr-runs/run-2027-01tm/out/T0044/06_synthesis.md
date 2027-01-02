# Review of "Observation of Kondo Effect in Rhombohedral Graphene Superlattices"

| | |
|---|---|
| Paper | arXiv:2609.24734v1 |
| Notices on the paper | none found on arXiv or in the Crossref record; the publisher's page for doi:10.1103/vc5l-ts6m (listed by arXiv as Phys. Rev. Lett. 137, 176501) could not be opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport in one hexalayer rhombohedral graphene/hBN moiré device and reads the behaviour near two electrons per moiré cell as a Kondo effect. The measured anomaly is clear: resistance that rises and then falls with magnetic field, a Hall resistance that changes sign, and gate tunability. The Kondo reading is a viable hypothesis but is not demonstrated. The single most important reason: the claimed release of carriers when Kondo singlets break is not measured. The "jump" in Hall density is where the Hall coefficient crosses zero, and no Fermi-surface size is measured on either side. No finding is rated Critical: each headline claim stands at least in a narrower form. The supplement was not obtainable, so claims resting on it are not judged.

**In plain language.** The authors see unusual electrical behaviour in a stack of graphene layers twisted slightly against boron nitride. They explain it by electrons that pair up with small local magnets and are freed by a magnetic field or heat. The measurements fit parts of that story, but they do not show that the local magnets exist or that electrons are freed. Other explanations have not been ruled out by measurement.

## 2. What the paper establishes

- The moiré period and twist angle follow from the quoted filling density (A-01), and the integer-filling peaks have the usual reading (A-02).
- On the positive-D side there is a ν = 1 state with the C = 1 Středa slope (A-06), and anomalous Hall loops show broken time-reversal symmetry (A-07).
- Between about ν = 2.0 and 2.3 at D = −0.43 V/nm, Rxx has a maximum in field and Rxy changes sign (B-01). This is the main new observation, shown as maps and line cuts down to 30 mK.
- The field of the maximum falls roughly linearly as |D| grows, up to about 0.45 V/nm (D-02).
- The Rxx maximum cannot come from a two-carrier model with constant densities and mobilities, which gives only monotonic magnetoresistance (E-01).
- In narrower form: at ν ≈ 2.23–2.34 the resistance has a maximum near 8 K, falls roughly as T² below about 4 K and roughly logarithmically from 10 to 30 K (C-01).
- The temperature data span three decades with little scatter.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Release of carriers at breakdown is not shown (F-03, D-06, B-04)

The abstract says breakdown "liberates carriers previously bound to localized moments". The resistance does fall past its peak and Rxy does change sign, and the cited MoTe2/WSe2 experiment shows both at breakdown [C-002]. There, however, the Fermi surface shrinks from 1 + x to x, and in Kondo-lattice theory the screened state has the larger surface [C-001]. The paper's evidence on carrier number is nH = 1/(eRH) (Fig. 3d). RH passes smoothly through zero (Fig. 3c), so nH must diverge and change sign there; this is not a step in carrier number (D-06). At low field RH ≈ −60 kΩ/T corresponds to 1.0×10¹⁰ cm⁻², against a gate density of 2.0×10¹² cm⁻² at ν = 2.07, so this number is not a Fermi-surface count. ΔnH ≈ 2.5×10¹¹ cm⁻² is quoted without its definition. Rxx is about 13 kΩ at zero field, 25 kΩ at the peak and 11.5 kΩ at 2 T (Fig. 4a). The quantum oscillations offered as support are in the unavailable supplement (B-04).

The authors could reply that the abstract offers this as a consistent explanation, and that carriers freed from singlets become light and mobile, as in [C-002]. That makes the reading possible, not measured. **Resolved by:** Fermi-surface areas below and above Bc.

#### I-2: Kondo physics is consistent with the data but not demonstrated (F-01, F-02, D-01, E-02, E-03, D-10)

The case rests on resemblance: a field maximum, a Hall sign change and a resistance maximum in temperature. No model reproduces Rxx(B,T), and the positive low-field magnetoresistance and the low-temperature upturns are not derived from breakdown. Spin-polarized, intervalley-coherent and antiferromagnetic states are dismissed in a sentence each in the main text, with details deferred to Supplementary Note 6, which was not available (E-03). Competing spin-antiferromagnetic, spin-polarized and valley-polarized insulators that respond to field are reported at ν = 2 in hexalayer graphene/hBN at other twist angles [C-007]; the intervalley-coherent metal cited against is at 1 < ν < 2 [C-009]. No bidirectional sweeps near ν = 2 are shown to support "absence of magnetic hysteresis". The moiré-distant control is in the supplement. Hence "Kondo interaction can be tuned" shows tuning of the anomaly, not of a measured Kondo coupling.

The paper itself says low-field oscillations were not accessible and calls the observations "most consistent with the Kondo scenario"; that wording is closer to the evidence than "demonstrate". **Resolved by:** parallel- and perpendicular-field maps compared with each candidate, raw sweeps, the D>0 control, and an extracted Kondo scale against n and D.

#### I-3: Local moments and the two-band premise are assumed (F-05, A-03)

The f-electrons are a cartoon (Fig. 1b). The band calculation is in Supplementary Note 2, and the text says the moiré potential here is weaker than in earlier devices (p. 4). **Resolved by:** compressibility or entropy evidence of free moments near ν = 2, and the bands at the working D.

#### I-4: The heavy-fermion liquid holds over a narrow range (C-01, C-04, C-06)

A refit of the plotted points reproduces the quoted A for a window up to about 4.5 K. With the window stopped at 2 K the four values change from 250, 229, 197, 107 to 201, 164, 146, −75 Ω/K². At ν = 2.12 and 2.17 the resistance rises on cooling below 1–2 K, yet Fig. 2f gives A at ν = 2.174, and at 2.147, for which no curve is shown. At ν = 2.07, where the Hall analysis is done, R(T) is nowhere T² (Fig. 4d). The text does note that near ν = 2 the fit fails, but the abstract does not. The "orders of magnitude" comparison is in the supplement. **Resolved by:** R − R0 against T² with the window marked, and reference values with densities.

#### I-5: The Kondo insulating state is not shown (F-04)

Near ν = 2 the resistance rises by under 10 % on cooling and levels off below h/e². A Kondo insulator does not follow from this. **Resolved by:** gap or compressibility measurements.

## 4. Minor and cosmetic points

- **A-04** (Contradicted): With the D>0 arrow of Fig. 1a and an upper moiré interface, electrons at D>0 move toward the moiré, opposite to the moiré-distant label.
- **A-05** (Partially Supported): Anomalous Hall loops appear in both regimes; only the D>0 side shows a Středa-consistent Chern state.
- **B-02** (Partially Supported): No sign reversal above ν ≈ 2.3, but Rxx is not monotonic everywhere outside the window.
- **B-03** (Partially Supported): At the same D, Rxy at small positive field is positive in Fig. 2 and negative in Figs. 3 and 4. A sign reversal exists either way; Figs. 3–4 agree with the stated electron-to-hole direction. The sign convention should be stated (figure below).
- **B-05** (Cannot Evaluate): The in-plane data are only in the unavailable supplement.
- **B-06** (Partially Supported): Only order-of-magnitude agreement; with g_v = 9 from the cited work the out-of-plane Zeeman energy is about a quarter of kB·8 K.
- **C-02** (Partially Supported): There is a resistance maximum near 6–10 K; it is a crossover, and its identification as TK is an assumption.
- **C-03** (Cannot Evaluate): The main text shows data only to about 30 K.
- **C-05** (Partially Supported, cosmetic): A is the T² coefficient; the Kadowaki–Woods ratio is A/γ². The loose name is also used in [13].
- **C-07** (Partially Supported): Rxx approaches h/2e² within 0.6 % at the two coldest points at one filling; no plateau in temperature, density or field is shown.
- **C-08** (Unsupported): One near-h/2e² value is not evidence of helical edges; the paper itself says more evidence is needed.
- **D-03** (Unsupported): The mechanism is asserted by analogy, and Bc does not keep decreasing: it rises again below ν ≈ 2.06.
- **D-04** (Unsupported): No temperature dependence or gap is shown beyond −0.45 V/nm, so a Mott insulator does not follow.
- **D-05** (Unsupported): β ≈ 2 is not a signature of non-Drude physics. RH from anti-symmetrized data is even in B, so a smooth RH(B) begins as a + bB²; a two-carrier Drude model also does. The YbB12 work cited used β = 3/2 and read it as a strange-metal signature [C-004].
- **D-07** (Unsupported): A saturating Rxy(T) does not by itself identify localized moments or exclude other anomalous or multi-carrier contributions.
- **D-08** (Unsupported): The attribution is not tested and sits uneasily with the exclusion of skew scattering in the previous sentence.
- **D-09** (Unsupported): No magnetization or sharp feature is shown; the curves evolve smoothly.
- **E-04** (Partially Supported): The cited calculation is for a different layer number and twist angle.
- **F-06** (Cannot Evaluate): No exhaustive literature search was made.
- **F-07** (Partially Supported): The data are a useful new observation; insight into a Kondo effect depends on establishing it.
- Zero-field Rxx at ν = 2.12 and 30 mK is 13.4 kΩ in Fig. 2c and 12.1 kΩ in Fig. 2e.
- One device; contact geometry, excitation and noise are not stated in the main text.

![Fig. 2d and Fig. 4b side by side](figures/hall_sign.png)

*What to look at: the sign of the low-field peak at B > 0, positive on the left (Fig. 2d) and negative on the right (Fig. 4b). From Figs. 2d and 4b of Liao et al., arXiv:2609.24734v1; cropped and placed side by side.*

## 6. References

Supporting in part: [10] (Fermi-volume physics, not release of carriers), [11] and [13] (breakdown signatures in another material, with Fermi-surface or nonlocal data this paper lacks), [56], [57], [58] (close but different states or systems), [78], [79] (same functional form, other exponents), [81], [82], [34]. Not supporting the use found: [75] for a U/W-driven Mott insulator. Not readable: [80]. Preprint versions were read throughout.

## 7. Methods

- **Sound:** twist angle from full filling; standard symmetrization; temperature coverage; the Středa check on the D>0 side.
- **Gaps:** probe geometry and excitation unstated; D sign and Hall sign conventions inconsistent; fit windows and parameters missing; nH read through a zero of RH; alternatives argued rather than measured; no data statement.

## 8. What would settle the open questions

1. Fermi-surface areas (oscillation frequencies) below and above Bc, against gate density. **Resolves I-1.**
2. An independent sign of local moments and a gap or compressibility measurement near ν = 2.
3. B∥ and B⊥ maps and raw bidirectional sweeps, compared with each isospin-ordered state.
4. The D>0 control at ν ≈ 2.07 in the main text.
5. The Hall sign and D sign conventions; the 10 % difference between data sets.
6. T² fits with windows and residuals; Hall fits with competing forms.
7. Gate dependence of Rxx and nonlocal data for the h/2e² value.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Kondo interactions demonstrated | established in part (compatible anomalies only) |
| B-01: non-monotonic MR and Hall anomaly | established |
| C-01: log rise then T², heavy fermion liquid | established in part |
| F-02: explained by Kondo-singlet breakdown | established in part |
| F-03: breakdown liberates carriers | established in part (resistance fall and sign change; release not measured) |
| D-01: Kondo interaction tuned by n and D | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | twist angle and moiré period | 1 | Supported | none | High |
| A-02 | resistance peaks at ν = 1, 2, 4 | 1 | Supported | none | Medium |
| A-03 | flat band overlapping a dispersive band | 2 | Cannot Evaluate | Major | High |
| A-04 | direction of D and proximity to the moiré interface | 1 | Contradicted | Minor | High |
| A-05 | Chern insulators in both regimes | 2 | Partially Supported | Minor | High |
| A-06 | C = 1 from the Landau fan | 2 | Supported | none | Medium |
| A-07 | broken time-reversal symmetry | 2 | Supported | none | Medium |
| B-01 | non-monotonic MR and Hall anomaly, 2 < ν < 2.3 | 2 | Supported | none | High |
| B-02 | monotonic and no reversal outside the window | 1 | Partially Supported | Minor | High |
| B-03 | carrier type changes from electrons to holes | 2 | Partially Supported | Minor | High |
| B-04 | quantum oscillations after the transition | 2 | Cannot Evaluate | Major | High |
| B-05 | in-plane critical field ten times larger | 2 | Cannot Evaluate | Minor | High |
| B-06 | Zeeman energy comparable to kB TK | 2 | Partially Supported | Minor | Medium |
| C-01 | logarithmic rise then T² fall | 2 | Partially Supported | Major | High |
| C-02 | transition at TK ≈ 8 K | 2 | Partially Supported | Minor | High |
| C-03 | log T up to 180 K | 2 | Cannot Evaluate | Minor | High |
| C-04 | T² coefficient up to 250 Ω/K² | 2 | Partially Supported | Major | High |
| C-05 | A called the Kadowaki–Woods coefficient | 1 | Partially Supported | Cosmetic | Medium |
| C-06 | A far larger than in other regions | 2 | Cannot Evaluate | Major | High |
| C-07 | quantized plateau at h/2e² | 3 | Partially Supported | Minor | High |
| C-08 | possible topological insulator | 3 | Unsupported | Minor | High |
| D-01 | Kondo interaction tuned by n and D | 3 | Partially Supported | Major | High |
| D-02 | Bc falls roughly linearly with |D| | 2 | Supported | none | Medium |
| D-03 | reason for Bc(ν) | 2 | Unsupported | Minor | High |
| D-04 | Mott insulator beyond −0.45 V/nm | 3 | Unsupported | Minor | High |
| D-05 | β ≈ 2 indicates non-Drude physics | 3 | Unsupported | Minor | High |
| D-06 | abrupt jump in Hall density at Bc | 3 | Unsupported | Major | High |
| D-07 | low-field Rxy(T) rules out skew scattering | 2 | Unsupported | Minor | Medium |
| D-08 | high-field sign change from asymmetric scattering | 2 | Unsupported | Minor | Medium |
| D-09 | meta-magnetic transition near 4 K | 3 | Unsupported | Minor | High |
| D-10 | no anomaly on the moiré-distant side | 2 | Cannot Evaluate | Major | High |
| E-01 | multi-band models cannot fit | 1 | Supported | none | High |
| E-02 | valley-polarized ferromagnet ruled out | 2 | Cannot Evaluate | Major | High |
| E-03 | no symmetry-broken scenario accounts for the data | 3 | Cannot Evaluate | Major | Medium |
| E-04 | Hartree–Fock favours a spin-polarized state | 2 | Partially Supported | Minor | High |
| F-01 | Kondo interactions demonstrated | 3 | Partially Supported | Major | High |
| F-02 | behaviours explained by Kondo breakdown | 3 | Partially Supported | Major | High |
| F-03 | breakdown liberates carriers | 3 | Partially Supported | Major | Medium |
| F-04 | emergence of a Kondo insulating state | 3 | Unsupported | Major | High |
| F-05 | Wannier orbitals act as local moments | 3 | Unsupported | Major | Medium |
| F-06 | earlier evidence elusive | 1 | Cannot Evaluate | Minor | Medium |
| F-07 | insight into moiré Kondo physics | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Coleman, Heavy Fermions and the Kondo Lattice: a 21st Century Perspective (2015) | full_text | confirmed |
| C-002 | W. Zhao et al., Gate-tunable heavy fermions in a moiré Kondo lattice, Nature 616, 61 (2023) | full_text | confirmed |
| C-003 | Z. Han et al., Topological Kondo insulator in MoTe2/WSe2 moiré bilayers, Nat. Phys. 22, 396 (2026) | full_text | corrected |
| C-004 | Z. Xiang et al., Hall Anomaly, Quantum Oscillations and Possible Lifshitz Transitions in Kondo Insulator YbB12, Phys. Rev. X 12, 021050 (2022) | full_text | confirmed |
| C-005 | I. M. Hayes et al., Superconductivity and quantum criticality linked by the Hall effect in a strange metal, Nat. Phys. 17, 58 (2021) | full_text | confirmed |
| C-006 | M. Čulo et al., Putative Hall response of the strange metal component in FeSe1-xSx, Phys. Rev. Res. 3, 023069 (2021) | metadata | unverified |
| C-007 | J. Zheng et al., Switchable Chern Insulators and Competing Quantum Phases in Rhombohedral Graphene Moiré Superlattices, Phys. Rev. Lett. 135, 136302 (2025) | full_text | confirmed |
| C-008 | C. Li et al., Stacking-orientation and twist-angle control on integer and fractional Chern insulators in moiré rhombohedral graphene (2025) | full_text | confirmed |
| C-009 | J. Xie et al., Unconventional Orbital Magnetism in Graphene-based Fractional Chern Insulators (2025) | full_text | confirmed |
| C-010 | S. Nair et al., Hall effect in heavy fermion metals, Adv. Phys. 61, 583 (2012) | full_text | confirmed |
| C-011 | S. Kitagawa et al., Metamagnetic Behavior and Kondo Breakdown in Heavy-Fermion CeFePO, Phys. Rev. Lett. 107, 277002 (2011) | full_text | confirmed |
| C-012 | S. Burdin, A. Georges, D. R. Grempel, Coherence Scale of the Kondo Lattice, Phys. Rev. Lett. 85, 1048 (2000) | full_text | confirmed |
| C-013 | L. Zhang et al., Heavy-Fermion Phase Diagram in Magic-Angle Twisted Trilayer Graphene, Phys. Rev. Lett. 137, 046301 (2026) | full_text | confirmed |
| C-014 | A. C. Jacko, J. O. Fjærestad, B. J. Powell, A unified explanation of the Kadowaki-Woods ratio in strongly correlated metals, Nat. Phys. 5, 422 (2009) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (Notes 1–6, Figs. S5–S15) was not available: arXiv has no ancillary files and the publisher's pages returned HTTP 403. Nine claims are Cannot Evaluate, and several findings could be answered by it.
- The published version was not opened; it may differ from v1.
- [80] (C-006) was not opened; only the note that the paper cites it rests on it. No Contradicted verdict or Critical severity does.
- Cited sources were read as preprints, by targeted keyword search and not end to end. "Not found" statements about them are limited to that search.
- Numbers marked as from vector coordinates reproduce the drawn figures, not the raw data.
- No search for other literature on Kondo effects in rhombohedral graphene was made (F-06).
