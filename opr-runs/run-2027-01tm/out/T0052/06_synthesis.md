# Review of "Revealing Hidden Inversion Symmetry Breaking in ZrTe5 via Phonon-Assisted Heterodyne Amplification"

| | |
|---|---|
| Paper | arXiv:2609.12359v1 |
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

The paper pumps ZrTe5 crystals with intense THz pulses and watches second-harmonic light at 400 nm. It finds an oscillation at the driven phonon frequency (1.38 THz) that grows linearly with THz field, beside one at twice the frequency that grows quadratically, although no static second-harmonic signal is visible. These observations stand, and they show that a pre-existing, coherent static second-harmonic field interferes with the phonon-driven one. What is not yet shown is that this field comes from a bulk polar distortion of the crystal. The amount needed is very small (of order 1e-4 to 1e-3 of the peak phonon-induced intensity), a distorted surface layer or stray light could supply it, and no rotation, reference-sample or depth-sensitive test is shown. The claim that the c axis is nonpolar rests on a non-detection at modest sensitivity, and two cited works report a c-axis polar direction.

**In plain language.** The authors use a strong terahertz flash to shake the atoms and look at the colour-doubled light that comes back. The pattern shows that some small source of that light existed before the flash. It could be a lopsided arrangement of atoms throughout the crystal, but it could also sit only near the surface, and the measurements shown do not tell which.

## 2. What the paper establishes

- No static second-harmonic signal is resolved (A-02), and the static signal is far weaker than in ZnTe (G-07).
- A THz field along a drives the 1.38 THz infrared phonon, and four sharp peaks appear (B-01 to B-04).
- The peak at twice the phonon frequency follows about E^2 and the fundamental about E^1.1, the latter dominating at low field (D-01, D-02, D-04). This scaling analysis is a clear test and shows that the interfering static term is not produced perturbatively by the THz field (D-03, H-04).
- The interference mechanism, a driven phonon acting as local oscillator, accounts for those scalings (C-01, C-03).
- A directional signal argues against randomly oriented dipoles (G-06). The cited literature does raise the possibility of inversion breaking (H-01).

An argument the paper does not spell out works in its favour: the measurement is at normal incidence (p. 4), where an ideal (010) surface of the Cmcm structure cannot emit an in-plane second-harmonic field by symmetry (reviewer's derivation). It does not cover steps, strain, defects or stray light.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Bulk inversion breaking is not separated from other static second-harmonic sources (C-02, G-02, H-05)

Any coherent static 400 nm field can act on the other side of the interference. Writing I = |chi_s + chi' Q0 cos wt|^2 gives chi_s/(chi' Q0) = A(Omega)/(4 A(2Omega)) = 0.35/(4 x 3.2) = 0.027 at 1000 kV/cm (Fig. 3a) for equal linewidths, or half that if the 2Omega line is twice as broad, as a decaying phonon implies; a phase difference between the two fields raises it. In centrosymmetric Bi2Se3 the surface field produces an oscillation at the phonon frequency, there at 30 degree incidence on a threefold surface [C-001]. The paper's replies are that the ac face has no topological surface states (surface second-harmonic light does not need them), that only a-axis drive shows the effect (a and c drives excite different phonons), and that normal incidence and the polarization analysis in the SI favour a bulk origin. Normal incidence does remove an ideal surface; it does not remove a near-surface layer in which steps, strain or defects break the mirror normal to a, or stray light, and the SI was not available. No depth dependence is shown. Resolution: rotate the sample by 180 degrees about its normal and follow the phase of IR(Omega); repeat on a centrosymmetric reference; vary cleave and thickness.

#### I-2: The polar axis assignment and the nonpolar c axis (F-02, F-03, H-03)

The c-axis spectrum (Fig. 3d) has a floor that could hide an Omega/2Omega ratio of about 0.2, and no limit is stated. The Fig. 4 patterns of IR(2Omega), which does not involve the static term, resemble those of IR(Omega), so they mainly reflect the driven mode. Ref. [20] reports a polar direction along c and refines a non-centrosymmetric structure by single-crystal x-ray diffraction [C-003]; ref. [21] reports a polar c axis below 30 K [C-004]. Crystals differ, so these do not refute the present result, but the paper cites both without mentioning the direction, and states that the cited measurements do not determine structural symmetry. The x-ray result is not mentioned: the paper's remark that the earlier measurements do not determine structure is true of the transport probes it names (H-02, Minor). The refined models in ref. [20] keep the mirror normal to a, so they do not allow the a-directed tensor claimed here. The novelty of inversion breaking as an overlooked variable must be stated against these. Resolution: a c-axis upper limit in a geometry sensitive to a c-polar tensor, and diffraction on the measured crystals.

#### I-3: Room-temperature persistence is marginal as shown (G-03)

At 300 K (shown x4, Fig. 4e) the feature near 1.33 THz is comparable to other fluctuations of the trace. No noise estimate or fitted area with uncertainty is given. Resolution: IR(Omega) area with uncertainty against temperature, with longer averaging at 300 K.

#### I-4: The Raman-mode "mode charge" argument (E-02, E-03, E-04)

The peaks involving the 1.2 THz mode scale as E^2.8 and E^2.5. Removing the phonon-squared factor (E^2.1) leaves E^0.7 and E^0.4 for the Raman amplitude, not E^1. Nonlinear phononics and tunneling are dismissed on field grounds with no estimate. This mode has been excited by THz fields up to 736 kV/cm in ZrTe5, with ionic Raman coupling proposed as a contributor [C-002]; the cited tunneling threshold in bismuth (about 200 kV/cm) lies inside the range used here, and above it the bismuth mode is itself quasi-linear in field [C-012]. The low residual exponent does count against a simple quadratic drive, but not against a saturating or carrier-mediated one. The inferred finite mode charge, offered as independent support for a noncentrosymmetric structure, therefore does not follow. Resolution: measure the 1.2 THz amplitude directly against field and driving phase.

## 4. Minor and cosmetic points

- A-01: no transport data or crystal count for the 136 K peak. A-03: ZnTe value and corrections behind 0.5 pm/V are not given.
- C-04: simulated IR(Omega)/IR(2Omega) is 0.31, measured 0.11. C-05: Fresnel route not separated from other mixing.
- E-01: exponents 2.5 and 2.8 are described as 3. E-05: photon energy alone does not exclude a displacive drive.
- F-01: c-axis null has no stated limit. F-04: polar plots lack angle and axis labels.
- G-01: the strong-TI report of ref. [13], with a surface state on this face [C-010], is not mentioned at this point.
- G-04, G-05: thermal-cycling data absent; Fig. S6 not available.
- Cosmetic: ref. [49], a tunneling study, is cited as photoemission (p. 4); the DOI linked for ref. [51] does not resolve (the article is 10.1103/74d5-4hsw [C-013]); Fig. 3a labels "~150" beside a shaded boundary near 120 kV/cm.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Deep-dives: [40] supports its use [C-005]; [14], [49], [7], [17] support the absence of topological states on the ac face [C-006] [C-007] [C-008] [C-009]. [46] supports that surfaces give a second-order response, and shows more: no topological state is needed [C-001]. [20] and [21] support inversion breaking but with a different polar direction [C-003] [C-004]. [10] reports THz excitation of the mode in question and proposes a second-order route [C-002]. [45] does not support "substantially stronger fields" relative to this experiment [C-012]. [51] addresses a different question and does not support the sentence it follows [C-013]. [23] was read as abstract only [C-014]. Sources read as arXiv versions, not the published ones.

## 7. Methods

The field-scaling analysis and the reference comparison for static SHG are sound. Gaps: no test against other static second-harmonic sources; probe and analyser polarizations not stated; no exponent or peak uncertainties; no c-axis detection limit; number of crystals and data availability not stated; model details in an SI that was not available.

## 8. What would settle the open questions

1. Phase of IR(Omega) under 180-degree sample rotation, and under THz polarity reversal (smallest set for I-1, with item 2).
2. Same measurement across fresh cleaves and thicknesses, and on a centrosymmetric reference.
3. A c-axis upper limit, and diffraction on the measured crystals.
4. Temperature series with peak areas and uncertainties.
5. Direct field and phase dependence of the 1.2 THz mode.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: No static SHG resolved | established |
| C-02: IR(Omega) signals inversion breaking | established in part |
| C-03: Phonon acts as local oscillator | established |
| D-02: IR(Omega) linear in field | established |
| D-03: chi2 pre-existing, not THz-induced | established |
| F-02: Polar distortion along a | established in part |
| F-03: c axis nonpolar | established in part |
| G-02: Bulk rather than surface | established in part |
| G-03: Persists to room temperature | established in part |
| H-05: Direct evidence for bulk inversion breaking | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No resistivity curve or sample count is shown. | 1 | Cannot Evaluate | Minor | High |
| A-02 | Fig. 1b shows only noise for ZrTe5 next to clear ZnTe lobes. | 1 | Supported | none | High |
| A-03 | The ZnTe value, Fresnel and absorption corrections behind the number are not given. | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | The plotted pump spectrum covers this range. | 1 | Supported | none | High |
| B-02 | Conductivity peak at about 1.4 THz and DFT mode displacing along a. | 1 | Supported | none | Medium |
| B-03 | All four peaks are clearly resolved. | 1 | Supported | none | High |
| B-04 | The time trace decays over roughly 10 ps. | 1 | Supported | none | Medium |
| C-01 | Correct within Eq. (1), which contains only the sample's chi2. | 1 | Supported | none | High |
| C-02 | IR(Omega) shows a static coherent SH field, not that it comes from bulk inversion breaking. | 3 | Partially Supported | Major | Medium |
| C-03 | The linear and quadratic field scalings match interference of phonon-induced and static SH fields. | 2 | Supported | none | Medium |
| C-04 | Frequencies match; relative peak heights do not, and parameters are in the SI. | 1 | Partially Supported | Minor | High |
| C-05 | Mixing explains the frequencies, but Fresnel modulation is not separated from Raman modulation of chi2. | 2 | Partially Supported | Minor | Medium |
| D-01 | Data follow E^2.1 over about a decade. | 1 | Supported | none | High |
| D-02 | E^1.1 over about a decade, with mild saturation at the top. | 2 | Supported | none | High |
| D-03 | A THz-induced susceptibility growing with field would give higher powers, which are not seen. | 2 | Supported | none | Medium |
| D-04 | Squares lie above triangles at the lowest fields. | 1 | Supported | none | High |
| E-01 | Fitted exponents are 2.8 and 2.5, over a window of about 120-500 kV/cm. | 2 | Partially Supported | Minor | High |
| E-02 | Dividing by the measured Q^2 factor leaves E^0.7 and E^0.4, not E^1. | 3 | Unsupported | Major | Medium |
| E-03 | No field scale is given for excluding nonlinear phononics or tunneling in ZrTe5; sources checked do not supply one. | 2 | Unsupported | Major | Medium |
| E-04 | A mode charge does not follow: the linear law is not shown and other drives are not excluded. | 3 | Unsupported | Major | Medium |
| E-05 | Photon energy alone does not exclude heating of free carriers by an intense THz field. | 2 | Unsupported | Minor | Medium |
| F-01 | No c-axis fundamental is seen, but the floor is high and no limit is given. | 2 | Partially Supported | Minor | High |
| F-02 | An a-polar static SH tensor is suggested; a bulk lattice polarity along a is not established and conflicts with cited reports. | 3 | Partially Supported | Major | Medium |
| F-03 | Only a non-detection at modest sensitivity; a cited source reports c-axis distortion. | 3 | Partially Supported | Major | High |
| F-04 | Fits follow the data, but whether they fix the axis cannot be judged without the model and angle labels. | 2 | Partially Supported | Minor | Medium |
| G-01 | The cited works support it; a strong-TI report with ac-surface states, cited elsewhere in the paper, is not mentioned here. | 2 | Partially Supported | Minor | Medium |
| G-02 | Anisotropy and geometry limit an ideal surface, but nothing measures depth. | 3 | Partially Supported | Major | Medium |
| G-03 | Clear at low temperature; at 300 K it is comparable to other fluctuations and no significance is given. | 3 | Partially Supported | Major | Medium |
| G-04 | No thermal-cycling data or sample count is shown. | 2 | Cannot Evaluate | Minor | High |
| G-05 | Fig. S6 was not supplied. | 1 | Cannot Evaluate | Minor | High |
| G-06 | Randomly oriented dipoles would average out; a directional signal needs a preferred direction. | 2 | Supported | none | Medium |
| G-07 | The static signal is far below ZnTe. | 2 | Supported | none | Medium |
| H-01 | The opened sources do raise it. | 1 | Supported | none | High |
| H-02 | True of the transport measurements named, but omits that ref. [20] also reports x-ray diffraction. | 2 | Partially Supported | Minor | High |
| H-03 | Bulk inversion breaking and a polar axis were already reported in cited work. | 2 | Partially Supported | Major | High |
| H-04 | Field scaling does separate induced from pre-existing static terms. | 2 | Supported | none | Medium |
| H-05 | Evidence for a static coherent SH source; its bulk origin is not shown. | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Bowlan et al., Probing and controlling terahertz-driven structural dynamics with surface sensitivity, Optica 4, 383 (2017) | full_text | confirmed |
| C-002 | C. Vaswani et al., Light-Driven Raman Coherence as a Nonthermal Route to Ultrafast Topology Switching, Phys. Rev. X 10, 021013 (2020) | full_text | confirmed |
| C-003 | Y. Wang et al., Gigantic Magnetochiral Anisotropy in the Topological Semimetal ZrTe5, Phys. Rev. Lett. 128, 176602 (2022) | full_text | confirmed |
| C-004 | N. Wang et al., Non-centrosymmetric topological phase probed by non-linear Hall effect, Natl. Sci. Rev. 11, nwad103 (2024) | full_text | confirmed |
| C-005 | N. Aryal et al., Robust and tunable Weyl phases by coherent infrared phonons in ZrTe5, npj Comput. Mater. 8, 113 (2022) | full_text | confirmed |
| C-006 | R. Wu et al., Evidence for Topological Edge States in a Large Energy Gap near the Step Edges on the Surface of ZrTe5, Phys. Rev. X 6, 021017 (2016) | full_text | confirmed |
| C-007 | X.-B. Li et al., Experimental Observation of Topological Edge States at the Surface Step Edge of the Topological Insulator ZrTe5, Phys. Rev. Lett. 116, 176803 (2016) | full_text | confirmed |
| C-008 | Y. Zhang et al., Electronic evidence of temperature-induced Lifshitz transition and topological nature in ZrTe5, Nat. Commun. 8, 15512 (2017) | full_text | confirmed |
| C-009 | P. Zhang et al., Observation and control of the weak topological insulator state in ZrTe5, Nat. Commun. 12, 406 (2021) | full_text | confirmed |
| C-010 | G. Manzoni et al., Evidence for a Strong Topological Insulator Phase in ZrTe5, Phys. Rev. Lett. 117, 237601 (2016) | full_text | confirmed |
| C-012 | B. Cheng et al., Terahertz-Induced Tunnel Ionization Drives Coherent Raman-Active Phonon in Bismuth, Phys. Rev. Lett. 135, 146901 (2025) | full_text | confirmed |
| C-013 | F. Yang et al., Terahertz-Induced Second-Harmonic Generation in Quantum Paraelectrics: Hot-Phonon Effect, Phys. Rev. Lett. 135, 056901 (2025) | full_text | confirmed |
| C-014 | E. Wang et al., Spontaneous Inversion Symmetry Breaking and Emergence of Berry Curvature and Orbital Magnetization in Topological ZrTe5 Films, Phys. Rev. Lett. 132, 266802 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

The Supplementary Information was not available (no arXiv ancillary files, no published version). Sources were read as arXiv versions, by targeted passages; [23] as abstract only. The ZnTe reference [31] could not be opened (repository hosts blocked), and no value from it is used. Raw data were not available. Plot values were read from 400 dpi renderings, with about 10-20% uncertainty on small amplitudes. The normal-incidence symmetry argument and the static-field estimate are the reviewer's own derivations and assume an ideal Cmcm termination and full overlap of the two spectral components; linewidth and phase assumptions are stated under I-1.
