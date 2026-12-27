# Review of "A tunable multi-gated platform for superlattice engineering in bilayer graphene"

| | |
|---|---|
| Paper | arXiv:2611.20998v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports bilayer graphene over a patterned graphite gate (50 nm triangular holes), with top and silicon gates, and reads the extra resistance peaks that appear under patterned-gate bias as superlattice miniband gaps that agree with a band calculation. The device work and the observation of gate-dependent extra peaks stand. The miniband reading does not: the extra peaks in the main device move continuously with gate voltage instead of sitting at densities fixed by the unit cell, and the calculated maps that appear to agree place the chemical potential by a free-particle formula that ignores the calculated bands.

**In plain language.** The researchers built an electronic "artificial lattice" by placing a perforated electrode under two sheets of carbon. They do see new features in the electrical resistance when that electrode is charged. But features caused by such a lattice should appear at a fixed number of electrons per lattice cell, and these do not. The computer calculation offered in support does not count electrons from its own energy levels.

## 2. What the paper establishes

- A triple-gate bilayer graphene device with a patterned graphite gate and a plain-gate control region was made, with D1 mobility of 2e5 to 3.4e5 cm^2/Vs (A-01, A-03, C-01).
- Biasing the patterned gate produces extra resistance peaks that are absent over the plain gate, in two sweep directions and both polarities (C-02, C-03, C-07).
- The peaks remain visible to about 100 K, flatten at low temperature and are activated at high temperature with a scale of tens of meV (D-01, D-02, D-03).
- The Hall response changes sign several times (E-01).
- Back-gate voltage changes the features in D1 and D2 and produces extra quantum Hall minima in D2, whose origin the paper leaves open (F-01, F-02, F-04).
- The plotted model bands behave as described, within the model's assumptions (B-02, B-05).
- The paper states that its activation energies depend on the fit window and shows it (Fig. S10).

## 3. Main problems

### 3.1 Critical

#### I-1: The extra peaks do not sit at miniband fillings (C-04, G-03; also C-05, C-06, Major)

For a 50 nm triangular lattice one filled fourfold miniband is 1.85e15 m^-2, which with the paper's capacitance (2.36e-3 F/m^2) is 0.125 V of top gate. Whatever the strength of the potential, a full-miniband gap belongs at a multiple of that. In Fig. S5b the IS2 peak moves from -0.09 V to -0.41 V as V_SL goes from 1.4 to 4.4 V, and IS3 from +0.23 to +0.33 V: 0.7 to 3.3 miniband fillings, continuously. The choice of neutrality offset does not remove this, because the separation between the peaks at a given V_SL is itself a density difference and it grows continuously. The paper converts these positions into a "period" that changes from about 65 to 29 nm (Fig. S5c) and attributes this to electrostatics. Electrostatics can change the amplitude and shape of a periodic potential, not its period. Gate-defined superlattices in the cited literature, including the bilayer device whose model the paper adopts, show peaks at fillings fixed by the cell [C-001] [C-002]; so does patterned-graphite monolayer graphene [C-003].

![Peak positions and the period inferred from them](figures/figS5_peak_positions.png)

*What to look at: in b the IS2 and IS3 positions slant with V_SL; in c the inferred "period" L halves. From Fig. S5 of Bhowmik et al., arXiv:2611.20998v1; CC BY 4.0; cropped and resized.*

A possible ordinary explanation (speculative, not tested by this review): hole centres and surrounding regions reach local neutrality at different top-gate voltages, offset in proportion to V_SL, and each opens a displacement-field gap. The paper's own simulated density contrast is large enough for this. It would be disfavoured if the peaks sat at V_SL-independent multiples of 4/A or gave Landau fans from such fillings.

D4 is the exception: its marked features do not move over V_SL = -0.3 to -0.6 V (F-07). No density conversion is given, so it cannot yet be said to show minibands.

#### I-2: The theory maps do not test the data (B-04, B-03)

Eq. S4 sets µ = ħ²πn/m*. The values marked in Fig. S30 are exactly 70.6 meV per volt of V_TG - V_D, equal at V_SL = 2 and 3 V where V_TG - V_D is equal, so µ was not obtained from the computed bands, although the main text says it was "self-consistently updated". At point I (V_TG - V_D = -0.25 V, two full minibands of holes) µ is drawn inside the neutrality gap. With filling counted from the bands, each miniband gap would stay near a fixed V_TG - V_D in Figs. 2g,i, within tens of mV. The slanted lines that resemble the data come from reading a growing gap energy against a fixed parabola. The paper calls the agreement qualitative; the model's electron-hole asymmetry does not depend on µ, but matching it to IS2 and IS3 presupposes that they are miniband gaps (I-1).

![Calculated map and the chemical potential at point I](figures/figS30_fermi_level.png)

*What to look at: at point I, -0.25 V from neutrality, µ (-17.66 meV) lies in the central gap, where the carrier density must be zero. From Fig. S30 of Bhowmik et al., arXiv:2611.20998v1; CC BY 4.0; panel a and panel I cropped and rearranged.*

### 3.2 Major

#### I-3: "Consistent with theory" gaps rest on a tuned parameter (D-06)

The screening parameter α = 0.55 was chosen because it "yields a gap consistent with experimental estimates" (p. 33). The interlayer term scales as (1-2α), so α = 0.51 gives a fifth of it. The amplitudes are also doubled by a density of states that omits a factor of two (I-4). The miniband gap corresponding to IS2 in Fig. 1c,d is about 8-10 meV against about 40 meV measured. The paper says order-of-magnitude and qualitative, and that much holds; it is not an independent confirmation. A prediction with independently fixed parameters would be one.

#### I-4: Potential amplitudes use half the density of states (B-01)

The text takes D = m*/(πħ²); bilayer graphene has 2m*/(πħ²) with spin and valley [C-004]. The quoted 64.6 meV/V and 4.54 meV/V become about 32 and 2.3 meV/V before α. The paper's own Fig. S5d is consistent with fourfold degeneracy.

#### I-5: Reconfiguration is shown; band design is not (F-05)

Gate combinations plainly change the transport (Fig. 4, S22-S23). No measurement is matched to a designed band structure.

#### I-6: D4 does not yet exclude inhomogeneity (F-07)

The D4 features are stationary in V_SL, but their fillings are not given and the test says nothing about D1.

## 4. Minor and cosmetic points

- A-04: the back gate acts through the holes, but the patterned gate reaches them too; the cross-talk in displacement field is not quantified.
- E-03: the multiple gaps are supported by activation (Figs. S7, S8), not by the Hall signs, which do not identify miniband gaps.
- F-06: "precisely" and "superior" are not backed by a comparison with earlier devices.
- A-02: the "2-3 × 10^5" mobility does not cover D2 (1.5-2e5) or D3 (0.9-1e5).
- D-04: IS2 is visible well below |V_SL| = 3.6 V (Figs. S5b, S7b); gap values move by about 10 meV with the fit window (stated by the paper), the error bars omit this, and Fig. 3c and S9c differ.
- D-05: the graphite-versus-metal gate explanation cannot apply to two sweeps of one device [C-006].
- E-02: arrows and sign changes are offset by up to about 0.15 V; the n_H unit should evidently be cm^-2; the dotted line in the Fig. 3e caption is missing.
- E-04: the correlation origin of the small peak is untested.
- F-03: the back gate strengthens a feature not shown to be a miniband gap.
- G-04: priority of the three-gate device could not be checked.
- Cosmetic: "Section III A" does not exist; "Fig. 4a,d" is cited for D2; Fig. S21 cites Fig. S14 for Fig. S20; hole diameter is 30 nm in one place and 25 nm in another; Cr/Au thicknesses differ between Methods and supplement.

## 6. References

Deep-dives on nine sources (preprint versions). [16], [18], [19], [25], [33], [40], [41] and Barcons Ruiz et al. support the use made of them or the benchmark drawn from them. [35] supports lower disorder in graphite-gated devices but not the use made of it for two sweeps of one device. [18] is notable: its peaks are stationary at integer fillings, the behaviour absent here. A correction notice exists for [37], a background citation; it was not read.

## 7. Methods

Sound: the patterned-gate fabrication with a plain-gate control, two sweep directions, a described COMSOL geometry, four devices, and disclosure of the fit-window sensitivity. Gaps: no filling analysis or fans for the secondary features (Topic 2); density of states, chemical potential and α in the model (Topic 3); window dependence of the gaps (Topic 4); Hall units and antisymmetrization (Topic 5); no data or code statement (Topic 6).

## 8. What would settle the open questions

The first two are the smallest set that resolves the Critical findings.

1. Replot all devices against n in units of 4/A, with Landau fans from each secondary feature; show whether any feature is stationary across V_SL.
2. Recompute Figs. 2g,i with µ(n) from the integrated band density of states, fourfold degeneracy and independently fixed α.
3. Fit the gaps with hopping included, or measure them by bias spectroscopy.
4. A simulation of hole-centre and surround density and displacement field per volt of each gate, and a two-region transport model as the null.
5. Deposit data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Device architecture | established |
| B-04: Calculated maps agree with experiment | contradicted |
| C-04: Insulating states characteristic of minibands | contradicted |
| D-03: Activated gaps and their values | established |
| D-06: Gaps consistent with theory | established in part |
| E-01: Hall sign changes | established |
| F-05: Reconfigurable superlattice and band design | established in part |
| G-03: Realization of minibands | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device architecture | 1 | Supported | none | High |
| A-02 | Mobility of the devices | 1 | Contradicted | Minor | High |
| A-03 | Gate geometry achieved | 1 | Supported | none | Medium |
| A-04 | Independent control of holey and non-holey regions | 2 | Partially Supported | Minor | Medium |
| B-01 | Potential amplitudes of the model | 2 | Contradicted | Major | High |
| B-02 | Band reconstruction with V_SL | 1 | Supported | none | Medium |
| B-03 | Chemical potential in the calculated maps | 2 | Contradicted | Major | High |
| B-04 | Calculated maps agree with experiment | 2 | Contradicted | Critical | High |
| B-05 | Electron-hole asymmetry of the model gaps | 1 | Supported | none | Medium |
| C-01 | Single peak in the unpatterned region | 1 | Supported | none | High |
| C-02 | Extra peaks under patterned-gate bias | 2 | Supported | none | High |
| C-03 | Peaks mirror with polarity | 1 | Supported | none | High |
| C-04 | Insulating states characteristic of minibands | 2 | Contradicted | Critical | High |
| C-05 | Voltage-dependent effective period | 3 | Contradicted | Major | High |
| C-06 | Dispersive features distinct from moiré | 2 | Unsupported | Major | High |
| C-07 | Robust against sweep configuration | 1 | Supported | none | High |
| D-01 | Insulating behaviour to high temperature | 1 | Supported | none | High |
| D-02 | Hopping at low temperature | 1 | Supported | none | Medium |
| D-03 | Activated gaps and their values | 2 | Supported | none | Medium |
| D-04 | V_SL dependence of the gaps | 2 | Partially Supported | Minor | Medium |
| D-05 | Larger gaps attributed to the graphite gate | 2 | Unsupported | Minor | High |
| D-06 | Gaps consistent with theory | 2 | Partially Supported | Major | Medium |
| E-01 | Hall sign changes | 1 | Supported | none | High |
| E-02 | Sign changes at the resistance peaks | 1 | Partially Supported | Minor | Medium |
| E-03 | Hall data validate multiple gaps | 2 | Partially Supported | Minor | Medium |
| E-04 | Correlation-induced extra peak | 3 | Unsupported | Minor | Medium |
| F-01 | Back gate splits the peak in D1 | 1 | Supported | none | High |
| F-02 | Back-gate-induced secondary feature in D2 | 1 | Supported | none | High |
| F-03 | Third gate reinforces the effect in D3 | 2 | Partially Supported | Minor | Medium |
| F-04 | Extra quantum Hall minima | 1 | Supported | none | High |
| F-05 | Reconfigurable superlattice and band design | 2 | Partially Supported | Major | High |
| F-06 | Superior tuning compared with earlier designs | 2 | Unsupported | Minor | Medium |
| F-07 | D4 excludes inhomogeneity | 2 | Partially Supported | Major | Medium |
| G-01 | Minibands motivate the platform | 1 | Supported | none | High |
| G-02 | Limits of twisted systems | 1 | Supported | none | Medium |
| G-03 | Realization of minibands | 2 | Unsupported | Critical | High |
| G-04 | First three-gated architecture | 2 | Cannot Evaluate | Minor | Low |
| G-05 | Extendable to complex lattices | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Forsythe et al., Band structure engineering of 2D materials using patterned dielectric superlattices, Nature Nanotechnology 13, 566 (2018) | full_text | confirmed |
| C-002 | J. Sun et al., Signature of correlated insulator in electric field controlled superlattice, Nano Letters 24, 13600 (2024) | full_text | confirmed |
| C-003 | D. Barcons Ruiz et al., Engineering high quality graphene superlattices via ion milled ultra-thin etching masks, Nature Communications 13, 6926 (2022) | full_text | confirmed |
| C-004 | E. McCann and M. Koshino, The electronic properties of bilayer graphene, Reports on Progress in Physics 76, 056503 (2013) | full_text | confirmed |
| C-005 | R. Huber et al., Gate-tunable two-dimensional superlattices in graphene, Nano Letters 20, 8046 (2020) | full_text | confirmed |
| C-006 | E. Icking et al., Transport spectroscopy of ultraclean tunable band gaps in bilayer graphene, Advanced Electronic Materials 8, 2200510 (2022) | full_text | confirmed |
| C-007 | T. Taychatanapat and P. Jarillo-Herrero, Electronic transport in dual-gated bilayer graphene at large displacement fields, Phys. Rev. Lett. 105, 166601 (2010) | full_text | confirmed |
| C-008 | K. Zou and J. Zhu, Transport in gapped bilayer graphene: the role of potential fluctuations, Phys. Rev. B 82, 081407(R) (2010) | full_text | confirmed |
| C-009 | S. A. A. Ghorashi et al., Topological and stacked flat bands in bilayer graphene with a superlattice potential, Phys. Rev. Lett. 130, 196201 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- All nine cited sources were read as arXiv preprints, relevant passages only; published versions were not opened.
- Raw data and code are not available; all numbers from plots are read from the PDF.
- The arXiv listing abstract was not compared word for word with the PDF.
- The two-region explanation is a hypothesis; no transport simulation of it was run.
- The model code was not seen; the finding on µ rests on Eq. S4 and the values printed in Fig. S30.
- References [2], [3], [6]-[11], [13], [14], [23], [24], [26]-[29], [32], [38], [39] were not checked.
