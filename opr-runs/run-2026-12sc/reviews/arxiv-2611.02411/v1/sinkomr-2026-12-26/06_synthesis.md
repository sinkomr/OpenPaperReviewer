# Review of "Gate-tunable superconductor-semiconductor coupling and its impact on zero-energy modes in PbTe-Pb nanowires"

| | |
|---|---|
| Paper | arXiv:2611.02411v1 (listed as Phys. Rev. B 114, L231407; published text not opened) |
| Notices on the paper | none found on the arXiv listing; publisher page not reached |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports tunnelling spectroscopy on a PbTe-Pb nanowire with a top "super gate" (VSG). At low VSG it finds a superconducting gap and zero-bias peaks that stay near zero over about 0.14-0.30 T; at high VSG the gap is smaller and only narrow crossings remain. The spectra and the contrast between them hold up, including under a re-processing of the deposited raw data. The central statement, a "direct link" between superconductor-semiconductor coupling and these peaks, is established only as a correlation with gate setting in one device. The main reason is that VSG, together with the retuned tunnel gate, also changes the chemical potential, the barrier and the dot configuration, and no measurement separates them.

**In plain language.** The authors turn a voltage knob on a tiny superconducting wire and see a signal of interest at some settings and not at others. The signal is real in their data. What the data do not show is which of several things the knob changes is responsible. The paper itself says the signal is not proof of the exotic "Majorana" states.

## 2. What the paper establishes

- A gate-dependent induced gap in two devices, strongly reduced at high VSG (A-01, A-08).
- A clean gap at low VSG (B-01), and gap values well below those of PbTe-Pb devices without the spacer layer (A-07).
- In the strong-coupling scans, sharp crossings at low field and long flat near-zero peaks at higher field (B-02, B-04, B-07, B-09). Re-processing the raw data puts the Fig. 2b peak within 25 µV of zero from 0.130 to 0.307 T.
- The peak stays at zero along both gate-compensated sweeps of Fig. 3 (B-06, B-07, B-11), within the resolution set by its width.
- Long flat peaks are absent in the informative scans at VSG 3.45-4 V (C-02, C-03).
- The paper limits its Majorana reading appropriately (E-03).
- The raw data are deposited and were sufficient to re-process the spectra.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The link to "coupling" is not separated from other gate effects (E-01, C-06)

Field scans show robust peaks at VSG 1.5-2.04 V and none at 2.48 V or at 3.45 V and above, and the gap is on average larger where they appear. But VSG also shifts the chemical potential (the paper's own alternative explanation, C-04), and the tunnel gate differs between the regimes by several volts (3.8-4.9 V at strong coupling, 1.8 to -1.5 V at weak), so barrier and dot states change too. Fig. 1d gives the same gap, 0.30 meV, at 2 and 3 V, while the peak splits above 2.2 V on one gate path (Fig. S6e). The second device has a larger gap at negative VSG and no robust peaks (Fig. S7). The continuous transition (C-06) rests on single-field gate sweeps along different paths, which behave differently; the field scan at 2.48 V, on one of those paths, shows only a crossing. Electric fields are known to change coupling, g, spin-orbit strength and density together [C-005]. The paper states that reproducibility in more devices is still to be shown; it does not state the separation problem. Its introduction counts a change of µ through charge transfer as part of coupling, but the gates also move µ and the barrier directly.

*Narrower statement that is established:* in one device, long near-zero peaks occur at low super-gate voltages and not at high ones.

*To resolve:* vary coupling at fixed µ and barrier (dual-side gating or simulation-calibrated gate pairs), with field scans at stepped VSG, in more than one device.

#### I-2: "Smaller and softer" gap is weaker than stated between 1 and 4 V (A-03, C-01)

Fig. 1d plots one line cut per VSG with no spread. Other figures of the same device give different values at the same VSG: about 0.34 meV at 2 V (Fig. 2b) against 0.30; 0.23 and 0.30 meV at 4 V (Figs. 2d, S5b) against 0.27. The red points below are from the deposited data. At 2.48 V the re-read gap (0.26 meV) is below one of the 4 V values. A decline survives between the paper's strong (1-2 V) and weak (4-5 V) settings when spectra are pooled, so the trend is supported on average. Softness also rises on average but depends on the measure: in Fig. 1c the subgap-to-peak ratio rises up to 5 V, whereas subgap-to-outside conductance is highest at 4 V and lowest at 5 V, and several 3.45-4 V spectra fall within the strong-coupling range. The informative absence of robust peaks is at 3.45-4 V, where the difference in gap is moderate.

![Gap against super-gate voltage from Fig. 1d and from other figures of the same device](figures/gap_vs_vsg.png)

*Compare the spread of points at one voltage with the step between voltages. Redrawn from the Fig. 1d values of Li et al., arXiv:2611.02411v1, with the reviewer's re-reading (half the separation of the zero-field coherence peaks) of the raw data for Figs. 2, 3, S4, S5 and S6j (Fig. 3g omitted: its two peaks are asymmetric) from the authors' Zenodo deposit (CC BY 4.0).*

*To resolve:* extract Δ and a hardness ratio from every zero-field spectrum by one stated rule and plot them against VSG.

#### I-3: The robust region is not shown to span more than 1 V (B-12)

Field scans with long flat peaks are at VSG 1.5-2.04 V. The only scan between that range and 3.45 V, at 2.48 V (Fig. S6j), shows branches that cross zero near 0.16 T and part again. It sits on the sweep lines of Fig. S6d,f, so their near-zero peaks at 0.16 T, up to about 2.8 V, do not show robustness in field. The authors could answer that another VTG at 2.48 V might give a robust peak; no such scan is shown.

*Narrower statement that is established:* robust peaks over about 0.5 V of super-gate voltage.

*To resolve:* field scans at several VSG between 2 and 3 V.

## 4. Minor and cosmetic points

- A-02: the four listed gap values are single settings; give a spread.
- D-02: "typically <10" for InSb and InAs is contradicted by the paper's own ref. [7], which uses g = 40 [C-002], and by the range 4-50 quoted for InAs-Al in ref. [31] [C-003]. "An order of magnitude larger" should be narrowed.
- D-03: "~1 T typically required in III-V" holds for many experiments [C-002, C-012] but not for ref. [3], which reports zero-bias states from about 100 mT [C-001]. No source is given for the comparison.
- D-01: g = 110-270 is consistent in size with slopes in the data, but the states and fits are not identified. D-04: the orbital origin is plausible, not isolated.
- E-04: the statement that the spacer layer enables robust peaks cites ref. [42], which reports hard gaps on a different substrate composition and nothing about such a spacer or about zero-bias peaks [C-004]. No comparison data are shown.
- A-05: no calculation shows that a top gate on the Pb side of the wire moves the wave function away from Pb; the III-V analogy uses a different gate geometry.
- A-04, A-06: "increasing subgap conductance" and "dramatic" need numbers.
- B-05: peak widths are 55-130 µV and change with field, several times 3.5 kBT at 50 mK; thermal broadening alone is unlikely.
- B-08: the scan of Fig. 3j is weak (about 0.01-0.03 of 2e²/h above background at 0.20-0.24 T); state the criterion for "robust".
- B-10: no modelling ties the second level to a finite-size version of gap reopening.
- C-04: the µ explanation is offered without a measure of µ. C-05: the 5 V data are too noisy for an absence to say much.
- E-02: no design guideline is stated beyond a gate range. E-08: the deposited notebook needs a package that is not included.
- E-05 (cosmetic): ref. [17] does not simulate a quantum dot as such.
- Not stated in the paper but present in the processing: a fixed -0.175 mV bias offset and a 3700 Ω series resistance. The offset checks out against gap symmetry; both should be in the methods.

## 6. References

Refs. [32] and [31] support gate-tunable coupling in III-V hybrids. [63]-[65] and [67] support their use; [66] and [17] in part. [42] supports the no-interlayer gap size but not the interlayer claim. [7] does not agree with the g comparison made, and [3] is an exception to the onset comparison. All were read as preprints. Ref. [7] carries a publisher correction whose content was not read. Ref. [60], one of four supports for orbital g enhancement, carries an expression of concern [C-019] and an erratum [C-020]. The other references were checked for record only, or not at all.

## 7. Methods

Sound: tunnelling spectroscopy with several field planes and gate-compensated sweeps; zero-bias calibration confirmed from the data; raw data deposited. Gaps: instrument corrections not stated; gap extraction without spread; no criterion for "robust"; coupling not separated from µ and barrier; total number of devices and how gate settings were chosen not stated; analysis package missing from the deposit.

## 8. What would settle the open questions

1. Field scans at stepped VSG with µ and barrier held by calibrated compensation (smallest set for I-1).
2. The same in further devices, reporting those without robust peaks.
3. Δ and hardness from all zero-field spectra by one rule (I-2).
4. An electrostatic simulation of the cross-section, giving lever arms and wave-function weight.
5. A stated robustness criterion; peak width against temperature and barrier transmission.
6. Non-local conductance, to test for bulk gap closing.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: tunable coupling demonstrated | established |
| A-03: gap systematically smaller and softer | established in part |
| B-01: clean gap in strong coupling | established |
| B-02: robust and non-robust ZBPs in distinct field ranges | established |
| C-01: gap narrow and soft at high gate | established in part |
| C-02: robust ZBPs disappear, non-robust persist | established |
| E-01: direct link between coupling and robust ZBPs | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | gate tunability of the coupling | 2 | Supported | none | Medium |
| A-02 | the four gap values | 2 | Partially Supported | Minor | High |
| A-03 | systematically smaller and softer gap | 2 | Partially Supported | Major | Medium |
| A-04 | softer with more positive gate | 1 | Partially Supported | Minor | Medium |
| A-05 | wave function pulled away from Pb | 2 | Unsupported | Minor | Medium |
| A-06 | dramatic modulation | 2 | Partially Supported | Minor | Medium |
| A-07 | strong coupling is intermediate | 1 | Supported | none | High |
| A-08 | second device | 1 | Supported | none | High |
| B-01 | clean gap | 1 | Supported | none | High |
| B-02 | two kinds of ZBP in distinct field ranges | 2 | Supported | none | High |
| B-03 | angular range | 1 | Supported | none | Medium |
| B-04 | field range of the robust ZBP | 1 | Supported | none | High |
| B-05 | low peak height explanation | 1 | Partially Supported | Minor | Medium |
| B-06 | stable under the chemical-potential gate | 1 | Supported | none | Medium |
| B-07 | stable while dot states cross | 2 | Supported | none | High |
| B-08 | every scan shows robust ZBPs | 2 | Partially Supported | Minor | Medium |
| B-09 | emerge from coalescing levels | 1 | Supported | none | High |
| B-10 | crossover equivalent to gap reopening | 2 | Partially Supported | Minor | Medium |
| B-11 | pinned over B, VSG and VTG | 2 | Supported | none | Medium |
| B-12 | prevalence over more than 1 V | 2 | Partially Supported | Major | Medium |
| B-13 | dot state can mimic | 1 | Supported | none | Medium |
| C-01 | narrow and soft gap at high gate | 2 | Partially Supported | Major | Medium |
| C-02 | robust ZBPs gone at high gate, non-robust stay | 2 | Supported | none | Medium |
| C-03 | no robust ZBPs at 4 V | 1 | Supported | none | High |
| C-04 | µ raises the onset field | 2 | Unsupported | Minor | Medium |
| C-05 | everything vanishes at 5 V | 1 | Partially Supported | Minor | Medium |
| C-06 | gradual degradation | 2 | Partially Supported | Major | Medium |
| D-01 | g-factor range | 2 | Partially Supported | Minor | Medium |
| D-02 | g ten times III-V | 2 | Contradicted | Minor | High |
| D-03 | onset field versus III-V | 2 | Partially Supported | Minor | Medium |
| D-04 | orbital origin of g | 2 | Partially Supported | Minor | Medium |
| E-01 | direct link between coupling and robust ZBPs | 3 | Partially Supported | Major | High |
| E-02 | guidelines | 2 | Partially Supported | Minor | Medium |
| E-03 | consistent with Majoranas, not proof | 2 | Supported | none | High |
| E-04 | interlayer enables robust ZBPs | 2 | Unsupported | Minor | High |
| E-05 | consistent with a dot simulation | 1 | Partially Supported | Cosmetic | Medium |
| E-06 | theory on dot robustness | 1 | Supported | none | Medium |
| E-07 | gap visibility theory | 1 | Supported | none | Medium |
| E-08 | data and code available | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. Mourik et al., Signatures of Majorana fermions in hybrid superconductor-semiconductor nanowire devices, Science 336, 1003 (2012) | full_text | confirmed |
| C-002 | Ö. Gül et al., Ballistic Majorana nanowire devices, Nature Nanotechnology 13, 192 (2018) | full_text | confirmed |
| C-003 | S. Vaitiekėnas et al., Effective g factor of subgap states in hybrid nanowires, Physical Review Letters 121, 037703 (2018) | full_text | confirmed |
| C-004 | Y. Gao et al., Hard superconducting gap in PbTe nanowires, Chinese Physics Letters 41, 038502 (2024) | full_text | confirmed |
| C-005 | M. W. A. de Moor et al., Electric field tunable superconductor-semiconductor coupling in Majorana nanowires, New Journal of Physics 20, 103049 (2018) | full_text | confirmed |
| C-006 | E. Prada, P. San-Jose, R. Aguado, Transport spectroscopy of NS nanowire junctions with Majorana fermions, Physical Review B 86, 180503 (2012) | full_text | confirmed |
| C-007 | T. D. Stanescu, S. Tewari, J. D. Sau, S. Das Sarma, To close or not to close, Physical Review Letters 109, 266402 (2012) | full_text | confirmed |
| C-008 | E. Prada, R. Aguado, P. San-Jose, Measuring Majorana nonlocality and spin structure with a quantum dot, Physical Review B 96, 085418 (2017) | abstract | confirmed |
| C-009 | D. J. Clarke, Experimentally accessible topological quality factor for wires with zero energy modes, Physical Review B 96, 201109 (2017) | abstract | confirmed |
| C-010 | A. Vuik, B. Nijholt, A. Akhmerov, M. Wimmer, Reproducing topological properties with quasi-Majorana states, SciPost Physics 7, 061 (2019) | abstract | confirmed |
| C-011 | R. V. Mishmash, D. Aasen, A. P. Higginbotham, J. Alicea, Approaching a topological phase transition in Majorana nanowires, Physical Review B 93, 245404 (2016) | abstract | confirmed |
| C-012 | M. T. Deng et al., Majorana bound state in a coupled quantum-dot hybrid-nanowire system, Science 354, 1557 (2016) | full_text | confirmed |
| C-013 | Publisher correction to Gül et al., Nature Nanotechnology (2024) | metadata | unverified |
| C-014 | R. Li et al., data deposit, Zenodo (2026) | full_text | confirmed |
| C-015 | C.-X. Liu, J. D. Sau, T. D. Stanescu, S. Das Sarma, Andreev bound states versus Majorana bound states in quantum dot-nanowire-superconductor hybrid structures, Physical Review B 96, 075161 (2017) | abstract | confirmed |
| C-016 | H. Pan and S. Das Sarma, Physical mechanisms for zero-bias conductance peaks in Majorana nanowires, Physical Review Research 2, 013377 (2020) | abstract | confirmed |
| C-017 | S. Takei et al., Soft superconducting gap in semiconductor Majorana nanowires, Physical Review Letters 110, 186803 (2013) | abstract | confirmed |
| C-018 | G. W. Winkler et al., Orbital contributions to the electron g factor in semiconductor nanowires, Physical Review Letters 119, 037701 (2017) | abstract | confirmed |
| C-020 | Erratum for ref. [60], Science (2025) | metadata | unverified |


## Appendix C: Limits of this review

- Ref. [60]'s expression of concern and erratum were confirmed as records only.
- The published version and any publisher notice were not opened (HTTP 403).
- All cited papers were read as arXiv preprints, several as abstracts only; relevant passages were found by search, not by reading each in full.
- The correction to ref. [7] was not read.
- Raw-data values come from the reviewer's own script using the notebook's parameters; the authors' notebook was not run. The deposit was not compared file by file with every figure.
- Peak-position and field-span numbers use a 25 µV window chosen by the reviewer.
- Three claim quotations cross page or column breaks and were checked by eye, not mechanically.
| C-019 | Editorial Expression of Concern on ref. [60], Science (2021) | metadata | unverified |
