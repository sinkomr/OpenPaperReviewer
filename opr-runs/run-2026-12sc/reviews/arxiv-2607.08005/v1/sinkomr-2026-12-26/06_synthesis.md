# Review of "Observation of giant nonvolatile magneto-thermal switching in superconductor-ferromagnet hybrids"

| | |
|---|---|
| Paper | arXiv:2607.08005v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds 0.7–12.3 vol% Fe particles to Pb by accumulative roll bonding and measures thermal conductivity κ at 2.0 K through a 0 → 1500 → 0 Oe field cycle. The central observation holds: every Fe-containing specimen keeps a raised κ at zero field after the cycle, the plain-Pb specimen does not, and one 8.7 vol% specimen gives a nonvolatile switching ratio of about 720%, above the published Pb–Sn best of about 300%. The explanation does not hold as written. The normal-state κ of that specimen is 3.1 times that of the plain Pb, whereas Maxwell's formula for isolated spherical particles at 8.7 vol% gives 1.29 times even if they conducted perfectly. So the large ratio cannot be credited to the conductivity of Fe, and the record value rests on one specimen whose normal-state κ is unexplained. The role of ferromagnetism is also not separated from that of particles as such.

**In plain language.** A thermal switch that stays "on" after the magnet is turned off was made by mixing iron powder into lead. The effect is visible in the data and large. Why the best sample is so good is not yet explained, and it has been made and measured only once, as far as the paper says.

## 2. What the paper establishes

- Plain processed Pb switches between about 4.2 and 11.8 W/(K m) with no remanent difference (B-01, B-04), consistent with published 3N-Pb (B-02).
- Adding Fe particles, even 0.7 vol%, leaves κ above its initial value after the field cycle (B-05).
- The measured ratio of about 720% at 8.7 vol% follows from the plotted data (C-01, as a single-specimen result) and is more than twice the published Pb–Sn best (C-03) and the volatile ratio of 3N-Pb (C-05).
- Zero-field-cooled magnetization shows full screening below 7.2 K, and field cooling leaves large positive moments that set in at Tc (D-01, D-02).
- Background statements that stand: A-04, D-04, E-01, E-05, E-07.

Done well: raw up- and down-sweep κ(H) points are shown for all six specimens, a plain-Pb null is included, and the derived ratios and nonvolatility factors recompute from the plots.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The thermal-conductivity changes are not explained by Fe conduction and phonon scattering (B-06, B-07, C-08, C-09)

κ at 1500 Oe reads 11.8, 22.6, 22.1, 16.8, 36.7 and 24.3 W/(K m) for 0, 0.7, 3.6, 6.2, 8.7 and 12.3 vol% (Fig. 4). The paper attributes the increase to the higher κ of Fe. The Maxwell (Maxwell–Garnett) result for isolated spheres, Eq. (13) of Kiradjiev et al. (arXiv:1812.11696), in the infinite-particle-conductivity limit is κ_eff/κ_m = (1+2f)/(1−f) (calculation): 12.1 W/(K m) at f = 0.007 against 22.6 measured, and 15.2 at f = 0.087 against 36.7.

Assumptions and sensitivity: isolated, compact particles (Fig. 3) and identical Pb matrices; this is a dilute-limit result, not a rigorous bound for clustered or percolating particles. Elongated particles aligned with the heat flow would need a depolarizing factor near 0.045 at 8.7 vol% and 0.008 at 0.7 vol% to reach the data; the 10 K moments suggest about 0.17 at 8.7 vol% (field direction not stated, so this is indicative). Interfacial resistance would lower the bound. The likely alternative is that the Pb matrix differs between specimens (speculation): 11.8 W/(K m) at 2 K corresponds by Wiedemann–Franz to roughly 0.4 µΩ cm residual resistivity, so modest processing differences could shift it by the observed factors.

κini is also not monotonic (4.2, 6.1, 4.5, 2.7, 3.2, 2.7), and no electron/phonon separation was made. What would resolve it: residual resistivity on each κ specimen and several processed plain-Pb controls. If the matrix resistivity of the 8.7 vol% piece equals that of the plain Pb and κ still is three times higher, this objection is wrong and some other transport channel is at work.

#### I-2: The record value and optimum rest on one specimen (C-01)

One specimen per composition, one field cycle, one temperature; no uncertainty, hold time or repeat. The 719% is high largely because this specimen's normal-state κ (and hence κfin) is high (I-1). A ±0.1 W/(K m) change in κini ≈ 3.2 moves the ratio by about 25 points, which is small next to the 140–300 point gaps to the neighbouring compositions; the open question is specimen-to-specimen reproducibility, not reading error. The advance over the Pb–Sn record does not rest on this specimen alone (6.2 and 12.3 vol% give about 415% and 578%, both above 300%); the maximum and "more than twice" do. Resolve with three or more independent 8.7 vol% specimens and κfin monitored over hours.

#### I-3: "Pure Pb" comparison in the abstract (C-04)

The abstract says 719% is more than twice the volatile ratio in pure Pb. The paper's own reference 34 (Yoshida et al., arXiv:2305.08332) reports above 1000% for 5N-Pb wire, up to 2000% at 3.2 K, and about 300% for 3N-Pb at 2.5 K. The statement holds for 3N wire (as §2.3 words it) and for the processed Pb here (about 180%), not for 5N-Pb, the purity of the starting plate.

#### I-4: The role of ferromagnetism is not isolated (D-07)

Fe powder causes the nonvolatility; that its magnetic moment does so is not tested. There is no non-magnetic particle control, and particle-containing composites trap flux without a ferromagnet (Pb–Sn, arXiv:2307.05957). Resolve with Pb containing non-magnetic particles (for example Cu) of the same size and fraction, processed identically. Equal nonvolatile ratios would falsify a specifically ferromagnetic mechanism.

#### I-5: The magnetization does not carry the conclusions drawn from it (D-08, D-09)

- The "remanent" 4πMr is measured at 10 Oe after cooling in 1500 Oe, while κ is cycled isothermally at 2 K after zero-field cooling. The two states need not be the same.
- At 12.3 vol% the moment (≈2730 G) exceeds the cooling field. Fully saturated Fe could supply about 2650 G (calculation), but the paper reports no hysteresis at 10 K and does not discuss how Fe would stay saturated at 10 Oe.
- In Fig. 6d, Pb–Sn points at about 550–630 G span factors from 0.20 to 0.86. There is no linear rise, and the two highest factors (0.80, 0.86) lie below the paper's 700 G threshold, so large 4πMr is not shown to be indispensable.

Resolve with 2 K M(H) loops after zero-field cooling on the κ geometry.

## 4. Minor and cosmetic points

- 4πMr is a field-cooled moment at 10 Oe; it is "much larger" than in Pb–Sn only at 6.2 vol% and above (D-03).
- The 12.3 vol% specimen is not imaged; its 10 K susceptibility suggests contact or elongation (A-01).
- EDX spectrum, interface images and composition magnetization data are not shown (A-02, A-03).
- Attribution of the low Pb κ to ARB is untested (B-03); κfin and the factor saturate by 3.6 vol% and are not ordered (B-08).
- "Monotonically increases" conflicts with 578% at 12.3 vol% (C-02).
- κini similarity with Pb–Sn and a 10–20 vol% minimum are not shown (C-06, C-07).
- The "cannot be explained solely" argument has no estimate; the vortex-cluster mechanism and the impossibility of a factor of 1 are asserted (D-05, D-06, D-10).
- "Sb region" should be "Sn region"; Hc1 is the lower critical field (E-02, E-03).
- Priority for Nb and V could not be checked (E-04); the Fe κ range could not be checked and refers to 5N, not the 3N powder (E-06); the design guideline is broader than the evidence (E-08).
- Reference 26 prints article number 169164. The paper it evidently means (same authors and volume) is 169174 [C-013]; 169164 belongs to an unrelated article [C-014].
- The field direction relative to heat flow is not stated. The Pb–Sn comparison values are at 2.5 K, not 2.0 K.

## 6. References

Reference 16 supports the Pb–Sn record (at 2.5 K). Reference 34 supports the 3N-Pb comparison but not an unqualified "pure Pb". References 15 and 38 support their use in the main; 24 supports magnetic pinning in a different host. References 14, 23, 27, 35 and 36 could not be read.

## 7. Methods

- κ measurement: raw points shown; geometry, field direction, settling and uncertainty not given.
- Replication: one specimen per composition; normal-state κ scatters by a factor of three.
- Composite transport: increase exceeds the isolated-sphere limit; no resistivity.
- Magnetometry: screening result sound; field history differs from the κ protocol.
- Microstructure: dispersion visible for four compositions.
- Controls: plain-Pb null present; non-magnetic particle control absent.

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. Replicate 8.7 vol% and processed plain-Pb specimens, each with residual resistivity and κ (I-1, I-2).
2. Non-magnetic particle control (I-4).
3. 2 K M(H) loops under the κ protocol (I-5).
4. κfin against time and repeated cycles; state field direction and uncertainties.
5. Name the Pb reference in the abstract (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: nonvolatility with under 1 vol% Fe | established |
| C-01: maximum 719% at 8.7 vol% | established in part |
| C-03: more than twice the Pb–Sn record | established |
| C-04: more than twice the volatile ratio of pure Pb | established in part |
| C-09: Fe raises electron and lowers phonon conduction | established in part |
| D-07: Fe moment with trapped flux breaks superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fe dispersion | 1 | Partially Supported | Minor | Medium |
| A-02 | No impurity peaks or voids | 1 | Unsupported | Minor | Medium |
| A-03 | Fe fraction from saturation magnetization | 1 | Cannot Evaluate | Minor | High |
| A-04 | No Pb–Fe intermetallics | 1 | Supported | none | Medium |
| B-01 | Plain Pb response | 1 | Supported | none | High |
| B-02 | Agreement with 3N-Pb | 1 | Supported | none | Medium |
| B-03 | ARB shortens mean free path | 1 | Partially Supported | Minor | Medium |
| B-04 | No remanent difference in plain Pb | 1 | Supported | none | High |
| B-05 | Nonvolatility with less than 1 vol% Fe | 2 | Supported | none | Medium |
| B-06 | κini falls with Fe content | 2 | Partially Supported | Major | High |
| B-07 | Normal-state κ raised by the conductivity of Fe | 3 | Contradicted | Major | High |
| B-08 | Nonvolatility grows with Fe content | 1 | Partially Supported | Minor | High |
| C-01 | Record 719% at 8.7 vol% | 2 | Partially Supported | Major | Medium |
| C-02 | Monotonic increase | 1 | Contradicted | Minor | High |
| C-03 | More than twice the Pb–Sn record | 2 | Supported | none | Medium |
| C-04 | Exceeds the volatile ratio of pure Pb | 2 | Partially Supported | Major | High |
| C-05 | Exceeds volatile 3N-Pb ratio | 2 | Supported | none | Medium |
| C-06 | κini comparison shows particle scattering | 1 | Unsupported | Minor | High |
| C-07 | κini minimum at 10–20 vol% | 1 | Partially Supported | Minor | High |
| C-08 | Breaking the κel–κph trade-off | 2 | Partially Supported | Major | High |
| C-09 | Fe raises electron and lowers phonon conduction | 3 | Partially Supported | Major | High |
| D-01 | ZFC magnetization | 1 | Supported | none | High |
| D-02 | Large positive moment after field cooling | 2 | Supported | none | High |
| D-03 | 4πMr larger than in Pb–Sn | 2 | Partially Supported | Minor | Medium |
| D-04 | No proximity effect into Fe | 1 | Supported | none | Medium |
| D-05 | Neither trapped flux nor Fe moment alone suffices | 2 | Partially Supported | Minor | Medium |
| D-06 | Vortex-cluster mechanism | 2 | Unsupported | Minor | Medium |
| D-07 | Fe moment with trapped flux breaks superconductivity | 2 | Partially Supported | Major | Medium |
| D-08 | Linear rise and saturation above 700 G | 2 | Contradicted | Major | High |
| D-09 | Large 4πMr is indispensable | 2 | Contradicted | Major | High |
| D-10 | A factor of 1 is impossible | 1 | Unsupported | Minor | Medium |
| E-01 | Nonvolatile ratios lag volatile ones | 1 | Supported | none | High |
| E-02 | Pb–Sn flux trapped in "Sb region" | 1 | Partially Supported | Cosmetic | High |
| E-03 | "Upper critical field Hc1" | 1 | Contradicted | Cosmetic | High |
| E-04 | Priority for Nb and V | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | Pure Pb switching is volatile | 1 | Supported | none | Medium |
| E-06 | κ of pure Fe is 100–1000 | 1 | Cannot Evaluate | Minor | Medium |
| E-07 | Volatile ratios over 2000% | 1 | Supported | none | High |
| E-08 | Guideline for hybrid design | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Arima et al., Commun. Mater. 5, 34 (2024) | full_text | confirmed |
| C-002 | Yoshida et al., J. Appl. Phys. 134, 065102 (2023) | full_text | confirmed |
| C-003 | Arima et al., J. Phys. Soc. Jpn. 93, 015001 (2024) | full_text | confirmed |
| C-004 | Arima et al., Sci. Technol. Adv. Mater. 26, 2506978 (2025) | full_text | confirmed |
| C-005 | Kiradjiev et al., arXiv:1812.11696 | full_text | confirmed |
| C-006 | Kemp et al., Ann. Phys. 460, 35 (1959) | metadata | unverified |
| C-007 | Arajs et al., J. Appl. Phys. 36, 2210 (1965) | metadata | unverified |
| C-008 | Arima et al., arXiv:2501.17465 | full_text | confirmed |
| C-009 | Yoshida et al., Physica C 623, 1354536 (2024) | metadata | unverified |
| C-010 | Di Giorgio et al., Sci. Rep. 6, 38557 (2016) | metadata | unverified |
| C-011 | Qin et al., Phys. Rev. B 66, 024516 (2002) | metadata | unverified |
| C-012 | Snezhko et al., Phys. Rev. B 71, 024527 (2005) | full_text | confirmed |
| C-013 | Liu et al., J. Magn. Magn. Mater. 551, 169174 (2022) | metadata | unverified |
| C-014 | Wang, Liu, Zou, J. Magn. Magn. Mater. 553, 169164 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- Six cited sources were not opened beyond the bibliographic record (C-006, C-007, C-009, C-010, C-011, C-013).
- Cited papers were read as arXiv versions; published versions were not opened. The review article [17] was read in full text on PubMed Central through a fetch sub-agent.
- The paper has no supplementary material and shares no data; values are read from 300 dpi renders.
- The search for a larger earlier nonvolatile ratio was a brief web search and the authors' review, not a systematic survey.
- Ad hoc checklist items P-22, P-24 and P-25 have no external benchmark.
