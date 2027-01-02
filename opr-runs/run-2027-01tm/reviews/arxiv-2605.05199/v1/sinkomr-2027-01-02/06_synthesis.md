# Review of "Field-induced asymmetric band flattening and ideal quantum geometry in rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2605.05199v1 |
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

The paper reports NanoARPES on back-gated rhombohedral pentalayer graphene and a tight-binding analysis, and argues that field-driven, electron-hole asymmetric band flattening plus near-ideal quantum geometry explains why the fractional quantum anomalous Hall effect (FQAHE) appears on the electron side at large field. The measurements establish a gate-induced gap at K on two devices and a valence band that develops an M shape. The model's near-ideal trace condition for the conduction band, and a field window where that band is also flat, reproduce on independent recalculation. No finding is Critical, but two central steps hold only in weaker form. Progressive flattening of the conduction band is a model result that the data are consistent with and do not resolve. The agreement between the model's favourable Δ and the FQAHE field is one of order of magnitude on the devices' own nominal scale: Δ is not fitted, the flattest band lies above 60 meV, and the one-gate devices sit at more than ten times the carrier density of the transport states.

**In plain language.** The experiment shows that an electric field opens a gap and bends one of the two electron bands in this material. The other band looks flat, but the measurement cannot show that the field makes it flatter; a calculation says it should. The link to the exotic states seen in transport experiments is a plausible idea that still needs a direct test.

## 2. What the paper establishes

- The gate opens a gap at K that grows with voltage on two devices (C-01), near 0.17 eV at 0.91 V/nm (C-02).
- The valence band acquires ring-like shoulders with lower, weak weight at K (D-01).
- The tight-binding model gives the gap and layer assignment (C-04), opposite Berry curvatures (E-01), a near-ideal trace condition for the conduction band in the stated window (E-04) and a field range where that band is both flat and near ideal (E-06); γ4 and V_ISP set most of its asymmetry (D-06).
- The compiled phase-diagram asymmetry (A-01), the effective field value (B-01) and the agreement of the two devices (B-05) stand. A limited search found no earlier gated ARPES of this material (A-02).
- Done well: in-situ gating with a sub-micrometre spot, parallel momentum cuts to locate K (ED Fig. 3), spatial homogeneity shown (ED Fig. 2), and model parameters taken from a separate zero-gate fit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Progressive flattening of the conduction band is not measured (D-02, D-03, D-04)

The paper gives no bandwidth, curvature or uncertainty. Reading Fig. 4a–e, the traced conduction band varies by 4–9 meV at each field, with 40 meV resolution, on a peak just below E_F. At zero field the merged band top is also flat to a few meV. The visible momentum range does grow (half-width about 0.027 to 0.058 Å^-1), but ARPES sees only filled states [C-004], and the one gate fills the band as it raises D: k_F = sqrt(π·2D/e) runs from 0.037 to 0.064 Å^-1 over the same settings (calculation; assumes all induced electrons in this fourfold-degenerate band). The range therefore does not show a flatter bottom or a higher density of states. What stands: the model flattens the band up to about 70 meV (Fig. 5b) and the data are consistent with it. The asymmetry seen directly is a change of shape, with the valence band becoming M-shaped. Resolution: fits with Fermi cutoff and resolution over one window, with uncertainties, ideally at fixed density.

#### I-2: The match to the FQAHE field is only approximate (E-09, E-07)

Δ = 60 meV is assigned to 1.18 V/nm without a fit; the measured gaps give about 52 meV there and 43 meV at 0.91 V/nm. With those values the model near 1 V/nm is near-ideal and its conduction band has narrowed to roughly a quarter to a third of its zero-field width, so the field scales do overlap. But the flatness minimum is near 69 meV, about 1.4 V/nm on a linear scale, and the band at 0.93 V/nm is several times wider than at the minimum. The devices also carry about 1e13 cm^-2 with no moiré potential, whereas the transport states are near 1e12 cm^-2 or less, some in moiré, dual-gated devices [C-001]; that source's model uses a far smaller layer potential. Resolution: Δ(D, n) computed or measured for the transport geometry.

#### I-3: Same nominal field, different carrier density (B-02)

n = 2D/e for one gate. The paper states that D and density are coupled but not how large the density is. It is 11 to 40 times that of the FQAHE and superconducting states in Fig. 1.

#### I-4: The model overstates the valence-band reshaping (D-05)

With the paper's Hamiltonian and parameters [C-003], Δ = 60 meV gives a shoulder-to-K depth of about 85–105 meV, as Fig. 5c also shows. The traces in Fig. 4e give about 31 meV. The K-point peak is very weak, so the measured depth carries a large uncertainty, but the paper does not discuss the difference.

#### I-5: The conduction band is not flattest at Δ = 60 meV (E-05)

Fig. 5b shows the 70 meV curve flatter than the 60 meV curve. Within |k| < 0.05 Å^-1 the recalculated widths are 16 meV at 60 and 5 meV at 70 (γ2 = 0). The position depends on the window (67 to 82 meV) and on V_ISP (58 to 83 meV for −0.02 to −0.08 eV). A favourable window of roughly 50–75 meV stands.

#### I-6: Berry curvature is not nearly uniform (E-02)

It rises by a factor of about 3.7 from K to 0.05 Å^-1 at Δ = 60 meV (Fig. 5h and recalculation). The trace condition still holds (E-04), but the uniformity the paper also asks of an ideal band (p. 28) does not [C-002].

#### I-7: From favourable geometry to the phase diagram (F-01, F-02, F-03)

The geometry is favourable for fractional states, but no moiré, interaction or correlated-phase measurement is involved. The link is plausible and qualitative, not direct, and the question is not resolved.

## 4. Minor and cosmetic points

- C-03: the conduction-band intensity gain mixes filling with layer polarization.
- C-05: negative-gate data show hole doping, not a reversed polarization.
- D-07: an annular Fermi surface needs hole filling of the valence band at large field, not reached here.
- E-03: uniform curvature does not imply the trace condition [C-002].
- E-08: idealness barely degrades at large Δ (0.97 to 0.95).
- B-03: robustness of the effective-field approximation is asserted.
- B-04: 0.25 V is 0.025 V/nm for S2, not below 0.02.
- p. 28: Ω_k lacks a factor 2(v_F/γ1)^2 (05_methods, Topic 4).
- Sample-to-figure list, hopping symbols, idealness sign and axis labels (05_methods, Topics 4 and 5).

## 6. References

Ref. 1 [C-001] supports the field and side of the FQAHE, not the transfer of a back-gated, moiré-free optimum to it. Ref. 24 [C-003] supports the model parameters; it does not fix γ2 or Δ. Ref. 55 [C-002] treats uniformity and saturation as separate conditions. Refs 4, 26, 39, 40 and 45 support the limited uses made of them [C-005 to C-008, C-010]. Ref. 27 does not report a gated gap and was dropped [C-009]. All were read as arXiv versions. The other references were not read.

## 7. Methods

Gating: one gate, so field and density move together (Topic 1). NanoARPES: sound spatial selection and gap measurement; no fits or uncertainties for band shapes (Topics 2, 3). Model: reproduces on recalculation; the 60 meV flatness minimum and uniformity statements do not (Topic 4). Samples: two devices, consistent (Topic 5). Data on request, no code (Topic 6).

## 8. What would settle the open questions

1. Gated ARPES with D and n varied independently (second gate or surface doping). Addresses I-1, I-2, I-3.
2. Δ(D, n) from a self-consistent calculation or a joint fit to gap and band shape, for both the ARPES and transport geometries.
3. Conduction-band fits with Fermi cutoff and resolution over a fixed window, with uncertainties.
4. Curves of width, curvature spread and idealness against Δ.
5. A second photon energy or polarization to recover valence weight at K.
6. Moiré-aligned, dual-gated ARPES in the FQAHE regime.

There is no Critical finding; items 1–3 bear most on the headline claims.

Falsification: if at fixed density the conduction band's width did not decrease with D, beyond the fit uncertainty, the flattening picture would fail; if it did, by more than the fit uncertainty, I-1 would be removed.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: FQAHE only on electron side at large D | established |
| C-01: Field opens gap at K | established |
| D-01: FVB becomes M-shaped | established |
| D-02: FCB progressively flattens | established in part |
| D-04: Direct view of asymmetric flattening | established in part |
| D-05: Model reproduces the reshaping | established in part |
| E-04: Near-ideal quantum geometry | established |
| E-06: Flatness and idealness share an optimum | established |
| E-09: Optimum matches FQAHE/SC field | established in part |
| F-01: Geometry supports topological phases | established in part |
| F-02: Direct link to phase diagram | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | FQAHE only on electron side at large D | 1 | Supported | — | Medium |
| A-02 | Field dependence not resolved before | 2 | Supported | — | Low |
| B-01 | D up to 1.18 V/nm applied | 1 | Supported | — | High |
| B-02 | Access to the FQAHE/SC regime | 2 | Partially Supported | Major | High |
| B-03 | Trends robust despite approximation | 2 | Unsupported | Minor | High |
| B-04 | Beam voltage below 0.02 V/nm | 1 | Partially Supported | Minor | High |
| B-05 | Two devices agree | 1 | Supported | — | Medium |
| C-01 | Field opens gap at K | 2 | Supported | — | High |
| C-02 | Eg = 0.17 eV at 0.91 V/nm | 2 | Supported | — | Medium |
| C-03 | Weight transfer shows layer polarization | 2 | Partially Supported | Minor | Medium |
| C-04 | Model gives gap and polarization | 1 | Supported | — | High |
| C-05 | Reversed gate reverses polarization | 2 | Partially Supported | Minor | Medium |
| D-01 | FVB becomes M-shaped | 2 | Supported | — | Medium |
| D-02 | FCB progressively flattens | 2 | Partially Supported | Major | Medium |
| D-03 | Wider flat bottom, higher DOS | 2 | Partially Supported | Major | Medium |
| D-04 | Direct view of asymmetric flattening | 2 | Partially Supported | Major | Medium |
| D-05 | Model reproduces the reshaping | 1 | Partially Supported | Major | Medium |
| D-06 | γ4 and V_ISP set the asymmetry | 2 | Supported | — | Medium |
| D-07 | Annular Fermi surface generated | 2 | Partially Supported | Minor | High |
| E-01 | Opposite Berry curvature at Δ = 60 | 1 | Supported | — | High |
| E-02 | FCB Berry curvature nearly uniform | 2 | Contradicted | Major | High |
| E-03 | Uniform curvature gives ideal geometry | 1 | Contradicted | Minor | High |
| E-04 | Near-ideal quantum geometry | 2 | Supported | — | High |
| E-05 | FCB maximally flat at Δ = 60 | 2 | Contradicted | Major | High |
| E-06 | Flatness and idealness share an optimum | 2 | Supported | — | High |
| E-07 | Δ = 60 meV equals 1.18 V/nm | 2 | Partially Supported | Major | Medium |
| E-08 | Off optimum, both degrade | 1 | Partially Supported | Minor | High |
| E-09 | Optimum matches FQAHE/SC field | 2 | Partially Supported | Major | Medium |
| F-01 | Geometry supports topological phases | 2 | Partially Supported | Major | Medium |
| F-02 | Direct link to phase diagram | 3 | Partially Supported | Major | Medium |
| F-03 | Resolves question, new paradigm | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lu et al., Nature 626, 759 (2024) | full text (arXiv v4) | confirmed |
| C-002 | Roy, Phys. Rev. B 90, 165139 (2014) | full text (arXiv v1) | confirmed |
| C-003 | Zhang et al., arXiv:2504.06251 | full text (v1) | confirmed |
| C-004 | Damascelli, Hussain, Shen, Rev. Mod. Phys. 75, 473 (2003) | full text (arXiv v1), searched passages | confirmed |
| C-005 | Joucken et al., Nano Lett. 19, 2682 (2019) | full text (arXiv v1), searched passages | confirmed |
| C-006 | Liu et al., Nat. Nanotechnol. 19, 188 (2024) | full text (arXiv v1), searched passages | confirmed |
| C-007 | Nguyen et al., Nature 572, 220 (2019) | full text (arXiv), searched passages | confirmed |
| C-008 | Lui et al., Nat. Phys. 7, 944 (2011) | full text (arXiv), searched passages | confirmed |
| C-009 | Bao et al., Nat. Phys. 7, 948 (2011) | full text (arXiv), searched passages | removed |
| C-010 | Ghazaryan et al., Phys. Rev. Lett. 127, 247001 (2021) | full text (arXiv v2), searched passages | confirmed |

## Appendix C: Limits of this review

- Values from Fig. 4 were read from 500–900 dpi renders, about ±5 meV and ±0.005 Å^-1; no raw spectra were available.
- The recalculation uses one valley, no self-consistency, and γ2 assumed (0 or ±10 meV).
- Of the paper's references only 1, 4, 24, 26, 27, 39, 40, 45 and 55 were opened, several only at the relevant passages. The correction notice on ref. 4 was not opened.
- The novelty check was two web searches on snippets.
- Published versions were not opened where arXiv copies were read.
- The densities assume a parallel-plate capacitor with ε_r = 4 and no trapped charge.
