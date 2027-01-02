# Review of "Axionic tunneling from a topological Kondo insulator"

| | |
|---|---|
| Paper | arXiv:2512.05057v3 |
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

The paper reads the bias-reversing spin contrast seen with SmB6-nanowire STM tips on antiferromagnetic Fe1+xTe as an axion-like magnetoelectric effect: a few tens of millivolts would magnetize the tip. The contrast reversal, its absence with Cr tips and its disappearance near 10 K are supported. The step to a voltage-induced magnetization is not. The main reason is that the analysis cannot distinguish a magnetization that changes with voltage from a fixed tip magnetization whose spin polarization depends on electron energy: both reproduce the measured I(V,Q) exactly. The size estimate that is meant to back the axion reading uses a bulk chromium moment of 3.6 µB, where the accepted value is about 0.4 µB r.m.s. Correcting it brings the moment inside the estimate's range, but the gap, screening and calibration behind that comparison are not established.

**In plain language.** A special microscope tip sees a magnetic pattern that flips when the voltage is flipped. That observation holds up. The paper's explanation, that the voltage itself creates magnetism through an exotic "axion" effect, is not shown by these data, because an ordinary magnetic tip whose polarization changes sign close to zero energy would look the same.

## 2. What the paper establishes

- SmB6-nanowire tips give an antiferromagnetic contrast on Fe1+xTe whose sign in topography depends on bias polarity, unlike Cr tips (A-01, D-01). The evidence is largely reproduced from the earlier study by some of the same authors (Aishwarya et al. 2022), as labelled.
- The contrast vanishes near 10 K, well below the substrate's ordering temperature, so the scale belongs to the tip or junction (D-02, D-03, D-04).
- A Fourier component at the antiferromagnetic wavevector is present in the new dI/dV line cut, with its odd part larger than its even part over the stated 0–5 mV range (A-03, A-04). Above about 15 mV, which the text does not discuss, Fig. 2b shows the even part larger.
- The Cr control on the same substrate is a sound piece of design (D-01).
- The theoretical statements that a momentum-summed Dirac spectrum and a time-reversal-invariant single-orbital apex carry no spin polarization are correct (E-01, E-02). The Bloch-wall solution and the lattice-model symmetry check out as model results (E-04, E-05).
- The arithmetic of the Eq. 3 estimate and the weak-tunnelling conductance reproduce (B-05, E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The data do not determine that the tip magnetization depends on voltage (A-02, C-02, C-03, C-05, F-01)

Established by derivation from the paper's Eq. 6: I(V,Q) = ∫_0^{eV} m_t(ω,V) dω (times I0, T→0). The paper assumes m_t = V X(ω) + m0. For the same measured I(V,Q), the choice m_t = M(ω) = dI/dV (per I0), with no dependence on applied voltage, satisfies the equation identically. Finite temperature broadens both alike. So the inversion does not "separate" an induced term from a static one (C-02); Figs. 3b–d are the ansatz plotted, not observations (C-03); and the small m0 is not a constraint on static magnetism (C-05). Static energy-dependent spin polarization is a known cause of bias-dependent and reversing contrast in spin-polarized STM (arXiv:1207.3995, cond-mat/0510147; abstracts read). The source study raised an antiferromagnetic Sm cluster on the tip as an alternative and argued against it because conventional magnetic tips are not expected to reverse with bias; the energy-dependence point weakens that argument, and this paper does not discuss it. The best reply is that a static spectrum would have to change sign within about 1–2 meV of the Fermi level; that is a special property, but the data do not exclude it. The abstract's "voltage-induced magnetization" and "evidence for an axion-like magnetoelectric response" (A-02, F-01) therefore are not established.

*Would resolve it:* I(V,Q) at fixed bias for several tip heights (a field-induced moment follows V/d); field training or thermal-cycling statistics of the absolute contrast sign.

#### I-2: The magnitude does not support the axion estimate (B-07; also B-02, B-03)

p. 8 gives about 0.4 µB per Sm from a ratio of 0.13 times a "bulk Cr" moment of 3.6 µB. p. 9 gives at most 0.15 µB from Eq. 3 with E = 10⁹ V/m. Calculation: 0.4 µB would need about 2.7×10⁹ V/m, a 0.15 Å gap at 40 mV. The accepted bulk Cr moment is 0.41 µB r.m.s. (0.39 ± 0.02 measured; arXiv:0708.1778), about 0.58 µB peak, which turns 0.4 µB into 0.05–0.08 µB. That lower figure lies inside the paper's stated range, and p. 9 calls the estimate an order-of-magnitude check. It still needs fields of (3.5–5.5)×10⁸ V/m (0.7–1.1 Å gap, not measured) and no screening inside a conducting tip, and it applies an orbital θ response to an apex spin moment (E-06). The two other problems are listed under I-4.

*Would resolve it:* a sourced apex moment or polarization, a measured gap, and an electrostatic calculation, each with ranges.

#### I-3: The axion mechanism does not predict the extracted spectrum (C-06)

A θ term gives M proportional to E. It predicts no energy-resolved spectrum. The analysis needs an X(ω) with a peak a few meV wide and a sign change near 2.3 meV, taken from the data. A response linear in V is what an axion-like coefficient would give, but the data do not single it out (I-1).

*Would resolve it:* a calculated apex spin spectrum under field, compared with Fig. 3a before fitting.

### 3.2 Major

#### I-4: The tip-moment numbers (B-01, B-02, B-03, B-04, B-06)

The moment ratio assumes contrast is proportional to moment and that the Te corrugation is the same fraction of the current for both tips; no uncertainty is given, and the SmB6 ratios in Fig. 2c differ by about a factor of 4 between +40 and −40 mV. The Cr constant is wrong by a factor of six to nine. The paper quotes 0.1 µB (p. 3), 0.4 µB (p. 8) and 0.01–0.15 µB (p. 9). The field V/d_eff assumes d_eff ≤ 4 Å and no screening.

#### I-5: A statement that disagrees with the paper's own figure (C-04)

p. 11 says the induced term dominates at ω = 1 meV for |V| ≤ 2 mV; Fig. 3b has a static intercept of about 4.7 and a slope of about 3.5 per mV, so the static term is the larger one below about 1.3 mV and is still two thirds of the induced one at 2 mV.

#### I-6: Sample polarization assumed energy independent (C-01)

All energy dependence is assigned to the tip. No measurement of the Fe1+xTe polarization over ±30 meV is offered.

#### I-7: Exclusion of tips by outcome (D-07)

Tips that stop reversing are classed as contaminated and excluded, with no independent marker or count.

#### I-8: Symmetry breaking and its spatial extent (D-05, E-06, E-07)

The loss of contrast near 10 K does not show a time-reversal-odd surface phase (D-05). The quantized θ coefficient comes from orbital coupling (Essin et al.), so it does not fix a spin magnetization (E-06). No screening length or interior field supports a response from an extended region; a surface-state depth of about 32 nm is not a field penetration depth (E-07).

#### I-9: The proposed application to axion electrodynamics (F-02)

Bias-selectable spin contrast is shown and was proposed for spintronics in the earlier study. Its use as a probe of axion electrodynamics depends on I-1.

## 4. Minor and cosmetic points

- The odd-over-even statement holds in the stated 0–5 mV range; say that above about 15 mV Fig. 2b shows the reverse (A-03).
- The Cr control is on topographic height, not the dI/dV odd/even decomposition it is called equivalent to (A-05).
- No Fano fit supports "characteristic Fano lineshape" (A-07).
- Temperature given as 1.7 K in captions and Methods and 3 K on p. 20 (C-09).
- No specific-heat data or reference for "absence of bulk anomalies" (D-06).
- Refs. 23 and 35 show a 7 K spectroscopic change and bulk fluctuations without order; refs. 36 and 37 show 0.6 K ferromagnetism and a hysteresis judged extrinsic. None supports surface magnetic order at 10 K (D-08, D-09).
- One ARPES preprint cited extrapolates two Dirac points to below the Fermi level and the other reports no clear Dirac point; three buried points are not shown (E-08).
- Refs. 17 and 18 report transport signatures, not a field-induced magnetization (E-09).
- The thermal-cycling test proposed in the Outlook may partly exist: the source study reports the reversal robust to cycling. Whether the absolute sign was kept should be stated (F-03).
- Cosmetic: "(BiBr)4" should read Bi4Br4; the momentum-summed density ω/4πv² on p. 21 should be |ω|/4πv².

## 6. References

Supporting their use: 19, 20, 21, 22. Supporting only in part: 9, 17, 18, 23, 25, 32, 33, 35, 36, 37. The other references were checked for their bibliographic record only; 39 and 50, without identifiers, were not checked. No record mismatch attributable to the paper and no retraction was found. Refs. 27 and 24 were not deep-dived.

## 7. Methods

- Bias versus energy dependence: not separated (the central gap).
- Line-cut Fourier analysis: a clear Q_afm peak at low bias; no noise floor, repetition or processing detail; an unexplained imaginary part of I(V,Q) comparable to the real part.
- Calibration and field estimate: arithmetic reproduces; constants and assumptions do not hold up.
- Controls: the Cr tip and temperature series are sound; exclusion rule and tip characterisation are not.
- Availability: data on request, no code.

## 8. What would settle the open questions

1. Gap-dependent I(V,Q) at fixed bias, on the same tip (smallest set for I-1 and I-3, with item 2).
2. Absolute contrast sign over many thermal and field cycles (electric plus magnetic cooling), as the Outlook proposes, including existing data.
3. Field response of the tip and imaging of a ferromagnetic reference, to detect a static moment.
4. Sourced calibration with uncertainties and an electrostatic estimate (I-2).
5. All tips with outcome-independent contamination tests; deposited line cut and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: contrast reverses with bias | established |
| A-02: bias induces a reversing tip magnetization | not established |
| B-07: field large enough to account for the magnitude | not established |
| C-05: static magnetism strongly constrained | not established |
| C-06: axion coupling accounts for the odd component | not established |
| D-01: tip channel, not substrate alone | established |
| D-04: ~10 K is a scale of the tip or junction | established |
| F-01: evidence for an axion-like response | not established |
| F-02: new route to probe axion electrodynamics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | contrast reverses with bias | 2 | Supported |  | High |
| A-02 | bias induces a reversing tip magnetization | 3 | Unsupported | Critical | High |
| A-03 | odd exceeds even from 0 to 5 mV | 2 | Supported |  | High |
| A-04 | odd signal at Q at 2 mV | 1 | Supported |  | Medium |
| A-05 | Cr data are even in voltage | 2 | Partially Supported | Minor | High |
| A-06 | canted Fe moments | 1 | Supported |  | High |
| A-07 | Fano line shape | 1 | Partially Supported | Minor | Medium |
| B-01 | moment ratio 0.13 | 2 | Partially Supported | Major | Medium |
| B-02 | bulk Cr moment 3.6 µB | 1 | Contradicted | Major | High |
| B-03 | tip moment 0.4 µB | 3 | Unsupported | Major | High |
| B-04 | tip moment 0.1 µB at 30 mV | 3 | Unsupported | Major | High |
| B-05 | Eq. 3 moment scale | 1 | Supported |  | High |
| B-06 | fields of 1e8–1e9 V/m | 2 | Partially Supported | Major | Medium |
| B-07 | field large enough to account for the magnitude | 3 | Unsupported | Critical | Medium |
| C-01 | sample polarization energy independent | 2 | Unsupported | Major | High |
| C-02 | inversion separates induced and static parts | 3 | Unsupported | Critical | High |
| C-03 | linear term shows field generation | 3 | Unsupported | Critical | High |
| C-04 | induced response dominates below 2 mV | 2 | Contradicted | Major | High |
| C-05 | static magnetism strongly constrained | 3 | Unsupported | Critical | High |
| C-06 | axion coupling accounts for the odd component | 3 | Unsupported | Critical | Medium |
| C-07 | X predominantly real | 1 | Supported |  | Medium |
| C-08 | sign change near 2.3 meV | 2 | Supported |  | Medium |
| C-09 | thermal filtering approximation | 1 | Partially Supported | Minor | High |
| C-10 | magnetic current does not reverse | 2 | Supported |  | Medium |
| D-01 | tip-channel, not substrate | 2 | Supported |  | Medium |
| D-02 | contrast suppressed above 10 K | 2 | Supported |  | High |
| D-03 | not the substrate ordering temperature | 1 | Supported |  | High |
| D-04 | a temperature scale of the SmB6 tip | 2 | Supported |  | High |
| D-05 | time-reversal-odd response below 10 K | 3 | Unsupported | Major | Medium |
| D-06 | no bulk phenomenon | 2 | Unsupported | Minor | Medium |
| D-07 | contaminated tips identified and excluded | 2 | Unsupported | Major | Medium |
| D-08 | anomalies on a 10–15 K scale | 1 | Partially Supported | Minor | Medium |
| D-09 | hysteretic behaviour in surface measurements | 1 | Partially Supported | Minor | High |
| E-01 | momentum sum removes spin-momentum locking | 1 | Supported |  | High |
| E-02 | TR-invariant tip gives no spin current | 2 | Supported |  | Medium |
| E-03 | weak-tunnelling conductance | 1 | Supported |  | High |
| E-04 | Bloch wall for lambda > 1 | 1 | Supported |  | High |
| E-05 | anomalous term symmetry | 1 | Supported |  | Medium |
| E-06 | axion term fixes orbital plus spin magnetization | 3 | Unsupported | Major | Medium |
| E-07 | field induces magnetization in an extended region | 3 | Unsupported | Major | Medium |
| E-08 | Dirac points buried | 1 | Partially Supported | Minor | Medium |
| E-09 | axionic behaviour detected by Hall currents | 1 | Partially Supported | Minor | Medium |
| F-01 | evidence for an axion-like response | 3 | Unsupported | Critical | High |
| F-02 | new route to probe axionic electrodynamics | 2 | Partially Supported | Major | Medium |
| F-03 | thermal cycling distinguishes mechanisms | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | similar reversal in other experiments | 1 | Supported |  | High |
| F-05 | axion response remains elusive | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Aishwarya et al., Spin-selective tunneling from nanowires of the candidate topological Kondo insulator SmB6, Science 377, 1218 (2022) (doi:10.1126/science.abj8765) | full_text | confirmed |
| C-002 | Feng et al., Pressure-tuned spin and charge ordering in an itinerant antiferromagnet (arXiv 0708.1778) (arXiv:0708.1778) | full_text | confirmed |
| C-003 | Biswas et al., Low-temperature magnetic fluctuations in the Kondo insulator SmB6, Phys. Rev. B 89, 161107(R) (2014) (doi:10.1103/PhysRevB.89.161107) | full_text | confirmed |
| C-004 | Nakajima et al., One-dimensional edge state transport in a topological Kondo insulator, Nat. Phys. 12, 213 (2016) (doi:10.1038/nphys3555) | full_text | confirmed |
| C-005 | Wolgast et al., Magnetotransport measurements of the surface states of samarium hexaboride using Corbino structures, Phys. Rev. B 92, 115110 (2015) (doi:10.1103/PhysRevB.92.115110) | full_text | confirmed |
| C-006 | Jiao et al., Additional energy scale in SmB6 at low-temperature, Nat. Commun. 7, 13762 (2016) (doi:10.1038/ncomms13762) | full_text | confirmed |
| C-007 | Xu et al., Surface and bulk electronic structure of the strongly correlated system SmB6 and implications for a topological Kondo insulator, Phys. Rev. B 88, 121102 (2013) (doi:10.1103/PhysRevB.88.121102) | full_text | confirmed |
| C-008 | Jiang et al., Observation of possible topological in-gap surface states in the Kondo insulator SmB6 by photoemission, Nat. Commun. 4, 3010 (2013) (doi:10.1038/ncomms4010) | full_text | confirmed |
| C-009 | Mogi et al., A magnetic heterostructure of topological insulators as a candidate for an axion insulator, Nat. Mater. 16, 516 (2017) (doi:10.1038/nmat4855) | abstract | confirmed |
| C-010 | Li et al., Giant nonlocal edge conduction in the axion insulator state of MnBi2Te4, Sci. Bull. 68, 1252 (2023) (doi:10.1016/j.scib.2023.05.011) | full_text | confirmed |
| C-011 | Essin, Moore and Vanderbilt, Magnetoelectric polarizability and axion electrodynamics in crystalline insulators, Phys. Rev. Lett. 102, 146805 (2009) (doi:10.1103/PhysRevLett.102.146805) | full_text | confirmed |
| C-012 | Wang et al., Atomic-scale spin sensing of a 2D d-wave altermagnet via helical tunneling (2025) (arXiv:2512.23290) | full_text | confirmed |
| C-013 | Yang et al., Visualizing spin-polarization of an altermagnet KV2Se2O via spin-selective tunneling (2026) (arXiv:2603.21969) | full_text | confirmed |
| C-014 | Hänke et al., Reorientation of the diagonal double-stripe spin structure at Fe1+yTe bulk and thin-film surfaces, Nat. Commun. 8, 13939 (2017) (doi:10.1038/ncomms13939) | full_text | confirmed |
| C-015 | Liu et al., Nontrivial nature and penetration depth of topological surface states in SmB6 thin films, Phys. Rev. Lett. 120, 207206 (2018) (doi:10.1103/PhysRevLett.120.207206) | abstract | confirmed |
| C-016 | Palotás, Prediction of the bias voltage dependent magnetic contrast in spin-polarized scanning tunneling microscopy (2013) (arXiv:1207.3995) | abstract | confirmed |
| C-017 | Yang et al., Energy dependent contrast in atomic-scale spin-polarized scanning tunneling microscopy of Mn3N2(010) (2005) (arXiv:cond-mat/0510147) | abstract | confirmed |

## Appendix C: Limits of this review

- Only v3 was reviewed; v1 and v2 were not opened.
- The supplement of ref. 19 (thermal cycling, other tips, Cr control details) was not available.
- Sources for findings were mostly read as arXiv versions, and in each only the passages bearing on the cited statement, except ref. 19, whose main text was read. Refs. 9 and 17 and the two bias-reversal sources were read as abstracts.
- The chromium moment rests on one preprint that quotes the accepted value.
- Values read from figures carry the stated reading uncertainties; raw data were not available.
- The statements on STM gap sizes and metallic screening are the reviewer's unverified judgement.
