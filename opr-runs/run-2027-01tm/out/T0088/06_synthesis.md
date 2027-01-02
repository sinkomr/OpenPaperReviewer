# Review of "Correlated topological-polarization surface states in the narrow-gap insulator FeSb2"

| | |
|---|---|
| Paper | arXiv:2608.05887, v2 (29 Dec 2026) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material was not available.

## 1. Summary

The preprint reports that FeSb2(101) films carry polar surface states of "topological-polarization" (Zak-phase) origin, governed by bulk correlations, and that ionic-liquid gating drives them magnetic. The measurements of interest exist: a temperature-dependent change in the X-ray valence density, a second-harmonic resistance linear in field below about 50 K, and nonlinear Hall resistance and negative magnetoresistance at 4–5 V. The topological framing does not hold as written. The paper's own Wannier-centre plot (Fig. 2i) has two centres on the interatomic mid-plane and the rest in ± pairs, so the Zak phase is 2π, that is zero. The surface states in the slab calculation are better described as obstructed-atomic-insulator states. The bulk-to-surface link also fails on the paper's own temperatures: the orbital change is at 100–200 K, the nonreciprocal signal appears near 40–50 K.

**In plain language.** The authors say a special property of the bulk crystal forces unusual conducting states onto its surface. Their own calculation plot indicates that this property adds up to zero in this material. The experiments show interesting changes in thin films, but do not yet show that they come from that property, or from magnetism of the surface.

## 2. What the paper establishes

- The slab calculation gives surface-weighted bands crossing E_F, decaying within a few layers (B-02, B-03), with two Wannier centres on the interatomic plane (B-04). This agrees with the published obstructed-atomic-insulator entry for FeSb2 [C-001].
- Synchrotron XRD shows a change in the fitted Fe valence density between 100 and 200 K, with dxz/dyz down and dxy up (C-01, C-02, C-08). The analysis chain is described in useful detail, and its systematic limits are partly stated.
- DFT+DMFT local spectra change modestly with temperature (C-04).
- Gating to 4–5 V lowers the sheet resistance and raises the Hall density (D-01, D-02), and brings negative magnetoresistance at 2 and 10 K (E-01).
- A clear H-linear second-harmonic resistance appears at low temperature, with γ peaking near 25 K at 0–3 V and 14 K at 4–5 V (D-06, D-10, E-09). The slopes agree with the quoted γ and current.
- Framing statements A-01, A-03 and the possible magnetic routes (E-08) stand as stated.

## 3. Main problems

### 3.1 Critical

#### I-1: The bulk has no net Zak phase (B-05, B-06)

Fig. 2i shows, per period, 16 Wannier centres in ± pairs about the Fe plane and 2 at 0.5 (one degenerate line on Γ̄–X̄–S̄, two lines on S̄–Ȳ–Γ̄). The sum in Eq. (1) is 2 × 0.5 = 1 period, so θ(k∥) = 2π ≡ 0 for every k∥, whichever inversion centre is the origin. Spin does not change this (the Wannier analysis is without SOC). Each interatomic centre alone sits at π, but the two bands are degenerate on part of the path and Eq. (1) sums them. Ref. [30], which the paper cites, lists FeSb2 as an obstructed atomic insulator with (101) among the planes carrying obstructed surface states [C-001]; that gives surface states without a dipole. Sec. II treats the two pictures as one description; if they are read as one claim, B-06 would be narrowed (Major) rather than rejected, while B-05 would still fail. Hirayama et al. note that surface states and the 0/π Zak phase are separate matters [C-002]. **Resolve by** printing θ(k∥) with the band list; if it is zero, recast the origin as obstructed Wannier centres.

![Fig. 2(i) top panel, enlarged: Wannier centres along the (101) normal](figures/fig2i_wcc.png)

*What to look at: the two lines at +0.5 (and their periodic images at −0.5) on S̄–Ȳ–Γ̄; count one of the two images per period. From Fig. 2(i) of Iwagaki et al., arXiv:2608.05887v2; CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/); cropped to the upper panel and rescaled.*

#### I-2: Bulk-edge correspondence and the design principle are not shown (D-11, D-13, F-01)

The claims of "direct evidence of bulk-edge correspondence", of a surface "governed by" bulk correlations, and of new design principles need a bulk quantity and a surface observable that follows it. No bulk polarization is nonzero (I-1), no correlated surface calculation exists, XRD is on bulk material while transport is on films, and the temperature scales differ (I-4). **Resolve by** a computed, nonzero invariant or a different stated one, and a same-sample surface observable that tracks the bulk change.

### 3.2 Major

#### I-3: The link to correlations and DMFT is weaker than stated (C-03, C-05, C-06, C-07, C-09)

The measured orbital transfer is never computed: Fig. 3e gives total local spectra only (C-06), and they show about 2.4 eV⁻¹ at E_F at 100 K, not a gap, with slightly less at higher temperature; only a dip near −40 meV fills on heating (C-05). The cited "gap" pictures are schematics. The stated reason against thermal excitation does not work, since exp(−Eg/2k_BT) ≈ 0.4 at 175 K, although the size of the change may still exceed a rigid-band estimate (C-03). So "correlation-driven" (C-07) and the predicted low-temperature strengthening of polarization (C-09) are not established. DMFT for FeSi finds occupations insensitive to temperature [C-005]. **Resolve by** computed occupancies versus temperature, with lattice effects.

#### I-4: The temperature scales do not coincide (D-09)

Fig. 3d is flat from 50 to 100 K and changes between 100 and 200 K. γ becomes finite below about 40–50 K (Fig. 4e, and the 50 K line in Fig. 5g). The onsets lie below 100 K, but "coinciding" does not hold for nonreciprocity; only the Hall sign change is near the edge of the reconstruction.

#### I-5: The nonreciprocal signal is not specific to the proposed states (D-04, D-07)

Any inversion asymmetry allows the signal [C-014], including the MgO interface, strain gradients and band bending. Rotating H cannot separate a Nernst voltage from an out-of-plane Joule-heating gradient, which has the same H dependence [C-007]; FeSb2 crystals have a very large Nernst coefficient [C-006]. Fig. S6 was not available. **Resolve by** substrate, capping and thickness variation and a thermal calibration.

#### I-6: Metallic surface states in the films are not demonstrated (D-12)

R_xx rises on cooling at every gate to 20–36 kΩ per square, no thickness series is shown, and the 2 K Hall density (about 3×10¹⁵ cm⁻²) is too large to be a surface-band population (compensated carriers can also inflate it). **Resolve by** thickness scaling or inverted-resistance geometry [C-011].

#### I-7: Gating may not be electrostatic, and the transition is not shown (D-03, E-06)

Nothing changes from 0 to 3 V in the Hall density, then it changes at 4–5 V; an electric double layer would respond from low voltage. No reversibility or leakage data are given, and ionic-liquid gating can be electrochemical [C-008]. Only integer volts are sampled and no critical behaviour is analysed. **Resolve by** return-to-0 V sweeps and fine steps on more than one device.

#### I-8: Surface ferromagnetism is not established (E-02, E-03, E-04, E-05, E-07, E-10)

The anomalous Hall signal is what remains after a linear fit, which two-carrier curvature also produces. The hysteresis loop at 5 V (about 0.1 Ω at zero field) is absent at 4 V and comparable with branch mismatch in the 0–3 V traces. Weak localization is not considered for the negative magnetoresistance. AHE and MR hysteresis were reported in ungated FeSb2 films on MgO [C-004] (abstract only), not cited. The doping threshold comes from substituted crystals. T_c rests on an unavailable supplementary figure. **Resolve by** magnetometry or MOKE, repeated loops, two-band fits and the supplement.

## 4. Minor and cosmetic points

- A-02: a π Zak phase gives polarization charge, not necessarily surface states.
- A-04: the 2015 film study of magnetism in FeSb2 films is not cited.
- B-01: the plotted PBE bands show essentially no indirect gap.
- E-11: the hedged altermagnetism suggestion rests on an unavailable supplementary note.
- B-07: surface branches span about 0.35–0.4 eV, not 200 meV.
- D-05, D-08: attribution of the signal and its gate dependence; film B reverses sign.
- D-14: one-band Hall density diverges at the sign change.
- D-15: film B data not available.
- F-02, F-03: outlook goes beyond the evidence.
- F-04: the data link is "https://...".
- Colour scales and isosurface levels differ between the Fig. 3a–c panels (C-01).
- Methods name Fe 3d and Sb 5p Wannier functions; Fig. 2i shows more bands than that basis would fill.

## 6. References

Deep-dives: [30], [35], [37], [38], [24], [54], [60] support their use. [22], [45], [50], [55]/[56] support in part. [55] was read as arXiv:0801.1350 [C-013]. [57] (Te doping) was not accessed [C-017]. One relevant uncited source, Duong et al. (2015), was read as abstract only [C-004]. Record checks found no mismatch beyond a diacritic in one author name; references without an identifier were not checked.

## 7. Methods

Sound: the X-ray procedure is documented; the slab shows the surface branches; the second-harmonic data and their current and γ values are internally consistent; a second film is said to reproduce the trends, and its sign reversal is disclosed. Gaps: no Zak-phase value; no DMFT occupancies; no gating reversibility; no thermal or interface controls; unstated Hall processing; statistical errors only; supplement and data not posted.

## 8. What would settle the open questions

The first three are the smallest set that addresses the Critical findings.

1. Print the total Zak phase of the occupied bands for the (101) normal (I-1).
2. State what bulk invariant the surface states correspond to, with a termination comparison (I-1, I-2).
3. Measure a bulk and a surface quantity on the same film over one temperature grid (I-2, I-4).
4. Gate reversibility, leakage and fine voltage steps (I-7).
5. Thickness, substrate and capping series with thermal calibration (I-5, I-6).
6. Magnetometry or MOKE, repeated Hall loops, two-band fits (I-8).
7. DFT+DMFT occupancies versus temperature (I-3).
8. Post the Supplemental Material and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: Bulk topological polarization | contradicted |
| B-06: Surface states of topological-polarization origin | contradicted |
| C-06: Consistent with DMFT | established in part |
| C-07: XRD visualizes a correlation-driven reconstruction | established in part |
| D-04: Nonreciprocity selectively detects the polar surface states | established in part |
| D-10: Emerges only below reconstruction onset | established |
| D-11: Direct evidence of bulk-edge correspondence | not established |
| D-12: Films host metallic polar surface states | established in part |
| D-13: Surface governed by bulk correlations | not established |
| E-06: Gate-driven quantum phase transition | established in part |
| F-01: Design principles for correlated topological matter | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Correlation and topology rarely coexist | 1 | Supported | none | Medium |
| A-02 | Zak phase gives polar surface states without SOC | 1 | Partially Supported | Minor | High |
| A-03 | Flat bands extend correlations to intermetallics | 1 | Supported | none | Medium |
| A-04 | Metallic surface states previously reported, origin unsettled | 1 | Partially Supported | Minor | Medium |
| B-01 | Gap between nonbonding and antibonding 3d states | 1 | Partially Supported | Minor | Medium |
| B-02 | Slab calculation gives surface bands in the gap | 2 | Supported | none | Medium |
| B-03 | Surface states decay within a few layers | 1 | Supported | none | Medium |
| B-04 | Wannier centres in interatomic region | 2 | Supported | none | High |
| B-05 | Bulk topological polarization | 3 | Contradicted | Critical | High |
| B-06 | Surface states of topological-polarization origin | 3 | Contradicted | Critical | Medium |
| B-07 | Narrow surface band, 200 meV | 2 | Partially Supported | Minor | High |
| C-01 | VED changes between 100 and 200 K | 2 | Supported | none | Medium |
| C-02 | dxz/dyz falls, dxy rises | 2 | Supported | none | Medium |
| C-03 | Too large for thermal excitation | 2 | Partially Supported | Major | Medium |
| C-04 | DMFT spectral redistribution | 1 | Supported | none | Medium |
| C-05 | Incoherent weight fills and leaves the gap | 2 | Contradicted | Major | Medium |
| C-06 | Consistent with DMFT | 2 | Partially Supported | Major | High |
| C-07 | XRD visualizes a correlation-driven reconstruction | 2 | Partially Supported | Major | Medium |
| C-08 | Antibonding weight weakens Fe–Fe bonds | 1 | Supported | none | Medium |
| C-09 | Polarization strongest at low T | 2 | Unsupported | Major | High |
| D-01 | Gate lowers sheet resistance | 1 | Supported | none | High |
| D-02 | Hall sheet density rises with gate | 1 | Supported | none | Medium |
| D-03 | Surface channel actively tuned | 2 | Partially Supported | Major | Medium |
| D-04 | Nonreciprocity selectively detects the polar surface states | 2 | Partially Supported | Major | High |
| D-05 | Second harmonic appears below 50 K, linear in H | 2 | Partially Supported | Minor | Medium |
| D-06 | γ peaks near 25 K | 1 | Supported | none | High |
| D-07 | Thermoelectric origin ruled out | 2 | Unsupported | Major | Medium |
| D-08 | Gate sensitivity corroborates surface origin | 2 | Partially Supported | Minor | Medium |
| D-09 | Onsets coincide with bulk reconstruction | 3 | Partially Supported | Major | Medium |
| D-10 | Emerges only below reconstruction onset | 2 | Supported | none | Medium |
| D-11 | Direct evidence of bulk-edge correspondence | 3 | Unsupported | Critical | High |
| D-12 | Films host metallic polar surface states | 2 | Partially Supported | Major | Medium |
| D-13 | Surface governed by bulk correlations | 3 | Unsupported | Critical | Medium |
| D-14 | Bulk gap becomes well defined | 2 | Partially Supported | Minor | Medium |
| D-15 | Reproduced in film B | 1 | Cannot Evaluate | Minor | High |
| E-01 | Negative MR at 4 V and above | 1 | Supported | none | High |
| E-02 | MR indicates spin-disorder suppression | 2 | Unsupported | Major | High |
| E-03 | Anomalous Hall resistance at 4 V | 2 | Partially Supported | Major | Medium |
| E-04 | Hysteresis shows surface ferromagnetism | 3 | Partially Supported | Major | Medium |
| E-05 | Tc reaches 50 K | 2 | Cannot Evaluate | Major | High |
| E-06 | Gate-driven quantum phase transition | 3 | Partially Supported | Major | Medium |
| E-07 | Doping below bulk threshold points to surface states | 2 | Unsupported | Major | Medium |
| E-08 | Stoner or RKKY routes | 1 | Supported | none | Low |
| E-09 | Nonreciprocity persists into magnetic phase | 1 | Supported | none | High |
| E-10 | Correlation and topology on a single surface | 3 | Unsupported | Major | High |
| E-11 | Altermagnetic spin splitting | 3 | Cannot Evaluate | Minor | High |
| F-01 | Design principles for correlated topological matter | 3 | Unsupported | Critical | High |
| F-02 | Extends to other 3d compounds | 2 | Unsupported | Minor | Medium |
| F-03 | Tens of kelvin with full tunability | 2 | Unsupported | Minor | Medium |
| F-04 | Data available at repository | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu, Elcoro, Li, Song, Regnault, Yang, Sun, Parkin, Felser, Bernevig, Three-dimensional real space invariants, obstructed atomic insulators and a new principle for active catalytic sites (2021) | full_text | confirmed |
| C-002 | Hirayama, Okugawa, Miyake, Murakami, Topological Dirac nodal lines and surface charges in fcc alkaline earth metals, Nat. Commun. 8, 14022 (2017) | full_text | confirmed |
| C-003 | Ohtsuka et al., Emergence of spin-orbit coupled ferromagnetic surface state derived from Zak phase in a nonmagnetic insulator FeSi, Sci. Adv. 7, eabj0498 (2021) | full_text | confirmed |
| C-004 | Duong, Rhim, Shin, Nguyen, Cho, Magneto-transport and thermoelectric properties of epitaxial FeSb2 thin film on MgO substrate, Appl. Phys. Lett. 106, 032106 (2015) | abstract | confirmed |
| C-005 | Tomczak, Haule, Kotliar, Signatures of electronic correlations in iron silicide, Proc. Natl. Acad. Sci. U.S.A. 109, 3243 (2012) | full_text | confirmed |
| C-006 | Sun, Xu, Tomczak, Kotliar, Søndergaard, Iversen, Steglich, Highly dispersive electron relaxation and colossal thermoelectricity in the correlated semiconductor FeSb2, Phys. Rev. B 88, 245203 (2013) | full_text | confirmed |
| C-007 | Roschewsky, Walker, Gowtham, Muschinske, Hellman, Bank, Salahuddin, Spin-orbit torque and Nernst effect in Bi-Sb/Co heterostructures, arXiv:1810.05674 (2018) | full_text | confirmed |
| C-008 | Leighton, Birol, Walter, What controls electrostatic vs electrochemical response in electrolyte-gated materials? A perspective on critical materials factors, APL Materials 10, 040901 (2022) | abstract | confirmed |
| C-009 | Hu et al., Weak ferromagnetism in Fe1-xCoxSb2, Phys. Rev. B 76, 224422 (2007) | full_text | confirmed |
| C-010 | Xu et al., Metallic surface states in a correlated d-electron topological Kondo insulator candidate FeSb2, Proc. Natl. Acad. Sci. U.S.A. 117, 15409 (2020) | full_text | confirmed |
| C-011 | Eo et al., Extraordinary bulk-insulating behavior in the strongly correlated materials FeSi and FeSb2, Appl. Phys. Lett. 122, 233102 (2023) | full_text | confirmed |
| C-012 | Petrovic et al., Kondo insulator description of spin state transition in FeSb2, Phys. Rev. B 72, 045103 (2005) | full_text | confirmed |
| C-013 | Hu, Mitrović, Petrovic, Anisotropy in the magnetic and transport properties of Fe1-xCoxSb2, Phys. Rev. B 74, 195130 (2006) | full_text | confirmed |
| C-014 | Tokura, Nagaosa, Nonreciprocal responses from non-centrosymmetric quantum materials, Nat. Commun. 9, 3740 (2018) | full_text | confirmed |
| C-015 | Mazin, Koepernik, Johannes, González-Hernández, Šmejkal, Prediction of unconventional magnetism in doped FeSb2, Proc. Natl. Acad. Sci. U.S.A. 118, e2108924118 (2021) | full_text | confirmed |
| C-016 | Aoyagi, Kitou, Nakamura, Arima, Kanazawa, Experimental quantification of electronic symmetry breaking through orbital hybridization phase (2026) | full_text | confirmed |
| C-017 | Hu, Mitrović, Petrovic, Magnetism and metal-insulator transition in Fe(Sb1-xTex)2, Phys. Rev. B 79, 064510 (2009) | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material (Figs. S1–S14, Tables S1–S5, Note 1) was not available in either arXiv version, and no published version was found.
- Values read from plots carry the reading uncertainties given in the extraction; the Hall-density inset is good to about a factor of 2.
- Most sources were read as arXiv preprints, in relevant passages, not as published versions. [C-004] and [C-008] were read as abstracts only.
- Ref. [57] [C-017] was not reached and is unverified (no verdict rests on it); references without identifiers were not checked.
- No raw data, code or input files were available.
