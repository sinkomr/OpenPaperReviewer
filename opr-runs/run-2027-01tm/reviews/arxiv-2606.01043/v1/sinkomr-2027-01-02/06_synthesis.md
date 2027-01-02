# Review of "Topological Surface States and Anisotropic Magnetotransport in SnSb6Te10"

| | |
|---|---|
| Paper | arXiv:2606.01043, v1 |
| Notices on the paper | none found (arXiv abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that SnSb6Te10 is a strong topological insulator, based on a PBE calculation, ARPES and magnetotransport. The crystals are identified as the stated phase, carry about 1.5×10^21 holes per cm^3, and the calculation as described gives a strong Z2 index (1;111). The experiments do not establish the topological part. No ARPES feature is shown to be a surface state. The Landau fan extrapolates to 0.34 ± 0.06, not the 1/2 stated, and the oscillations analysed are not evenly spaced in inverse field over the plotted range. Several transport panels conflict with symmetry or with one another: the angle-dependent resistance has a 360° period while it is fitted and described as sin²θ, the angle-dependent transverse signal never changes sign, and the weak-antilocalization fit is, in the units printed, over 200 times larger than the measured magnetoresistance allows.

**In plain language.** The authors argue that a layered crystal conducts on its surface in a special, protected way. Their computer model says it should. Their measurements show a metal whose bulk carries plenty of current, and they do not pick out the special surface conduction. Some plots cannot be right as labelled, and should be checked before the conclusions are relied on.

## 2. What the paper establishes

- A-01, A-02, A-03: crystals of the rhombohedral phase with c-axis faces and near-nominal composition.
- B-04, B-05: hole-type metal with about 10^21 cm^-3 carriers (H∥c Hall data).
- C-01, C-02, C-05: within PBE with spin–orbit coupling, a parity inversion at Z and a strong Z2 index, with a warped surface contour.
- E-03: the arithmetic from 23.93 T to k_F.
- F-01: a low-field cusp in magnetoresistance for two field directions, consistent with antilocalization.
- G-04: the measured angle-sweep amplitude roughly halves between 2 and 10 K.
- H-03: no earlier experimental study was found by a limited search.

## 3. Main problems

### 3.1 Critical

#### I-1: No surface state is identified experimentally (D-02)

The ARPES uses one photon energy (20 eV), the Dirac point is above the Fermi level, no spin information is given, and the text does not point to a measured band as the surface state. The evidence is overlap with a calculation that contains both bulk and surface states (Fig. 3). Bulk bands would give sixfold contours too. Resolution: photon-energy dependence to find a k_z-independent band, and spin-resolved or unoccupied-state data. Ando's review names spin-resolved ARPES as the confirming step [C-002].

#### I-2: The quantum-oscillation analysis does not support a π Berry phase (E-01, E-04, E-05)

- **Fan intercept.** The eight points plotted in Fig. 5e give slope 26.5 ± 0.4 T and intercept 0.34 ± 0.06, not 0.5. With the slope fixed at the reported 23.93 T the intercept is 0.77 ± 0.13. A non-zero phase is not excluded, but its value is undetermined.
- **Periodicity.** Maxima in Fig. 5c sit at 0.104, 0.116, 0.141, 0.166/0.175, 0.213, 0.272 and 0.347 T^-1; the spacing grows toward low field. A 24 T oscillation needs 0.042 T^-1 throughout. The 24 T peak dominates the spectrum of the plotted trace only if the window stops near 0.25 T^-1.
- **Mobility.** From Fig. 4, μ ≈ 0.6 cm²/V·s and μB ≈ 7×10^-4 at 12 T, far below what quantization needs. The paper's units conflict (Ω in Eq. 2, mΩ·cm in Fig. 4a); even if the resistivity were 1000 times smaller, μB stays below 1. A high-mobility minority channel would escape this estimate, which is why E-01 has Medium confidence.

Resolution: raw sweeps, temperature and angle dependence, Lifshitz–Kosevich analysis, and a fixed-slope fan fit of σxx with uncertainties.

#### I-3: The angle anisotropy is not tied to a Fermi surface or to surface conduction (G-02)

The abstract attributes the anisotropy to Fermi-surface topology and mixed bulk–surface transport. No Fermi-surface model is compared with the data and no surface contribution is separated. The rotation data themselves have the faults in I-6. The authors can point to the layered structure and the Fig. 5 difference; the former makes anisotropy expected without showing its cause, and Fig. 5b is described as longitudinal, so geometry is mixed in. Resolution: corrected data, a transport calculation and a thickness series.

### 3.2 Major

#### I-4: "Strong topological insulator" rests on the calculation alone (H-01)

The PBE parity result stands. The measured crystals are metals with about 10^21 cm^-3 holes, and the experimental lines of evidence (I-1, I-2, antilocalization) do not identify a topological state. A narrower statement is established: this calculation predicts a strong Z2 index. The paper cites an earlier trivial prediction [32] without explaining the difference; that source could not be opened here.

#### I-5: Agreement with ARPES is looser than stated (D-01)

No measured Fermi-surface map is shown, although the abstract refers to Fermi surface contours. The calculation is shifted by 0.33 eV, and its many intersecting contours are not resolved in the data. What holds is broad overlap and sixfold symmetry.

#### I-6: The angle-dependent data conflict with symmetry and geometry (G-01, G-03, G-05, G-06, G-07, G-08)

- Fig. 7c: 0 at θ = 0°, 0.78 % at 180°. Reversing the field cannot change a symmetrized resistance, and a + b sin²θ has a minimum at 180°. The inset curve drawn is not the function named.
- Fig. 7b at 0° reaches about 0.17 % at 9 T; Fig. 5a, the same orientation by the stated geometry, reaches 0.79 %. The 90° trace described in the text is not shown.
- Fig. 7d: ρxy from −49.6 to −39.2 µΩ·cm, where Fig. 4b implies ±4.9 µΩ·cm with a sign change. The half-range, 5.2, suggests a Hall term on a large offset, with the sign near 0° opposite to Fig. 4b.
- Fig. 7e,f: the transverse signal does not follow cos θ and survives at 90°, where Fig. 7a puts the field along the current. A carrier density cannot depend on field direction, and Fig. 7f itself falls before it rises.

Resolution: repeat with both field polarities, verify the zero of θ and the contact geometry, and withdraw n_h(θ). A difference between the two field sweeps of Fig. 5 remains (transverse against longitudinal, as the text describes them).

![Redrawn from the paper's Fig. 7c vector data](figures/amr_2K.png)

*What to look at: the 2 K angle sweep (points) peaks at 180°, where sin²θ (dashed) is zero. Redrawn from the vector paths of Fig. 7c of Mudgal et al., arXiv:2606.01043v1; sin²θ and sin²(θ/2) curves added, scaled to the data maximum.*

#### I-7: The antilocalization fit and what is drawn from it (F-02, F-04)

Fig. 5a gives MR = 0.12 % at 1 T, hence Δσ ≈ −0.018 (mΩ·m)^-1 with ρ = 6.7 mΩ·cm; Fig. 6a shows −4.9. No choice of milli or micro prefixes brings them within a factor of three. Eq. 8 is a 2D sheet-conductance formula fitted to a bulk conductivity, with no α, thickness or fit range, and prints h for ħ. The phase coherence lengths and the two-channel inference do not follow. Resolution: refit ΔG = Δσ × thickness and report all parameters.

#### I-8: Electron–phonon scattering is not dominant in the paper's own fit (B-01)

At 240 K the fitted T² term is 1.73 Ω and the exponential term 0.87 Ω; the residual 6.69 Ω exceeds both at all temperatures. The exponential term is the larger temperature-dependent term only between about 20 and 155 K.

## 4. Minor and cosmetic points

- B-02: the resistivity minimum is near 13 K, not 25 K; steps near 48–64 K and 110–128 K are not discussed.
- B-03: antilocalization raises conductivity on cooling and cannot cause the upturn [C-003].
- B-06: the opened comparison source reports densities about fifty times lower, and n-type [C-001].
- B-07: the H∥ab density ends higher than it starts, but through one jump and non-monotonically.
- C-03, C-04: the computed pocket needs a 0.33 eV shift; the density "match" follows from choosing it.
- D-03: a single contour evolving from circle to warped hexagon is not visible.
- E-02: the frequency is 24 ± 3 T given the 6 T spectral step.
- F-03: the "predominantly 3D" statement rests on a 2D-formula length and no stated thickness.
- H-02: the reason for disagreeing with [32] should be given.
- H-04: "promising platform" has no criterion.
- Cosmetic: Fig. 5 caption says 2 K for (b), the panel says 3 K; the text says both MR curves have H perpendicular to the plane, panel (b) is H∥ab; [17]/[44] and [37]/[45] are duplicate references; crystal size is given as 5 mm and 3 × 3 mm².

## 6. References

[34] supports its use. [35] supports an upturn in nanowires but not the stated cause. [45] (= [37]) does not support the sin²θ statement and its carrier densities are far lower (read as arXiv preprint). [32] could not be accessed. Other references were not deep-read.

## 7. Methods

Structural and compositional characterization is adequate for identifying the phase, and the H∥c Hall measurement is sound. ARPES uses one photon energy. The oscillation analysis lacks temperature and angle dependence and fixed-slope fitting. The antilocalization fit mixes 2D and 3D quantities. The rotation measurements fail basic symmetry checks. No uncertainties or crystal counts are given.

## 8. What would settle the open questions

Smallest set for the Critical findings (1–3):

1. Photon-energy-dependent and, ideally, spin-resolved ARPES showing a surface band.
2. Repeat SdH sweeps at several temperatures and angles, with fixed-slope fan analysis of σxx.
3. Corrected rotation data with both polarities and a stated geometry.

Then:

4. Refit antilocalization in sheet-conductance units with α and thickness.
5. HSE or GW check of the band order and a parity table, with the structure used.
6. Raw data deposit, thickness, crystal count, consistent resistivity units.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Electron-phonon dominance | established in part |
| B-05: Hole density | established |
| C-01: Z2 invariant | established |
| C-02: SOC-driven inversion | established |
| D-01: Calculation agrees with ARPES | established in part |
| D-02: Evidence for surface states | not established |
| E-01: SdH oscillations observed | not established |
| E-04: Berry phase | not established |
| E-05: Dirac-like surface states from SdH | not established |
| F-01: WAL cusps in both orientations | established |
| G-01: Anisotropy of magnetotransport | established in part |
| G-02: Anisotropy attributed to Fermi surface and bulk–surface mixing | not established |
| H-01: Strong topological insulator | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Rhombohedral structure | 1 | Supported | none | High |
| A-02 | c-axis growth | 1 | Supported | none | High |
| A-03 | Composition | 1 | Supported | none | Medium |
| B-01 | Electron-phonon dominance | 1 | Partially Supported | Major | High |
| B-02 | Upturn temperature and anomaly | 1 | Partially Supported | Minor | High |
| B-03 | Origin of the upturn | 2 | Unsupported | Minor | High |
| B-04 | Hall sign and linearity | 1 | Supported | none | Medium |
| B-05 | Hole density | 1 | Supported | none | High |
| B-06 | Comparison of density | 1 | Partially Supported | Minor | Medium |
| B-07 | Temperature trend of density | 2 | Partially Supported | Minor | High |
| C-01 | Z2 invariant | 2 | Supported | none | Medium |
| C-02 | SOC-driven inversion | 2 | Supported | none | Medium |
| C-03 | Hole pockets | 1 | Partially Supported | Minor | Medium |
| C-04 | Density match | 1 | Partially Supported | Minor | High |
| C-05 | Hexagonal warping of the calculated contour | 1 | Supported | none | Medium |
| D-01 | Calculation agrees with ARPES | 2 | Partially Supported | Major | Medium |
| D-02 | Evidence for surface states | 2 | Unsupported | Critical | High |
| D-03 | Evolution of contours | 1 | Partially Supported | Minor | Medium |
| E-01 | SdH oscillations observed | 2 | Unsupported | Critical | Medium |
| E-02 | Dominant frequency | 1 | Partially Supported | Minor | High |
| E-03 | Fermi wave vector | 1 | Supported | none | High |
| E-04 | Berry phase | 2 | Unsupported | Critical | High |
| E-05 | Dirac-like surface states from SdH | 2 | Unsupported | Critical | High |
| F-01 | WAL cusps in both orientations | 1 | Supported | none | Medium |
| F-02 | Phase coherence length | 2 | Unsupported | Major | High |
| F-03 | Predominantly 3D WAL | 2 | Unsupported | Minor | Medium |
| F-04 | Coexisting channels from Δσ | 2 | Unsupported | Major | High |
| G-01 | Anisotropy of magnetotransport | 1 | Partially Supported | Major | High |
| G-02 | Anisotropy attributed to Fermi surface and bulk–surface mixing | 2 | Unsupported | Critical | High |
| G-03 | Twofold sin² form | 2 | Contradicted | Major | High |
| G-04 | Temperature dependence of AMR | 1 | Supported | none | High |
| G-05 | Angular dependence of the WAL cusp | 2 | Unsupported | Major | Medium |
| G-06 | Hall resistivity versus angle | 2 | Partially Supported | Major | High |
| G-07 | Angle-dependent carrier density | 2 | Contradicted | Major | High |
| G-08 | Hall anisotropy supports anisotropic electronic structure | 2 | Unsupported | Major | High |
| H-01 | Strong topological insulator | 2 | Partially Supported | Major | High |
| H-02 | Earlier prediction of triviality | 1 | Cannot Evaluate | Minor | Low |
| H-03 | Experimentally unexplored | 1 | Supported | none | Low |
| H-04 | Promising platform | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cao et al., PRL 108, 216803 | full_text (preprint) | confirmed |
| C-002 | Ando, J. Phys. Soc. Jpn. 82, 102001 | full_text (preprint) | confirmed |
| C-003 | Lu and Shen, PRL 112, 146601 | full_text (preprint) | confirmed |
| C-004 | Ning et al., Sci. Rep. 3, 1564 | full_text | confirmed |
| C-005 | Fu and Kane, PRB 76, 045302 | full_text (preprint) | confirmed |
| C-006 | Vergniory et al., PRB 92, 045134 | metadata | unverified |

## Appendix C: Limits of this review

- [32] was not read (publisher refused; repository hosts blocked); H-02 is Cannot Evaluate.
- [8], [24], [36], [38], [40] and other references were not deep-read.
- C-001, C-002, C-003 and C-005 were read as arXiv preprints.
- Values from Figs. 5 and 7 were digitized from the PDF vector paths; other values were read from 400 dpi crops.
- No raw data are available; no calculation was rerun.
- The novelty search (H-03) was a single web search.
- The mobility estimate assumes the Fig. 4a resistivity and a single carrier type.
