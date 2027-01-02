# Review of "Candidate for a Fractional Topological Insulator in Twisted MoTe2"

| | |
|---|---|
| Paper | arXiv:2601.18508v4 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that at hole filling ν = −4/3 twisted MoTe2 (3.7° and 3.9°) shows no circular dichroism in a field window of a few mT, switching sharply and hysteretically to strongly valley-polarized states, and proposes a fractional topological insulator (FTI) candidate. The field-induced switching is well shown, in transient and static reflectance, on two devices and several spots. The interpretation goes further than the data. In the window the transient signal is absent in both helicities and the plotted zeros are set by the analysis, so equal valley populations are not measured. In one device, and in some loops and spots of another, one sweep direction is fully polarized at zero field. The calculations support close competition between sectors but not an FTI at the unmodified interaction. The single most important reason for caution is that the "unpolarized" state is identified from a missing signal.

**In plain language.** The authors see a material's magnetic signal switch on suddenly when a very weak magnet is applied at one particular electron density. That is a clear and interesting effect. Whether the "off" state is the exotic topological state they suggest is not yet shown. Other states would look the same to this measurement.

## 2. What the paper establishes

- A window without circular dichroism at ν = −4/3 bounded by sharp, hysteretic switching, in D1 and D2 (B-03, B-07), also visible without the pump (ED Fig. 7).
- The same pattern with σ+ or linear pump (A-03) and at delays up to 1.2 ns.
- Devices and contrast method (A-01, A-02), a resistive feature near this filling in cited transport (E-04), and loss of the window at |D| of about 0.1 V/nm (C-05).
- No other filling shows the switching in gate maps at 0 and −6 mT (C-06), and the data are consistent with, though not diagnostic of, an FTI (E-02).
- The calculations show that band mixing can favour the non-polarized sector in small clusters (D-01), and the paper states their finite-size limits.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The unpolarized state is read from a missing signal (B-02, B-06)

Between the switching fields neither σ+ nor σ− shows an AP feature. The zero-signal regions are removed before fitting (Methods 6), so ⟨Sz⟩ = 0 there is not a measured ratio. At ν = −2, identified as non-polarized, both helicities respond strongly and equally (ED Fig. 10). What the data show is no net dichroism, transient or static (static spectra are finite in both helicities but do not resolve the AP there); they do not show 2/3 hole per cell in each valley, zero susceptibility or a gap in each valley. Resolve with fitted static oscillator strengths for both helicities in the window.

#### I-2: Zero field does not always give zero magnetization (B-08)

In D2, the backward sweep stays at ⟨Sz⟩ = −1 from +5 mT through 0 down to about −1.8 mT (Fig. 2n, 2r). At D1 spots 3, 5 and 6 one branch is also ±1 at 0 mT (ED Fig. 4), and so is the forward sweep of ED Fig. 7 (window about +1 to +3.5 mT). D1 in Fig. 2i does have the window around zero. A hysteretic magnet with an intermediate step would look like this. Resolve with zero-field-cooled data and a calibrated zero of field.

#### I-3: The valley fillings of the polarized states are not determined (B-05)

Outside the window ⟨Sz⟩ = ±1. With the paper's Eqs. 1-2, the assigned state (−1, −1/3) would give 0.5. The paper notes that for −1.3 < ν < −1 only one helicity appears, which could reconcile this, but then the AP weight does not measure the minority filling. Full polarization is argued against from the absence of a second transition up to 6 T and small-cluster ED. Resolve with a Streda or Hall measurement of the outer states.

#### I-4: Switching-field range (B-04)

Read values run from about 0.3 to 10 mT at 1.6 K (Fig. 2; Fig. 3b1; ED Figs. 4, 5), wider than "2-6 mT". The mT scale itself holds.

#### I-5: Probe back-action is not excluded (C-01, C-03)

Methods 7 compares the fluence of one probe pulse with a 10 s threshold fluence, and its threshold flux is about 100× too low. Its own probe numbers disagree (200 nW stated; 60-70 nW from pulse energy and fluence). Either way the probe power is 0.6-2× the 100 nW the paper quotes for switching, not four orders of magnitude below; only part of the broadband probe is resonant, which the paper does not quantify. Published work on ν = −1 and −2/3 finds loops disturbed by tens to hundreds of nW (arXiv:2508.19063; arXiv:2508.18639; preprints read, not the published versions). The switching is not a pump transient (ED Figs. 6, 7), and changing the pump fluence leaves critical fields similar (ED Fig. 2g-l), but neither varies the probe. Resolve with a probe-power series.

#### I-6: Twist-angle selectivity rests on one device per angle (C-07)

One device each stands for 4.0° and 3.3°, with ν extrapolated from 0 to −1, while loops vary strongly from spot to spot in D1. Resolve with more devices and spots.

#### I-7: The calculations are summarized more strongly than they are (D-02, D-03)

The sub-meV differences are sector energies on 9-16 sites, not energies of an identified FTI; on 36 sites at λ = 1 the ground state is fully polarized. Near degeneracy does not explain mT switching: mT fields supply about 1 µeV per moiré cell (g = 10 assumed; 0.3-3 µeV for g = 3-30) at 5 mT, and switching fields of hysteretic magnets are set by domain processes.

#### I-8: The theory prediction is misstated and time-reversal symmetry is not established (E-01, E-03)

Ref. [16] requires a large added short-range attraction and reports no narrow window around 3.7°; its own angle scan gives an FTI at 3.5-3.8° and not at 3.9° (published version read). The "with TRS" part of the candidacy rests on absent dichroism in a window that does not include zero field in every loop (I-2). In the paper's calculations an FTI needs intervalley coupling scaled below about 0.45, and Hartree-Fock finds intervalley coherence between about 0.5 and 0.95 (ED Fig. 14). The data remain consistent with an FTI, as the abstract states (E-02), but do not single it out. Resolve with edge-resolved or nonlocal transport, zero-field-cooled data and a test for intervalley coherence.

## 4. Minor and cosmetic points

- A-04: ED Fig. 2g-l suggests approximate saturation, but no curve is shown and Methods 4 states linear growth with fluence.
- A-05: the ν = ±2 calibration applies to D1 only.
- C-02: lock-in averaged data cannot test pulse-to-pulse reproducibility; the absence of signal in both helicities argues better against equal domains.
- C-04: the window survives at 4 K; Tc lies between 4 and 6 K.
- C-08: novelty not searched.
- D-04, D-05: the FTI region at the experimental angles ends below λ = 0.5, and the theory has no lower angle limit matching 3.3°.
- Methods 2 prints θ = √(8n/(√3a₀²)), which is dimensionally wrong; the relation is θ = √(√3a₀²n/2). ED Fig. 9 title mentions field dependence that is not shown. [43] and [54] are duplicates. "Extended Data Fig. 10" is cited for probe fluence (Methods 4) but shows ν = −2.
- Ref. [12] has an Author Correction on applied fields in Extended Data captions.
- "~14 T" at 3.8° for ν = −2 (p. 9) was not found in the preprint of [25].

## 6. References

[12], [14], [35], [58] support their use. [13] supports in part (peak described near ν = −1.3; preprint). [16] does not support the narrow-window statement (its Fig. 3d was read). [23] supports in part and is used here against the switching argument. [25] supports in part (preprint). [27]: the quoted 100 nW was not found in the preprint (600 nW), so it could not be judged.

## 7. Methods

Sound: dual-gated devices, static cross-check, delay series, spot map, stated finite-size limits. Gaps: dark-channel valley readout, imposed zeros, unquantified saturation, no probe-power series, no field calibration or loop statistics, thin twist-angle controls, theory summarized beyond its matched comparisons.

## 8. What would settle the open questions

Smallest set first; none of the findings is Critical, and the first three address the main Major ones.

1. Fitted static AP spectra in both helicities in the window.
2. Zero-field-cooled data and repeated loops with calibrated field.
3. Probe-power series.
4. More devices at 3.3° and 4.0°, and field sweeps at other fractions.
5. Edge or nonlocal transport, and a test for intervalley coherence.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: equal valley populations in the window | established in part |
| B-04: switching at 2-6 mT | established in part |
| B-05: polarized states are PVP (−1, −1/3) | established in part |
| B-08: zero magnetization in a window around 0 mT | established in part |
| C-01: intrinsic rather than light-induced | established in part |
| C-06: absent for all other states | established |
| C-07: absent at 4.0° and 3.3° | established in part |
| D-02: ΔE < 1 meV between FTI and PVP | established in part |
| E-02: consistent with an FTI | established (consistency only) |
| E-03: candidate FTI with TRS | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Four devices and twist angles | 1 | Supported | none | Medium |
| A-02 | Background-free sensitivity | 1 | Supported | none | Medium |
| A-03 | Independent of pump polarization | 1 | Supported | none | Medium |
| A-04 | Signal saturates with fluence | 1 | Partially Supported | Minor | Medium |
| A-05 | Filling calibration | 1 | Partially Supported | Minor | High |
| B-01 | No CD at 0 mT in gate map | 2 | Supported | none | Medium |
| B-02 | Equal valley populations | 3 | Partially Supported | Major | Medium |
| B-03 | Sharp first-order transition | 2 | Supported | none | High |
| B-04 | Switching at 2-6 mT | 3 | Partially Supported | Major | High |
| B-05 | Outer states are PVP (−1, −1/3) | 3 | Partially Supported | Major | Medium |
| B-06 | Zero susceptibility, gapped | 2 | Unsupported | Major | Medium |
| B-07 | Reproducible across spots | 2 | Supported | none | Medium |
| B-08 | Zero magnetization around 0 mT | 3 | Partially Supported | Major | High |
| C-01 | Intrinsic, not light-induced | 2 | Partially Supported | Major | Medium |
| C-02 | Pulse reproducibility excludes domains | 2 | Unsupported | Minor | High |
| C-03 | Optical switching ruled out | 2 | Contradicted | Major | High |
| C-04 | Tc about 4 K | 2 | Partially Supported | Minor | High |
| C-05 | Ec about 0.1 V/nm | 1 | Supported | none | Medium |
| C-06 | Absent for other states | 2 | Supported | none | Medium |
| C-07 | Absent at 4.0° and 3.3° | 2 | Partially Supported | Major | High |
| C-08 | Novelty of Ising AFM | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Band mixing favours NP | 2 | Supported | none | Medium |
| D-02 | ΔE < 1 meV, FTI vs PVP | 2 | Partially Supported | Major | High |
| D-03 | Degeneracy explains mT fields | 2 | Unsupported | Major | High |
| D-04 | Upper angle limit matches | 2 | Partially Supported | Minor | Medium |
| D-05 | FTI stable to λ ~ 0.5 | 2 | Partially Supported | Minor | High |
| E-01 | Window near 3.7° predicted in [16] | 2 | Contradicted | Major | High |
| E-02 | Consistent with an FTI | 3 | Supported | none | Medium |
| E-03 | Candidate FTI with TRS | 3 | Partially Supported | Major | Medium |
| E-04 | Resistive state at −4/3 | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Nature 641, 1149 | full text (preprint) | confirmed |
| C-002 | Park et al., Nat. Phys. | full text (preprint) | confirmed |
| C-003 | Xu et al., arXiv:2504.06972 | full text | confirmed |
| C-004 | Kwan et al., Commun. Phys. | full text | confirmed |
| C-006 | Huber et al., Nature 649, 1153 | full text (preprint) | confirmed |
| C-007 | Holtzmann et al., Nature 649, 1147 | full text (preprint) | confirmed |
| C-008 | Park et al., Nat. Phys. 21, 549 | full text (preprint) | confirmed |
| C-009 | Kang et al., Nature 628, 522 | full text (preprint) | confirmed |
| C-010 | Chou and Das Sarma, arXiv:2603.10103 | full text | confirmed |
| C-011 | Author Correction to [12] | full text | confirmed |

## Appendix C: Limits of this review

- The published PRX version was not compared.
- References other than those above were not opened; [59], [60] (optical analysis) were not read.
- [12], [13], [23], [25], [27], [35] were read as arXiv preprints.
- The figshare deposit [65] could not be checked, and no data were reanalysed.
- Field and colour-scale values were read from figures.
- No systematic novelty search.
