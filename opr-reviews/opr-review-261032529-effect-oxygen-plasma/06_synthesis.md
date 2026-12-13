# Review of "Effect of oxygen plasma treatment on the structural and superconducting properties of atomic-layer-deposited NbN thin films"

| | |
|---|---|
| Paper | arXiv:2610.32529, v1 (23 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper exposes four PE-ALD NbN films (~11.4 nm) to an O2 plasma for 0–60 s and reports four main findings. XPS shows a Nb2O5 surface over an unchanged interior. GIXRD shows the δ-NbN phase intact. The thickness grows and saturates. Tc and the 4.2 K switching currents of 500 nm wires are unaffected, while the treated wires lose their supercurrent ≥0.5 K below the untreated one, which the authors attribute to a proximity-coupled, partially oxidized surface layer.

The structural and surface-chemistry results stand, and the low-temperature results stand in the narrow form that four single wires show no dose trend. The paper's distinctive conclusion, an oxygen signature confined near Tc, is not established (E-02, E-05, E-06). It rests on one wire per dose. The paper itself reports that the offset between the supercurrent and resistive temperature scales varies by about 1 K between samples, twice the effect. And the untreated wire is recorded as superconducting at 13.0 K, above the temperature at which its own R(T) shows nearly full normal resistance.

**In plain language.** A short oxygen-plasma treatment turns the top of these superconducting films into niobium oxide without visibly changing the rest of the film, and the wires made from them carry about the same current at 4.2 K. The paper also says the treated wires stop superconducting about half a kelvin earlier on warming. That difference is about as large as the differences in temperature reading that the paper's own data show between measurements, so it may not be caused by the oxygen. Checking it would need several wires of each kind measured side by side.

## 2. What the paper establishes

- **Surface oxidation to Nb2O5** (B-01). Fig. 2(a), (d) show a clear conversion of the Nb 3d and O 1s envelopes after 60 s, and no Nb2O5 component is resolved after sputtering (B-03, in part).
- **Crystalline δ-NbN preserved** (A-02). The four GIXRD patterns are indistinguishable, with no new reflections. The paper correctly notes that an amorphous oxide would be invisible.
- **Carbide invisible to GIXRD** (B-07, in part). Recomputed: the NbC/NbN (111) separation (~0.65°) is half the Scherrer width.
- **Consistent normal-state numbers** (C-03, and the arithmetic of C-01). The percentages and the ρdc/ρopt = 2.49 ± 0.05 ratio recompute from Table I.
- **Switching currents and depairing calculation** (D-01, D-02, D-05, D-06). The current densities, D = 0.53 cm²/s from the Bc2 slope, ξ, λ, Jdep and Idep all recompute. The 0.74 prefactor of Eq. (3) follows from Clem and Kogan [C-001], β0 = 2.0 from Bolle et al. [C-004], and the KL closed form from Charaev et al. [C-002]. The Tcfit offset is a phenomenon reported before [C-003] (D-04).
- **No dose trend at 4.2 K** (D-02; E-08 in part). In four single wires the low-temperature switching current shows no monotonic dependence on dose.
- **Good practice.** The data-exclusion and max-of-two rules for Isw are disclosed. The XPS spectra are normalized so that panels can be compared directly. Sputter artefacts are acknowledged. The analysis inputs (β0, D, ρopt) are stated explicitly enough to recompute every derived number in Table II.

## 3. Main problems

### 3.1 Critical

**The near-Tc "oxygen signature" is not separated from temperature-scale and wire-to-wire differences (E-02; also E-05, E-06; supported by E-01).**

The comparison is one untreated wire against three treated wires, one wire each, with no untreated replicate (Sec. II.A).

- The paper reports that Tcfit, the temperature scale of the supercurrent, exceeds the resistive midpoint by 0.6–1.6 K across the four samples (Sec. III.B.2). That spread of about 1 K is twice the ≥0.5 K effect.
- The A_0s wire is recorded as carrying a supercurrent at 13.0 K (Fig. 3(a)). Its R(T) midpoint is 12.13 K with ΔTc = 0.93 K (Table I), so R(T) shows nearly the full normal resistance at about 12.6 K. The two measurements cannot be on one temperature scale.
- Fig. 3(b) shows that once each curve is rescaled by its own Tcfit, the four curves coincide for t ≳ 0.6. The "signature" is therefore a per-wire temperature scale, which an uncalibrated offset between cooldowns would reproduce.
- The thermometer location and calibration on the dipstick are not described (Sec. II.B.2).
- An untreated Hall-bar film from the same process has Tc 0.6 K below A_0s (Appendix A), and similar offsets occur in untreated NbTiN wires [C-003].

The proximity-effect mechanism (E-05) and the conclusion that oxygen "narrows the temperature range of the supercurrent from above" (E-06) depend on this observation. The mechanism is also argued only qualitatively, with no proximity-model calculation.

*Would resolve it:* Isw(T) and R(T) of several untreated and treated wires measured together in one cooldown on one calibrated thermometer.

### 3.2 Major

- **Thickness normalization of the resistivity rise (C-01, C-06).** The thickness behind ρdc is not stated, while current densities use the total XRR thickness, oxide included. With that thickness, the sheet resistance rises from 471 to 502 Ω/sq, only ~6.5%, all within the first 20 s. Most of the headline "21%" would then reflect counting the dielectric oxide as conductor. *Would resolve it:* report sheet resistances and the thickness used.
- **Tc "unchanged" (C-02).** Tc varies non-monotonically by 0.42 K (B_20s and D_60s 0.36 K below A_0s) against a stated accuracy of 0.01 K, with n = 1 per dose. What is established is no trend beyond the ~0.4–0.6 K chip-to-chip scatter.
- **Oxidation "without etching" (A-01).** Established only as no net thickness loss; whether NbN is consumed is not determined (thickness data unpublished).
- **Self-limiting oxide growth (A-06; data in A-05).** Saturation rests on 12.8 against 12.9 nm, from single chips, without uncertainties, and from an unpublished source [C-011]. The increments (+0.4, +1.0, +0.1 nm) do not trace a decelerating curve.
- **Bulk chemically identical; grain boundaries unchanged (B-02, B-08).** XPS was taken at one unquantified sputter depth on a duplicate pair grown on a different substrate, with no detection limit. Grain boundaries were not probed by any method.
- **Depairing efficiency depends on the resistivity chosen (D-07; also D-03, D-08).** η ≈ 0.4 uses ρopt. With ρdc, which is what Charaev et al. use for the same formula [C-002], η ≈ 1. The KL description holds only after a free temperature rescaling, with visible systematic misfit and no alternative model tested (D-03). The benchmark comparison with Ref. [37] could not be checked (D-08).
- **Exclusion of alternatives (E-03, E-04; C-05).** The predicted 0.06 K Tc shift from homogeneous disorder is not reproducible from the stated input: linear and logarithmic extrapolations give ~0.16 and ~0.5 K. The exclusion of constrictions depends on E-02.
- **Low-temperature capacity unchanged (E-08).** It holds for four single wires. Reductions up to ~20% (B_20s is −18% in current) cannot be excluded.

## 4. Minor and cosmetic points

- A-03: texture is inferred from GIXRD relative intensities without a reference pattern or pole figure.
- A-04, A-07: crystallite sizes come from one reflection without uncertainties or instrumental correction; the D_60s decrease and its interpretation are unsupported.
- B-04: the weak N 1s 400 eV feature does not establish N substitution by O.
- B-05: "Nb2O5 needs stronger oxidation than air" conflicts with the paper's introduction and with Ref. [11] [C-006]; the air-exposure time is not stated.
- B-06: XPS cannot place the oxynitride at grain boundaries.
- C-04, C-07: ratio constancy and "well-connected grains" are qualitative readings; ρdc/ρopt = 2.5 implies the boundary contribution is the larger part of the resistivity.
- E-07: "no new weak spots" holds for four single wires.
- F-01, F-02: passivation and the proxy-for-ageing idea are untested hypotheses.
- Fig. 3(b): the closed-form KL(0) = 0.41 saturates at 0.55, not 0.53, which may account for part of the "0.55–0.56" in the caption.
- The "1.2 standard deviations of the extrapolation uncertainty" is quoted without the uncertainty itself.
- Ref. [14] carries a published correction notice (doi:10.1109/tasc.2017.2698538), not mentioned; its use is background only [C-012].

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

The deep-dives (04_references/) found the following.

- **Support their use:** [32] Clem and Kogan [C-001] (Eq. (3) prefactor and the 0.386 ratio); [33] Bolle et al. [C-004] (β0 = 2.0); [38] Hortensius et al. [C-003] (Tcfit offset); [35] Kupriyanov and Lukichev [C-008] (abstract).
- **Support in part:** [36] Charaev et al. [C-002]. The formula and D are as cited, but the edge-layer model concerns damaged edges, and the source uses a dc resistivity where the paper uses ρopt. [11] Darlinski and Halbritter [C-006], abstract only: the layer sequence and grain-boundary dielectrics are confirmed, the thicknesses are unchecked, and the abstract also reports metallic NbN1−xOx beneath the oxide. Henrich et al. [46] [C-005] supports the claim that bends reduce Ic mostly at low temperature.
- **Could not access:** [23] (unpublished) [C-011]; [37] (thesis not found) [C-009]; [40] (record only) [C-010]; [21], whose abstract supports the grain-boundary framing but not the numbers behind the 0.06 K estimate [C-007].
- **Record checks:** all 46 references with a DOI match their records. Ref. [14] has a correction notice [C-012].

## 7. Methods

Details are in 05_methods.md.

- **Replication (Topic 1):** n = 1 per dose throughout, and sample-to-sample scatter is invoked but never measured.
- **Thermometry (Topic 2):** the R(T) and Isw(T) temperature scales demonstrably disagree, by more than the key effect.
- **Thickness normalization (Topic 3):** a growing oxide is counted as conducting thickness.
- **XPS (Topic 4):** the surface conversion is sound; bulk and interior claims lack quantification and depth resolution.
- **Isw acquisition and fitting (Topic 5):** the disclosure is good, but there are no uncertainties or residuals, and η depends on the choice of resistivity.
- **Unpublished companion data (Topic 6)** carry the thickness and optical results.
- **No data availability statement (Topic 7).**

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** Measure several untreated and treated wires together in one cooldown on one calibrated stage, with R(T) taken in the same setup at the I-V bias. Report the endpoint and Tcfit uncertainties.
2. **(Resolves the Critical finding)** Add untreated replicate wires to estimate the wire-to-wire spread of Tcfit and Isw.
3. Report sheet resistances and the thickness used for ρdc, and give two-layer XRR fits (NbN plus oxide) with uncertainties.
4. Run longer plasma doses (≥120 s), with XRR before and after on the same chips, to test self-limitation.
5. Take a quantitative XPS depth profile with a detection limit on the transport chips.
6. Report η computed with both ρopt and ρdc, and give an independent superfluid-density measurement.
7. Show the calculation behind the 0.06 K estimate, and publish or include the data of Ref. [23].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: plasma oxidizes the surface without etching | established in part |
| A-02: δ-NbN remains intact | established |
| A-06: thickness saturates, self-limiting oxide | established in part |
| B-01: surface converted to Nb2O5 | established |
| B-02: bulk chemically identical | established in part |
| B-08: plasma modifies only the surface | established in part |
| C-01: resistivity rises 21% (dc), 25% (optical) | established in part |
| C-02: Tc and transition width unchanged | established in part |
| D-02: Jsw at 4.2 K shows no systematic dose dependence | established |
| D-03: Jsw(T) follows the dirty-limit KL form | established in part |
| D-07: η = 39–46% | established in part |
| D-08: agreement with the width dependence of [37] | not established (could not be evaluated) |
| E-02: oxygen signature confined near Tc, supercurrent vanishes ≥0.5 K earlier | not established |
| E-05: consistent with a proximity-coupled partially oxidized layer | not established |
| E-06: oxygen narrows the supercurrent temperature range from above | not established |
| E-08: low-temperature current-carrying capacity not systematically reduced | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | an O2 plasma for 0 to 60 s, which oxidizes the surface without etching… | 1 | Partially Supported | Major | Medium |
| A-02 | No additional diffraction peaks or peak splitting are observed across … | 1 | Supported | none | Medium |
| A-03 | The (111) reflection is the most intense one, indicating a preferred o… | 1 | Unsupported | Minor | Medium |
| A-04 | The crystallite size from the Williamson-Hall analysis remains approxi… | 1 | Partially Supported | Minor | Medium |
| A-05 | The film thickness measured by XRR is 11.4, 11.8, 12.8, and 12.9 nm fr… | 1 | Cannot Evaluate | Major | Low |
| A-06 | the total film thickness rises and saturates between 40 and 60 s, indi… | 2 | Partially Supported | Major | Medium |
| A-07 | The smaller crystallite size of D_60s may reflect a reduced coherent N… | 1 | Unsupported | Minor | Medium |
| B-01 | the surface of A_0s consists of NbN with some NbC and a niobium oxynit… | 1 | Supported | none | Medium |
| B-02 | whereas the bulk of the treated film is chemically identical to that o… | 2 | Partially Supported | Major | Medium |
| B-03 | The spectra before and after sputtering thus suggest that the carbide … | 1 | Partially Supported | Minor | Medium |
| B-04 | D_60s shows a feature near 400 eV corresponding to N–O bonding [26]. T… | 1 | Unsupported | Minor | Medium |
| B-05 | Nb2O5 ... was not detected at the A_0s sample. This suggests that its … | 1 | Unsupported | Minor | Medium |
| B-06 | The niobium oxynitride found in the film is therefore a grain-boundary… | 2 | Unsupported | Minor | Medium |
| B-07 | The reflections of the two compounds therefore overlap, which explains… | 1 | Partially Supported | Minor | Medium |
| B-08 | The plasma therefore modifies only the surface. It changes neither the… | 2 | Partially Supported | Major | Medium |
| C-01 | The normal-state resistivity rises by 21% (dc) and 25% (optical) with … | 2 | Partially Supported | Major | Medium |
| C-02 | The critical temperature lies within a narrow band of 11.7–12.2 K for … | 2 | Partially Supported | Major | Medium |
| C-03 | The ratio of the dc to the optical resistivity remains approximately c… | 1 | Supported | none | High |
| C-04 | Their constancy shows that they do not change with the O2 exposure. Th… | 2 | Partially Supported | Minor | Medium |
| C-05 | Extrapolating that suppression to the 20.7% increase observed here pre… | 1 | Unsupported | Major | Medium |
| C-06 | The measured resistivity increase of 20.7% predicts RRR ≈ 0.92, in agr… | 1 | Partially Supported | Minor | Medium |
| C-07 | The grains in our films are therefore well connected, and the boundary… | 1 | Partially Supported | Minor | Low |
| D-01 | At the base temperature of 4.2 K the measured switching currents are 3… | 1 | Supported | none | High |
| D-02 | The switching current densities of 4.9–6.2 MA/cm2 at 4.2 K show no sys… | 2 | Supported | none | Medium |
| D-03 | Their temperature dependence follows the dirty-limit depairing current… | 2 | Partially Supported | Major | Medium |
| D-04 | Tcfit exceeds the resistive midpoint by 0.6–1.6 K. A comparable offset… | 2 | Supported | none | High |
| D-05 | The electron diffusion coefficient, D = 0.53 cm2/s, was determined fro… | 1 | Supported | none | Medium |
| D-06 | The resulting depairing currents lie between 13.6 and 17.8 MA/cm2, i.e… | 2 | Supported | none | Medium |
| D-07 | the extrapolated switching currents reach 39–46% of the depairing curr… | 2 | Partially Supported | Major | Medium |
| D-08 | in agreement with the width dependence reported for nanowires from the… | 2 | Cannot Evaluate | Major | Low |
| E-01 | Above approximately 7 K the three oxygen-exposed samples fall progress… | 2 | Partially Supported | Major | Medium |
| E-02 | The oxygen signature is confined to temperatures near Tc, where the su… | 2 | Unsupported | Critical | Medium |
| E-03 | Geometric constrictions and current crowding are thereby excluded. | 2 | Unsupported | Major | Medium |
| E-04 | Homogeneous disorder enhancement is quantitatively insufficient as wel… | 2 | Unsupported | Major | Medium |
| E-05 | consistent with a partially oxidized surface layer that acts on the fi… | 2 | Unsupported | Critical | Medium |
| E-06 | At these doses, oxygen narrows the temperature range of the supercurre… | 2 | Unsupported | Critical | Medium |
| E-07 | The plasma treatment thus creates no new weak spots in the current pat… | 1 | Partially Supported | Minor | Medium |
| E-08 | but does not systematically reduce the low-temperature current-carryin… | 2 | Partially Supported | Major | Medium |
| F-01 | We find that the plasma oxidizes the film surface to Nb2O5 in a selfli… | 2 | Unsupported | Minor | Medium |
| F-02 | A controlled O2 plasma dose separates the oxidation from these variabl… | 2 | Unsupported | Minor | Medium |

Verdict counts: 8 Supported, 17 Partially Supported, 13 Unsupported, 0 Contradicted, 2 Cannot Evaluate (40 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. R. Clem and V. G. Kogan, Kinetic impedance and depairing in thin and narrow superconducting films, Phys. Rev. B 86, 174521 (2012) | full_text | confirmed |
| C-002 | I. Charaev et al., Proximity effect model of ultranarrow NbN strips, Phys. Rev. B 96, 184517 (2017) | full_text | confirmed |
| C-003 | H. L. Hortensius, E. F. C. Driessen, T. M. Klapwijk, K. K. Berggren and J. R. Clem, Critical-current reduction in thin superconducting wires due to current crowding, Appl. Phys. Lett. 100, 182602 (2012) | full_text | confirmed |
| C-004 | F. Bolle et al., Signatures of Dynes density of states in the terahertz response of atomic layer deposition grown superconducting NbN thin films, Phys. Rev. B 114, 144505 (2026) | full_text | confirmed |
| C-005 | D. Henrich et al., Geometry-induced reduction of the critical current in superconducting nanowires, Phys. Rev. B 86, 144504 (2012) | full_text | confirmed |
| C-006 | A. Darlinski and J. Halbritter, Angle-resolved XPS studies of oxides at NbN, NbC, and Nb surfaces, Surf. Interface Anal. 10, 223 (1987) | abstract | confirmed |
| C-007 | J.-H. Tyan and J. T. Lue, Grain boundary scattering in the normal state resistivity of superconducting NbN thin films, J. Appl. Phys. 75, 325 (1994) | abstract | confirmed |
| C-008 | M. Yu. Kupriyanov and V. F. Lukichev, Temperature dependence of pair-breaking current in superconductors, Sov. J. Low Temp. Phys. 6, 210 (1980) | abstract | confirmed |
| C-009 | E. M. Knehr, Technology and readout for scaling up superconducting nanowire single-photon detectors, PhD thesis, Karlsruhe Institute of Technology (2022) | none | unverified |
| C-010 | A. Ermolieff, M. Girard, C. Raoul, C. Bertrand and T. M. Duc, An XPS comparative study on thermal oxide barrier formation on Nb and NbN thin films, Appl. Surf. Sci. 21, 65 (1985) | metadata | unverified |
| C-011 | M. Teke et al. (2026), unpublished | none | unverified |
| C-012 | M. D. Henry et al., Corrections to 'Degradation of Superconducting Nb/NbN Films by Atmospheric Oxidation', IEEE Trans. Appl. Supercond. 27 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Ref. [23] (unpublished) holds the XRR and ellipsometry data, including thicknesses, ρopt, Drude parameters and the pre-treatment comparison; it could not be read (A-05 Cannot Evaluate; A-06, C-01, C-04 limited).
- Ref. [37] (PhD thesis) could not be located (D-08 Cannot Evaluate).
- Refs. [11], [21], [35] were read as abstracts only; [40] as a record only; [31], [24], [48], [12], [26], [47] were not opened.
- No supplementary material or raw data exist; R(T) curves and I-V characteristics are not shown, so the temperature-scale inconsistency could only be inferred from Table I and Fig. 3.
- Values read from Fig. 3 are approximate (read from the rendered page).
- The review was run by a single agent without sub-agents, so no part of it was done independently of the rest (see 07_verification.md).
