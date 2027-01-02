# Review of "Magnetic-fluctuation-driven suppression of spin-orbit hybridization in the surface ferromagnet GdAg2/Ag(111)"

| | |
|---|---|
| Paper | arXiv:2604.18009, v1 |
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

The paper reports temperature- and polarization-dependent ARPES on GdAg2/Ag(111). It concludes that band crossings survive above T_C (taken as 85 K), that spin-orbit (SOC) hybridization develops in the ordered state and is suppressed on warming by spin decoherence and band-dependent scattering, and that this gives a control knob for Berry curvature. The measurements show that the bands persist with little change in energy, that the electron band sharpens at low temperature, and that it sits up to about 25 meV deeper near |k| = 0.2-0.28 Å^-1. They do not show SOC hybridization. The main reason: the paper's own DFT gap at this crossing is about 2.5 meV, far below the 90-175 meV linewidths; the observed shift has the same sign on both sides of the crossing, which level repulsion would not give; and the changes in the electron band appear mainly below about 30 K, not at T_C.

**In plain language.** The paper says that magnetism switches on a small energy gap in the electrons of a one-atom-thick magnetic alloy, and that heat washes it out. The data show that some features get sharper and move slightly when the sample is very cold. They do not show that a gap opens, and the changes do not line up with the temperature at which the material becomes magnetic.

## 2. What the paper establishes

- An electron-like band near 0.3 eV binding energy at Γ, with polarization selectivity that separates it from a steeper band (B-01, B-02, B-03).
- The main features persist from 10 K to 100-150 K with nearly unchanged energies (C-01, C-02, C-05). The Γ-point series in 10 K steps (Fig. 3c) is a useful, dense dataset.
- On cooling, spectral weight at the sampled momentum moves from near E_F to about 0.25 eV (D-02), and the electron band sits about 25 meV deeper near |k| = 0.21-0.28 Å^-1 (D-03).
- The electron-band width falls sharply between 30 and 20 K (E-03, with the qualification there).
- The two-band non-Hermitian algebra is correct as algebra (E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: SOC hybridization is not shown (D-04, D-05, D-01)

No gap, avoided crossing or orbital mixing is extracted.

*Size.* In Fig. 1(d) the closest approach along Γ-M is 2.5 ± 0.3 meV. The electron-band FWHM is 90-175 meV. Ref. [37], cited for these gaps, calls the gap of the nodal line it studies at E_F (probably not this crossing) "negligible" [C-001].

![Magnified DFT crossing with a gap of about 2.5 meV](figures/fig1d_dft_gap.png)

*What to look at: the separation of the two middle points, on a scale where the ticks are 20 meV apart. From Fig. 1(d) of Noguchi et al., arXiv:2604.18009v1; cropped.*

*Sign.* Level repulsion should move the electron band down inside the crossing (|k| < 0.22 Å^-1) and up outside it. Fig. 4(d) shows a downward shift of about 25 meV out to 0.28 Å^-1. Producing even the inside shift (about 15-20 meV at 0.19 Å^-1) by repulsion would need V of roughly 50-80 meV. This estimate uses the paper's band assignment (Fig. 2d) and a steep-band velocity of 5.6-9 eV Å.

![Electron-band positions at 100 K and 10 K](figures/fig4d_shift.png)

*What to look at: 10 K (blue) lies below 100 K (red) on both sides of k_y ≈ -0.22 Å^-1. From Fig. 4(d) of Noguchi et al., arXiv:2604.18009v1; cropped.*

*Dispersion.* The "pronounced bending" of the steep band (D-01) is not extracted in the paper. Tracing Fig. 4(a), the reviewer finds only small, method-dependent differences between 100 K and 20 K (up to about 0.015 Å^-1, roughly 85-135 meV) and no clear bend; smaller bending is not excluded. The two-branch shape in Fig. 4(e) rests on hand-drawn guides (D-05).

*Simpler explanation.* The electron-band width falls by about a third between 30 and 20 K. That can sharpen the EDC peak of Fig. 4(b) without any hybridization: although Fig. 4(b) is p-polarized, the Fig. 4(a) maps show the edge of the electron band at every temperature.

*What would resolve it:* fitted positions of both branches through the crossing, at several temperatures with a warm-up repeat, compared with a calculated gap for the actual magnetization direction.

#### I-2: The changes are not tied to magnetic order (D-06)

"Formed below the ferromagnetic transition temperature" and "only in the presence of long-range magnetic order" are not supported. From 30 to 80 K, below the quoted T_C, the electron-band width is the same as at 100 K (Fig. 4f), the 60 K EDC has no 0.25 eV peak (Fig. 4b), and the 40-80 K maps look like the 100 K map (Fig. 4a). The Γ width narrows gradually below about 60 K with no feature at 85 K (Fig. 3c). T_C was not measured on these samples.

![Linewidths against temperature](figures/fig4f_widths.png)

*What to look at: the electron-band width (bottom) changes between 30 and 20 K, not at the dashed T_C line. From Fig. 4(f) of Noguchi et al., arXiv:2604.18009v1; cropped.*

*What would resolve it:* a hybridization measure on a fine temperature grid with magnetization of the same preparation.

#### I-3: Neither proposed mechanism is demonstrated (E-01, E-05, E-04, E-06, F-04)

Spin decoherence (E-01) is illustrated by a schematic and not calculated. For the damping mechanism, Eq. (3) depends on δΓ itself, but only its change (15 meV) is quoted. Converting the hole-band width of Fig. 4(f) (0.067-0.078 Å^-1) with 5.6-9 eV Å gives Γ2 of 0.19-0.35 eV, so |δΓ| would be about 0.06-0.15 eV and *larger* at 20 K than at 60 K. These widths also contain resolution, disorder and overlap contributions that are not separated, so this does not disprove the idea; it does show that the paper has not established it. With the DFT value of V (≤ 1.3 meV), δΓ could switch the splitting only if |δΓ| were below about 1 meV at low temperature, which is not shown, and the whole effect would be at most 2.5 meV.

*What would resolve it:* V(T) and δΓ(T) from a fit at the crossing, and a disordered-moment calculation.

#### I-4: No control knob or Berry-curvature result (F-01, F-02, F-03)

No Berry curvature, transport, field or magnetization-direction measurement or calculation is presented. Only temperature is varied, which also changes phonons and linewidths. The claim depends on I-1 to I-3.

### 3.2 Major

#### I-5: Persistence above T_C is shown for band positions, not for splitting or its cause (C-06, C-07)

Bands seen cold are still seen at 100 K and above. No exchange splitting is measured, the spin assignment comes from DFT, and a temperature-independent position does not by itself identify spin fluctuations as the reason. Narrower statement: the band positions and the apparent crossing persist above the literature T_C, consistent with a local-moment picture. Spin-resolved spectra would settle it.

#### I-6: The non-Hermitian platform is an outlook, not a result (F-05)

Band-dependent damping in magnets is reported elsewhere [C-008, C-009], so magnetic materials are reasonable candidates. No non-Hermitian spectral feature is shown here.

## 4. Minor and cosmetic points

- The 0.2 eV subband (C-03) has no spectrum shown; the reviewer's intensity profile from Fig. 3c shows no peak there, at most a slight flattening. C-04 depends on it and on the missing supplement.
- Fig. 3(c) is labelled HWHM (about 120-200 meV) and Fig. 4(f) FWHM (90-175 meV); they are hard to reconcile (E-03). The text's "∼ 60 meV" reads as about 75 ± 25 meV from Fig. 4(f).
- "Largely in agreement" with theory (B-04) hides an offset of about 0.14 eV at the Γ touching point. The crossing is shown as a schematic (B-05).
- SOC gaps in DFT (A-06): the statement should give the gap size (2.5 meV on the magnified cut) and the magnetization direction assumed, on which gapping depends [C-001].
- Anomalous Hall response expected but not calculated (A-07).
- Polarization degree and geometry not stated (A-03). LEED not shown (A-02).
- Ref. [45] is "[url]": the supplement is missing. Ref. [44] could not be checked (C-08).
- Cosmetic: the Eu-compound statement says "above TC" where the sources concern antiferromagnets above T_N (C-09). Ref. [3] should read Science 340, 167, by C.-Z. Chang et al.

## 6. References

[37] supports nodal lines and SOC gapping in some geometries but calls the relevant gap of its nodal line negligible; its crossing is at E_F and may not be the one discussed here. [51] supports the form of the model. [48] supports interband SOC but not the non-Hermitian term. [18] and [19] support fluctuation-induced splitting above T_N in Eu compounds. [52] and [53] support band- or spin-dependent damping. [46] supports the structure and reports an in-plane easy axis. [44] could not be read.

## 7. Methods

Sound: a dense temperature series at Γ, error bars on fitted positions and widths, and useful polarization contrast. Gaps: no fits of the steep band; linewidths not separated from other contributions or converted consistently; no magnetization or T_C on the samples; no sample count or temperature cycling; polarization not characterised; supplement and data not available.

## 8. What would settle the open questions

The first two form the smallest set that would resolve the Critical findings.

1. Fitted dispersions of both branches through the crossing from about 10 K to above T_C in fine steps, repeated on warming, with magnetization of the same preparation.
2. DFT (with substrate and stated magnetization direction) giving the gap at the measured crossing, and simulated spectra with the measured widths to show the effect is visible.
3. V(T) and δΓ(T) from a fit to the two-band form, both in energy units.
4. Spin-resolved ARPES above and below T_C.
5. The supplement, raw EDCs for the subband, and the polarization geometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-06: crossings preserved above T_C by spin fluctuations | established in part |
| C-07: band splitting above T_C | established in part |
| D-04: SOC hybridization well-defined only at low T | not established |
| D-06: gap formed below T_C | not established |
| E-01: spin decoherence suppresses the matrix element | not established |
| E-05: non-Hermitian damping plays a key role | not established |
| F-01: control knob for hybridization and Berry curvature | not established |
| F-05: platform for non-Hermitian band physics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Preparation of the alloy | 1 | Supported |  | High |
| A-02 | Own LEED confirms the moiré | 1 | Cannot Evaluate | Minor | High |
| A-03 | Polarization of the He-lamp light | 1 | Partially Supported | Minor | Medium |
| A-04 | T_C ≈ 85 K from the literature | 1 | Supported |  | Medium |
| A-05 | DFT without SOC: spin-split bands and crossings | 1 | Supported |  | High |
| A-06 | SOC opens gaps, as in earlier work | 2 | Partially Supported | Minor | High |
| A-07 | Large anomalous Hall response expected | 2 | Unsupported | Minor | Medium |
| B-01 | Electron band near 0.3 eV | 1 | Supported |  | High |
| B-02 | Isotropic near Γ, anisotropic further out | 1 | Supported |  | Medium |
| B-03 | Electron band vanishes in p polarization | 1 | Supported |  | High |
| B-04 | Agreement with theory | 1 | Partially Supported | Minor | High |
| B-05 | Crossing near ±0.2 Å^-1 | 2 | Partially Supported | Minor | Medium |
| B-06 | Crossings nearer E_F not resolved | 1 | Supported |  | Medium |
| C-01 | Features persist on cooling | 1 | Supported |  | High |
| C-02 | Main-band energy nearly unchanged | 1 | Supported |  | High |
| C-03 | A subband at 0.2 eV at low T | 2 | Unsupported | Minor | Medium |
| C-04 | Subband not in DFT, possibly magnetic | 2 | Cannot Evaluate | Minor | High |
| C-05 | Broadening with constant position at Γ | 1 | Supported |  | High |
| C-06 | Crossings preserved above T_C by spin fluctuations | 2 | Partially Supported | Major | Medium |
| C-07 | Band splitting above T_C | 2 | Partially Supported | Major | Medium |
| C-08 | Earlier proposal of splitting above T_C | 1 | Cannot Evaluate | Minor | Low |
| C-09 | Eu compounds: Weyl states above ordering | 1 | Partially Supported | Cosmetic | Medium |
| D-01 | Pronounced bending of the hole band on cooling | 2 | Unsupported | Major | Medium |
| D-02 | Spectral weight moves to higher binding energy | 2 | Supported |  | Medium |
| D-03 | Electron band shifts near the crossing | 2 | Supported |  | Medium |
| D-04 | SOC hybridization appears at low temperature | 2 | Unsupported | Critical | High |
| D-05 | Clearer redistribution away from Γ | 2 | Unsupported | Major | Medium |
| D-06 | Gap formed below T_C | 2 | Unsupported | Critical | High |
| E-01 | Spin decoherence suppresses the SOC matrix element | 2 | Unsupported | Critical | High |
| E-02 | Lifetime difference reduces the two-level splitting | 1 | Supported |  | High |
| E-03 | Electron band broadens by about 60 meV | 1 | Partially Supported | Minor | Medium |
| E-04 | Scattering-rate difference of 15 meV | 2 | Partially Supported | Major | High |
| E-05 | Non-Hermitian damping plays a key role | 2 | Unsupported | Critical | High |
| E-06 | A unique platform with combined control | 2 | Unsupported | Major | High |
| F-01 | Control knob for hybridization and Berry curvature | 2 | Unsupported | Critical | High |
| F-02 | Route to control the anomalous Hall effect | 2 | Unsupported | Minor | High |
| F-03 | Continuous modulation by fluctuations | 2 | Unsupported | Minor | High |
| F-04 | V_eff and δΓ become comparable | 2 | Unsupported | Major | Medium |
| F-05 | Magnetic systems as a non-Hermitian platform | 2 | Partially Supported | Major | Medium |
| F-06 | Band-dependent damping in magnets | 1 | Supported |  | Medium |
| F-07 | Fluctuations and SOC hybridization not systematically studied | 1 | Supported |  | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Feng et al., PRL 123, 116401 (2019), read as arXiv:1901.01429v1 | full_text | corrected |
| C-002 | Ormaza et al., Nano Lett. 16, 4230 (2016) | metadata | unverified |
| C-003 | Correa et al., Nanoscale 8, 19148 (2016), read as arXiv:1712.06974v1 | full_text | confirmed |
| C-004 | Ma et al., Sci. Adv. 5, eaaw4718 (2019), read as arXiv:1907.05956v1 | full_text | confirmed |
| C-005 | Sprague et al., PRB 110, 045130 (2024), read as arXiv:2407.14481v1 | full_text | confirmed |
| C-006 | Bentmann et al., PRL 108, 196801 (2012), read as arXiv:1203.6190v1 | full_text | confirmed |
| C-007 | Kozii and Fu, PRB 109, 235139 (2024), read as arXiv:1708.05841v1 | full_text | confirmed |
| C-008 | Jo et al., Nat. Commun. 12, 7169 (2021), read as arXiv:2109.08538v1 | full_text | confirmed |
| C-009 | Hahn et al., PRL 127, 256401 (2021), read as arXiv:2111.07750v2 | full_text | confirmed |
| C-010 | Damascelli, Hussain, Shen, Rev. Mod. Phys. 75, 473 (2003), read as arXiv:cond-mat/0208504 | full_text | corrected |
| C-011 | Chang et al., Science 340, 167 (2013), read as arXiv:1605.08829v1 | full_text | corrected |

## Appendix C: Limits of this review

- The supplement (ref. [45]) was not available: sample preparation, LEED, DFT settings, subband discussion.
- Ref. [44] was not read (no open copy found; repository and PubMed hosts unreachable), so the source of T_C and of the proposed splitting above T_C is unverified. T_C = 85 K is taken as repeated by [37] and [46].
- All other deep-dived sources were read as arXiv versions, mostly the relevant passages; published versions were not opened. Finding I-1 uses the arXiv version of [37].
- Values were read from figures; the intensity tracking of Figs. 3c and 4a inverted a rendered colour map and is coarse (a repeat trace of Fig. 4a in verification differed by about 0.01 Å^-1). No raw data were available.
- The band assignment used in the sign and size estimates is the paper's schematic (Fig. 2d).
- Background references were not read.
