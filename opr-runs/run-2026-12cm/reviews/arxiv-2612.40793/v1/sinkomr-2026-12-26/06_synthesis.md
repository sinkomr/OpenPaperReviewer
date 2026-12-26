# Review of "Ultrafast Polaron Formation Efficiently Traps Electrons Beneath the Rutile TiO2(110) Surface"

| | |
|---|---|
| Paper | arXiv:2612.40793, v1 |
| Notices on the paper | none found on the arXiv listing (read 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps a reduced rutile TiO2(110) crystal at 3.6-4.1 eV and watches photoemission at 6.2 eV. It reports a long-lived intensity P about 0.3 eV below the Fermi level, assigns it to electron polarons, and concludes that most photoexcited electrons are trapped within 17 fs beneath the surface, which limits their use in chemistry. The data establish the pump-induced feature, its energy, its slow decay, a 50 meV later shift and its insensitivity to surface preparation. The polaron reading is the leading one. The stronger statements go beyond the measurements: the electron share assumes equal matrix elements, a 17 fs rise needs a route that bypasses the observed 40-80 fs hot electrons and is not shown, no depth is measured, and no charge transfer is measured. The most important single reason is that the headline numbers and consequences rest on interpretation steps that are not tested.

**In plain language.** Light knocks electrons into higher energy states in a titanium dioxide crystal, and the authors see many of them appear at a lower energy very quickly. It is plausible that they are caught in a local distortion of the crystal. The experiment does not show how deep below the surface they sit, what exact fraction is caught, or how much this hinders chemical reactions.

## 2. What the paper establishes

- A gap state at about 0.63 eV below E_F and two preparations with different work functions (A-01, A-02); the instrument response agrees with the pulse lengths (A-04).
- Short-lived electrons above E_F with apparent lifetimes of 40-80 fs, somewhat longer than theory (B-01, B-02, B-04).
- A broad pump-induced intensity P near -0.3 eV that survives to about 30 ps (C-01, E-07) and shifts down by about 50 meV on a 133 fs scale (E-04).
- P changes little, within noise, between surface preparations (D-03); it does not shift with fluence (D-08); it is not explained by weakly bound excitons or by the long-lived surface photovoltage (D-06, D-09).
- For a non-degenerate surface, 0.3 eV below E_F bounds the depth below the band edge (E-08). Intrinsic electron polarons in rutile are established independently (E-11).

Showing the raw stationary spectrum, the two window transients and the fit residuals lets a reader check the scale of the signal and the fits.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Depth below the surface is inferred, not measured (D-04, D-05)

One probe energy and one emission angle are used. The argument is that P does not move when the surface defect density changes. The paper does not give the size of the band-bending change, and takes a 1-2 nm space-charge width from refs. [62-64]. Ref. [64] reaches 10-25 Å at 1.3 × 10^21 cm^-3 and notes about 10 nm as the usual expectation at 10^19 cm^-3 (C-007). Ref. [63] treats a Cu2O/anatase interface (C-008); ref. [62] could not be read. This review's estimate of the accumulation length at 100 K is 0.7 to 6.9 nm for donor densities of 10^20 to 10^18 cm^-3, and the density is not stated. The data disfavour a vacancy-bound surface state and fit subsurface polarons, but do not place P below the space-charge layer. A probe-energy or emission-angle series, or adsorbate dosing, would settle it.

The control also has a labelling conflict (A-03, rated Minor): in Fig. S2 the large shift belongs to the curve keyed S_low, while the text assigns it to S_high.

![Fig. S2 of the paper: the curve keyed S_low carries the large shift](figures/figS2_labels.png)

*What to look at: the blue curve, keyed S_low, rises by about 13 meV; the text says the surface with the upward shift is S_high. The top tick label also does not match the tick spacing. From Fig. S2 of Zhang et al., arXiv:2612.40793v1; cropped and enlarged.*

#### I-2: The electron share rests on untested assumptions (C-05)

The window integrals, 61 and 8, give 88 %. That assumes a localized state and a delocalized band state have the same photoemission matrix element and the same collection within ±0.1 Å^-1, and that everything in -0.6 to 0 eV is trapped. No range is given for any of these. The paper states the matrix-element assumption (p. 8, SI 4), but its abstract and conclusions rely on the share as established. The statement that most detected intensity near Γ lies below E_F holds; the population share is not measured. Probe-energy, polarization and angle dependence would constrain it.

#### I-3: The route to a 17 fs rise is not shown (E-03)

The paper has hot electrons reaching the band bottom in 40-80 fs and calls P former conduction-band electrons. Feeding from that population could not give a rise much faster than the feeding. In Fig. S4, P is at about half height near time zero, no later than the hot signal. The paper treats hot electrons and polarons as two types (Sec. 3), so direct trapping in parallel is possible and would keep the claim; the data do not show it. Otherwise part of the prompt signal is not a trapped population. Also, the peak is at -0.243 eV early and reaches -0.295 eV later, so "17 fs" and "0.3 eV" do not describe the same instant. The 17 ± 7 fs value itself depends on a time zero taken from a hot-electron fit that misses its data (E-02, Minor). One rate-equation fit of all energy windows would test this.

#### I-4: Changes of the occupied spectrum are not excluded (C-04, E-01)

P's peak is about 0.45 % of the stationary spectrum's maximum (Fig. S1). The paper argues that intensity below E_F must come from newly generated states. A difference spectrum is also positive where an occupied level shifts or broadens. By this review's pixel-trace calculation, a rigid upward shift of about 2 meV gives a positive lobe of P's size. It peaks at the wrong energy and predicts a much larger dip at the cut-off than is seen, so a rigid shift alone is disfavoured. A change confined to the gap state has not been tested. P's pump threshold and its similarity across surfaces count in favour of the polaron reading, which remains the leading one. A fit of each delayed spectrum with cut-off, gap state and an added peak would settle it.

#### I-5: Consequences for transfer and catalysis go beyond the data (F-02, F-03, F-04, F-05)

No adsorbate, interface, reaction or transport is measured. Lower electron energy does reduce driving force, so a narrower statement stands. "Extremely unlikely" to find accepting states conflicts with work proposing that the deeper Ti 3d gap state of rutile(110) supplies charge for O2 adsorption and dissociation (C-010, abstract). Trapping also does not stop migration: intrinsic electron small polarons are released thermally above about 15 K (C-011, abstract). Measured transfer yields against time and temperature would settle these.

## 4. Minor and cosmetic points

- B-03: the 70 fs comparison could not be checked; the abstract of [12] gives 45 ± 10 fs for retrapping (C-006).
- C-02: the cause of N is not isolated. C-03: no dynamics for other surfaces are shown, despite "literally identical".
- D-01: the action spectrum has five labelled points and no errors. D-02: 3.6 eV is not the fundamental gap (about 3.03 eV). D-07: surface excitons are excluded only as far as I-1 allows.
- E-05: multi-mode relaxation is not tested. E-06: "longer than 300 ps" should read 30 ps. E-09: 0.3 eV is below the predicted 0.5-1 eV. E-10: the three IR sources report different quantities.
- F-01, F-06, F-07: "all elementary steps", "depth-dependent" and "still missing" need narrowing.
- Cosmetic: broken cross-references "Figure a", "Figure b", "Figure ."; "Figure 5" cited where Fig. 4 is meant (p. 14); "Fig. 1a" for Fig. 2a (SI 4); the SI has no reference list; refs [37]/[42] and [38]/[43] are duplicates.

## 6. References

[36] and [37] support the theory values they are cited for. [70] and [71] support 4 meV. [46], [50] and [51] support the 0.3 eV statement only in part. [64] supports the 1-2 nm width only in a different regime, [63] does not support it, and [62] could not be read. [12]'s 70 fs could not be checked. [26] supports 3.6 eV as a dipole-allowed transition, not as the fundamental gap. [11] reports a shallower supply depth in rutile than anatase films and attributes it to excitons, not electron polarons (C-018). All 85 records resolve; [3], [54] and [65] carry corrections.

## 7. Methods

Sound: raw spectra and residuals shown, fluence linearity, a surface-preparation control, errors on fit parameters. Gaps: no decomposition of delayed spectra, no independent time zero, no band-bending magnitude or depth-sensitive measurement, no constraint on matrix elements, no run counts, no pump spot size or excitation density, data only on request.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Fit all delayed spectra as stationary components plus a new peak (I-4).
2. One kinetic model for all windows with an independently measured time zero (I-3).
3. Probe-energy or angle series, or adsorbate dosing; donor density; corrected Fig. S2 (I-1).
4. Matrix-element constraints (I-2).
5. Transfer yield to an adsorbed acceptor (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: most electrons trapped, few quasi-free | established in part |
| D-04: trapped beneath the surface | established in part |
| E-01: P is polaronic | established in part |
| E-03: trapped within 17 fs at 0.3 eV | established in part |
| E-08: 0.3 eV bounds the vertical ionization energy | established |
| F-02: transfer and reactivity strongly limited | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gap state in the stationary spectrum | 1 | Supported |  | High |
| A-02 | Two surface preparations | 1 | Supported |  | Medium |
| A-03 | Band bending on the two surfaces | 2 | Contradicted | Minor | High |
| A-04 | Cross-correlation width | 1 | Supported |  | Medium |
| B-01 | Hot electrons above E_F | 1 | Supported |  | High |
| B-02 | Hot-electron lifetimes | 2 | Supported |  | Medium |
| B-03 | Agreement with earlier 70 fs | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Theory is shorter but similar | 1 | Supported |  | Medium |
| C-01 | Position and width of P | 1 | Supported |  | High |
| C-02 | Origin of the negative feature N | 2 | Partially Supported | Minor | Medium |
| C-03 | P identical across surfaces | 2 | Unsupported | Minor | High |
| C-04 | Intensity below E_F needs new states | 2 | Partially Supported | Major | Medium |
| C-05 | Share of electrons in P | 3 | Partially Supported | Major | Medium |
| D-01 | Threshold at the direct gap | 2 | Partially Supported | Minor | Medium |
| D-02 | 3.6 eV called the fundamental gap | 1 | Contradicted | Minor | High |
| D-03 | P insensitive to surface preparation | 2 | Supported |  | Medium |
| D-04 | P originates beneath the surface | 3 | Partially Supported | Major | Medium |
| D-05 | Band bending confined to 1-2 nm | 2 | Unsupported | Major | Medium |
| D-06 | Free and defect-bound excitons excluded | 1 | Supported |  | Medium |
| D-07 | Surface and defect excitons excluded | 2 | Partially Supported | Minor | Medium |
| D-08 | Band gap renormalization excluded | 1 | Supported |  | Medium |
| D-09 | Surface photovoltage excluded | 1 | Supported |  | Medium |
| E-01 | P is polaronic | 2 | Partially Supported | Major | Medium |
| E-02 | Fitted rise time | 2 | Partially Supported | Minor | Medium |
| E-03 | Trapping of CB electrons within 17 fs | 2 | Partially Supported | Major | Medium |
| E-04 | Later energy shift | 2 | Supported |  | Medium |
| E-05 | Shift read as further polaron relaxation | 2 | Partially Supported | Minor | Low |
| E-06 | Lifetime above 300 ps | 2 | Unsupported | Minor | High |
| E-07 | Lifetime above 30 ps | 1 | Supported |  | High |
| E-08 | 0.3 eV as a lower bound | 2 | Supported |  | Medium |
| E-09 | Agreement with predicted binding | 2 | Partially Supported | Minor | High |
| E-10 | Match to IR polaron energies | 2 | Partially Supported | Minor | Medium |
| E-11 | Polarons as intrinsic property | 1 | Supported |  | High |
| F-01 | All relaxation steps resolved | 2 | Partially Supported | Minor | Medium |
| F-02 | Transfer and reactivity strongly limited | 3 | Partially Supported | Major | Medium |
| F-03 | No accepting states for transfer | 3 | Contradicted | Major | Medium |
| F-04 | Bulk carriers contribute less | 3 | Unsupported | Major | Medium |
| F-05 | Migration diagrams inconsistent | 3 | Unsupported | Major | Medium |
| F-06 | First depth-resolved study | 2 | Partially Supported | Minor | Medium |
| F-07 | No earlier study after gap excitation | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Pascual, J. Camassel, H. Mathieu, Fine structure in the intrinsic absorption edge of TiO2, Phys. Rev. B 18, 5606 (1978) | abstract | confirmed |
| C-002 | L. Chiodo et al., Self-energy and excitonic effects in the electronic and optical properties of TiO2 crystalline phases, Phys. Rev. B 82, 045207 (2010) | full_text | confirmed |
| C-003 | Z. Dai, F. Giustino, Identification of large polarons and exciton polarons in rutile and anatase polymorphs of titanium dioxide, PNAS 121, e2414203121 (2024) | full_text | confirmed |
| C-004 | M. Setvin et al., Direct view at excess electrons in TiO2 rutile and anatase, Phys. Rev. Lett. 113, 086402 (2014) | full_text | confirmed |
| C-006 | Y. Zhang et al., State-selective dynamics of TiO2 charge-carrier trapping and recombination, J. Phys. Chem. Lett. 10, 5265 (2019) | abstract | confirmed |
| C-007 | Y. Jiao et al., Schottky barrier formation and band bending revealed by first-principles calculations, Sci. Rep. 5, 11374 (2015) | full_text | confirmed |
| C-008 | M. Asadinamin et al., Role of interfacial morphology in Cu2O/TiO2 and band bending: insights from density functional theory, ACS Appl. Mater. Interfaces 16, 35781 (2024) | full_text | confirmed |
| C-009 | R. A. Parker, Static dielectric constant of rutile (TiO2), 1.6-1060°K, Phys. Rev. 124, 1719 (1961) | abstract | confirmed |
| C-010 | M. Wendt et al., The role of interstitial sites in the Ti 3d defect state in the band gap of titania, Science 320, 1755 (2008) | abstract | confirmed |
| C-011 | S. Yang et al., Intrinsic small polarons in rutile TiO2, Phys. Rev. B 87, 125201 (2013) | abstract | confirmed |
| C-012 | H. Sezen et al., Probing electrons in TiO2 polaronic trap states by IR-absorption: evidence for the existence of hydrogenic states, Sci. Rep. 4, 3808 (2014) | full_text | confirmed |
| C-013 | D. A. Panayotov, S. P. Burrows, J. R. Morris, Infrared spectroscopic studies of conduction band and trapped electrons in UV-photoexcited, H-atom n-doped, and thermally reduced TiO2, J. Phys. Chem. C 116, 4535 (2012) | abstract | confirmed |
| C-014 | H. Idriss, Infrared spectroscopic measurements of excited polaronic states of TiO2(110) rutile and TiO2(101) anatase single crystals, J. Am. Chem. Soc. 147, 41067 (2025) | abstract | confirmed |
| C-015 | O. Olvera-Neria et al., Strongly bound Frenkel excitons on TiO2 nanoparticles: an evolutionary and DFT approach, Int. J. Photoenergy 2024, 4014216 (2024) | abstract | confirmed |
| C-016 | C. Gao et al., Tuning the lifetime of photoexcited small polarons on rutile TiO2 surface via molecular adsorption, J. Phys. Chem. C 125, 27275 (2021) | abstract | confirmed |
| C-017 | J. Wu et al., Layer-dependent band-gap evolution and convergence in R-TiO2(110) surfaces, Comput. Theor. Chem. 1257, 115680 (2026) | metadata | unverified |
| C-018 | T. Luttrell et al., Why is anatase a better photocatalyst than rutile? Model studies on epitaxial TiO2 films, Sci. Rep. 4, 4043 (2014) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data are not public (the paper offers them on request); values read from figures carry the stated reading uncertainty. The 2 meV shift estimate comes from a pixel trace of Fig. S1 and is indicative only.
- [62] was not read. Refs. [12], [37], [46], [51], [70] and [71], and the sources this review brought in (Wendt 2008, Yang 2013, Parker 1961), were read as abstracts only. Open copies of [12] and the publisher PDF of [70] sit on hosts blocked by the session network policy.
- [26], [32], [36], [63], [64] were read as arXiv versions, not the published ones.
- [13], [55], [56], [65], [66] and other background sources were not opened.
- Novelty statements were checked only against sources opened here; no systematic literature search was made.
- The SI's own references [1]-[9] cannot be resolved because no SI list is printed.
