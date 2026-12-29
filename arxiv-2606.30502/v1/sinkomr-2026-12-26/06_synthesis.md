# Review of "Ultrasound Evidence for a Low-Temperature Anomaly Inside the Superconducting State of 4Hb-TaS2"

| | |
|---|---|
| Paper | arXiv:2606.30502, v1 |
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

The paper reports pulse-echo ultrasound on two Se-substituted 4Hb-TaS2 crystals and an anomaly near T* ≈ 1 K inside the superconducting state (Tc ≈ 2.9 K). The anomaly is established for these crystals: velocity turns over, attenuation drops, and both are removed by fields well below Hc2. Differencing the paper's own curves confirms that in the 1% crystal the zero-field attenuation follows the field-suppressed curve from Tc down to about 1.1 K. What is not established is the reading of that as a separate, electronic, strain-coupled dissipative channel that the main gap fails to remove: the same smooth temperature dependence is present without superconductivity, no background or absolute level is measured, and in the 2% crystal the C44 attenuation does fall from Tc. Part of the loss that survives Tc is removed below T* in the 1% crystal, but its nature is open. Nothing shows that Se suppresses the excitations damping sound above T*.

**In plain language.** The authors sent sound through a superconductor and saw something change at about 1 degree above absolute zero, well below where it first becomes superconducting. That change looks real. The data do not yet show what is absorbing the sound in between, or that it is the electrons. More crystals and a way of separating instrumental effects are needed.

## 2. What the paper establishes

- Bulk superconductivity near 2.9 K in the characterised crystal (A-02), with no comparably sharp second anomaly in heat capacity or susceptibility (A-05).
- An acoustic anomaly near 1 K in the 1% crystal, much weaker in the 2% crystal, in velocity and attenuation (B-01, B-03).
- In the 1% crystal the C66 attenuation is not suppressed at Tc and falls below the field-suppressed trend only under about 1.1 K (B-06, D-02).
- T* is removed by fields far below Hc2 for both field directions (C-01), which makes a superconducting origin a fair possibility (D-05).
- The elastic moduli and their uncertainties are consistent with the quoted velocities (A-04). Kinks at Tc in velocity behave as expected under field (B-02, C-04, C-05).
- Done well: the attenuation is declared relative (A-03), many fields and several modes are shown as raw traces, and high-field curves that can serve as a reference are included.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The "additional dissipative channel" between Tc and T* is not isolated (B-05, B-07, D-01, D-03)

Δα is a change from its 4 K value. From 4.5 K down to about 1.1 K the 1% crystal shows the same change with and without superconductivity (figure below, panels a, b). The observation is therefore sound for that crystal, but it has a plain reading as well: whatever sets the smooth temperature dependence (transducer, bond, lattice or defect loss) is present at all fields and says nothing about the superconducting spectrum. In the normal state the resistivity of this compound is in its residual regime [C-008], so free-electron absorption would hardly depend on temperature, yet Δα falls by several dB/cm there. A free-electron estimate (speculative in its v_F input; Methods) gives about 3e-5 dB/cm at 39 MHz against observed changes of 1-10 dB/cm; but field-removable changes of 2-3.5 dB/cm show that the estimate misses something, so it is only a flag. In the 2% crystal the C44 attenuation starts to fall at Tc (panel c), which the abstract's general statement does not allow for.

![Difference between zero-field and high-field attenuation](figures/attenuation_difference.png)

*What to look at. Panels a, b stay near zero from 4.5 K (through Tc, red dotted) to about 1.1 K (blue dotted); panel c leaves zero at Tc; panel d (2% C66) dips by under 1 dB/cm between Tc and about 1.3 K. Redrawn from Figs. 2d,f and 3d,f of Li et al., arXiv:2606.30502v1: traces digitised by this review from the page images, high-field curve subtracted from the 0 T curve, offset set to zero over 4-4.9 K; reading uncertainty about ±0.4 dB/cm.*

The authors can reply that the fall below the field-suppressed curve under T* shows that some of the loss surviving Tc is sensitive to the low-temperature state. That is accepted: the loss seen with superconductivity suppressed continues unchanged down to about 1.1 K in the 1% crystal, and part of it (2-3.5 dB/cm in C66) is removed under T*. What is not shown is that this is a separate or electronic channel, or that it is general. Resolution: absolute or multi-frequency attenuation, path lengths, a background measurement, and the subtraction for every mode.

#### I-2: The Se dependence (C-02)

The T* feature is weaker in the 2% crystal, but this is one crystal against one, at nominal compositions, with C66 measured at 39 and 110 MHz; attributing it to Se is not established (C-02). The abstract's statement holds only as a comparison of the two crystals measured. Resolution: matched modes and frequencies on several crystals with measured composition, including none.

#### I-3: The conclusion is worded for 4Hb-TaS2 as a whole (D-09)

The data come from one 1% crystal (clear) and one 2% crystal (weak). No unsubstituted crystal and no bound on inclusions of another polytype are given. The narrower statement, that the acoustic response of the measured 1% crystal changes near 1 K, holds. Resolution: further crystals, including unsubstituted ones, and a volume-fraction bound.

## 4. Minor and cosmetic points

- "Strong coupling" is not quantified; the velocity excess is of order 1e-4 (B-04).
- Heat capacity on a linear scale gives no bound on a jump at T*, and a fully screening χ′ cannot register a second transition (D-04).
- Susceptibility cannot test magnetism below Tc; hidden magnetism has been reported in this compound [C-006] (D-06).
- The argument against multicomponent order has no quantitative test (D-07).
- The 1T-layer idea is labelled speculation and has no layer-selective evidence (D-08).
- Nothing isolates the damping above T*, so the statement that Se suppresses the excitations behind it is not shown: the total smooth change, background included, is if anything larger in the 2% crystal (about 3.0 against 0.75 dB/cm for C11 from 4.5 to 0.45 K) (C-03).
- The introduction's residual-attenuation rule needs an electronic part measured from a known zero (E-06).
- T* markers differ between velocity (about 0.85 K) and attenuation (about 1.15 K) with no stated criterion.
- Propagation is given as the b axis and also "[100]"; C44 appears in Fig. 3 but not in the methods.
- "dumping" for damping; "1T ans 1H".
- No data availability statement.

## 6. References

The introduction's statements on [3], [7], [8] and the observation from [9] are supported by the preprint versions. The round-vortex-core inference of isotropy is drawn by [8] more than by [9], which argues for mild nodes. [15] supports the 1T statement: depletion is almost complete, but small Fermi pockets remain. [11], [12] support the generic use of ultrasound. [10] was not opened. Not cited and relevant: Persky et al. on hidden magnetism [C-006] and Wang et al. on multigap superconductivity [C-008].

## 7. Methods

Sound: bulk characterisation; velocity kinks and their field dependence; elastic moduli. Gaps: no measured composition or polytype check; no path length, bonding or background information; no normal-state subtraction; no criteria for Tc and T*; no bound on a heat-capacity jump; no replication; no data statement.

## 8. What would settle the open questions

1. Attenuation at two or more frequencies on an absolute scale, with a background run (I-1).
2. Difference curves against the field-suppressed state for every mode and crystal (I-1).
3. Several crystals including 0% Se, measured composition, matched modes and frequencies (I-2, I-3).
4. C/T with a bound on any jump near 1 K, and zero-field muSR or scanning SQUID through T*.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: bulk transition at 2.9 K | established |
| B-01: anomaly near 1 K | established |
| B-03: velocity anomaly | established |
| B-05: Δα unsuppressed until T* | established in part |
| C-01: field suppression | established |
| C-02: suppression by Se | established in part |
| D-01: additional dissipative channel | established in part |
| D-02: weaker dissipation below T* | established |
| D-05: possible superconducting origin | established |
| D-09: state not acoustically homogeneous | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Se substitution stabilises large crystals | 1 | Supported | none | Medium |
| A-02 | Bulk transition at 2.9 K | 1 | Supported | none | High |
| A-03 | Δα is relative | 1 | Supported | none | High |
| A-04 | Elastic constants of the 2% crystal | 1 | Supported | none | Medium |
| A-05 | No comparable second anomaly in C or χ | 1 | Supported | none | High |
| B-01 | A second anomaly near 1 K | 2 | Supported | none | High |
| B-02 | Tc kink in velocity shifts with field | 1 | Supported | none | High |
| B-03 | Velocity anomaly at T* | 2 | Supported | none | High |
| B-04 | Strong coupling to the lattice | 2 | Partially Supported | Minor | Medium |
| B-05 | Δα is not suppressed at Tc and drops only near T* | 2 | Partially Supported | Major | Medium |
| B-06 | Transverse C66 response | 2 | Supported | none | High |
| B-07 | Qualitatively different from a fully gapped superconductor | 2 | Partially Supported | Major | Medium |
| C-01 | Field suppresses T* well below Hc2 | 2 | Supported | none | High |
| C-02 | Se substitution suppresses T* | 2 | Partially Supported | Major | Medium |
| C-03 | Se suppresses the excitations damping sound above T* | 2 | Unsupported | Minor | Medium |
| C-04 | 2% transition visible, Tc slightly lower | 1 | Supported | none | High |
| C-05 | Upper line behaves as Hc2 | 1 | Supported | none | Medium |
| D-01 | An additional dissipative channel between Tc and T* | 3 | Partially Supported | Major | Medium |
| D-02 | Weaker dissipation below T* | 2 | Supported | none | Medium |
| D-03 | Gap does not remove modes that couple to sound | 3 | Partially Supported | Major | Medium |
| D-04 | Invisible in C and χ, hence small entropy | 2 | Partially Supported | Minor | High |
| D-05 | Possible superconducting origin | 2 | Supported | none | Medium |
| D-06 | Magnetism unlikely from susceptibility | 2 | Unsupported | Minor | High |
| D-07 | Multicomponent superconductivity unlikely | 2 | Unsupported | Minor | Medium |
| D-08 | Induced superconductivity in the 1T layers | 3 | Unsupported | Minor | High |
| D-09 | Not one acoustically homogeneous state | 2 | Partially Supported | Major | Medium |
| E-01 | μSR enhancement | 1 | Supported | none | High |
| E-02 | Little-Parks phase shifts | 1 | Supported | none | High |
| E-03 | Two-fold Hc2 and stripes | 1 | Supported | none | High |
| E-04 | Round vortex cores | 1 | Supported | none | High |
| E-05 | Attenuation falls below Tc in conventional superconductors | 1 | Supported | none | High |
| E-06 | Large residual attenuation implies an extra channel | 2 | Partially Supported | Minor | Medium |
| E-07 | 1T layers metallic by charge transfer | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Ribak et al., Chiral superconductivity in the alternate stacking compound 4Hb-TaS2, Science Advances 6, eaax9480 (2020) | full_text | confirmed |
| C-002 | A. Almoalem et al., The observation of π-shifts in the Little-Parks effect in 4Hb-TaS2, Nature Communications 15, 4623 (2024) | full_text | confirmed |
| C-003 | I. Silber et al., Two-component nematic superconductivity in 4Hb-TaS2, Nature Communications 15, 824 (2024) | full_text | confirmed |
| C-004 | A. K. Nayak et al., Evidence of topological boundary modes with topological nodal-point superconductivity, Nature Physics 17, 1413 (2021) | full_text | confirmed |
| C-005 | A. Almoalem et al., Charge transfer and spin-valley locking in 4Hb-TaS2, npj Quantum Materials 9, 36 (2024) | full_text | confirmed |
| C-006 | E. Persky et al., Magnetic memory and spontaneous vortices in a van der Waals superconductor, Nature 607, 692 (2022) | full_text | confirmed |
| C-007 | M. Gillig et al., Thermal transport and low-temperature specific heat in 4Hb-TaS2, arXiv:2606.30874 (2026) | full_text | confirmed |
| C-008 | H. Wang et al., Evidence for multiband gapless superconductivity in the topological superconductor candidate 4Hb-TaS2, arXiv:2412.08450 (2024) | full_text | confirmed |
| C-009 | E. Navarro-Moratalla et al., Enhanced superconductivity in atomically thin TaS2, Nature Communications 7, 11043 (2016) | full_text | confirmed |
| C-010 | S. Benhabib et al., Ultrasound evidence for a two-component superconducting order parameter in Sr2RuO4, Nature Physics 17, 194 (2021) | full_text | confirmed |
| C-011 | S. Ghosh et al., Thermodynamic evidence for a two-component superconducting order parameter in Sr2RuO4, Nature Physics 17, 199 (2021) | full_text | confirmed |
| C-012 | R. Kurihara et al., Critical slowing down of quadrupole and hexadecapole orderings in iron pnictide superconductor, J. Phys. Soc. Jpn. 86, 064706 (2017) | full_text | confirmed |
| C-013 | C. Halcrow et al., Ultrasound evidence for multicomponent superconducting order parameter in Ba1-xKxFe2As2 with electron quadrupling phase, npj Quantum Materials 10, 107 (2025) | full_text | confirmed |
| C-014 | B. Batlogg et al., Anisotropic (triplet) superconductivity in UPt3 (invited), J. Appl. Phys. 57, 3060 (1985) | metadata | unverified |
| C-015 | K. T. Law and P. A. Lee, 1T-TaS2 as a quantum spin liquid, PNAS 114, 6996 (2017) | full_text | confirmed |
| C-016 | A. Ribak et al., Gapless excitations in the ground state of 1T-TaS2, Phys. Rev. B 96, 195131 (2017) | full_text | confirmed |
| C-017 | H. Murayama et al., Effect of quenched disorder on the quantum spin liquid state of the triangular-lattice antiferromagnet 1T-TaS2, Phys. Rev. Research 2, 013099 (2020) | full_text | confirmed |
| C-018 | A. B. Pippard, Ultrasonic attenuation in metals, Philosophical Magazine 46, 1104 (1955) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; all curve values are digitised from the figures (about ±0.4 dB/cm), with offsets chosen by this review.
- [C-014] (Batlogg) and [C-018] (Pippard) were not opened; the free-electron formula is from recall.
- Published versions of most sources were not opened; preprints were read. Correction notices on [11], [15] and Persky et al. were not read.
- The order-of-magnitude estimate assumes a Fermi velocity and free-electron coupling.
- No claim is judged Contradicted, and no Critical or Major finding rests only on a source that was not opened.
