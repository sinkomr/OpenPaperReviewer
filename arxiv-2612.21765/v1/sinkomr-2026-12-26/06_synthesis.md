# Review of "Mott-Anderson localization in Ca1−xGdxMnO3"

| | |
|---|---|
| Paper | arXiv:2612.21765v1 (with Supplemental Material) |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Ids with two digits (C-05) are claims; ids with three digits (C-005) are outside sources.

## 1. Summary

The paper reports resistivity and magnetisation of ceramic Ca1−xGdxMnO3 (x = 0.05 to 0.20) and argues that x = 0.20 has two parallel conduction channels below a charge-order transition: activation across a mean-field-like gap, and variable-range hopping among localized states at the Fermi level, together taken as strong evidence for Mott-Anderson localization. The measurements (resistive transitions, a large field response, magnetisation and ac susceptibility anomalies) stand, and so does the sharp rise of the activation energy at the transition. The localization conclusion does not: nothing measured identifies localized states at the Fermi level, and the hopping law is not fixed by the data. The size and onset of the gap depend on how the prefactor ρ0 is chosen, since ρ(T) is already activated with about 400 K above the transition.

**In plain language.** The study measures how well a ceramic oxide conducts as it cools in different magnetic fields. The authors split the current into two kinds of motion and read a particular quantum localization effect from the split. Something does change sharply at one temperature, but the split depends on choices made in the fitting, and the data do not yet show that particular effect.

## 2. What the paper establishes

- A Pnma perovskite majority phase and cation ratios close to nominal (A-01, A-02), with grain sizes of about 0.8–1.5 µm (A-03) and a lattice that expands with Gd content (A-05).
- Room-temperature resistivity falls with x (B-01). A 16 T field turns x = 0.15 metallic-like at low temperature (B-04), and brings x = 0.10 and 0.15 to nearly the same low-temperature resistivity although they differ about 10^5-fold at zero field (B-05).
- Curie-Weiss moments agree with the stoichiometric values within 4 %, and Θ rises with x (C-01, C-02).
- The activation energy of ρ(T) for x = 0.20 rises sharply at a transition near 150 K (supports D-05 and E-01 in narrower form).
- x ≤ 0.15 shows a ferromagnetic-type transition near 110 K (C-04), seen consistently in χ′, χ″, the third harmonic and M(H).

The warming and cooling ac data and the field series from 0 to 16 T are clearly presented and are a useful basis for further analysis.

## 3. Main problems

### 3.1 Critical

#### I-1: Localized states at E_F, and so the Mott-Anderson conclusion, are not established (E-02, E-03, F-03)

The second conduction channel is assigned to hopping among localized states at E_F induced by spin disorder and tied to a glass-like anomaly. No density of states is measured, the hopping law is not determined (I-3), the glass is not established (I-6), and no quantity links the two. The field response suggests spins matter for low-temperature transport, but it does not place localized states at E_F. One numerical study the paper cites finds soft gaps, with a density of states that vanishes toward E_F and a modified hopping law [C-013]. A doped ceramic with an ordering transition combines interaction and disorder in any case, and activated-plus-hopping conduction from ordinary disorder or mixed phases would look alike. The abstract's "strongest experimental evidence" is offered without a comparison, while the paper's own Ref. [14] reports several independent probes of a Mott-Anderson transition in another material [C-015]. The data are compatible with Mott-Anderson localization; they do not single it out.

### 3.2 Major

#### I-2: The size and onset of the gap depend on the prefactor, and its identity is not shown (D-05, D-03, E-01)

The paper writes ρ = ρ0 exp(Δ(T)/T) and sets ρ0 so that Δ vanishes at T_CO (SM p. 11). A zero gap at the transition is therefore an input. The top inset of Fig. 2 shows d ln ρ/d(1/T) of about 400–500 K for x = 0.20 between 200 and 300 K; a fit to the 10 T curve digitised from Fig. 6(a) gives Δ = 390 K over 170–300 K, or 2Δ ≈ 800 K, close to the claimed 2Δ(0) = 880 K at that field. With ρ0 taken from that slope the total 2Δ is 1200–1500 K between 35 and 100 K and does not vanish at T_CO. Changing ρ0 by a factor of 3 moves 2Δ by 180 K at 80 K (panel b below).

The authors can fairly reply that only the excess over the high-temperature law belongs to the new order. That excess does switch on near the transition: about 30 K at 150 K, 320 K at 123 K and 710 K at 80–100 K, and a BCS shape with T_c = 135 K describes 35–110 K about as well as the paper's form. So additional activation at the transition stands. Its size (here about 1000 K rather than 880 K), its onset temperature and whether it is the charge-order gap do not follow from dc transport alone. The optical study the paper cites reports, at x ≈ 0.5, a gap-like feature far above T_CO with non-BCS behaviour, though a BCS form at x = 0.60 and 0.67 [C-003]. Optical or tunnelling spectra across 150 K would settle it.

![Two tests of the decomposition on the 10 T curve](figures/decomposition_tests.png)

*What to look at. Redrawn by this review from the 10 T curve digitised from Fig. 6(a) of Novosel et al., arXiv:2612.21765v1. (a) The second channel is given four different exponents, each fitted over 20.5–28 K. (b) The same data with four prefactors ρ0. Digitising adds an error of a few percent in ρ.*

#### I-3: The second channel is not unique, and 3D variable-range hopping is not selected (D-01, D-02, D-08)

No residuals or fit windows are given. The paper's choice of exponent 1/4 is reproduced as the best of the four, but only marginally. Hopping dominates only from 20 to about 30 K. On the digitised curve, exponents 1/4, 1/3, 1/2 and 1 fit 20.5–28 K with rms in ln ρ of 0.016 to 0.029, and all four give nearly the same Δ(T) above 35 K (panel a). The conclusion that survives: if the gap is required to have a BCS shape, some additional conducting term is needed at low T. The field dependence of T0 inherits the assumed law. Fits with residuals for each form, and data to lower temperature, would settle it.

#### I-4: The transition is not identified as charge order (B-02)

A derivative peak and hysteresis show a resistive transition. Electron-doped CaMnO3 near x = 0.15–0.2 with Y or Sm has a monoclinic distortion with C-type antiferromagnetism and orbital order [C-006, C-007, C-008], which the paper does not discuss. Low-temperature diffraction would decide.

#### I-5: Antiferromagnetic order is not shown (C-05)

A broad χ′ maximum near 148 K (cooling) and 156 K (warming) without loss or third harmonic excludes a net moment there; it does not show AFM order, although C-type order near this doping in related compounds makes it plausible. Nd0.5Ca0.5MnO3 has antiferromagnet-like susceptibility between T_CO and T_N with no magnetic order seen by neutrons [C-009].

#### I-6: The cluster-glass reading is weak (C-07, C-09)

The Fig. 5(d) inset gives a frequency shift of about 0.16 ± 0.07 K, below the printed 0.002 (C-08). The peak height differs almost threefold between cooling and warming, and the dc field-cooled curve drops below its peak rather than levelling off. Aging, memory and wider-band ac data would test glassiness.

#### I-7: The ferromagnetic fraction assumes Gd moments parallel to Mn (C-03)

Gd couples antiferromagnetically to Mn in related manganites [C-010, C-011]. With that sign, the fractions become about 42, 76, 75 and 92 % instead of 18.7, 31.3, 8.6 and 4.7 %. These are the other extreme, not a better estimate (92 % sits uneasily with the insulating x = 0.20); canting and unsaturated moments are untreated too. The paper calls the estimate crude, but uses it to argue for small clusters at x = 0.20 and percolation at low x.

#### I-8: Disorder, boundaries and percolation are argued, not tested (A-04, B-07, B-08, E-04)

Micrometre grains do not show that boundary resistance is minor; the paper's Ref. [30] says boundaries matter in such polycrystals and reports grains of a few µm but crystallites of about 30 nm that add boundary scattering [C-002]. No single-mechanism fits are shown. A non-Arrhenius ρ(T) across a transition with a temperature-dependent gap does not by itself require disorder. Percolation is inferred from ρ(T,H), and the cited theories support it only in part [C-012 to C-015].

## 4. Minor and cosmetic points

- B-03: a broad transition does not by itself show short-range order.
- B-06: "small influence" and "slight shift" for x = 0.20 conflict with T_CO falling from 147 to 103 K (Table S7).
- C-06: the "first case" AFM-signature claim is not demonstrated.
- C-08: the frequency shift reads about 0.0008 (log10) or 0.0003 (ln), not 0.002.
- C-10: coincidence of AFM and CO temperatures is not shown; the cited neutron study appears to cover other compositions (unverified, C-004).
- D-04: Δ(T) is continuous only to about 30 K; below that a few scattered points reach about 21 K.
- D-06: Table S7 ratio errors omit ρ0 and model systematics.
- E-05: "beyond the percolation threshold" for x = 0.05 rests on Ref. [30]'s argument.
- F-01: the abstract says such a gap has not been clearly demonstrated by transport; p. 5 says it has, in α-(BEDT-TTF)2I3.
- F-02: the priority claim depends on I-1 and I-2.
- Table S3: the x = 0.15 carbon entry (4 ± 1 at.%) repeats the wt.% value and the row sums to about 97 %.

## 6. References

All 45 DOI records match; no retraction notice was reported. [13] and [43] support their uses. [30], [34] and the theory set [14], [17], [20], [21] support their uses in part. [36] could not be read. [37], [44], [45]–[48] were not opened, so statements attributed to them are not checked here.

## 7. Methods

Phase and composition analysis and the Curie-Weiss analysis are sound and recompute. The decomposition is described, but its prefactor, windows and residuals are missing and its sensitivity is untested. The ac work covers a narrow frequency band. No data or code are deposited.

## 8. What would settle the open questions

The first two are the smallest set that would address the Critical finding.

1. Optical or tunnelling spectroscopy of x = 0.20 from above 200 K to low temperature, including the states near E_F.
2. Publish ρ0, VRH prefactor, windows and residuals, with Δ(T) under other ρ0 and exponent choices; determine the hopping law to higher resistance, with specific heat for the density of states.
3. Low-temperature synchrotron and neutron diffraction: charge superstructure, P21/m distortion, magnetic structure.
4. XMCD or neutrons for the Gd–Mn coupling and ordered fraction.
5. Single crystal or grain-size series; impedance spectroscopy.
6. Aging, memory and wider-frequency susceptibility.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: two parallel channels are required | established in part |
| D-03: activation channel is mean-field-like | established in part |
| D-05: gap opens at the CO/AFM transition | established in part |
| E-01: activated channel is the CO gap | established in part |
| E-02: hopping among spin-disorder states at E_F | not established |
| E-03: insulating state is Mott-Anderson | not established |
| F-03: strongest evidence to date | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dominant Pnma phase | 1 | Supported |  | High |
| A-02 | cation composition | 1 | Supported |  | High |
| A-03 | grain size | 1 | Supported |  | Medium |
| A-04 | grain boundaries negligible | 2 | Unsupported | Major | Medium |
| A-05 | volume expansion | 1 | Supported |  | Medium |
| B-01 | room-temperature resistivity falls | 1 | Supported |  | High |
| B-02 | charge-order transition | 2 | Partially Supported | Major | Medium |
| B-03 | short-range order from width | 2 | Unsupported | Minor | Medium |
| B-04 | field destroys insulating state at x = 0.15 | 1 | Supported |  | High |
| B-05 | 16 T values converge | 1 | Supported |  | High |
| B-06 | small field effect at x = 0.20 | 1 | Contradicted | Minor | High |
| B-07 | no single mechanism | 2 | Partially Supported | Major | High |
| B-08 | not Mott alone | 3 | Unsupported | Major | Medium |
| C-01 | effective moments | 1 | Supported |  | High |
| C-02 | Weiss temperature rises | 1 | Supported |  | High |
| C-03 | FM cluster fraction | 2 | Unsupported | Major | Medium |
| C-04 | FM transition for x ≤ 0.15 | 2 | Supported |  | Medium |
| C-05 | AFM transition near 160 K | 2 | Unsupported | Major | Medium |
| C-06 | first AFM-like ac signature | 2 | Unsupported | Minor | Medium |
| C-07 | spin-glass-like characteristics | 2 | Partially Supported | Major | Medium |
| C-08 | frequency shift 0.002 | 2 | Contradicted | Minor | High |
| C-09 | frozen FM clusters | 2 | Unsupported | Major | Medium |
| C-10 | AFM and CO coincide | 2 | Unsupported | Minor | Medium |
| D-01 | two channels required | 2 | Partially Supported | Major | High |
| D-02 | 3D VRH preferred | 2 | Partially Supported | Major | Medium |
| D-03 | mean-field shape | 3 | Partially Supported | Major | High |
| D-04 | down to lowest temperature | 2 | Partially Supported | Minor | Medium |
| D-05 | gap opens at the transition | 3 | Partially Supported | Major | Medium |
| D-06 | constant ratio | 2 | Partially Supported | Minor | Medium |
| D-07 | large ratios elsewhere | 1 | Supported |  | High |
| D-08 | spin-dependent VRH | 2 | Partially Supported | Major | Medium |
| E-01 | activated channel is CO gap | 2 | Partially Supported | Major | Medium |
| E-02 | hopping among localized states | 3 | Unsupported | Critical | Medium |
| E-03 | Mott-Anderson origin | 3 | Unsupported | Critical | Medium |
| E-04 | percolation for low doping | 2 | Partially Supported | Major | Medium |
| E-05 | position relative to threshold | 2 | Partially Supported | Minor | Medium |
| F-01 | gap not shown before | 2 | Contradicted | Minor | High |
| F-02 | first in manganites | 2 | Unsupported | Minor | Medium |
| F-03 | strongest evidence | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Ivek et al., Semimetallic and charge-ordered α-(BEDT-TTF)2I3: on the role of disorder in dc transport and dielectric properties, Phys. Rev. B 96, 075141 (2017) | full_text | confirmed |
| C-002 | T. Ivek et al., Kondo-like Behavior in Lightly Gd-Doped Manganite CaMnO3, Nanomaterials 15, 784 (2025) | full_text | corrected |
| C-003 | K. H. Kim et al., Charge Ordering Fluctuation and Optical Pseudogap in La1-xCaxMnO3, Phys. Rev. Lett. 88, 167204 (2002) | full_text | corrected |
| C-004 | M. Pissas et al., Evolution of the magnetic structure in overdoped antiferromagnetic La1-xCaxMnO3, Phys. Rev. B 107, 035110 (2023) | metadata | unverified |
| C-005 | C. V. Topping and S. J. Blundell, A.C. susceptibility as a probe of low-frequency magnetic dynamics, J. Phys.: Condens. Matter 31, 013001 (2019) | full_text | confirmed |
| C-006 | N. Sharma et al., Phase separated behavior in Yttrium doped CaMnO3, arXiv preprint (2016) | full_text | confirmed |
| C-007 | R. Mahendiran et al., Magnetic-field-induced structural changes in the electron doped manganites CaxSm1-xMnO3 (x = 0.8, 0.85), arXiv preprint (2001) | full_text | confirmed |
| C-008 | A. M. Oleś and G. Khaliullin, Dimensional crossover and the magnetic transition in electron doped manganites, Phys. Rev. B 84, 214414 (2011) | full_text | confirmed |
| C-009 | F. Millange, S. de Brion and G. Chouteau, Charge, Orbital and Magnetic Order in Nd0.5Ca0.5MnO3, arXiv preprint (2000) | full_text | confirmed |
| C-010 | J. Hemberger et al., Complex interplay of 3d and 4f magnetism in La1-xGdxMnO3, arXiv preprint (2003) | full_text | confirmed |
| C-011 | P. Dasgupta et al., Experimental and theoretical demonstration of negative magnetization induced by particle size reduction in nano-form Gd1-xCaxMnO3, arXiv preprint (2021) | full_text | confirmed |
| C-012 | K. Byczuk, W. Hofstetter and D. Vollhardt, Mott-Hubbard transition vs. Anderson localization of correlated, disordered electrons, Phys. Rev. Lett. 94, 056404 (2005) | full_text | confirmed |
| C-013 | H. Shinaoka and M. Imada, Single-particle excitations under coexisting electron correlation and disorder, J. Phys. Soc. Jpn. 78, 094708 (2009) | full_text | confirmed |
| C-014 | H. Terletska and V. Dobrosavljević, Fingerprints of intrinsic phase separation: magnetically doped two-dimensional electron gas, Phys. Rev. Lett. 106, 186402 (2011) | full_text | confirmed |
| C-015 | M. Parzer et al., Mapping delocalization of impurity bands across archetypal Mott-Anderson transition, Phys. Rev. Lett. 135, 066302 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Numbers from figures were read from the PDF's raster images. The re-analysis uses the 10 T curve of Fig. 6(a) only; the authors' raw data were not available.
- The alternatives from other compounds (C-006 to C-011) are not measurements on this composition.
- Theory references were read by targeted search, not in full.
- The check of an excess gap over the high-temperature law (I-2) used exponent 1/4 and T_c chosen from 123, 135, 145 and 155 K; it is a sensitivity test, not a fit of the authors' data.
- [36] not read; [37], [44]–[48] not opened; [23] has no open copy (not needed for any verdict).
- Preprint versions were read for [13], [14], [17], [20], [21], [34], [43].
