# Review of "Hybridization Gap and Edge States in Strained-Layer InAs/In0.5Ga0.5Sb Quantum Spin Hall Insulator"

| | |
|---|---|
| Paper | arXiv:2511.02281v2 |
| Notices on the paper | none found on the arXiv abstract page; the publisher page of a later journal version could not be reached |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE growth of InAs/In0.5Ga0.5Sb quantum wells, a calculated hybridization gap of 25.48 meV, an Arrhenius gap of 244 K, and a large rise of the Hall-bar peak resistance in a perpendicular field, and concludes that the system is a quantum spin Hall insulator with edge states protected by time-reversal symmetry. The growth, the gate-tunable charge neutrality point and the large magnetoresistance of the measured resistance are shown. The topological conclusion is not. The main reason is that the paper's own Corbino data give a bulk conductance of about 10 µS per square at 300 mK at the back-gate voltage used for the edge measurements, enough at that temperature to account for much or all of the Hall-bar conductance that is attributed to edge states. The bulk was not measured at the 30 mK of the field data.

**In plain language.** The authors grew a new version of a layered semiconductor that might carry current only along its edges in a special, protected way. Their own measurements show that the inside of the material still conducts at the gate settings where they study the edges, at least at a somewhat higher temperature. So the large effect of a magnetic field that they see cannot yet be assigned to the edges, and the protection is not demonstrated.

## 2. What the paper establishes

- Wells with nominal x = 0.5 were grown and conduct well enough to show a quantum Hall effect (B-01, D-01); the nominal structure is strongly compressively strained (B-02); the imaged interfaces are coherent (B-03).
- A k·p calculation of plausible size gives a 25.48 meV gap (C-01).
- Both gates move the charge neutrality point, and the peak resistance grows with back-gate voltage (C-02, D-02).
- The peak resistance rises monotonically with perpendicular field in both samples, about 25× at 0.8 T in sample A and 2.9× in sample B (E-01).
- Earlier strained-layer studies also find a resistance rise in a field, as the paper says (E-02).
- The background statements on strain-enhanced gaps and the limits of InAs/GaSb agree with the sources opened (A-01 to A-03).

Using a Corbino geometry to isolate the bulk is the right design, and it is what makes the problem below visible.

## 3. Main problems

### 3.1 Critical

#### I-1: Time-reversal-protected helical edges are not demonstrated (E-04, E-05)

The evidence is a conductance minimum, a finite peak resistance and its rise in a perpendicular field (Figs. 3, 4). There is no quantized or near-quantized short-device value, no length series, no non-local signal, no in-plane field and no experimental sign of band inversion, which rests on the calculation. Edge conduction also occurs in the trivial regime of InAs/GaSb (Nichele et al., C-006). A positive magnetoresistance is allowed for a helical edge, but it is also what a residual bulk would show on localizing in the field (I-2), so agreement in sign with the Z2 picture does not confirm it. The BHZ model is not used to predict any size or form of the effect. What would resolve it: edge transport isolated from the bulk, on several edge lengths including short ones, with in-plane and perpendicular fields and an independent demonstration of inversion.

The strongest reply from the paper is that at Vback = +8 to +10 V, where the bulk is more resistive, the Hall bar still reads about 0.8-1.2 MΩ (Fig. 4b). That may well be edge conduction, but the linear Corbino axis cannot show whether the bulk is below the corresponding 1 µS, no field data are given there, and conducting edges alone would not show that they are helical or protected.

### 3.2 Major

#### I-2: The bulk conducts at the setting used for the edge data (C-03, D-03, E-03)

At Vback = 0 V and 300 mK the Corbino minimum is about 10 µS per square (p. 7, Fig. 3c); below 10 K it changes slowly, from about 20 µS (Fig. 3d). The paper states the 300 mK value but then reads the Hall-bar resistance as edge resistance. The strained-layer studies it builds on report about 100 MΩ per square or more at 20-30 mK (C-002, C-003). That is not a like-for-like comparison: C-002 also reports about 300 kΩ per square at about 500 mK, so the bulk here could be far more resistive at 30 mK.

Order-of-magnitude estimate: 10 µS per square is 100 kΩ per square. A 40 × 20 µm bar has at most 2 squares between voltage probes, so the bulk alone gives at most 200 kΩ, against 145 kΩ measured at zero field and 30 mK (Fig. 4c). At the Corbino temperature of 300 mK, the larger 180 × 60 µm bar reads about 160 kΩ at the same back gate (Fig. 4b), also comparable with the bulk. This assumes the Corbino disc represents the Hall bars. For the 30 mK data it also assumes that the bulk does not freeze out strongly below 300 mK, which is not measured; a Corbino trace at 30 mK would settle it.

Consequences: the coherence lengths of 4.3 and 8.1 µm assume no bulk current, which is not shown, and the 50 µm edge length used is not explained by the stated 40 × 20 µm device (D-03). The 25× rise is shown for Rxx, not for edge states (E-03): the authors may reply that the field localizes the bulk, as C-002 and C-003 report, but then only the high-field resistance is the edge's, and the edge's zero-field value, and so its increase, stays unknown. The earlier studies mostly see a smaller rise (41 % at 1 T, C-002; about 1.6× at 0.25 T at low current, C-003), though C-003 reaches about 6× in an in-plane field.

#### I-3: The 244 K gap depends on the fit window (C-04, C-06)

The dashed line in the Fig. 3d inset follows only the hottest points. Digitized values give a local Δ of about 260-360 K between 100 and about 70 K (the inset resolves 1/T poorly there) and about 140 K between about 70 and 45 K, with saturation below. No window or uncertainty is stated. The data support an activation scale of order 100-350 K, which is comparable to the calculation, but not a value to three figures. The statement that gap and edge properties both match theory (C-06) holds at most for the rough gap of sample A; no quantitative edge prediction is given. For comparison, Irie et al. report 35 meV at x = 0.40 with a two-term activation fit (C-004).

#### I-4: Film-wide structural quality is not measured (B-04)

The STEM images cover about 26 nm. The paper itself attributes AFM mounds to threading dislocations and mentions lattice relaxation. With an assumed 10^8 cm^-2 dislocation density and a 50 nm lamella, the expected count per image is about 0.001, so clean images are expected either way. Reciprocal-space maps and a defect density would settle it.

## 4. Minor and cosmetic points

- A-04 (cosmetic): the 20-40 % indium range is not reported by Ref. [18] alone.
- A-05: "highest reported" holds for the QSHI studies checked (up to x = 0.40), not as an unrestricted priority.
- A-06: x = 0.40 Hall-bar data with a noted edge contribution exist (Ref. [16]).
- B-05, B-06, B-07: streaky RHEED does not show the growth mode; "lattice relaxation" is not measured and conflicts with coherence; RMS 0.56-0.69 nm is not atomically smooth.
- C-05: attributing the 17.6 % gap difference to gate bias is untested.
- D-04, E-06, E-07: quality, gap-opening and application statements go beyond the data.
- Reporting (methods, Topic 6): 20 mK in the text against 30 mK in Fig. 4; AFM/STEM panel letters wrong on p. 4; Fig. 3 caption errors (In1-xGaxSb, inset in (c), Gxx); density 5 against 5.2 ×10^11 cm^-2; the sample A peak sits at different front-gate voltages in Figs. 4b and 4c at the same labelled back gate.

## 6. References

Refs. [15] and [19] support the gap enhancement and the sign of the field response, not its size. Ref. [8] supports the coherence-length formula where the bulk is insulating, a condition not met here. Ref. [18] supports gap enhancement but not the quoted indium range. Refs. [16] and [17] support the gap range. Ref. [9] is cited only for gate tunability but also reports trivial edge conduction, which bears directly on the interpretation. All were read as arXiv versions. Refs. [1]-[7], [10]-[14], [20], [21] were not read.

## 7. Methods

Sound: a detailed growth sequence, lattice-resolved STEM of all interfaces, dual gating, and a Corbino geometry alongside Hall bars. Gaps: no strain or composition measurement; a narrow unstated Arrhenius window; bulk shown on a linear axis that hides the minimum; no excitation current or input impedance for measurements up to 3.6 MΩ; no controls for the topological interpretation; no device counts, uncertainties or data statement.

## 8. What would settle the open questions

The smallest set for the Critical finding is items 1-3.

1. Corbino and Hall-bar devices from one wafer at 30 mK, same gate settings, on a logarithmic scale, in perpendicular field 0-0.8 T, with a current series.
2. Hall-bar and non-local measurements for several edge lengths, including lengths shorter than 1-2 µm, at a setting where the bulk is shown to be negligible.
3. In-plane-field Corbino data and two-carrier analysis showing inversion, and a trivial-regime control.
4. A multi-term activation fit over a wider temperature range with uncertainties.
5. XRD reciprocal-space maps, composition and dislocation density.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: growth of x = 0.5 strained-layer wells | established |
| B-04: exceptional, coherent, dislocation-free films | established in part |
| C-03: insulating hybridization gap | established in part |
| C-04: Arrhenius gap of 244 K | established in part |
| C-06: gap and edge properties match theory | established in part |
| E-03: giant magnetoresistance of edge states | established in part |
| E-04: QSHI phase protected by time-reversal symmetry | not established |
| E-05: agreement with BHZ Z2 prediction confirms protected edges | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Strain enlarges the gap | 1 | Supported | none | High |
| A-02 | Binary InAs/GaSb gap | 1 | Supported | none | High |
| A-03 | Gap range with strain | 1 | Supported | none | High |
| A-04 | Strain per indium step and range | 1 | Partially Supported | Cosmetic | High |
| A-05 | Highest indium content | 2 | Partially Supported | Minor | Low |
| A-06 | Earlier edge studies stop at 32 % | 1 | Partially Supported | Minor | Medium |
| B-01 | Growth of x = 0.5 wells | 2 | Supported | none | Medium |
| B-02 | Compressive strain | 1 | Supported | none | Medium |
| B-03 | STEM coherence | 1 | Supported | none | Medium |
| B-04 | Exceptional film quality | 2 | Partially Supported | Major | High |
| B-05 | Layer-by-layer growth | 1 | Partially Supported | Minor | Medium |
| B-06 | Weak reconstruction blamed on relaxation | 2 | Unsupported | Minor | Medium |
| B-07 | Smooth surface | 1 | Partially Supported | Minor | Medium |
| C-01 | Calculated gap | 1 | Supported | none | Medium |
| C-02 | Conductance minimum and gate control | 1 | Supported | none | High |
| C-03 | Insulating hybridization gap | 2 | Partially Supported | Major | Medium |
| C-04 | Activation gap 244 K | 2 | Partially Supported | Major | High |
| C-05 | Origin of gap difference | 2 | Unsupported | Minor | High |
| C-06 | Gap and edges match theory | 2 | Partially Supported | Major | High |
| D-01 | Mobility and quantum Hall | 1 | Supported | none | High |
| D-02 | Gate dependence of the peak | 1 | Supported | none | High |
| D-03 | Edge coherence length | 2 | Unsupported | Major | Medium |
| D-04 | Data show high quality | 1 | Unsupported | Minor | High |
| E-01 | Peak resistance rises with field | 1 | Supported | none | Medium |
| E-02 | Agreement with earlier magnetotransport | 2 | Supported | none | High |
| E-03 | Giant edge magnetoresistance | 2 | Partially Supported | Major | Medium |
| E-04 | QSHI protected by time reversal | 3 | Unsupported | Critical | High |
| E-05 | Agreement with BHZ Z2 prediction | 3 | Unsupported | Critical | High |
| E-06 | Possible edge gap opening | 3 | Unsupported | Minor | High |
| E-07 | Avenues and applications | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Du et al. 2015 | full_text | confirmed |
| C-002 | Du et al. 2017 | full_text | confirmed |
| C-003 | Li et al. 2017 | full_text | corrected |
| C-004 | Irie et al. 2020 | full_text | confirmed |
| C-005 | Akiho et al. 2016 | full_text | corrected |
| C-006 | Nichele et al. 2016 | full_text | confirmed |
| C-007 | Avogadri et al. 2022 | full_text | confirmed |

## Appendix C: Limits of this review

- All seven sources were read as arXiv versions; the published versions were not opened. The I-2 comparison with earlier bulk resistances and field responses rests on these preprints.
- A web search indicates the paper appeared in Chinese Physics Letters (doi:10.1088/0256-307X/43/1/010704). That page could not be reached from this environment, so the published version and any notice on it were not checked.
- The bulk conductance of these samples is not known below 300 mK, so the estimate in I-2 may not hold for the 30 mK field data. The Critical finding does not depend on it alone.
- No supplementary material or data were available.
- Values read from figures carry about ±10 % (Arrhenius inset) or a few µS (Corbino minima).
- Lattice constants used for strain estimates are textbook values recalled, not checked in this run.
- The novelty statement (A-05) was checked with one web search only.
