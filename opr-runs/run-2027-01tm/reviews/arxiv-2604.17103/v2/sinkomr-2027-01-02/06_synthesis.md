# Review of "Experimental Signatures of Topological Transport in Polycrystalline FeSi Thin Films"

| | |
|---|---|
| Paper | arXiv:2604.17103v2 (the PDF title reads "… in Weyl semimetal candidate FeSi") |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in a 65 nm polycrystalline FeSi film made by reacting Fe with Si, and concludes that FeSi is a Weyl semimetal. The measurement of a hysteretic anomalous Hall signal whose sheet conductance stays near 14 µS per square from 1.7 to 200 K stands, and so does a low-temperature conduction channel far more conductive than the bulk. The Weyl conclusion does not. The main reason is that the in-plane anisotropic magnetoresistance has the opposite sign to a chiral anomaly: resistivity is higher, not lower, with field along the current. In addition, the quoted Weyl-point separation of 0.36 omits a length in the formula, and a constant Hall conductance measured beside a changing parallel bulk conductance does not identify an intrinsic mechanism.

**In plain language.** The authors made a thin film of iron silicide and saw an unusual voltage across it even without a magnetic field. That observation looks solid. The paper says it shows an exotic kind of electronic state, but one of its own tests comes out the opposite way from what that state predicts, and one of its key numbers is computed with a missing quantity. A magnetic skin on the film is a more ordinary possibility that has not been ruled out.

## 2. What the paper establishes

- A B20 FeSi film forms on Si(100) by this route, with about 1% α-Fe seen by CEMS (F-05, and A-02 in narrowed form).
- The film resistivity saturates near 8.6 mΩ·cm at 1.7 K, about 10⁴ below a crystal, and its low-temperature form is reproduced by the quoted fit (B-03, B-04, B-01).
- Magnetoresistance changes sign with temperature; a positive anomalous Hall signal spans three decades up to room temperature with a hysteresis that weakens on warming (C-01, C-02, C-04, C-07).
- The anomalous sheet Hall conductance is 13–16 µS per square below 200 K (D-01), recomputed here from the film's ρ_xx and ρ_xy, and it agrees between the three excitation currents as plotted (D-02).
- In-plane fields give an even signal with sin φ cos φ and an odd one with cos φ dependence (E-02). The current density is far below the quoted switching threshold (E-06).
- Raw Hall and magnetoresistance isotherms are shown (Fig. S5), which let the extraction be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The anisotropy has the wrong sign for a chiral anomaly, so the Weyl-semimetal conclusion is not supported (E-03, F-01)

In Fig. 4a, ρ at 0.8 T is about 6.748 mΩ·cm with B along the current (φ = 0°) and 6.741 mΩ·cm with B across it (90°); Fig. 4b shows the same offset of about 6 µΩ·cm. A chiral anomaly raises conductance for B ∥ I, so ρ∥ < ρ⊥ (Nandy et al., arXiv:1705.09308, C-004). The negative magnetoresistance is also present with B across the current, and looks closer to linear than to B². The planar Hall sign cannot rescue the assignment: it depends on lead polarity and rotation sense, which are not stated, whereas ρ_xx does not. Part of the offset (about 3 µΩ·cm) is already present at zero field; measured from each curve's own zero the sign is the same. Equal PHE and AMR amplitudes shifted by 45° follow from any in-plane resistivity anisotropy, including that of a ferromagnetic layer. With this, and the AHE argument of I-3, nothing offered establishes Weyl nodes; the film also shows activated transport (36 and 66 meV), and ARPES on crystals finds no topological Fermi arcs near E_F (C-007).

![Crops of Fig. 4a and 4b](figures/fig4ab.png)

*What to look at: the φ = 90° data (B across the current) lie lowest. From Fig. 4 of Mantovan et al., arXiv:2604.17103v2; cropped.*

**Would resolve it:** confirm the φ zero; then measure Δρ against B up to several tesla for B ∥ I and B ⊥ I.

#### I-2: The Weyl-point separation 0.36 is dimensionally incomplete (F-02)

For a 3D Weyl semimetal σ_xy = (e²/h)·Δk/2π with σ_xy in S/m (Burkov and Balents, arXiv:1105.5138, C-011). The paper inserts the sheet value: 14 µS / 38.7 µS = 0.36. Restoring the thickness (derivation): Δk/2π = σ_sheet/((e²/h)·d) = 5.6×10⁻³ nm⁻¹ for d = 65 nm, or 0.0025 of 2π/a with a ≈ 0.447 nm, about 145 times smaller. It scales as 1/d, so the answer depends on which layer carries the signal, which is unknown. A value of 0.36 in units of 2π/a would need a Hall-active layer one lattice constant thick behaving as a 3D Weyl semimetal, which the paper does not propose. Even the corrected number presumes Weyl nodes at E_F (I-1), which p. 9 itself leaves open. The follow-on statement k₊ = −k₋/3 (F-03) has no derivation.

### 3.2 Major

#### I-3: The mechanism of the anomalous Hall effect is not identified (D-03, F-04)

σ_xx in Fig. 3d is the total film conductance, and its variation is mostly the thermally activated bulk added in parallel (Fig. 2a). If a Hall-active layer of constant sheet Hall conductance σ_H sits beside a bulk with no anomalous Hall response, then σ_xy = σ_H and ρ_xy ≈ σ_H/G² follow for any microscopic origin of σ_H. The data are compatible with an intrinsic surface AHE (also argued for crystals in arXiv:2609.28418, later than this paper), but do not show it "unequivocally". The Berry phase predicted by Kübler et al. is a different quantity (C-002), and priority for a Berry-phase surface AHE in FeSi is not shown (C-001).

#### I-4: The scaling is neither universal nor proof of surface conduction (D-04, D-05)

Read from Fig. 3b, crystal points of one dataset imply sheet conductances from about 2 to 135 µS against 14 µS for the line; some amorphous points are further off (the paper sets aside the silicon-poor compositions, but the figure does not say which points those are). Signs differ between crystals and this film (pp. 4–5) but magnitudes are plotted. The sheet conversion is proportional to an assumed thickness. The FeSi film data, this one and the MBE ones, do agree within a factor of a few. Surface or interface conduction at low T is indicated by the resistivity, not by the scaling, and above about 100 K the bulk dominates.

![Crop of Fig. 3b](figures/fig3b.png)

*What to look at: black triangles (crystals) above the dashed line at 10–20 Ω/sq and below it near 6×10³ Ω/sq. From Fig. 3b of Mantovan et al., arXiv:2604.17103v2; cropped.*

#### I-5: The magnetisation comparison does not exclude a magnetic origin (C-06)

The Hall loop is hysteretic at zero field, which needs broken time-reversal symmetry. The M loop it is compared with was taken with field in the plane, not along the normal, and would be insensitive to a thin perpendicular-anisotropy layer of the kind reported for FeSi films (arXiv:2104.12438, C-001) and surface ferromagnetism is also reported on crystals (arXiv:2402.14006, C-010).

#### I-6: The temperature and resistivity of the 5 mA in-plane data are not secured (E-07, E-05)

At a nominal 10 K, the anomalous ρ_xy is about 102 µΩ·cm at 1 µA and 44 at 5 mA, with half the coercivity (Fig. S4a): both match the film near 40 K, which suggests self-heating (hypothesis). Fig. 4, labelled 43 K and 5 mA, has ρ_xx = 6.76 mΩ·cm, whereas Fig. 2a gives about 4.5 at 43 K and reaches 6.76 only near 15–20 K. Heating would lower ρ, so this second discrepancy has another cause. Fig. 3d itself places the 43 K planar-Hall point at 4.5 mΩ·cm. A different mounting in the second cryostat could explain it, but the paper does not say so. The anomalous Hall conductance is not affected (D-02). The planar-Hall power law uses the Fig. 2a resistivity and rests on two points below 80 K (three with 85 K).

![Crop of Fig. S4a](figures/figS4a.png)

*What to look at: the green 5 mA loop saturates at less than half the 1 µA loop. From Fig. S4a of Mantovan et al., arXiv:2604.17103v2; cropped.*

**Would resolve it:** ρ_xx and ρ_xy against current at fixed bath temperature, and ρ(T) measured on the same device in both cryostats.

## 4. Minor and cosmetic points

- "Perfect stoichiometry" is not shown by CEMS (A-01); an XRD peak near 43° is marked "?" and not discussed (A-02).
- Fe droplets are unlikely but were excluded by an in-plane M loop (A-03).
- [23] is cited as polycrystalline films on p. 3 and used as single crystals in Fig. 3 (B-02).
- The two-channel fit is about 20% low at 300 K (B-05); CI peaks at 1.26 where equal channels would give 1.41 (B-06); crystallite control holds near 300 K, less at 100 K (B-07); [26] does not appear to report surface conduction (B-08).
- The ordinary Hall sign change is near 8 K at 1 T and above 35 K at 12 T (C-03); the M coercivity versus T is not shown (C-05).
- The LHE origin is not separated from tilt or heating (D-06); AMR is shown at one temperature (E-01); amplitude differences do not add to the symmetry argument (E-04).
- Presentation: "S·sq" axis units; (ρ_xx+ρ_xy)² for ρ_xx²+ρ_xy²; the arXiv listing abstract prints "14 S/sq." for µS/sq and carries a different title; "[17b]" in the Fig. 2 caption has no entry; [30]'s DOI was not found.

## 6. References

Used appropriately in part: Ohtsuka et al. [7] (surface conduction and data; it points to ferromagnetism), Nagaosa et al. [9], Changdar et al. [17]. Not supporting the use made: Nandy et al. [14] (opposite sign to the data), Kübler et al. [18] (different quantity). Could not be read: [22], [23], [25], and for the statement concerned [26] (preprint only).

## 7. Methods

Sound: several independent structural probes; stated geometry; raw isotherms shown; standard even/odd decomposition of in-plane signals. Gaps: one film with no device count; no channel separation; magnetisation in one geometry; no tilt or temperature check at 5 mA; almost no uncertainties; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (1–3):

1. Confirm the φ reference, then Δρ(B) for B ∥ I and B ⊥ I to several tesla.
2. A thickness series of the sheet Hall and sheet longitudinal conductance, to find where the signal lives.
3. Evidence for nodes near E_F in these films, or withdraw the Weyl-separation estimate.
4. Out-of-plane magnetisation or XMCD/MOKE against the Hall loop.
5. Current and temperature series with on-chip thermometry; same-device ρ(T) in both cryostats.
6. Signed, tabulated literature data with thicknesses for Fig. 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: σ_AHE ≈ 14 µS/sq, T-independent below 200 K | established |
| D-03: unequivocally intrinsic, Berry-curvature AHE | established in part |
| D-04: universal ρ_xy ∝ ρ_xx² | established in part |
| D-05: surface-dominated transport | established in part |
| E-03: PHE and AMR are the chiral anomaly | contradicted |
| F-01: FeSi is a Weyl semimetal | contradicted |
| F-02: Weyl-point separation 0.36 | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Perfect stoichiometry from CEMS | 1 | Partially Supported | Minor | High |
| A-02 | Only ~1% Fe impurity | 1 | Partially Supported | Minor | High |
| A-03 | Fe droplets excluded | 1 | Partially Supported | Minor | Medium |
| B-01 | 300 K resistivity agrees | 1 | Supported |  | Medium |
| B-02 | Gap agrees with [23] films | 1 | Contradicted | Minor | High |
| B-03 | 10^4 below crystal at 1.7 K | 1 | Supported |  | High |
| B-04 | Low-T power-law fit | 1 | Supported |  | High |
| B-05 | Two-channel fit, full range | 1 | Partially Supported | Minor | High |
| B-06 | CI maximum marks equality at 43 K | 2 | Unsupported | Minor | High |
| B-07 | Crystallites control above 100 K | 2 | Partially Supported | Minor | Medium |
| B-08 | Surface conductivity per [26] | 1 | Partially Supported | Cosmetic | Medium |
| C-01 | MR sign changes | 1 | Supported |  | High |
| C-02 | Positive AHE, three decades | 2 | Supported |  | High |
| C-03 | OHE negative over 20 K | 1 | Partially Supported | Minor | High |
| C-04 | Hall coercivity falls | 1 | Supported |  | Medium |
| C-05 | M coercivity vs T | 1 | Cannot Evaluate | Minor | High |
| C-06 | AHE unrelated to any moment | 3 | Unsupported | Major | High |
| C-07 | ρxy ∝ ρxx² in this film | 2 | Supported |  | High |
| D-01 | σAHE ≈14 µS/sq below 200 K | 2 | Supported |  | High |
| D-02 | σAHE independent of current | 1 | Supported |  | Medium |
| D-03 | Unequivocally intrinsic AHE | 3 | Partially Supported | Major | High |
| D-04 | Universal ρxy ∝ ρxx² | 3 | Partially Supported | Major | High |
| D-05 | Surface-dominated transport | 2 | Partially Supported | Major | High |
| D-06 | LHE and AHE differ in origin | 2 | Unsupported | Minor | Medium |
| E-01 | Anisotropic negative MR | 2 | Partially Supported | Minor | High |
| E-02 | PHE and LHE angle forms | 1 | Supported |  | High |
| E-03 | PHE/AMR are chiral anomaly | 3 | Contradicted | Critical | High |
| E-04 | PHE and LHE differ in nature | 2 | Partially Supported | Minor | Medium |
| E-05 | σPHE ∝ σxx^(-2/3) | 3 | Unsupported | Major | High |
| E-06 | Current below switching level | 1 | Supported |  | High |
| E-07 | Fig. 4 taken at 43 K | 1 | Unsupported | Major | Medium |
| F-01 | FeSi is a Weyl semimetal | 3 | Contradicted | Critical | Medium |
| F-02 | Weyl separation 0.36 | 3 | Contradicted | Critical | High |
| F-03 | k+ = -k-/3 | 3 | Unsupported | Minor | High |
| F-04 | First demonstration of Berry phase | 3 | Unsupported | Major | High |
| F-05 | FeSi synthesis on Si | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Ohtsuka et al., Emergence of spin-orbit coupled ferromagnetic surface state derived from Zak phase in a nonmagnetic insulator FeSi, Sci. Adv. 7, eabj0498 (2021) | full_text | confirmed |
| C-002 | J. Kubler, B. Yan, C. Felser, Non-vanishing Berry phase in chiral insulators, EPL 104, 30001 (2013) | full_text | confirmed |
| C-003 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-004 | S. Nandy, G. Sharma, A. Taraphder, S. Tewari, Chiral anomaly as the origin of the planar Hall effect in Weyl semimetals, Phys. Rev. Lett. 119, 176804 (2017) | full_text | confirmed |
| C-005 | Y. Fang et al., Evidence for a conducting surface ground state in high-quality single crystalline FeSi, PNAS 115, 8558 (2018) | full_text | confirmed |
| C-006 | P. Sinha, N. A. Porter, C. H. Marrows, Strain-induced effects on the magnetic and electronic properties of epitaxial Fe1-xCoxSi thin films, Phys. Rev. B 89, 134426 (2014) | full_text | confirmed |
| C-007 | S. Changdar et al., Electronic structure studies of FeSi: A chiral topological system, Phys. Rev. B 101, 235105 (2020) | full_text | confirmed |
| C-008 | T. Hori et al., A Noble-Metal-Free Spintronic System with Proximity-Enhanced Ferromagnetic Topological Surface State of FeSi above Room Temperature, Adv. Mater. 35, 2206801 (2023) | metadata | unverified |
| C-009 | A. E. Petrova et al., Magnetoresistance of a bulk sample of FeSi, JETP Lett. 120, 837 (2024) | full_text | confirmed |
| C-010 | K. E. Avers et al., Disordered 2D ferromagnetism at the surface of FeSi, arXiv:2402.14006 (2024) | full_text | corrected |
| C-011 | A. A. Burkov, L. Balents, Weyl semimetal in a topological insulator multilayer, arXiv:1105.5138 (2011) | full_text | confirmed |
| C-012 | V. V. Glushkov et al., Spin-polaron transport and magnetic phase diagram of iron monosilicide, JETP 99, 394 (2004) | metadata | unverified |
| C-013 | Y.-C. Pan et al., Intrinsic anomalous Hall effect in the surface conduction regime of non-magnetic narrow-gap insulator FeSi, arXiv:2609.28418 (2026) | full_text | confirmed |
| C-014 | N. A. Porter, G. L. Creeth, C. H. Marrows, Magnetoresistance in polycrystalline and epitaxial Fe1-xCoxSi thin films, Phys. Rev. B 86, 064423 (2012) | metadata | unverified |
| C-015 | S. Paschen et al., Low-temperature transport, thermodynamic, and optical properties of FeSi, Phys. Rev. B 56, 12916 (1997) | metadata | unverified |

## Appendix C: Limits of this review

- [22], [23], [25], [8], [13], [29], [32] were not opened (publisher refusals, login pages or hosts blocked by this session's network settings). The negative AHE of crystals and the Fig. 3 literature values are therefore taken as the paper states them.
- All outside sources were read as arXiv preprints, not published versions.
- Values read from plots carry the uncertainties stated where used; no raw data were available.
- The sign convention of φ is taken from Figs. 1c, S1e and S4. The Hall-lead polarity and rotation sense are not stated in the paper.
- No human has checked this review.
