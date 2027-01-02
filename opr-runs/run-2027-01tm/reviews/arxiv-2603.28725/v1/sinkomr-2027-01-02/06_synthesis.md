# Review of "Observation of Floquet-induced gap in graphene"

| | |
|---|---|
| Paper | arXiv:2603.28725v1 (listing gives Nature Materials, doi:10.1038/s41563-026-02549-y; published version not opened) |
| Notices on the paper | none found (arXiv abstract page and DOI record) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a light-induced hybridization gap in monolayer graphene on SiC, seen by time- and angle-resolved photoemission under a mid-infrared pump. The gap itself holds up: the pumped spectra at the resonance momenta need more than two peaks, the equilibrium spectra do not, the effect follows the pump pulse, grows roughly as the square root of fluence, and depends strongly on momentum direction and polarization. The stronger statement that the gap vanishes along the pump field, leaving two symmetry-protected Dirac nodes, is not established. The zero at 0° comes from fitting that one spectrum with a single peak, and the sample has a substrate-induced gap at the Dirac point which, if it is a sublattice mass term as the cited work proposes, removes exact nodes.

**In plain language.** Shining strong infrared light on graphene changes the energies its electrons can have, and the experiment sees a gap open while the light is on. The paper also says the gap disappears completely in one direction. The data shown cannot tell "no gap" from a fairly large one in that direction, and the material's own properties suggest some gap should remain.

## 2. What the paper establishes

- A pump-induced splitting of the photoemission peaks at the Floquet resonance momenta (B-01, B-02, B-03, B-08). An independent refit of the plotted points of Fig. 2h gives χ² of 156–175 with two Lorentzians and 65–91 with four; the equilibrium spectra need only two.
- It is present only near time zero (C-01, C-03), scales consistently with √F (C-05, exponent 0.45 ± 0.19 from the plotted values), and appears at a second drive energy (C-06).
- It is strongly anisotropic: about 240 meV at 90° and 109 meV at 15° from the field axis (D-01).
- The prior TrARPES studies of graphene that were checked resolved no gap (F-02), so the observation advances the field (F-03).
- Done well: a sub-threshold, near-normal pump; momentum-window variation tested (B-07); equilibrium, delay, fluence, photon-energy and polarization comparisons all shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The gap is not shown to vanish along the field, and exact nodes are not expected in this sample (D-02, D-03)

**The 0° spectrum does not show that the gap is zero.** All other angles are fitted with two components; 0° is drawn with one Lorentzian of width 0.628 eV (Fig. 4e), and the 0° and 180° points of Fig. 4f show no error bar. Refitting the plotted points, a single Voigt peak fits well (χ² = 43.8 for 49 points), but so do two peaks of comparable height and equal, free width: Lorentzian, Gaussian or Voigt pairs fit no worse than zero splitting up to 0.16 eV, and 0.24 eV is disfavoured (Δχ² of 7 or more). If the widths are instead held at the values plotted for 90° or 60°, zero is disfavoured and 0.12–0.16 eV fits better. The answer depends on an assumption about linewidth. Only one branch is visible at 0° (Fig. 4c), and the Fig. 4f values at φ and φ+180° coincide to 3 meV, as if mirrored.

**The symmetry argument drops the sample's own gap.** The paper reports a substrate-induced gap at the Dirac point (p.5; about 0.16 eV between the K-point tick marks of Fig. 2e; 0.26 eV in the cited study, attributed to A/B sublattice asymmetry). The argument and model use massless graphene. With a mass term m σ_z the drive no longer commutes with the Hamiltonian along the field, and to first order Δ(0°) ≈ Δ(90°)·2m/ħω, or 33–53% of the maximum. A numerical Floquet calculation gives 70 meV (2m = 0.16 eV) and 114 meV (2m = 0.26 eV), within what the 0° spectrum does not exclude (up to about 0.16 eV). The neighbouring data lean the same way: 109 meV at 15° and 155 meV at 30° against 62 and 120 meV for a |sin φ| law (a preference at the 2.5–3σ level for a curve with a gap, not a rejection).

![Gap against angle: plotted values and calculated curves](figures/delta_vs_phi.png)

*Red points rise above the massless curve at 15–45°; the only points on zero are the two fitted with a single peak. Values replotted from Fig. 4f of Wang et al., arXiv:2603.28725v1 (reconstructed from the figure geometry, equivalent angles folded, error bars omitted); curves are the reviewer's Floquet calculation with V = 0.49 ħω and ħω = 0.49 eV.*

The premise matters. The origin of the equilibrium gap has been argued (the cited 2007 study mentions, and rejects, an electron–plasmon reading of similar data [C-001]). If the feature were not a mass term, exact nodes could survive; the paper states a substrate-induced gap and does not argue that. Resolution: one fit model at all angles with an upper limit on Δ(0°) well below 70 meV, or the measurement on gapless graphene; and a model that includes the mass.

### 3.2 Major

#### I-2: The sidebands are not separated from Volkov replicas (A-05, C-02)

The paper says near-normal incidence suppresses Volkov states (photon-dressed outgoing electrons). That removes only the out-of-plane channel. The pump is polarized along Γ-K, and photoelectrons at K have a large in-plane momentum along it. With the paper's own field, the in-plane Volkov parameter e E_i k_K/(m_e ω²) is about 1.0 (1.5 with the corrected field of §4). An earlier study of the same material states that this term is minimized only with polarization orthogonal to K [C-002]. The sidebands exist (Fig. 3f,i), and since the gap implies Floquet dressing they should contain a Floquet part, but its share is undetermined. Floquet–Volkov interference could explain their weakness. A polarization-angle scan of sideband intensity would settle it. This does not affect the gap, since final-state dressing does not hybridize initial bands.

#### I-3: Polarization control of nodes rests on an unbounded null (D-04, D-05)

The s-polarized spectrum shows no visible splitting, in clear contrast to p polarization. It is drawn with two peaks and no limit; in a profile test it behaves like the pre-pump spectrum up to about 0.16 eV. It shows polarization dependence, not movable gapless nodes. A bounded splitting, using the same model as for p polarization, would resolve it.

## 4. Minor and cosmetic points

- **The Methods field estimate uses the wrong boundary condition (E-02, E-03).** The in-plane field is obtained with n = 4.32, apparently graphene's own optical constant (the source was read only as an abstract). A 0.34 nm sheet does not set the tangential field in a 2.5 µm wave; the SiC substrate does. With n ≈ 2.55 [C-006], t = 2/(1 + n) ≈ 0.56 instead of 0.376, so E_i ≈ 2.7×10⁸ V/m, β ≈ 0.74 and Δ = βħω ≈ 360 meV, against 241 meV measured. The 240 meV estimate, which matches the measurement, therefore does not test the theory. The beam-area definition adds up to a factor of about 2 in field (E-01). No conclusion in the main text rests on the estimate; a thin-film calculation and a field calibration would correct it.
- Pauli blocking stops only one-photon excitation (A-03).
- The high-binding-energy width changes from 0.46 to 0.49 eV; the cited Supplementary Fig. S1 was not available (A-04).
- Δ = 241 ± 18 meV omits a fit-model systematic; the outer fitted peaks share one fixed width, which is not stated (B-04). The linewidth (about 0.44 eV) exceeds the gap, so "resolved unambiguously" rests on the fit model (B-05).
- Coincidence with the pump does not by itself confirm a Floquet origin (C-04).
- The simulation overlay has much narrower lines than the data (E-05).
- The cited study reports electron–electron and optical-phonon times of 13 and 80 fs, with slower cooling at 0.86 ps, so scattering does not wait "a few hundred fs" (E-06).
- The "guiding principles" were not individually tested (F-04).
- Cosmetic: 6.4 against 6.0 mJ/cm² for the 600 meV drive; kinetic energy labelled binding energy (ED Fig. 1); ED Fig. 5 title; a duplicated heading on p.8.

## 6. References

Refs 43, 44, 19 and 27 support their use. Ref 30 supports the analogy. Ref 26 supports the parameters and replicas but not the Volkov-suppression statement. Refs 46 and 47 apply to a regime (small in-plane momentum; massless Dirac cone) that differs from this one. Ref 16 does not support the stated timescale (preprint read). Ref 52 was read only as an abstract, and the index value could not be checked. All records checked matched; ref 25 carries an Author Correction with no bearing here.

## 7. Methods

The experimental design is sound: sub-threshold near-normal pumping, and delay, fluence, energy and polarization dependences. The weak points are in analysis and modelling: unstated fit constraints and different component numbers where a gap is said to be absent; apparently mirrored angular points; no beam sizes, repeat count or raw-data deposit; a field estimate with the wrong boundary condition; and a model without the equilibrium gap.

## 8. What would settle the open questions

1. **(Smallest set for the Critical findings)** Refit all angles with one stated model and quote an upper limit on Δ(0°), from both branches and from spectra not mirrored.
2. **(Same set)** Add the Dirac-point mass to the Floquet model and compare with Δ(φ); or repeat on gapless graphene.
3. Scan sideband intensity against polarization angle to separate Floquet and Volkov parts.
4. Recompute the field for the vacuum/graphene/SiC stack and give beam sizes and power.
5. State the fit constraints and deposit the spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: intensity suppression at the crossings shows a gap | established |
| B-08: direct observation of a Floquet-induced gap | established |
| C-02: accompanied by coherent Floquet sidebands | established in part |
| D-01: pronounced momentum anisotropy | established |
| D-02: gap vanishes at 0° and 180°, two Dirac nodes | not established |
| D-03: nodes protected by spatiotemporal symmetry | contradicted, given the substrate gap the paper states |
| D-04: tunable by light polarization | established in part |
| F-02: the gap had remained elusive | established |
| F-03: demonstration of Floquet band engineering | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | monolayer graphene on SiC | 1 | Supported | — | Medium |
| A-02 | doping and Dirac-point gap | 1 | Supported | — | High |
| A-03 | carriers suppressed | 1 | Partially Supported | Minor | High |
| A-04 | no significant broadening | 2 | Partially Supported | Minor | Medium |
| A-05 | Volkov states suppressed | 2 | Contradicted | Major | Medium |
| B-01 | notch at crossings | 2 | Supported | — | Medium |
| B-02 | multiple-peak EDCs | 2 | Supported | — | High |
| B-03 | four peaks, VB and CB gap | 2 | Supported | — | Medium |
| B-04 | Δ = 241 ± 18 meV | 2 | Partially Supported | Minor | Medium |
| B-05 | resolved unambiguously | 2 | Partially Supported | Minor | High |
| B-06 | small residuals | 1 | Supported | — | High |
| B-07 | window variation | 1 | Supported | — | High |
| B-08 | direct observation of gap | 2 | Supported | — | Medium |
| C-01 | gap only when driven | 2 | Supported | — | High |
| C-02 | Floquet sidebands | 2 | Partially Supported | Major | Medium |
| C-03 | 150 fs window | 1 | Supported | — | Medium |
| C-04 | timing confirms origin | 2 | Partially Supported | Minor | High |
| C-05 | √F scaling | 2 | Supported | — | Medium |
| C-06 | gap at 600 meV | 2 | Supported | — | Medium |
| D-01 | anisotropy | 2 | Supported | — | Medium |
| D-02 | vanishes at 0°/180° | 3 | Unsupported | Critical | Medium |
| D-03 | symmetry-protected nodes | 3 | Contradicted | Critical | Medium |
| D-04 | tunable by polarization | 2 | Partially Supported | Major | Medium |
| D-05 | s-pol null | 2 | Partially Supported | Major | Medium |
| E-01 | field 4.8×10⁸ V/m | 1 | Partially Supported | Minor | High |
| E-02 | in-plane field 1.8×10⁸ V/m | 2 | Contradicted | Minor | Medium |
| E-03 | calculated 240 meV | 2 | Unsupported | Minor | Medium |
| E-04 | literature parameters | 1 | Supported | — | Medium |
| E-05 | simulation overlay | 1 | Partially Supported | Minor | Medium |
| E-06 | scattering timescale | 1 | Partially Supported | Minor | Medium |
| F-01 | background | 1 | Supported | — | High |
| F-02 | gap previously elusive | 2 | Supported | — | Medium |
| F-03 | demonstrates Floquet engineering | 2 | Supported | — | Medium |
| F-04 | guiding principles | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al. (doi:10.1038/nmat2003) | full_text | confirmed |
| C-002 | Choi et al. (doi:10.1038/s41567-025-02888-8) | full_text | confirmed |
| C-003 | Merboldt et al. (doi:10.1038/s41567-025-02889-7) | full_text | confirmed |
| C-004 | Aeschlimann et al. (doi:10.1021/acs.nanolett.1c00801) | full_text | confirmed |
| C-005 | Kim et al. (doi:10.1103/PhysRevLett.100.176802) | full_text | confirmed |
| C-006 | Pitman et al. (doi:10.1051/0004-6361:20078468) | full_text | confirmed |
| C-007 | Tikuišis et al. (doi:10.1103/PhysRevMaterials.7.044201) | abstract | confirmed |
| C-008 | Gierz et al. (doi:10.1038/nmat3757) | full_text | confirmed |
| C-009 | Fregoso et al. (doi:10.1103/PhysRevB.88.155129) | full_text | confirmed |
| C-010 | Zhou et al. (doi:10.1038/s41586-022-05610-3) | full_text | confirmed |
| C-011 | Oka et al. (doi:10.1103/PhysRevB.79.081406) | full_text | confirmed |
| C-012 | Syzranov et al. (doi:10.1103/PhysRevB.78.045407) | full_text | confirmed |
| C-013 | Zhong et al. (doi:10.34133/ultrafastscience.0063) | full_text | confirmed |
| C-014 | Wang et al. (doi:10.1126/science.1239834) | full_text | confirmed |
| C-015 | McIver et al. (doi:10.1038/s41567-019-0698-y) | full_text | confirmed |
| C-016 | Mahmood et al. (doi:10.1038/nphys3609) | full_text | confirmed |

## Appendix C: Limits of this review

- The published version and the Supplementary Information (including Fig. S1) were not available.
- Preprint versions were read for refs 16, 19, 26, 27, 30, 43, 44, 46, 47; ref 52 only as an abstract (its one open copy was blocked by the session's network rules). The field-estimate point in §4 rests on a source [C-006] that lists the SiC index as a sample property, and on textbook boundary conditions.
- No systematic literature search for other reports of a graphene Floquet gap was made.
- The refits use points recovered from the figures (not raw data), a noise model set by the reviewer, and simple lineshapes with linear backgrounds. Fig. 4f values were reconstructed from a perspective drawing (±5 meV); its error bars were read from the image and assumed to be 1σ.
- The Floquet calculation is a single-particle two-band Dirac model without damping or pulse envelope.
