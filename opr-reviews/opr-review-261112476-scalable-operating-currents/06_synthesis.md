# Review of "Scalable operating currents in amorphous W–N/FePt superconducting rectifiers"

| | |
|---|---|
| Paper | arXiv:2611.12476, v1 (9 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports field-free superconducting diodes made of sputtered W–N films (18, 24, 28 nm) capped with 48-nm stripe-domain FePt. After an in-plane field sets the FePt magnetization, the bridges show diode efficiencies of about 75–80% at 3 K, maximal for magnetization perpendicular to the current and suppressed for parallel. The window between the two critical currents grows about fivefold with thickness. The core transport results hold: the asymmetry, its reversal with the magnetization (on the 28-nm device), its angular dependence (all three), the efficiencies at the stated criterion, and the thickness and temperature trends. The main weaknesses are in scope and reporting. Polarity reversal and temperature behaviour are generalised in the conclusions to all three bilayers but shown for one (E-09, F-03). The efficiency rests on an Ic criterion extrapolated below the plotted noise floor (E-06). The "amorphous" label of the title is not shown in this paper (A-02).

**In plain language.** The authors made tiny superconducting wires on top of a magnetic film. Current flows without resistance much more easily in one direction than the other, and which direction is easy depends on how the magnet was set. The basic effect is convincingly shown, and thicker wires carry more current while keeping the same one-way behaviour. Some of the broader statements, for instance that all three devices flip direction when the magnet is reversed, are shown for only one device.

## 2. What the paper establishes

- **A field-free diode effect of magnetic origin** (E-01–E-04, G-03). In W–N(28)/FePt at 3 K, one polarity shows gradual dissipation from ≈0.25 mA while the other stays nearly dissipationless to ≈1.8 mA (Fig. 5). Reversing the magnetization on the same bridge mirrors the curves, and magnetization along the current makes them nearly symmetric. Because the reversal happens with the geometry unchanged, a geometric origin is excluded. A bare W–N(28) bridge does not rectify (Fig. 4).
- **Angular dependence in all three bilayers** (E-05). η rises from ≈0 at θ = 0° to a plateau of ≈75–80% for θ ≈ 70–100° (Fig. 6), with error bars.
- **The efficiency and current values** (E-06, E-07, E-08, F-01). At the stated 2 µV criterion, the thresholds recompute to η = 75%, 81%, 76% and windows of 0.30, 0.85 and 1.55 mA. Every value quoted in the abstract, the text and Fig. 6 agrees.
- **Thickness scaling at constant efficiency over 18–28 nm** (G-05), and **temperature tuning at constant η with falling η\*** for W–N(28)/FePt (F-02).
- **Superconducting parameters** (C-01–C-05). Tc, Hc2(0), ξ(0), D and the depairing currents all recompute from the stated formulas and Table 1. The depairing formula matches Clem–Kogan (C-005), and the films lie approximately within its regime.
- **Methods done well.** The paper uses pulsed four-terminal I–V and states the Ic criterion and the extrapolation procedure, applied to both polarities. It has a single-layer control of the same geometry, tests the field range in which edge ratchets appear in [8], checks thickness by STEM, and quotes uncertainties for ρN and Hc2(0). The mechanism is stated cautiously, with the explicit caveat that transport cannot fix the vortex distribution (G-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Reversal of polarity is generalised to all three bilayers but shown for one (E-09).** Sec. 4 opens with "Across the three W–N thicknesses investigated" and then states that the response is "reversed upon reversal of the remanent magnetization". The abstract makes the same statement. Fig. 5 shows θ = 270° and θ = 180° only for W–N(28)/FePt. Fig. 6 covers θ = 0–110/120° for all three and contains no reversed-magnetization data. The maximum near 90° and the suppression at 0° are shown for all three. For W–N(18)/FePt, whose transition is broadened (Fig. 3(b)), reversal cannot simply be assumed. *Resolve:* I–V curves at θ = 270° (and 180°) for the 18- and 24-nm bilayers.

## 4. Minor and cosmetic points

- **Efficiency depends on an extrapolated criterion** (E-06; Methods Topic 1). The log–log data begin at ≈3–5 µV, but Ic^low is extrapolated to 2 µV, and the noise floor is not stated. At a 5 µV criterion, η for W–N(18)/FePt would be ≈70–75%. The near order-of-magnitude threshold ratio is robust.
- **Temperature behaviour is said to hold "across the three bilayers"** but is shown only for W–N(28)/FePt (F-03: Cannot Evaluate).
- **The thickness trend is attributed to cross section and Tc suppression** (F-04: Partially Supported). On the paper's own depairing scaling, these two factors give about ×2 (×1.56 from cross section, ×1.2 from Tc), against a fivefold rise. Ic^high grows from ≈23% to ≈56% of a Tc-corrected depairing scale; this is the reviewer's estimate, using single-layer ρN and D.
- **"Amorphous" W–N is not shown** (A-02, G-08: Cannot Evaluate). The paper gives no diffraction. Only the abstract of [20] could be read, and it speaks of "coexistence of amorphous nitrides". The same group's [21] reports nanocrystalline or mixed phases for neighbouring N2 fractions (C-002).
- **The single-layer symmetry is shown for W–N(28) only** (D-02, D-03: Partially Supported). The W–N(18) self-field Ic is missing from Table 1, and the control did not go through the in-plane preparation protocol.
- **Unshown data:** the M(H) loops of the other bilayers (B-03) and the second-microbridge reproducibility data (G-06) are both Cannot Evaluate.
- **The mechanism of the jump at Ic\*** (LO instability or heating) is left open, untested (F-05: Unsupported as a testable statement).
- **Field at the sample:** the residual field of the electromagnet after the 0.5 T preparation is not stated (Topic 2). Fig. 4 bounds its effect.
- **Pulse duty cycle and thermometry** are not stated (Topic 7).
- Ic^high for W–N(28)/FePt (1.8 mA) exceeds the single-layer self-field Ic (1.55 mA) despite a lower Tc. This is called "comparable" (E-08) and not discussed.
- The ratio Ic^high/Ic^low for W–N(24)/FePt is ≈9.5, slightly outside the stated "7–9" (E-06).

## 6. References

- [14] and [15] (C-003, C-004, full text) contain the quoted stray-field values (≈160–180 mT plateaus, 280 and 365 mT at the edges) and the edge-entry picture. They describe Mo2N/FePt and NbN/FePt, as the paper says. Verdict: Supports in part.
- [26] Clem–Kogan (C-005, full text) gives the 0.74 coefficient (from Eq. 31) and the (1 − t²)^3/2 approximation. Verdict: Supports.
- [8] Porrati et al. (C-006, abstract) shows an edge ratchet peaking at 16 mT, which validates the 0–28 mT control range. Verdict: Supports.
- [20] Hofer et al. (C-001, abstract only; the full text host was refused by the session's network proxy) supports Tc near 5 K. It does not settle "amorphous" for the 15% N2 recipe. Verdict: Could not access.
- Also opened: [21] (C-002, full text), [2] (C-007, abstract), [6] (C-008, abstract), [18] (C-009, abstract) and [25] (C-010, full text).
- All 25 references with identifiers match their records (scripts/verify_citations.py), and none carries a notice. [24] and [27] have no identifier and were not checked.

## 7. Methods

1. **Ic criterion:** disclosed, but it sits below the plotted noise floor, so η is criterion-sensitive by a few percent.
2. **Field preparation:** sound design. The residual field is unstated but bounded by Fig. 4.
3. **Replication:** one bridge shown per sample, and one film per thickness, so thickness is confounded with the deposition run.
4. **Coverage:** reversal and temperature tests were done on one of three bilayers.
5. **Depairing scale:** sound for the single layers, absent for the bilayers.
6. **Film structure:** thickness was checked by STEM; structure and composition were not measured.
7. **Thermometry and heating:** pulsed measurement is appropriate, but the duty cycle is unstated.

## 8. What would settle the open questions

1. I–V curves at θ = 270° and 180° for W–N(18)/FePt and W–N(24)/FePt (E-09, the Major finding; this alone would resolve it).
2. η at two or three voltage criteria inside the measured range, with the noise floor stated (E-06).
3. Temperature dependence of Ic^high, Ic^low and η for the 18- and 24-nm bilayers (F-03).
4. Ic and η for every bridge measured (G-06), and the single-layer I–V for the 18 and 24 nm films (D-02).
5. A bilayer-specific depairing estimate and Ic^high/Idep against thickness (F-04).
6. Diffraction on a W–N film from the same run (A-02).
7. A critical vortex-velocity analysis and a pulse-length test at Ic\* (F-05).

No Critical finding needs resolving.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: all-sputtered at room temperature | established |
| A-02: amorphous W–N | not established (Cannot Evaluate: no structural data; cited source not readable in full) |
| C-05: bilayer Tc ≈ 4.1–4.3 K | established |
| E-01: configuration I thresholds 0.25 / 1.8 mA | established |
| E-02: polarity reverses with magnetization (W–N(28)) | established |
| E-03: near symmetry for M antiparallel to I | established |
| E-04: magnetic origin of the nonreciprocity | established |
| E-05: similar angular dependence in all three | established |
| E-06: η ≈ 75–80% | established (at the stated, extrapolated 2 µV criterion) |
| E-07: windows 0.30 → 1.55 mA with thickness | established |
| E-09: reversal and angular control across all three thicknesses | established in part (reversal shown for one device) |
| F-02: η constant, η\* 25 → 7% with temperature | established (W–N(28)/FePt) |
| G-01: consistent with stray-field-controlled vortex entry | established (as "consistent with") |
| G-03: high-efficiency, field-free SDE | established |
| G-05: scalable operating currents via thickness | established (18–28 nm) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All-sputtered at room temperature | 1 | Supported | none | High |
| A-02 | W–N films amorphous | 1 | Cannot Evaluate | Minor | Low |
| A-03 | STEM thicknesses, flat interfaces | 1 | Supported | none | Medium |
| A-04 | Sub-100-nm edge modulation | 1 | Supported | none | High |
| B-01 | Ms ≈ 1100 emu cm⁻³, Hc ≈ 15 mT | 1 | Supported | none | Medium |
| B-02 | MFM stripes along preparation direction | 1 | Supported | none | Medium |
| B-03 | Similar loops for other bilayers | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Single-layer Tc 4.7–4.8 K | 1 | Supported | none | High |
| C-02 | ρN values | 1 | Supported | none | Medium |
| C-03 | Hc2(0), ξ(0), D | 1 | Supported | none | High |
| C-04 | Depairing currents | 1 | Supported | none | High |
| C-05 | Bilayer Tc 4.1–4.3 K | 1 | Supported | none | High |
| C-06 | Tc suppression consistent with proximity | 1 | Supported | none | Medium |
| D-01 | Ic^sf 35–37% of Idep | 1 | Supported | none | High |
| D-02 | Symmetric single-layer I–V | 1 | Partially Supported | Minor | High |
| D-03 | Edge ratchet below resolution | 2 | Partially Supported | Minor | Medium |
| E-01 | Configuration I thresholds | 2 | Supported | none | High |
| E-02 | Polarity reversal (W–N(28)) | 2 | Supported | none | High |
| E-03 | Near symmetry at θ = 180° | 2 | Supported | none | High |
| E-04 | Magnetic origin | 2 | Supported | none | High |
| E-05 | Similar angular dependence | 2 | Supported | none | High |
| E-06 | η ≈ 75–80%, ratio 7–9 | 2 | Supported | none | Medium |
| E-07 | Thresholds and windows vs thickness | 2 | Supported | none | High |
| E-08 | Ic^high comparable to single-layer Ic | 1 | Supported | none | High |
| E-09 | Reversal and angular control in all three | 2 | Partially Supported | Major | Medium |
| F-01 | Ic*, ΔI_S–D, ΔI_S–N at 3 K | 1 | Supported | none | High |
| F-02 | η constant, η* falls (W–N(28)) | 2 | Supported | none | High |
| F-03 | Temperature behaviour in all three | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | Trend reflects cross section and Tc | 2 | Partially Supported | Minor | Medium |
| F-05 | LO or thermal origin of Ic* | 1 | Unsupported | Minor | Medium |
| F-06 | Output voltage tunable by length | 1 | Supported | none | Medium |
| G-01 | Consistent with stray-field vortex entry | 2 | Supported | none | Medium |
| G-02 | Simulated stray-field scale | 1 | Supported | none | High |
| G-03 | High-efficiency field-free SDE | 2 | Supported | none | Medium |
| G-04 | No intentional geometric asymmetry | 1 | Supported | none | High |
| G-05 | Scalable currents via thickness | 2 | Supported | none | Medium |
| G-06 | Reproducibility over ≥2 bridges | 1 | Cannot Evaluate | Minor | Medium |
| G-07 | Complementary tuning means | 2 | Supported | none | High |
| G-08 | W–N chosen as amorphous, weak pinning | 1 | Cannot Evaluate | Minor | Low |

Counts: 29 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 5 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hofer et al., Mater. Adv. 4, 150 (2023) [20] | abstract | confirmed |
| C-002 | Hofer & Haberkorn, Thin Solid Films 685, 117 (2019) [21] | full_text | confirmed |
| C-003 | Cruz et al., arXiv:2610.16972 (2026) [14] | full_text | confirmed |
| C-004 | Zapata et al., arXiv:2610.30556 (2026) [15] | full_text | confirmed |
| C-005 | Clem & Kogan, Phys. Rev. B 86, 174521 (2012) [26] | full_text | confirmed |
| C-006 | Porrati et al., Small Methods 9, e01430 (2025) [8] | abstract | confirmed |
| C-007 | Nadeem, Fuhrer & Wang, Nat. Rev. Phys. 5, 558 (2023) [2] | abstract | confirmed |
| C-008 | Hou et al., Phys. Rev. Lett. 131, 027001 (2023) [6] | abstract | confirmed |
| C-009 | Álvarez et al., J. Phys. D 48, 405003 (2015) [18] | abstract | confirmed |
| C-010 | Buzdin, Rev. Mod. Phys. 77, 935 (2005) [25] | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists. Data the text calls "not shown" were unavailable: the single-layer curves for 18 and 24 nm, the other bilayers' M(H) loops, the temperature data for the 18- and 24-nm bilayers, and the second-bridge data.
- The full text of [20] (pubs.rsc.org) was refused by the session's network proxy, so only its abstract was read. [8] was read only as an abstract (the Wiley PDF returned an HTML page and PMC was refused). [24] and [27] were not checked.
- Values read from figures (thresholds, η, Tc) are estimates from 100–250 dpi renderings of the PDF.
- The Tc-corrected depairing scale used under F-04 is the reviewer's own estimate, not a value from the paper.
- The whole run used a single agent: no sub-agent tool was available in this session.
