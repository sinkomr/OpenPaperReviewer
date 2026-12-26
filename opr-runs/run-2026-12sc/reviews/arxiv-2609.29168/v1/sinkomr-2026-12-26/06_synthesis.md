# Review of "Hidden magnetic order within the pressure induced superconducting dome of UTe2"

| | |
|---|---|
| Paper | arXiv:2609.29168v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ac susceptibility and ac calorimetry of UTe2 under pressure and claims a hidden, probably antiferromagnetic, order inside the pressure-induced superconducting dome, with a quantum critical point at the pressure of maximum Tc that may drive the triplet pairing. The measurements show a low-temperature anomaly below about 0.8 K between 1.1–1.2 and 1.45 GPa. They do not show that it is magnetic, or that it is a new transition. The main reasons: no measurement probes magnetic moments, and the specific-heat anomaly lies within the range reported for the lower superconducting transition SC1 [C-001] [C-002] [C-004], with no test that separates the two. The susceptibility feature is real and unusual, but it is far too large to be a magnetic susceptibility, so it reflects a change in superconducting screening. The quantum critical point at 1.0 GPa does not follow from the plotted points and the values quoted in the text.

**In plain language.** The authors cooled a superconducting uranium compound under pressure and saw a new bump in their signals at very low temperature. They read it as hidden magnetism that could explain the unusual superconductivity. The data show the bump, but not that it is magnetism, and part of it may be a second superconducting transition that was already known. The proposed special pressure point is not supported by the numbers shown.

## 2. What the paper establishes

- Two superconducting transitions under pressure, with SC2 forming a dome with a maximum near 3.1 K around 1.1 GPa, in both probes (B-01, C-02).
- A low-temperature χ′ feature in sample S1 that sharpens and moves up with pressure to 1.45 GPa, and a C/T anomaly in S3 that does likewise (B-06, C-04). Both are absent at 1.5 GPa and above, together with superconductivity (C-10, B-07).
- AFM and weak-magnetic-order anomalies at 1.5 and 1.7 GPa with TN ≈ 3.2–3.3 K, in agreement with earlier work (C-06, C-07).
- Field dependences up to 15 T at 1.4 and 1.5 GPa (D-03, D-05, D-06). These are useful data, and the change between 5 and 7 T at 1.4 GPa is clear.
- The pressure was calibrated in situ with a Pb manometer, and two independent probes were used.

## 3. Main problems

### 3.1 Critical

#### I-1: The anomaly is not shown to be magnetic, or distinct from SC1 (C-09, C-05)

The case rests on a rise of χ′ on cooling, a C/T anomaly and suppression by field. None identifies magnetic moments. Nor is the anomaly separated from SC1. Quantitative calorimetry by Vasina et al. puts SC1 at about 0.6 K at 1.29 GPa and about 0.5 K, as a very sharp peak, at 1.43 GPa [C-002]. The paper's values are 0.58 K (1.25 GPa), 0.4–0.63 K (1.4 GPa) and 0.57–0.73 K (1.45 GPa), and there its calorimetry shows only one anomaly below SC2 (Fig. 2a). Its own SC1 peaks at 0.7–1.1 GPa extrapolate into the same range, and its SC1 line runs into the new points near 1.3 GPa (Fig. 4a). NMR at 1.2 GPa (Ref. 18, cited here for another result) finds a transition at 0.5 K with a drop of the b-axis Knight shift, interpreted as superconducting [C-003]. Thomas et al. state there is no evidence of magnetic order inside the superconducting state below 1.4 GPa [C-004].

The authors have a reply. In susceptibility, Wu et al. find SC1 higher, 0.85 K at 1.42 GPa in flux-grown crystals like theirs [C-001]; Thomas et al.'s lower transition falls toward zero near 1.3 GPa [C-004]; and SC1 appears in χ as more screening, while the new feature is less. So a distinct transition is possible, and the χ′ feature deserves study. Showing it needs SC1 and the anomaly followed together, and magnetism needs a probe of moments. *Resolution:* zero-field µSR or NQR/NMR across 0.6 K at 1.3–1.45 GPa, or calorimetry resolving both transitions.

#### I-2: The quantum critical point at the SC2 maximum does not follow from the data (E-01)

The curve in Fig. 4a reaches T = 0 at 1.0 GPa. No fit function or uncertainty is given. The text reports the anomaly at 0.55 K at 1.1 GPa, and Fig. 1a marks about 0.47 K, but Fig. 4a has no point there, and the curve passes at about 0.25 K. Illustrative least-squares fits made for this review (T^(1/ν) linear in P; ν = 1, 2/3, 1/2) to points read from Fig. 4a (±0.05 K) give:

| Points used | Intercept Pc (GPa) |
|---|---|
| all drawn | 0.77 – 0.97 |
| without the single S2 point at 1.2 GPa | −0.9 – 0.21 |
| without S2, with the 1.1 GPa values | 0.08 – 0.65 |
| all drawn plus the 1.1 GPa values | 0.44 – 0.82 |

A negative value means the points are too flat to fix any critical pressure. The SC2 maximum is itself flat from about 0.8 to 1.2 GPa. *Resolution:* points between 0.8 and 1.2 GPa measured to 0.1 K, and a stated fit with uncertainty.

#### I-3: The pairing mechanism proposed rests on both of the above (G-01)

That HMO is the parent phase of the fluctuations pairing SC2 needs HMO to be magnetic (I-1) and critical at the Tc maximum (I-2). The quantum-critical signatures cited are near 1.3 GPa, not 1.0 GPa [C-002] [C-004] [C-005]. The text on p. 4 says the mechanism remains to be clarified; the abstract's "could" still presents an HMO critical point as found.

### 3.2 Major

#### I-4: The susceptibility feature is read as a magnetic peak (B-04, B-05, D-01)

At 1.1 GPa there is an upturn but no peak (Fig. 1a); there are peaks at 1.25 and 1.45 GPa. At 1.45 GPa the step is about 0.4 of the whole screening signal (Fig. 1d). A susceptibility of about 0.04 emu/mol [C-009] is χ_SI ≈ 0.01 (molar volume 53.6 cm³/mol, from recalled cell constants), about 40 times too small if screening is near full. So this is a change of screening, which magnetism might cause but which does not show it. The S2 "reproduction" peaks near 0.19 K, with a different shape, where S1 and S3 give about 0.5–0.7 K at nearby pressures. Suppression by field is equally expected of a superconducting or screening anomaly. *Resolution:* calibrated χ′ and χ″ with amplitude, frequency and hysteresis tests.

#### I-5: The 1.1 GPa calorimetric anomaly is not resolved (C-03)

Below the SC1 peak the trace levels off and turns up very slightly at its end; no peak or step is resolved at the red arrow (Fig. 2a), and the point is absent from Fig. 4a. This is the only calorimetric evidence below 1.25 GPa. *Resolution:* data to 0.1 K at 1.1 GPa.

#### I-6: Link to the ambient-pressure fluctuations (D-02)

No wave vector is measured for HMO. The cited neutron study of the 3D-AFM phase suggests the ambient-pressure fluctuations may be the precursor of that order [C-007].

#### I-7: The claimed change of picture (G-02)

This depends on I-1 and I-2. The data add a susceptibility anomaly worth following up.

## 4. Minor and cosmetic points

- Crystal quality of S1–S3 is not characterised (A-01); no self-heating test is shown (A-02).
- Ref. 38 is offered as consistent with a new ground state, but it assigns that low-temperature peak to SC1 [C-002] (C-08).
- Ref. 35 is cited for a divergence of the resistivity coefficient A; it reports a finite maximum near 1.3 GPa [C-005] (E-03).
- The γ maximum and T-linear resistivity lie near 1.3 GPa [C-002] [C-004], which the text calls slightly above Pc2; they do not locate a critical point of HMO (E-04).
- At 1.45 GPa, TSC2 from χ (2.4 K) and from C/T (about 1.55–1.7 K) differ and this is not discussed (B-02).
- SC1 "cannot be discerned above 1.1 GPa" holds for S1 χ only (B-03).
- At 0.2 GPa the calorimetry shows a shoulder rather than two resolved transitions (C-01).
- The criterion for T_HMO differs between Fig. 2a (flank) and Fig. 3c (maximum).
- The change at 5–7 T is not resolved, and the 3D-AFM identification there is by analogy (D-04, D-07). The kink in TWMO(B) is not clearly distinct from smooth curvature (E-06).
- Attributions: the earlier QCP proposal (E-05), the wave-vector relation (F-01), FM suppression (F-02), the negative half of the theory statement (F-03), and "polarisation disfavours SC2", which NMR at 1.2 GPa complicates (F-04).
- Abstract wording: "could corresponds" should read "could correspond".

## 6. References

Refs. 18, 31, 37, 41 and 42 support their use. Refs. 34, 38, 40, 45 and 48 support it in part. Ref. 35 does not support the divergence it is cited for. All were read as arXiv versions, not the published ones. Refs. 39, 43 and 50, and the background references, were checked only as records.

## 7. Methods

In situ pressure calibration and the use of two probes are sound. The gaps are: χ′ read as magnetism without χ″ or drive tests; calorimetric features at the edge of the temperature window with no self-heating test; no microscopic magnetic probe; an extrapolation with no stated function and an omitted point; samples not characterised and no data statement.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Zero-field µSR, or NQR/NMR, at 1.3–1.45 GPa from 1 K to below 0.3 K.
2. Calorimetry to 0.1 K at 0.9–1.45 GPa on one crystal, following SC1 continuously.
3. A table of all transition temperatures with sample, criterion and uncertainty, including 1.1 GPa, and a stated boundary fit.
4. Calibrated χ′ and χ″ with amplitude, frequency and warming/cooling tests on S1 and S2.
5. Neutron diffraction, if a moment is found.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: calorimetry confirms an additional magnetic transition | established in part (an anomaly, not its nature or novelty) |
| C-09: a hidden, likely AFM, order within the dome | not established |
| C-10: it vanishes with superconductivity at Pc1 | established (for the anomaly) |
| E-01: its boundary ends in a QCP at the SC2 maximum | not established |
| G-01: it is the parent phase of the pairing fluctuations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal growth and quality | 1 | Partially Supported | Minor | High |
| A-02 | reduced heater current avoids heating | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | single transition at 0.2 GPa | 1 | Supported | none | High |
| B-02 | pressure dependence of TSC2 from susceptibility | 1 | Partially Supported | Minor | High |
| B-03 | SC1 not discernible above 1.1 GPa | 1 | Partially Supported | Minor | High |
| B-04 | a pronounced magnetic peak appears at 1.1 GPa | 2 | Unsupported | Major | Medium |
| B-05 | reproduced in sample S2 | 2 | Partially Supported | Major | Medium |
| B-06 | feature moves up with pressure | 2 | Supported | none | High |
| B-07 | no features at 1.55 GPa | 1 | Supported | none | High |
| B-08 | no magnetic anomaly in ac susceptibility elsewhere | 1 | Supported | none | High |
| C-01 | two transitions at 0.2 GPa | 2 | Partially Supported | Minor | Medium |
| C-02 | SC2 dome in calorimetry | 1 | Supported | none | High |
| C-03 | anomaly at 0.55 K at 1.1 GPa | 2 | Unsupported | Major | Medium |
| C-04 | anomaly grows and moves up with pressure | 2 | Supported | none | Medium |
| C-05 | calorimetry confirms an additional magnetic transition | 2 | Partially Supported | Major | Medium |
| C-06 | superconductivity and low anomaly absent at 1.5 GPa | 2 | Supported | none | High |
| C-07 | TN at 1.5 and 1.7 GPa | 1 | Supported | none | High |
| C-08 | Ref. 38 is consistent with a change of ground state | 2 | Unsupported | Minor | Medium |
| C-09 | a hidden, likely antiferromagnetic, order is revealed | 2 | Unsupported | Critical | Medium |
| C-10 | the feature vanishes with superconductivity at Pc1 | 2 | Supported | none | High |
| D-01 | field suppression as expected for an AFM | 2 | Partially Supported | Major | High |
| D-02 | HMO linked to the ambient-pressure b* fluctuations | 3 | Unsupported | Major | Medium |
| D-03 | three transitions at 1.4 GPa and their field suppression | 2 | Supported | none | Medium |
| D-04 | SC2 gives way to 3D-AFM at 7 T | 2 | Partially Supported | Minor | Medium |
| D-05 | WMO temperature rises faster above SC2 field | 1 | Supported | none | Medium |
| D-06 | non-monotonic TN(B) at 1.5 GPa | 2 | Supported | none | Medium |
| D-07 | field just below Pc1 replaces superconductivity by 3D-AFM | 2 | Partially Supported | Minor | Medium |
| E-01 | boundary extrapolates to a QCP at the SC2 maximum | 3 | Unsupported | Critical | Medium |
| E-02 | phase diagram trends around Pc1 | 2 | Supported | none | Medium |
| E-03 | the A coefficient diverges near Pc2 | 2 | Contradicted | Minor | High |
| E-04 | gamma maximum and T-linear resistivity in the same region | 2 | Partially Supported | Minor | High |
| E-05 | earlier work ascribed the QCP to WMO | 2 | Partially Supported | Minor | High |
| E-06 | WMO competes with SC2 | 2 | Partially Supported | Minor | Medium |
| F-01 | b* fluctuation vector differs from the 3D-AFM vector | 1 | Partially Supported | Minor | High |
| F-02 | pressure suppresses FM and enhances AFM fluctuations | 2 | Partially Supported | Minor | Medium |
| F-03 | theory favours b* but not the 3D-AFM vector | 2 | Partially Supported | Minor | Medium |
| F-04 | b-axis spin polarisation disfavours SC2 | 2 | Partially Supported | Minor | Medium |
| F-05 | field-induced superconductivity for H along c above Pc | 2 | Supported | none | High |
| F-06 | metamagnetic field and easy axis under pressure | 1 | Supported | none | Medium |
| G-01 | HMO is the parent phase of the pairing fluctuations | 3 | Unsupported | Critical | Medium |
| G-02 | the findings significantly alter the picture | 3 | Unsupported | Major | Medium |
| G-03 | UTe2 has multiple candidate triplet phases | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., Phys. Rev. Lett. 134, 236501 (2025) | full_text | confirmed |
| C-002 | Vasina et al., arXiv:2603.29760 (2026) | full_text | confirmed |
| C-003 | Kinjo et al., Sci. Adv. 9, eadg2736 (2023) | full_text | confirmed |
| C-004 | Thomas et al., Sci. Adv. 6, eabc8709 (2020) | full_text | confirmed |
| C-005 | Braithwaite et al., Commun. Phys. 2, 147 (2019) | full_text | confirmed |
| C-006 | Knafo et al., Phys. Rev. B 104, L100409 (2021) | full_text | confirmed |
| C-007 | Knafo et al., Phys. Rev. X 15, 021075 (2025) | full_text | confirmed |
| C-008 | Aoki et al., J. Phys. Soc. Jpn. 90, 074705 (2021) | full_text | confirmed |
| C-009 | Li et al., J. Phys. Soc. Jpn. 90, 073703 (2021) | full_text | confirmed |
| C-010 | Vijayan Ambika et al., Phys. Rev. B 113, 014510 (2026) | full_text | corrected |
| C-011 | Hakuno et al., Phys. Rev. B 109, 104509 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Cited works were read as arXiv versions, by targeted passages, not the published versions.
- Values were read from figures; no raw data are available.
- The cell constants used for the molar volume are from recall; the conclusion of B-04 holds for any value within a factor of two.
- The extrapolation fits are this review's illustration, not a reconstruction of the authors' curve.
- Records of references without a finding were checked by identifier only.
