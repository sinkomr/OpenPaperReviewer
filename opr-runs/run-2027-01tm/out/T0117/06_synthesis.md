# Review of "Proximity-Induced Skyrmion Stabilization at the Cu2OSeO3/Bi2Se3 Interface"

| | |
|---|---|
| Paper | arXiv:2606.31896v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper covers one Cu2OSeO3 crystal with a 10 QL Bi2Se3 film and reports microwave resonance, resonant x-ray scattering (REXS) and susceptibility. It concludes that the interface stabilizes a second, interfacial skyrmion phase and enhances the stability of chiral textures. The spectra and diffraction images do show skyrmion and tilted-conical signatures and a second weak component next to the skyrmion resonance after field cycling. The interface conclusions are not established, mainly because no bare crystal was measured; the study cited for the absence of the new resonance in bare crystals reports no like branch, but does report tilted-conical resonances.

**In plain language.** Skyrmions are tiny magnetic whirls. The authors put a special film on a magnetic crystal and say the film creates and stabilizes extra whirls at the boundary. They did not measure the crystal without the film in the same way, and earlier work on bare crystals shows several of the same things. The effect may exist, but these data do not show it.

## 2. What the paper establishes

- A distinct resonance branch appears below Hc2 in the covered crystal, seen in three data sets (B-01), and its amplitude falls with field cycling (B-04).
- Low-frequency modes with the expected field slopes appear (C-01), and after cycling the skyrmion resonance has a weaker component at higher frequency (C-02). The arithmetic converting the splitting to 34 mT is right (C-06).
- REXS shows no ordered skyrmion signal before cycling (D-01), six satellites after it (D-03), and a smooth rise of skyrmion intensity with falling tilted-conical intensity over 500 cycles (D-04). This is the clearest data set in the paper. The model patterns illustrate it (D-08).
- The derivative-divide processing is standard and traces are shown with fits (A-03); the phase diagram separates data from schematic lines (A-04); the film recipe is stated (A-01).
- Cited statements on bare-crystal domain patterns and long-range interfacial DMI are supported (D-06, F-05).

## 3. Main problems

### 3.1 Critical

#### I-1: No like-for-like bare reference for the claimed enhancement (F-01, F-03)

Every comparison with bare Cu2OSeO3 is with other work; the paper's data are all from one covered platelet (Sec. II). The skyrmion resonance is reported up to 25 K in plane. A bare plate-shaped crystal is reported to lose the phase at 25 K, and a bare cuboid to keep it to 40 K [C-002]. Shape, crystal quality and history set these ranges, so no enhancement, and no route to engineering it, follows. A measurement of this crystal without the film, same protocols, would resolve it.

#### I-2: The second resonance is not shown to come from the interface (C-04, C-05, C-09, F-02)

- No measurement varies depth, film thickness or overlayer (P-6, P-20). Neither exchange coupling nor interfacial DMI is measured.
- The branch assigned to the interface falls within about 70 MHz of the only line seen without cycling (Fig. 3c). On the paper's assignment, uncycled data would then show interfacial skyrmions only, which the paper does not discuss.
- Order-of-magnitude estimate by this review: a proximity layer of 10 nm or less against a 0.5 mm crystal, or a CPW field reaching about 0.1-1 mm, is a volume fraction of 1e-5 to 1e-4. The second component is a sizeable fraction (order 0.1 or more, judged by eye) of the main line. This assumes signal proportional to precessing volume and a mode confined to the proximity layer.
- Alternatives not excluded: a remaining unconverted population, non-uniform internal field in a rectangular platelet, anisotropy-induced mode hybridization (predicted for bare crystals [C-002]).

![Fig. 3(c): the higher cycled branch follows the uncycled line](figures/fig3c.png)

*What to look at: the small orange triangles (second component, cycled) lie close to the green triangles (uncycled). From Fig. 3(c) of Mehboodi et al., arXiv:2606.31896v1; cropped from the page, otherwise unchanged.*

Resolving it: the bare control. If the shoulder remains without Bi2Se3, the interfacial assignment fails.

### 3.2 Major

#### I-3: Absence of the new branch without the film is not shown (B-02, B-03)

The paper says the excitation is not observed in bare Cu2OSeO3, citing ref. [22]. That study shows no separate branch like it (compared by eye), but it does report resonant modes of the tilted conical state in a bare crystal of another shape [C-001], and a bare surface shows a tilted-conical texture in REXS [C-003]. So "not reported there" stands; "absent in bare Cu2OSeO3", as the abstract puts it, does not, and no enhancement of interfacial DMI follows from it. A matched bare control would decide.

#### I-4: The splitting is not a single 238 MHz (C-03)

Read from Fig. 3(c), the separation is about 150, 195, 250, 145 and 205 MHz at 32, 38, 54, 48 and 64 mT (each ±20 MHz), about 180 MHz on average. The paper's own fit labels in Fig. S10 run from 140 to 280 MHz. The Results say "up to" 238 MHz; the abstract, conclusion and S4 use 238 MHz for the whole range.

#### I-5: Easier nucleation and interface-induced ordering (D-05, D-07)

No bare nucleation rate is compared; bare crystals also populate the phase with cycling [C-001, C-004]. The single sixfold pattern is shown, but no field-alignment accuracy is given (S3 states only H ∥ ⟨001⟩), and field tilt selects this orientation in bare crystals [C-004]. A tilt scan through alignment, with and without the film, would settle both.

#### I-6: The two phase diagrams do not isolate the interface (E-01)

The REXS region (about 30-155 mT at 5 K) is wider than the susceptibility one (about 70-135 mT), but narrower in temperature (about 20 K against 30 K). REXS used field cycling and susceptibility did not; the susceptibility outline has no data points; both are on the covered crystal. A bare surface already differs from the bulk picture [C-003].

## 4. Minor and cosmetic points

- A-02 (a note; the claim is Supported): the two field directions are equivalent crystallographically, not magnetically for this platelet (demagnetizing factors about 0.54 and 0.23, computed here).
- C-07: the 5 percent DMI estimate scales the whole frequency with Hc2 at fixed field; scaling only the zero-field intercept gives about 6 percent.
- C-08, D-09: LTS linewidth and coherence-length statements have no numbers or profiles; Fig. S8(d3) shows the high-temperature phase.
- D-02: an empty detector image does not indicate random clusters; a conical state gives the same.
- E-02: a 1 mT susceptibility modulation is not shown to act like 25-50 mT cycling.
- F-04: heterostructure damping is not reported; Bi2Se3 raised damping strongly in a garnet film [C-007].
- Scan labels (methods topic 3): the Fig. 3 caption swaps cycled and uncycled scans 51 and 181; Fig. S10 scan numbers and fields disagree with Fig. 3(b).
- Ref. [20] describes moderate tilting, above about 15 degrees in one protocol, not "a few degrees" (D-06).
- Ref. [50] has a placeholder URL.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. [22] supports the use made of it only in part: no like branch is reported there, but tilted-conical resonances are. Refs. [23], [16], [49] and [35] support the points they were read for; [20] supports in part; [51] supports on its abstract only. Background references were not read.

## 7. Methods

Sound: standard derivative-divide processing with traces and fits shown; consistent REXS geometry; a well-sampled intensity-versus-cycle trend. Gaps: no bare control or film characterization; no fit uncertainties or linewidths; inconsistent scan labels; field-alignment accuracy and REXS histories unstated; different histories for the two phase diagrams; no data statement.

## 8. What would settle the open questions

The first item alone addresses all the Critical findings.

1. **Same crystal without Bi2Se3**, same resonance, cycling and REXS protocols.
2. Film-thickness series and a control overlayer with weak spin-orbit coupling.
3. REXS tilt scan through alignment.
4. Fit parameters, uncertainties and linewidths; corrected scan table.
5. REXS and susceptibility with identical histories.
6. Film characterization and deposited raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: enhanced stability of textures versus bare | not established |
| B-01: a resonance branch in the tilted-conical range | established |
| B-02: that branch is absent in bare Cu2OSeO3 | established in part |
| C-02: two resonances after cycling | established |
| C-03: separated by about 238 MHz | established in part |
| C-04: bulk and interfacial origin | not established |
| C-05: distinct energy landscapes | not established |
| F-02: interfacial phase stabilized by proximity | not established |
| E-01: wider skyrmion field range at the interface | established in part |
| F-03: interface engineering route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample stack | 1 | Supported | none | Medium |
| A-02 | equivalent field directions | 1 | Supported | none | High |
| A-03 | derivative-divide processing | 1 | Supported | none | High |
| A-04 | phase diagram from resonance | 2 | Supported | none | Medium |
| B-01 | resonance in the tilted-conical range | 2 | Supported | none | High |
| B-02 | branch absent in bare crystal | 2 | Partially Supported | Major | Medium |
| B-03 | proximity enhances TC stability | 3 | Unsupported | Major | High |
| B-04 | TC amplitude falls with cycling | 1 | Supported | none | High |
| C-01 | CCW mode without cycling | 2 | Supported | none | Medium |
| C-02 | two resonances after cycling | 2 | Supported | none | Medium |
| C-03 | 238 MHz separation | 2 | Partially Supported | Major | High |
| C-04 | bulk and interfacial assignment | 3 | Unsupported | Critical | Medium |
| C-05 | distinct energy landscapes | 3 | Unsupported | Critical | Medium |
| C-06 | 34 mT effective field | 2 | Supported | none | High |
| C-07 | 5 percent DMI and pitch change | 2 | Partially Supported | Minor | Medium |
| C-08 | linewidth consistent with two populations | 2 | Unsupported | Minor | High |
| C-09 | splitting shows overlayer modifies energetics | 3 | Unsupported | Major | High |
| D-01 | no LTS in REXS without cycling | 2 | Supported | none | Medium |
| D-02 | random skyrmion clusters | 3 | Unsupported | Minor | High |
| D-03 | six satellites after cycling | 2 | Supported | none | Medium |
| D-04 | cycling raises LTS and lowers TC | 2 | Supported | none | High |
| D-05 | more readily populated than bare | 3 | Unsupported | Major | High |
| D-06 | bare crystals need tilting | 1 | Supported | none | Medium |
| D-07 | single domain without tilting | 3 | Partially Supported | Major | Medium |
| D-08 | model reproduces satellites | 1 | Supported | none | High |
| D-09 | broader LTS peaks mean shorter coherence | 2 | Unsupported | Minor | High |
| E-01 | wider LTS field range at interface | 3 | Partially Supported | Major | High |
| E-02 | AC modulation explains bulk LTS | 2 | Unsupported | Minor | Medium |
| F-01 | enhanced stability versus bare | 3 | Unsupported | Critical | High |
| F-02 | interfacial phase stabilized by proximity | 3 | Unsupported | Critical | High |
| F-03 | route to engineering stability | 3 | Unsupported | Critical | High |
| F-04 | SOC plus low damping | 2 | Partially Supported | Minor | Medium |
| F-05 | long-range interfacial DMI precedent | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aqeel et al. 2021 [22] | full_text (preprint) | confirmed |
| C-002 | Lee et al. 2021 [23] | full_text (preprint) | confirmed |
| C-003 | Mehboodi et al. 2024 [16] | full_text | confirmed |
| C-004 | Chacon et al. 2018 [20] | full_text (preprint) | confirmed |
| C-005 | Fedel et al. 2025 [51] | abstract | confirmed |
| C-006 | Maier-Flaig et al. 2018 [49] | full_text (preprint) | confirmed |
| C-007 | Liu et al. 2020 [35] | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- Refs. [22], [23], [20], [49], [35] were read as arXiv preprints; the published versions were not opened. The B-02 verdict rests on the preprint of [22], and the comparison of its spectra with this paper's was made by eye.
- Ref. [51] was read as an abstract only.
- Citation verification "all" covers the sources this review relies on; it does not mean the paper's reference list was checked.
- Background references were not read; statements citing [42, 43] on proximity effects were not registered as claims.
- Core-checklist benchmark sources were not opened; checklist items are used as questions, not as evidence.
- No raw data were available; values were read from figures.
- Publicly posted corrections after 2027-01-02 are not covered.
