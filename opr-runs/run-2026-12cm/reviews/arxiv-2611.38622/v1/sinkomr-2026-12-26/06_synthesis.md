# Review of "Sulfur Plasma Opens Low-Temperature Reactive Sputtering to Diverse Sulfides"

| | |
|---|---|
| Paper | arXiv:2611.38622v1 |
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

The paper reports sputtering W, Mo, Zn and Cu targets in the presence of an ICP-activated sulfur source, giving oriented layered WS2/MoS2-type films at 300 °C, wurtzite ZnS and Cu1.8S. The structural observations on glass hold. What is not yet shown is that the plasma is the reason: no film of these four materials was grown with sulfur vapor and the plasma off. The composition of the layered films was not measured, the polyimide film has no structural data, the ZnS "supply ratio" was changed by two settings at once, and the deposition-rate comparison is not cross-checked (the paper's own WS2 micrograph shows a film less than half as thick as the tabulated rate predicts). No finding is Critical: each headline claim survives in a narrower form.

**In plain language.** The authors made several metal-sulfide films at low temperature without using a toxic gas. The films clearly have the reported crystal structures. The paper has not yet proved that the sulfur plasma is what makes this work, or how much sulfur and other elements are in most of the films.

## 2. What the paper establishes

- With elemental sulfur and argon as the only reactive feed, films were deposited from four metal targets (A-04, F-02).
- WS2- and MoS2-type films on SiO2 glass at 300 °C, without post-anneal, have basal planes parallel to the substrate; two XRD geometries and HRTEM agree (B-01, B-02). The lattice distortions recompute from the figures (B-04).
- A MoS2-recipe film on polyimide showed no visible delamination on bending (B-07).
- ZnS films are wurtzite-type (D-01), and the second recipe is far more transparent (D-03).
- Cu1.8S (digenite reflections) forms without substrate heating (F-01).
- Only 1–3 % of the supplied sulfur is incorporated, which recomputes from Ref. [24] (A-06). The energy figures recompute (C-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The role of the plasma is not isolated (C-01, C-03)

No WS2, MoS2, ZnS or Cu1.8S film was grown with the ICP off, and there is no substrate-temperature series. Species and energy fluxes were not measured; the paper says dissociation and ionization "remain to be quantified", but the conclusion states them as the cause. The wurtzite argument compares films differing in target, temperature and sulfur supply. The group's earlier SnS work had an ICP-off control that gave mainly metallic Sn [C-002]; that supports higher reactivity for Sn, not low-temperature crystallization of these materials. *Resolve:* S8-only runs at identical settings; a T_Sub series; flux diagnostics.

#### I-2: Flux independence and composition control are not measured (A-05, D-05)

Neither flux was measured at the substrate. The ZnS demonstration changed RF power (30 to 5 W) and sulfur temperature (100 to 105 °C) together. After the same 5 h the 30 W film is thinner (350 nm) than the 5 W film (440 nm), so the zinc retained did not follow the power and the arriving Zn:S ratio is unknown. *Resolve:* vary one setting at a time over three or more points with measured fluxes.

#### I-3: Deposition rates and poisoning rest on unchecked thickness estimates (E-01, E-04, E-03)

Table S2 gives 4.0e16 W cm⁻² h⁻¹ for WS2: at bulk density 22 nm/h, or 11 nm in 30 min. Fig. 2a shows 4.9 ± 0.5 nm after 30 min, and the XRD peak width agrees (about 4.5 nm). If representative, the W ratio is near 0.3, not 0.7. Incubation or a different substrate temperature could explain it; the rate films' temperature is not stated. The H2S comparison values are from other conditions; the Mo value is the ratio of number densities at an assumed equal 20 nm thickness, for films grown at 800 °C [C-008]. *Resolve:* RBS/XRF areal densities at matched temperature; target voltage with sulfur on and off.

![WS2 film in cross-section](figures/fig2a_ws2.png)

*The dark layered film spans about 4.9 nm against the 5 nm scale bar, after a 30 min deposition. From Fig. 2a of Motai et al., arXiv:2611.38622v1; cropped from the page render.*

#### I-4: The composition of the layered films is not measured (B-03)

No S/W, S/Mo or O values exist for the layered films. The WS2 a axis is 4.4 % below bulk. The paper attributes the c expansion to turbostratic stacking and notes (S1) that an a contraction has been reported with it in sputtered MoS2; no measurement here tests this, and oxygen on sulfur sites remains a hypothesis (speculative). *Resolve:* XPS depth profile or ERDA/SIMS.

#### I-5: No structural data for the polyimide film (B-08)

The abstract includes MoS2 on polyimide among films with planes parallel to the substrate; only a photograph is shown. *Resolve:* XRD or Raman of that film.

#### I-6: "Universal deposition method" goes beyond five binaries (F-03)

Among the new films only the two ZnS films have a measured composition, and both are sulfur-deficient. The supported statement is that the process is a promising route that gave crystalline films of five binary sulfides.

## 4. Minor and cosmetic points

- A-01: "equivalent approach ... elusive" should say H2S-free; H2S reactive sputtering exists, and sulfur-cracker plasma has been used with a metal target [C-010].
- B-05: turbostratic stacking is untested; 13 % is far above the +3 % cited for WS2.
- B-09: "without incorporating hydrogen impurities" has no film measurement, and H2S in the exhaust shows hydrogen is present in the process. The abstract and conclusion do not repeat the claim.
- C-04: wurtzite ZnS does not show energy delivery; the reference film differs in target, temperature and sulfur supply.
- C-05: "a lower temperature than conventional methods require" holds against the cited sputtering routes; the same section cites crystalline films at 300 °C by ALD and plasma sulfurization [C-004, C-005], whose abstracts do not show parallel orientation.
- C-06: Ref. [18] reports some texture, not simply poor orientation.
- C-07: the 700 °C statement could not be checked beyond the abstract.
- C-08: through-thickness uniformity is a suggestion without a depth profile.
- D-02: no EPMA uncertainty or O. Both ZnS films have spacings below the wurtzite reference (about 2 % and 1 %), not discussed.
- D-04, D-06, E-05, F-04: causal or comparative statements without a test.
- Fig. S3(a): the reference reflection near 55° is labelled 220; 311 is expected.
- Table S2 Zn rate (1.9e17) does not match the 440 nm thickness of Fig. S1 (2.2e17), unless a different film was used.
- No data availability statement; no repeats or error bars.

## 6. References

Supporting their use: [4], [24], [25], [38], [31] (abstract). In part: [18], [32], [47]. Could not access for the specific point: [6] (rate ratio), [8], [11]; the W and Sn H2S ratios of Table 2 are therefore unverified. Record lookup on 54 references found no mismatch; two NIST database DOIs were not resolvable; [33] has an erratum.

## 7. Methods

Sound: two-geometry XRD with in-plane scans, HRTEM with FFT agreeing with XRD, metallic reference films for rates, exhaust-gas monitoring. Gaps: no plasma-off control; no flux calibration; composition only for ZnS and without O; rates from single films at assumed bulk density; no repeats or data statement.

## 8. What would settle the open questions

1. S8-only (ICP off) depositions of WS2, MoS2 and ZnS at identical settings.
2. Composition including O and H for all films.
3. Areal-density rate measurements at matched substrate temperature.
4. One-variable ZnS series with calibrated fluxes.
5. XRD/Raman of the polyimide film.

There are no Critical findings; items 1–3 would resolve the largest Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: H2S-free platform | established |
| A-05: independent supply control | established in part |
| B-02: oriented layered films at 300 °C | established |
| B-08: including on polyimide | established in part |
| C-01: plasma species and energy drive growth | established in part |
| C-03: plasma enables low-temperature growth | established in part |
| D-05: composition tuned by supply ratio | established in part |
| E-01: 60–80 % metal rate | established in part |
| E-04: poisoning suppressed | established in part |
| F-01: Cu1.8S unheated | established |
| F-03: universal method | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No equivalent approach for sulfides | 2 | Partially Supported | Minor | High |
| A-02 | S8 vapor is poorly reactive | 1 | Supported | - | Medium |
| A-03 | H2S toxicity and hydrogen impurities | 1 | Supported | - | Medium |
| A-04 | H2S-free sulfur-plasma platform | 2 | Supported | - | High |
| A-05 | Independent control of metal and sulfur supply | 2 | Partially Supported | Major | Medium |
| A-06 | 1-3 % of supplied sulfur is incorporated | 1 | Supported | - | Medium |
| B-01 | Layers parallel to substrate in HRTEM | 1 | Supported | - | High |
| B-02 | Oriented layered films at 300 C | 2 | Supported | - | High |
| B-03 | The films are 2H WS2 and MoS2 | 1 | Partially Supported | Major | Medium |
| B-04 | Lattice distortion values | 1 | Supported | - | Medium |
| B-05 | Expansion from turbostratic stacking | 1 | Partially Supported | Minor | Low |
| B-06 | Self-orientation from vdW surface energy | 1 | Supported | - | Medium |
| B-07 | MoS2 deposited on polyimide | 1 | Supported | - | Medium |
| B-08 | Polyimide film is layered and oriented | 2 | Partially Supported | Major | High |
| B-09 | No hydrogen incorporated | 1 | Unsupported | Minor | High |
| C-01 | Plasma delivers dissociated, ionized sulfur that carries energy | 2 | Partially Supported | Major | Medium |
| C-02 | Reaction and neutralization energies | 2 | Supported | - | Low |
| C-03 | Plasma enables low-temperature crystal growth | 2 | Partially Supported | Major | High |
| C-04 | Wurtzite ZnS as evidence of energy delivery | 1 | Unsupported | Minor | Medium |
| C-05 | Lower temperature than conventional methods | 2 | Partially Supported | Minor | Medium |
| C-06 | Compound-target sputtering gave poor orientation at 400 C | 1 | Partially Supported | Minor | High |
| C-07 | 700 C needed in Ar/H2S sputtering | 1 | Cannot Evaluate | Minor | Low |
| C-08 | Uniform sulfur through thickness | 1 | Unsupported | Minor | High |
| D-01 | ZnS films are wurtzite | 1 | Supported | - | Medium |
| D-02 | S/Zn values 0.71 and 0.91 | 1 | Partially Supported | Minor | Medium |
| D-03 | Transparency increases | 1 | Supported | - | High |
| D-04 | Transparency from fewer S-deficiency defects | 1 | Partially Supported | Minor | Low |
| D-05 | Composition tuned by supply ratio | 2 | Partially Supported | Major | Medium |
| D-06 | Advantage over existing methods | 2 | Unsupported | Minor | Medium |
| D-07 | Reference film from ZnS target is mixed phase | 1 | Supported | - | Medium |
| E-01 | Metal rate 60-80 % of metallic | 2 | Partially Supported | Major | Medium |
| E-02 | Zn ratio above 1 from re-evaporation | 1 | Supported | - | Medium |
| E-03 | Ratios several times higher than with H2S | 2 | Partially Supported | Major | Medium |
| E-04 | Target poisoning suppressed | 2 | Partially Supported | Major | Medium |
| E-05 | Why the target stays clean | 1 | Partially Supported | Minor | Medium |
| F-01 | Digenite Cu1.8S on unheated substrates | 2 | Supported | - | Medium |
| F-02 | Five sulfides from one source | 1 | Supported | - | High |
| F-03 | Universal deposition method | 2 | Partially Supported | Major | High |
| F-04 | Analogue of O and N radical sources | 2 | Partially Supported | Minor | Medium |
| F-05 | Exhaust H2S below exposure limit | 1 | Supported | - | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Matsumura et al. (doi:10.35848/1347-4065/adf3be) | full_text | confirmed |
| C-002 | D. Motai et al. (doi:10.1038/s41598-025-14093-x) | full_text | confirmed |
| C-003 | R. Kaindl et al. (doi:10.3762/bjnano.8.113) | full_text | confirmed |
| C-004 | M. Mattinen et al. (doi:10.1002/admi.201700123) | abstract | confirmed |
| C-005 | H. Seok et al. (doi:10.1021/acsnano.0c06989) | abstract | confirmed |
| C-006 | V. Weiß et al. (doi:10.1063/1.2716395) | abstract | confirmed |
| C-007 | M.M.S. Villamayor et al. (doi:10.1016/j.vacuum.2021.110205) | abstract | confirmed |
| C-008 | A. Deshpande et al. (doi:10.1116/6.0002701) | abstract | confirmed |
| C-009 | P.-A. Cormier et al. (doi:10.1002/ppap.201700009) | abstract | confirmed |
| C-010 | D.M. Roberts et al. (doi:10.1021/acs.nanolett.0c02115) | full_text | confirmed |
| C-011 | F.A. Cevallos et al. (doi:10.1021/acs.cgd.9b00785) | full_text | confirmed |
| C-012 | F. Frey et al. (doi:10.3406/bulmi.1986.7921) | abstract | confirmed |
| C-013 | A. Anders, corrigendum (doi:10.1016/j.tsf.2024.140574) | metadata | unverified |
| C-014 | NIST-JANAF tables (doi:10.18434/T42S31) | none | unverified |
| C-015 | NIST Atomic Spectra Database (doi:10.18434/T4W30F) | none | unverified |

## Appendix C: Limits of this review

- [31], [32], [6], [8], [47], [11] were read as abstracts only; several repository and publisher hosts were blocked in this session.
- JANAF and NIST values (refs [34], [36]; C-014, C-015) and the ZnO/ZnS lattice comparison are from recall and unverified.
- Plot readings carry about ±0.2° in 2θ and ±0.5 nm in TEM thickness.
- No raw data were available.
