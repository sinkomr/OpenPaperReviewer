# Review of "Field-Induced Dissociation Reveals Excitonic Long-Range Photocarrier Transport in Bulk-Insulating Bi2Se3 Nanoribbons"

| | |
|---|---|
| Paper | arXiv:2607.25128, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper applies a transverse electric field to Sb-doped Bi2Se3 nanoribbons and reports that the long-range photocurrent collapses only at tens of mV/um, and that at 12 K and low fluence the ratio D/mu is far above kB T/q. It concludes that the response is carried by a charge-neutral correlated (excitonic) state. The measured collapse, its position-independent and two-sided character, and its trends with temperature and fluence are shown clearly. The excitonic conclusion is not established. Both discriminators compare the data with independent carriers of one species, but a neutral population of ordinary free electrons and holes can also resist drift and violate that Einstein relation, and the densities that decide this are not reported. The Poole-Frenkel analysis offered as confirmation does not hold with the paper's own binding-energy estimate: the fitted coefficient would remove a 3 meV barrier already at about 2 mV/um.

**In plain language.** The researchers shine light on a tiny ribbon and see an electrical signal from very far away that a sideways voltage has trouble switching off. They argue the signal is carried by bound electron-hole pairs, which have no charge. The effects look real, but other, more ordinary explanations were not ruled out, and one of the supporting calculations does not add up.

## 2. What the paper establishes

- A nearly flat photocurrent over a few hundred micrometres at 20 K in device D1, with a quantum efficiency near 0.3 (B-01, B-02).
- A collapse of that photocurrent between about 10 and 60 mV/um, uniform in laser position, with an equal shift on the far side of the collection contacts (B-04, B-08, B-09).
- A half-suppression field in device D2 that falls smoothly with temperature and with fluence (D-06, D-08).
- A recovery time that grows with fluence and responds to field clearly at high fluence and not measurably at low fluence (E-01, E-02); D/mu near one to three at 80 to 150 K (E-05).
- A diffusion model with one fitted asymmetry that reproduces the profile shape, insensitive to the diffusion length in this limit (D-02, D-04).
- Prior long-range transport reported by the cited works (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Ordinary neutral electron-hole transport is not excluded (C-04, F-01, C-01, F-03)

Eq. (1) gives a threshold independent of mobility only for one species obeying D = mu kB T/q. A photoexcited electron-hole population moves ambipolarly. Without background carriers a neutral packet does not drift at all [C-003]. In standard drift-diffusion (derived here) Da/mu_a = (kB T/q)(n+p)/(n-p), so that Eth = (2 kB T/qd)(n+p)/|n-p|. The observed factor of about 48 would then need an imbalance |n-p|/(n+p) of about 2%, with no excitons. This is a hypothesis, not a demonstrated explanation. It depends on the channel being near compensation: in a strongly n-type channel at low injection, minority holes would drift and Eq. (1) would apply. In its simplest form it also predicts a larger D/mu at higher injection, opposite to Figs. 3d and 4f, unless density, temperature or recombination change with fluence too. The paper gives no carrier density, so neither case can be decided. The paper's own wording, that the response "is not carried by free charge carriers", therefore goes beyond the data (F-01). The proposed two-part diagnostic inherits the same gap (F-03). A gate sweep of Eth and D/mu with measured densities would resolve it: ambipolar transport predicts a maximum near charge neutrality.

#### I-2: The Poole-Frenkel fit does not confirm a bound pair (D-05, D-07)

From Fig. 2c (refitted from digitized points) beta is about 2.1 meV per sqrt(mV/um) at 20 K. With Eb = 3 meV (p. 8), Eb - beta sqrt(E) reaches zero at 2.0 mV/um and is about -9 meV at 33 mV/um. A barrier surviving to 47 mV/um needs Eb of at least 15 meV, which would move the estimated dissociation field far above the observed one if aB is unchanged. The paper calls Eb unknown and its estimate rough, so this does not show that no pair is dissociating; it shows that the fit cannot confirm one. The textbook coefficient [C-005] with the bulk eps_r of about 100 [C-006] is 0.24 meV per sqrt(mV/um), nine times smaller than the fit; much weaker screening (eps_r about 1 to 2) would be needed to match it. The temperature law (D-07) does not add independent support: a straight line in Eth fits the read-off points at least as well as one in sqrt(Eth), and at 150 K kB T is 13 meV, four times Eb. The fit may remain a useful empirical form; it does not identify a bound pair.

### 3.2 Major

#### I-3: The size of the threshold discrepancy and its comparison with exciton dissociation (C-03, C-05)

"Nearly 50 times" is device D1. The five devices span 11 to 33 mV/um, or about 16 to 48 times if geometry and temperature are the same. The field in the ribbon is assumed to be Vt/d. The 27 mV/um estimate uses values the paper calls unknown and rough; it is near D1's 50% field, not the 10 mV/um onset.

#### I-4: The tenfold Einstein-relation violation is not robust (E-04, E-10)

The central value at 14 uJ/cm2 recomputes (about 45 against 48). The lower edge, 13, falls to about 6 under the factor-2 prefactor uncertainty that the paper itself states. A several-fold excess survives. The imaging mobility of about 460 cm2/Vs (Fig. S15, not supplied) is four to seven times below the Eq. (5) values at high fluence; if it applied, the high-fluence D/mu would be about 14, not about 3.

#### I-5: The violation does not disappear with fluence (E-09, E-07)

Fig. 4f shows about 3.6 (12 K) and 5.5 (20 K) at 93 uJ/cm2. Temperature, not fluence, brings the ratio near one. The dismissal of degeneracy covers injected carriers only; dark densities reported for similar ribbons [C-002] would make a 12 K electron gas degenerate.

#### I-6: The model's current and its multiple-pass inference (D-01, D-03)

A change of the probe asymmetry with bias would shift all positions equally without any sink. The model sets the side-contact sink to zero at zero bias although p. 6 describes losses there, and does not connect the exciton density to a current of the measured size.

#### I-7: Supporting tests were not available (B-06)

The exclusion of Joule heating and misalignment is only in material that was not supplied.

## 4. Minor and cosmetic points

- F-02: no measurement bears on condensation; the paper says only "consistent with".
- B-10: the far-side signal grows by about 240%, not about 100% (Fig. 1c).
- E-06: a common prefactor cannot explain 150 K while 120 K sits at one.
- E-03: at 23.2 uJ/cm2 the slope is not consistent with zero by the Fig. 4f error bar.
- E-08: the relaxation toward one is not monotonic.
- A-03: bulk insulation of these devices is not shown in the supplied material.
- B-03, B-05, B-07: rest on Fig. S2, Fig. S4 and Table S1.
- D-09: the density-weakened binding is untested.
- p. 8 calls the 27 mV/um estimate consistent with the "onset" (part of C-05).
- A-02 (cosmetic): cite the primary counterflow Hall work [C-009] in place of papers that recount it [C-007, C-008].

## 6. References

The 2019 study supports the transport length [C-001]; its main article does not contain the Eb and aB values, and its supplement was not obtained. The 2025 work was read as a preprint [C-002] and reports n-type or ambipolar ribbons with high dark densities. Refs. [15] and [16] support the counterflow statement second-hand [C-007, C-008]. The nanosecond-lifetime study supports its use [C-010]. Ref. [28] could not be read [C-011].

## 7. Methods

Sound: wide field, temperature and fluence sweeps; two complementary probes; a symmetric response pattern. Gaps: channel field not measured; no carrier densities; fit parameters not quoted; uncertainty on D/mu not propagated; Supporting Information and data not available.

## 8. What would settle the open questions

Smallest set for the Critical findings: (a) gate-tuned dark density with Eth and D/mu on one device, and (b) beta and Eb from a joint field-temperature fit, checked against the permittivity.

1. Gate sweep and Hall or field-effect densities (I-1, I-5).
2. Potential mapping of the channel under bias; T1-T2 current and power; bias on the unused side pair (I-1, I-6).
3. Independent measurement of Eb (I-2, I-3).
4. Mobility by TPVM and Eq. (5) at matched fluence and temperature; propagated intervals (I-4).
5. Release of the Supporting Information and a per-device table (I-3, I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: field nearly 50 times the free-carrier value | established in part |
| C-05: comparable to the exciton dissociation field | established in part |
| D-05: field-assisted dissociation of a bound pair confirmed | not established |
| E-04: D/mu violated more than tenfold | established in part |
| F-01: carried by a neutral correlated state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In bulk-insulating Sb-doped Bi2 Se3 exhibiting nanosecond recombination lifetimes, 12… | 1 | Supported | none | Medium |
| A-02 | bilayer quantum Hall systems, where the absence of a Hall… | 1 | Partially Supported | Cosmetic | High |
| A-03 | Sb substitution compensates the residual bulk donors of Bi2 Se3… | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | at 20 K the photocurrent remains flat as the excitation… | 2 | Supported | none | High |
| B-02 | the internal quantum efficiency (IQE, defined as electrons collected per… | 2 | Supported | none | Medium |
| B-03 | The non-local efficient transport persists up to 60 K and… | 2 | Cannot Evaluate | Minor | High |
| B-04 | the measured photocurrent remains essentially unchanged as the transverse field… | 2 | Supported | none | High |
| B-05 | The threshold and the suppression are independent of bias polarity | 2 | Cannot Evaluate | Minor | High |
| B-06 | We ruled out the potential artifacts including bias-induced Joule heating… | 2 | Cannot Evaluate | Major | High |
| B-07 | Among the five devices we measured, Eth ranges from 11… | 2 | Cannot Evaluate | Minor | High |
| B-08 | The suppression is in fact uniform for any laser position… | 2 | Supported | none | High |
| B-09 | at the bias where the field-region-side photocurrent is fully suppressed,… | 2 | Supported | none | High |
| B-10 | corresponding to a ∼100% increase relative to its zero-bias value | 1 | Contradicted | Minor | High |
| C-01 | The diffusivity and mobility cancel: Eth is set entirely by… | 1 | Partially Supported | Major | High |
| C-02 | A more rigorous numerical simulation by solving the 2D drift-diffusion… | 1 | Supported | none | Medium |
| C-03 | suppression of the photocurrent requires a transverse electric field nearly… | 2 | Partially Supported | Major | High |
| C-04 | A discrepancy of this magnitude cannot be reconciled with any… | 3 | Unsupported | Critical | Medium |
| C-05 | yet comparable to the expected exciton dissociation field | 2 | Partially Supported | Major | Medium |
| D-01 | Such a global shift has no counterpart in a single-pass… | 2 | Partially Supported | Major | Medium |
| D-02 | A single asymmetry parameter η = 0.997, reflecting a slight… | 1 | Supported | none | Medium |
| D-03 | because the collection contacts sense rather than absorb excitons, the… | 3 | Unsupported | Major | Medium |
| D-04 | reducing Ld from 900 to 500 µm leaves both the… | 1 | Supported | none | Medium |
| D-05 | sT (Et ) [Fig. 2(c)], which spans about three orders… | 3 | Unsupported | Critical | Medium |
| D-06 | Eth extracted from (a) versus temperature | 2 | Supported | none | High |
| D-07 | Figure 3(b) confirms this predicted linear dependence of √Eth on… | 3 | Unsupported | Major | Medium |
| D-08 | increasing the fluence from 4.5 to 89.1 µJ/cm2 shifts the… | 2 | Supported | none | High |
| D-09 | at higher fluence the larger photoexcited carrier density weakens the… | 2 | Unsupported | Minor | Medium |
| E-01 | At zero transverse field, the recovery time, extracted by an… | 2 | Supported | none | High |
| E-02 | Applying a transverse field markedly accelerates the recovery at high… | 2 | Supported | none | High |
| E-03 | At 12 K, the recovery rate is nearly independent of… | 2 | Partially Supported | Minor | Medium |
| E-04 | the photocarrier diffusivity exceeds the value implied by the Einstein… | 3 | Partially Supported | Major | Medium |
| E-05 | At elevated temperatures (80–150 K) the ratio is of order… | 1 | Supported | none | High |
| E-06 | which shifts all points multiplicatively and likely accounts for the… | 1 | Contradicted | Minor | High |
| E-07 | Carrier degeneracy, which enhances D/µ above kB T /q, cannot… | 2 | Partially Supported | Major | Medium |
| E-08 | relaxes toward unity as either temperature or fluence increases | 2 | Partially Supported | Minor | High |
| E-09 | this violation disappears at elevated temperature or fluence | 2 | Contradicted | Major | High |
| E-10 | the photovoltage-suppression peak drifts under bias in the direction that… | 2 | Cannot Evaluate | Major | Medium |
| F-01 | the long-range photoresponse is not carried by free charge carriers… | 3 | Unsupported | Critical | Medium |
| F-02 | consistent with an exciton condensate | 3 | Unsupported | Minor | Medium |
| F-03 | the transverse-field threshold and the diffusivity-mobility decoupling constitute a transport-based… | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hou et al., Millimetre-long transport of photogenerated carriers in topological insulators, Nature Communications 10, 5723 (2019) | full_text | confirmed |
| C-002 | Becerra Silva et al., Super-diffusion of Photoexcited Carriers in Topological Insulator Nanoribbons, arXiv:2502.03558 (2025) | full_text | confirmed |
| C-003 | Shen and Vignale, Interacting drift-diffusion theory for photoexcited electron-hole gratings in semiconductor quantum wells, arXiv:1212.1933 (2012) | full_text | confirmed |
| C-004 | Efros, Anomalous low temperature ambipolar diffusion and Einstein relation, arXiv:0912.2768 (2009) | full_text | confirmed |
| C-005 | Musolino et al., A physical model for the reverse leakage current in (In,Ga)N/GaN light-emitting diodes based on nanowires, arXiv:1511.04044 (2015) | full_text | corrected |
| C-006 | Butch et al., Strong surface scattering in ultrahigh mobility Bi2Se3 topological insulator crystals, arXiv:1003.2382 (2010) | full_text | confirmed |
| C-007 | Nandi et al., Exciton condensation and perfect Coulomb drag, Nature 488, 481 (2012) | full_text | confirmed |
| C-008 | Finck et al., Exciton transport and Andreev reflection in a bilayer quantum Hall system, Physical Review Letters 106, 236807 (2011) | full_text | confirmed |
| C-009 | Kellogg et al., Vanishing Hall resistance at high magnetic field in a double-layer two-dimensional electron system, Physical Review Letters 93, 036801 (2004) | full_text | confirmed |
| C-010 | Gross et al., Nanosecond dynamics in intrinsic topological insulator Bi2-xSbxSe3 revealed by time-resolved optical reflectivity, Physical Review B 103, L020301 (2021) | full_text | confirmed |
| C-011 | Liraz and Tessler, Charge dissociation in organic solar cells - from Onsager and Frenkel to modern models, Chemical Physics Reviews 3, 031305 (2022) | none | unverified |

## Appendix C: Limits of this review

- The Supporting Information (Figs. S1-S15, Table S1) was not available: no ancillary files and no published version listed.
- The supplement of ref. [13] could not be fetched; ref. [28] was not read; refs. [14], [15], [16] were read as preprints; most background references were checked only as records or not at all.
- The ambipolar relations and the Poole-Frenkel refit are the reviewer's derivations from read-off values (reading error about 10% in sT and 0.03 in sqrt(Eth)). The Poole-Frenkel conclusion assumes Fig. 2c is at 20 K.
- No raw data. No person has checked this review.
