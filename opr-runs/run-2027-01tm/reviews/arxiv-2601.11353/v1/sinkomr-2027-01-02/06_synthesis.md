# Review of "Unexpected Anisotropic Mn-Sb Anti-site Distribution and Van der Waals Epitaxy of MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2601.11353, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Mn-Sb anti-sites in a long-annealed MnSb2Te4 polycrystal are unevenly shared between the two Sb planes of each septuple layer, and that MnSb2Te4 grows by pulsed laser deposition on Sb2Te3 seeds over SiOx. The film growth is shown in cross-section, and the atomic-resolution EDS signals of the two Sb planes do differ consistently. That this is an occupancy asymmetry is not yet secured: no specimen tilt or rotation control is reported and the HAADF intensities that could test it are not compared. The statements that the asymmetry is an equilibrium property, that gap interstitials were observed, and that ferrimagnetism is demonstrated go further than the data.

**In plain language.** The authors mapped where the atoms sit in a layered magnetic material and saw that one side of each layer looks slightly richer in manganese than the other. The pattern is clearly in their measurement, but a slightly tilted sample could possibly produce it too, and that was not checked. They also made thin films of the material on silicon oxide, which the images support.

## 2. What the paper establishes

- A mostly MnSb2Te4 polycrystalline ingot with ordered septuple layers and uniform composition at large scale (A-03, A-05; A-01 and A-04 in narrower form).
- Mn-Sb site mixing on the Sb planes (B-01), and a consistent difference between the EDS signals of the two Sb planes over successive layers and a second region (B-04). The second region and the summed spectra are a real strength.
- A non-detection of structural asymmetry, reported as such (B-10).
- Hysteresis at 5 K, the field dependence of the field-cooled maximum, and a change of Curie-Weiss slope near 50-70 K (C-01, C-02, C-05, C-08).
- Van der Waals epitaxy of septuple layers on Sb2Te3 seeds over amorphous SiOx, with the film's defects openly described (D-01, D-03, D-06, D-08).

One further point is worth a reader's attention although it is rated Minor (C-07): the zero-field moment above the ordering temperature in Fig. 4f equals the susceptibility of Fig. 4e times a constant field of about -0.85 mT (±10 % reading error). This points to the magnet's trapped field, so the curve is not remanence and not independent evidence of the anomaly.

## 3. Main problems

No finding is rated Critical.

### 3.2 Major

#### I-1: The asymmetry is a signal difference whose origin is not yet tested (B-05)

The two Sb planes differ by a few at% on a baseline of about 16 at% Mn. The sense is the same in every layer, which is what a real polar occupancy would give and also what a small crystal mistilt or a scan-direction effect could give. Residual tilts that are hard to see can make column-pair contrast asymmetric (shown for HAADF in ZnSe [C-005]). The Te planes show no asymmetry, which counts in the paper's favour but is not a control. No tilt, rotation or thickness control is described, no site occupancy is derived, and Fig. S2.1 offsets the HAADF intensities of the planes. A rough estimate gives a 7 % column-intensity difference for a 0.1 occupancy difference, so the existing images may be able to decide this. Resolution: rotate the lamella 180° about the beam and tilt it deliberately; the asymmetry should turn with the crystal.

![Fig. 3b line profiles](figures/fig3b_profiles.png)

*Compare the two Sb-plane peaks (orange arrows) with each other, and note that Te still reads about 51 at% at the van der Waals gap (blue band). From Fig. 3b of Chavez Ponce de Leon et al., arXiv:2601.11353v1; cropped and resized.*

#### I-2: Equilibrium origin and growth-condition dependence are not shown (B-08, D-11)

One ingot, one 62-day anneal and a slow cool cannot separate equilibrium from ordering on cooling. The conclusion that mixing is suppressed out of equilibrium is not shown either. The film has Sb on the Mn planes (Fig. S5.3), though Mn appears only in the middle layer, and nothing is quantified. If the asymmetry is meant, the film gives no null, because it was not resolved atomically. Resolution: quenched samples after different anneal times, and quantified anti-site fractions for films.

#### I-3: Interstitials in the gap are not demonstrated (B-02)

At the gap position Te reads about 51 at%, close to its value on Te planes, and the small Mn and Sb maxima there (Mn about 1 at%) mirror a dip in Te, as percentages summing to 100 would. Atomic percent stays finite where few atoms and few counts are present. The hedged coupling argument that uses interstitials (C-12, rated Minor) depends on this. Resolution: raw counts compared with a simulation of an interstitial-free cell.

#### I-4: Ferrimagnetism is consistent but not demonstrated here (C-10)

Hysteresis and remanence show a net moment, not antiparallel sublattices. The sample mass is not given, so the moment per Mn cannot be computed. Published neutron work supports ferrimagnetism in this compound [C-001]; that is outside support, not a result of this sample. Resolution: mass and saturation moment per Mn, or neutron diffraction.

## 4. Minor and cosmetic points

- XRD: no refinement; the bump near 11.2° called background sits at the MnSb4Te7 (003) position for c = 23.76 Å [C-004], and nothing is visible below 10°, so that phase is not excluded (A-01, A-02).
- Ingot composition differs between methods (Mn 14.5, 14.7, 17.5 at%) (A-04). The legend of Fig. S4.2 gives weight fractions different from Table S4.
- About 17 at% O appears inside the film core in Fig. 3e and is not discussed (D-10).
- A sub-nanometre length scale does not explain why neutrons would miss an asymmetry repeated in every layer (B-09).
- Curie-Weiss fit just above Tc (C-04); explanations of the magnetic anomalies are untested (C-03, C-06, C-09, C-11).
- Film: grain size and in-plane disorder not shown (D-02); particulate origin and seed evaporation not isolated (D-04, D-05); Mn out-diffusion lacks an unexposed comparison (D-09); film anisotropy is taken from raw data without a substrate control, and shape anisotropy is not considered (D-12, D-13); non-detection in the film is uninformative (D-07).
- The ideal compound is described as a predicted topological insulator. The cited Wimmer work does predict this, but Liu et al. calculate it as trivial and the paper does not mention the disagreement (E-04).
- Outlook statements on Janus physics, gating and XRD (E-01, E-02, E-03, E-05); in-plane homogeneity shown for contrast only (A-06, B-07); mechanism and extent statements (A-07, A-08, B-03, B-06).
- Reference [48] is cited for the MnTe pattern, but its title concerns actinide NaCl-type compounds (title only; source not opened, C-009). "Fermi lever" in the abstract should read "Fermi level".

## 6. References

Liu et al. [C-001] and Yan et al. [C-002] support what they are cited for (read as arXiv versions). Wimmer et al. [C-003] support both the Curie-temperature statement and the ideal-topological-insulator prediction; other calculations disagree with the latter. Murakami et al. [C-006], Orujlu et al. [C-007] and Kochetkova et al. [C-008] could not be read; no verdict rests on them.

## 7. Methods

STEM-EDS: repeated region and spectra are good practice; tilt control and raw counts are missing. HAADF: positions analysed well; intensities not compared between planes. Synthesis: no anneal series. SQUID: useful field series; no mass, no remanent-field or substrate control. XRD: three ingot parts sampled; no refinement. Data are available on request only.

## 8. What would settle the open questions

1. Rotation and tilt series of atomic EDS on the same lamella, and a second grain (smallest set for I-1).
2. Un-offset HAADF intensities of the two Sb planes with their spread (no new measurement needed).
3. Anneal-time and quench series (I-2).
4. Raw EDS counts and multislice simulation for the gap (I-3).
5. Powder mass, moment per Mn, and a degaussed zero-field run (I-4, C-07).
6. Rietveld refinement and a holder-subtracted low-angle scan.
7. Film XRD and background-subtracted magnetometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Mn signal higher on one Sb plane, Sb lower | established |
| B-05: anti-sites unevenly distributed | established in part |
| C-01: hysteresis at 5 K, vanishing at 25 K | established |
| C-10: sample exhibits ferrimagnetism | established in part |
| D-01: van der Waals epitaxy on Sb2Te3 seeds | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD phase identification | 1 | Partially Supported | Minor | Medium |
| A-02 | Exclusion of MnSb4Te7 | 1 | Unsupported | Minor | Medium |
| A-03 | Spatial uniformity by XRD | 1 | Supported | none | High |
| A-04 | Ingot stoichiometry | 1 | Partially Supported | Minor | High |
| A-05 | Ordered septuple layers | 1 | Supported | none | High |
| A-06 | No in-plane contrast variation | 2 | Partially Supported | Minor | Medium |
| A-07 | QL defects near voids | 1 | Partially Supported | Minor | Medium |
| A-08 | Vacancy-ordering mechanism | 2 | Unsupported | Minor | Medium |
| B-01 | Mn-Sb site mixing | 1 | Supported | none | High |
| B-02 | Interstitials in the vdW gap | 2 | Unsupported | Major | Medium |
| B-03 | No intermixing on Te planes | 1 | Partially Supported | Minor | High |
| B-04 | Signal asymmetry between Sb planes | 3 | Supported | none | Medium |
| B-05 | Uneven anti-site occupancy | 3 | Partially Supported | Major | Medium |
| B-06 | Extent of the asymmetry | 2 | Partially Supported | Minor | High |
| B-07 | In-plane homogeneity | 2 | Partially Supported | Minor | High |
| B-08 | Equilibrium origin | 3 | Unsupported | Major | Medium |
| B-09 | Why neutrons missed it | 2 | Unsupported | Minor | Medium |
| B-10 | No structural asymmetry | 1 | Supported | none | Medium |
| C-01 | Hysteresis | 1 | Supported | none | High |
| C-02 | Field sensitivity of the FC maximum | 1 | Supported | none | High |
| C-03 | Anisotropy origin of the maximum | 2 | Unsupported | Minor | Medium |
| C-04 | Curie-Weiss intercept near 25 K | 1 | Partially Supported | Minor | High |
| C-05 | High-temperature slope change | 1 | Supported | none | High |
| C-06 | Spin-freezing analogy | 2 | Unsupported | Minor | Medium |
| C-07 | Anomaly in the remanent moment | 2 | Partially Supported | Minor | High |
| C-08 | Inflections in the remanence | 1 | Supported | none | Medium |
| C-09 | Doped quintuple layers | 2 | Unsupported | Minor | Medium |
| C-10 | Ferrimagnetism of the powder | 2 | Partially Supported | Major | Medium |
| C-11 | Coupling model | 2 | Partially Supported | Minor | High |
| C-12 | Interstitial-mediated coupling | 2 | Unsupported | Minor | High |
| D-01 | Van der Waals epitaxy on seeds | 2 | Supported | none | Medium |
| D-02 | Film texture and grain size | 1 | Partially Supported | Minor | Medium |
| D-03 | Septuple layers are MST | 2 | Supported | none | Medium |
| D-04 | Particulates come from the plume | 2 | Unsupported | Minor | Medium |
| D-05 | MST seeds evaporate | 2 | Partially Supported | Minor | Medium |
| D-06 | Mn in the middle layer | 1 | Supported | none | Medium |
| D-07 | Missing asymmetry is kinetic | 3 | Unsupported | Minor | High |
| D-08 | Surface is Mn-rich | 1 | Supported | none | High |
| D-09 | Mn out-diffusion | 2 | Partially Supported | Minor | Medium |
| D-10 | Stoichiometry transfer | 1 | Partially Supported | Minor | High |
| D-11 | Mixing suppressed out of equilibrium | 3 | Unsupported | Major | Medium |
| D-12 | Film magnetic anisotropy | 2 | Unsupported | Minor | Medium |
| D-13 | Surface and interface anisotropy | 2 | Unsupported | Minor | Medium |
| E-01 | Janus resemblance and potential | 2 | Partially Supported | Minor | Medium |
| E-02 | Predicted stability of Janus Sb2TeSe2 | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Step toward gated Si devices | 2 | Partially Supported | Minor | Medium |
| E-04 | Ideal MST predicted topological | 1 | Partially Supported | Minor | Medium |
| E-05 | XRD misestimate of mixing | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Phys. Rev. X 11, 021033 (2021) | full_text (arXiv) | confirmed |
| C-002 | Yan et al., Phys. Rev. B 100, 104409 (2019) | full_text (arXiv) | confirmed |
| C-003 | Wimmer et al., Adv. Mater. 33, 2102935 (2021) | full_text (arXiv) | corrected |
| C-004 | Huan et al., MnSb4Te7, arXiv:2101.10149 | full_text | confirmed |
| C-005 | Den Hertog et al., arXiv:1207.5024 | full_text | confirmed |
| C-006 | Murakami et al., Phys. Rev. B 100, 195103 (2019) | metadata | unverified |
| C-007 | Orujlu et al., Phys. Chem. Solid State 22, 39 (2021) | metadata | unverified |
| C-008 | Kochetkova et al., Chem. Mater. 37, 1446 (2025) | metadata | unverified |
| C-009 | Kruger and Moser, J. Phys. Chem. Solids 28, 2321 (1967) | metadata | unverified |

## Appendix C: Limits of this review

- Liu, Yan and Wimmer were read as arXiv versions; published versions not opened.
- Murakami, Orujlu, Kochetkova and Kruger were not read (hosts blocked or refused; no arXiv copy found).
- Most other references were not opened or record-checked.
- No raw data; values were read from figures. The trapped-field reading assumes Fig. 4e and 4f share H units of A/m and the same powder specimen; the paper does not state the latter for both.
- No search for independent reports of a polar Sb-plane asymmetry was completed; novelty is not assessed.
- The EDS counting-noise statement is an estimate from peak heights.
