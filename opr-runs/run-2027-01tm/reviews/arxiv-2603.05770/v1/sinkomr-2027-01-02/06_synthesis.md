# Review of "Efficiently gate-tunable ferromagnetism in ferromagnetic semiconductor-Dirac semimetal p-n heterojunctions"

| | |
|---|---|
| Paper | arXiv:2603.05770v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE-grown Cd3As2 / In1−xMnxAs bilayers whose anomalous Hall resistance changes with a top gate, and reads this as gate control of the Curie temperature TC with a non-monotonic peak near charge neutrality that needs a Dirac-semimetal-mediated interaction. The bilayers, the hysteretic anomalous Hall effect and its gate dependence are shown. The TC results are not: the one Arrott plot shown does not yield a TC, the loops at 6 K stay open where TC is plotted at or below about 5-6 K, and the gate field behind the quoted sensitivity does not follow from the stated 30 nm dielectric. The most important single reason is that neither the Arrott plot nor the loops shown yield the TC values plotted. The gate also changes the sheet resistance, which by itself changes the Hall resistance, so the size of the magnetic change is not separated from that.

**In plain language.** The team made a two-layer film in which an electric voltage changes a magnetism-related electrical signal. That much is seen. The paper goes on to say the voltage changes the temperature at which the material stops being magnetic, in a surprising way. The data shown do not establish that, and some of them point the other way.

## 2. What the paper establishes

- Bilayers of n-type Cd3As2 on p-type, perpendicularly magnetized InMnAs were grown, with single-layer controls and a cross-section image (A-01, A-02, B-01, B-03).
- The anomalous Hall signal at fixed bias falls as the InMnAs layer is thinned and is absent in the 12 nm heterostructure S6 (B-06).
- In both gated devices the anomalous Hall resistance is larger at negative gate voltage than at positive (C-03). This is a clear, large effect in S6-F.
- Low-density Cd3As2 exists at similar lattice mismatch, so the high density here is not forced by mismatch (A-04).
- The gate changes the shape of the hysteresis loops, not only their height (remanence over saturation in S5-F rises from about 0.5 to 0.96 from -8 to 8 V), so it does act on the magnetic response (E-03, in part).
- The DFT alignment (D-01, low confidence), the Mn-segregation background (F-02), the (Ga,Fe)Sb outlook (F-05) and the guarded statement of promise (F-03) stand.

## 3. Main problems

### 3.1 Critical

#### I-1: The Curie-temperature results are not established (C-05, C-06, C-07, C-09, C-12)

Every TC value comes from Arrott analysis, of which one panel is shown (Fig. 4e, S5-F, Vg = -5 V). All its isotherms, including 12 K, level off at a positive ρyx², which read literally puts TC above 12 K, not at the 9-11 K plotted; several have negative high-field slope; fitting the steep low-field part instead gives, by eye, negative intercepts already at 4-6 K, so neither window gives 9-11 K; no S6-F isotherms are shown [C-014]. The loops in Fig. 4(d) are open at 6 K at every gate voltage, with a remanence-to-saturation ratio of about 0.3 from -6 to 3 V and about 0.17 at 6 V (read from the raster, ±0.05), while Fig. 4(f) gives TC falling from 12 K to 5 K over Vg = -4 to 0 V. The introduction's switching from "completely quenched" order to 12 K is contradicted by the open loops at +3 and +6 V and by a smallest plotted TC of 5 K. The claimed saturation and peak at neutrality rest on one S6-F point on the negative side, one temperature step below the maximum.

![Fig. 4(c,d): hysteresis loops at 6 K](figures/fig4cd_loops.png)

*Loops remain open at all gate voltages, including S6-F at 0, 3 and 6 V. From Fig. 4(c,d) of Steinebronn et al., arXiv:2603.05770v1; cropped and resized.*

Resolution: remanent ρxy versus temperature at several gate voltages until hysteresis vanishes, all Arrott isotherms with fits, and points on both sides of neutrality.

#### I-2: The quoted field does not follow from the stack, and the sensitivity is not established (C-10, C-11)

6 V across 30 nm of Al2O3 is 2 MV/cm and the 12 V span is 4 MV/cm, not "about 1 MV/cm" (a field inside the semiconductor would be smaller, but no such definition is given). On the oxide field the largest plotted change, 7 K over 4 V, is about 5 K/(MV/cm) (3.8-6.8 with the printed ±1 K bars) and the whole span gives about 2. Only the single step from 12 to 9 K over 1 V reaches 9 (3-15 with the bars), close to the quoted value of about 10. Since the TC values themselves are not established (I-1), no narrower figure stands. State the field definition and voltage interval and recompute.

#### I-3: The non-monotonic behaviour and its mechanism are not supported (E-02, E-04, E-06, C-02, F-04)

The conclusion says both TC and the AHE amplitude are enhanced near the neutrality point. The AHE amplitude is not: it is larger at -8 V than at -4 V in S5-F and no smaller at -6 V than at -3 V in S6-F (which has no loop at -4 V). The TC bump is one to two temperature steps high. The neutrality point is a resistance maximum without a Hall sign change, and about 4 V cannot remove S5-F's 1.4e13 cm^-2 electrons for a 30 nm Al2O3 gate (estimate with εr = 7-9). The Poisson model is non-monotonic only in the Cd3As2 tail; InMnAs-side quantities are monotonic, and the InMnAs charge density drawn is ten times the measured S1 value. The cited theory concerns a topological-insulator surface [C-008]. Ordinary explanations (resistance scaling, inhomogeneous depletion, multi-component AHE, which the authors' earlier preprint examined for similar devices [C-004]) are not tested. A gated InMnAs-only control and validated, finely spaced TC(Vg) would decide it.

### 3.2 Major

#### I-4: How much of the Hall change is magnetic is not shown (E-03)

For parallel conducting sheets ρxy ≈ σxy/σxx², so gating the Cd3As2 channel changes the measured anomalous Hall resistance even with an unchanged magnetic layer. ρxx changes by 1.7 times (S6-F) and 2.6 times (S5-F) over the gate range. The estimate ρxy/ρxx² (using ρxx at 2 K and loops at 6 K, so approximate) changes only 1.5-fold in S6-F against 4.5-fold in ρxy, and in S5-F does not fall overall toward positive gate. The paper does not make this comparison. The change of loop shape shows that the gate does affect the magnetic signal, but not that it controls ferromagnetic order by charge transfer. It would be resolved by σxy(Vg) from data taken together and by a magnetization-sensitive measurement.

#### I-5: The 25 nm Cd3As2 film is not shown to be a Dirac semimetal (A-05)

The paper cites [31] for choosing 25 nm to stay in the Dirac state. That work studies 14-22 nm (001) films, finds 2D topological and trivial insulators, and describes thin Cd3As2 films as nearly ideal 3D topological insulators [C-005]; [30] reports the same for 12-24 nm [C-006]. Neither studied 25 nm, but neither supports a Dirac-semimetal state there. (A topological-insulator surface would in fact be closer to the setting of the theory in [33].)

#### I-6: The excess Hall conductance does not locate the signal (E-05)

Estimates from Fig. 3 reproduce an excess for S4 (about 8 times) and, using the 12 nm film as proxy, S5 (about 5 times); S6 shows no anomalous Hall signal, as the paper says. An excess can also come from InMnAs that differs from the control films after overgrowth. The analysis is in supplementary material not supplied.

#### I-7: The difference between the two devices is not explained (C-13)

S5-F and S6-F differ in density and in InMnAs thickness, the latter being the design variable of Fig. 2(d-f). No measurement separates screening from thickness.

## 4. Minor and cosmetic points

- B-07: the excess conductance holds for S4 and S5 from Fig. 3; there is no 17 nm control and the analysis is in the supplement.
- C-04: "almost quenched" describes the Hall resistance; hysteresis remains.
- D-02: the Poisson model is non-monotonic only on the Cd3As2 side, draws an InMnAs charge density ten times the measured S1 value, and no conclusion rests on it.
- A-03, E-07: XRD, AFM and PNR results cannot be checked without the supplement.
- B-02: disappearance of the AHE below 12 nm has no data.
- B-04: the carrier density is about 100 times, not 10 times, the optimized value.
- B-05: S6 conducts about three times better than its two layers in parallel; a buffer control is missing.
- C-01: the paper's numbers give mobilities of about 440 and 260 cm²/Vs.
- C-08: the S5-F bump equals the error-bar width.
- D-03: thinning to quench is a hypothesis.
- E-01: the coercive field does not rise toward negative gate.
- F-01: earlier III-Mn-V gating includes larger TC shifts than "a few K".
- Eq. (1): with fourfold degeneracy the Dirac density prefactor appears to be twice that written (medium confidence; SI II not available).
- Fig. 3(c,d) is cited for Fig. 4(c,d), Fig. 4(e) for 4(f), "SF-6" for S6-F; PNR is placed in SI IV and in SI V; the data link is a placeholder; the URLs of references [4] and [7] point to other works; Fig. 3 states no measurement temperature.

## 6. References

Supporting their use: [15], [16], [17], [19], [27], [33], [36]. Supporting in part: [18], [26] (abstracts only, no magnitudes), [30] (supports the density, not the factor of ten, which is the paper's arithmetic). Contradicting: [31] for the thickness choice. Could not be judged: [24] and [32] (abstracts only). The Arrott method is credited to a multilayer paper [32] without the original [C-014].

## 7. Methods

Sound: single-layer controls, lithographic gated devices, symmetrization of Hall data, cross-sectional microscopy. Gaps: devices differ greatly from their parent films (S6-F against S6); Hall resistance is read without correcting for channel resistance; TC extraction is not shown; the field conversion is inconsistent; one device per condition with no repeats; supplement and data are not available.

## 8. What would settle the open questions

The first three form the smallest set for the Critical findings.

1. Remanent ρxy(T) and full Arrott data at several Vg in S6-F and S5-F.
2. σxy(H, Vg) from ρxx and ρxy measured at the same temperature.
3. A gated InMnAs-only control of the same thickness, and repeat sweeps or devices.
4. The gate field definition, and Hall sign across the resistance maximum.
5. A buffer-only and a 17 nm InMnAs control.
6. The supplementary material and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: gate-tunable p-n heterojunction grown | established |
| C-06: TC tuned with about 10 V | not established |
| C-09: quenched FM to about 12 K | contradicted |
| C-11: about 10 K per MV/cm | not established |
| C-12: tuning saturates near neutrality | not established |
| E-02: non-monotonic behaviour needs a DSM interaction | not established |
| E-03: AHE tuning shows control of FM order | partly: the gate changes the loops; control of order by charge transfer is not shown |
| E-04: TC and AHE amplitude enhanced near neutrality | contradicted |
| F-03: potentially attractive platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | p-n heterojunction grown | 2 | Supported | none | Medium |
| A-02 | Interface and grain boundaries | 1 | Supported | none | Medium |
| A-03 | XRD and roughness | 1 | Cannot Evaluate | Minor | High |
| A-04 | Disorder not from mismatch | 2 | Supported | none | Medium |
| A-05 | 25 nm film stays a DSM | 2 | Contradicted | Major | Medium |
| B-01 | Control films are FM with PMA | 1 | Supported | none | High |
| B-02 | AHE vanishes below 12 nm | 1 | Unsupported | Minor | High |
| B-03 | Carrier types | 1 | Supported | none | Medium |
| B-04 | Order of magnitude above optimized films | 1 | Contradicted | Minor | High |
| B-05 | Current flows in Cd3As2 | 2 | Partially Supported | Minor | Medium |
| B-06 | AHE falls with InMnAs thickness | 1 | Supported | none | High |
| B-07 | Hall conductance more than doubles | 2 | Partially Supported | Minor | Medium |
| C-01 | Electron-type devices, mobility | 1 | Partially Supported | Minor | Medium |
| C-02 | CNP at -4 V | 2 | Partially Supported | Major | Medium |
| C-03 | AHE resistance falls with positive gate | 1 | Supported | none | High |
| C-04 | AHE almost quenched in S6-F | 2 | Partially Supported | Minor | High |
| C-05 | TC from Arrott plots | 2 | Unsupported | Major | High |
| C-06 | TC tuned with about 10 V | 2 | Unsupported | Critical | Medium |
| C-07 | Sharp enhancement at CNP in S6-F | 2 | Unsupported | Major | High |
| C-08 | S5-F nearly constant | 2 | Partially Supported | Minor | Medium |
| C-09 | Quenched to 12 K across gate range | 2 | Contradicted | Critical | High |
| C-10 | Field of 1 MV/cm | 1 | Contradicted | Major | Medium |
| C-11 | Sensitivity 10 K per MV/cm | 2 | Unsupported | Critical | Medium |
| C-12 | Saturates near CNP | 2 | Unsupported | Critical | High |
| C-13 | Screening explains the two devices | 2 | Unsupported | Major | Medium |
| D-01 | DFT band alignment | 2 | Supported | none | Low |
| D-02 | Model shows non-monotonic gate response | 2 | Partially Supported | Minor | Medium |
| D-03 | Thinner InMnAs enables quenching | 2 | Unsupported | Minor | High |
| E-01 | Coercivity rises at negative gate | 1 | Contradicted | Minor | High |
| E-02 | Non-monotonic TC needs DSM interaction | 3 | Unsupported | Critical | High |
| E-03 | AHE tuning shows control of FM order | 2 | Partially Supported | Major | Medium |
| E-04 | TC and AHE amplitude peak near CNP | 3 | Contradicted | Critical | High |
| E-05 | Excess conductance argues against InMnAs alone | 2 | Partially Supported | Major | Medium |
| E-06 | Dirac electrons likely mediate FM | 3 | Unsupported | Major | High |
| E-07 | PNR detects Cd3As2 magnetization | 2 | Cannot Evaluate | Minor | High |
| F-01 | Earlier tuning was modest and monotonic | 1 | Partially Supported | Minor | Medium |
| F-02 | Mn doping segregates | 1 | Supported | none | High |
| F-03 | Platform for emergent phenomena | 1 | Supported | none | Medium |
| F-04 | Results qualitatively different | 3 | Unsupported | Major | High |
| F-05 | Path to room temperature | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ohno et al., doi:10.1038/35050040 | abstract | confirmed |
| C-002 | Dietl & Ohno, doi:10.1103/RevModPhys.86.187 | full_text | corrected |
| C-003 | Chiba et al., doi:10.1063/1.2362971 | abstract | confirmed |
| C-004 | Islam et al., arXiv:2403.18485 | full_text | confirmed |
| C-005 | Lygo et al., doi:10.1103/PhysRevLett.130.046201 | full_text | confirmed |
| C-006 | Kealhofer et al., doi:10.1103/PhysRevB.104.035435 | full_text | confirmed |
| C-007 | Kealhofer et al., doi:10.1103/PhysRevX.10.011050 | abstract | confirmed |
| C-008 | Liu et al., doi:10.1103/PhysRevLett.102.156603 | full_text | confirmed |
| C-009 | Mitra et al., doi:10.1103/PhysRevMaterials.7.094201 | full_text | confirmed |
| C-010 | Xiao et al., doi:10.1103/PhysRevMaterials.6.024203 | full_text | confirmed |
| C-011 | Rice et al., arXiv:2601.18989 | full_text | confirmed |
| C-012 | Ruotolo et al., doi:10.1063/1.1757658 | abstract | confirmed |
| C-013 | Tu et al., doi:10.1063/1.4948692 | abstract | confirmed |
| C-014 | Arrott et al., doi:10.1103/PhysRev.108.1394 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Sections I-V) was not supplied; claims resting on it were not judged.
- No raw data. Plot readings carry the stated uncertainties; the ρxy/ρxx² estimates combine 2 K and 6 K data.
- References read only as abstracts: [18], [24], [26], [32], [36], Arrott 1957. Preprint versions were read for [15], [17], [19], [31], [33]; [30] as an accepted manuscript.
- References not on the reading list were checked only as records.
- DFT, STEM and PNR analyses were not independently assessed.
