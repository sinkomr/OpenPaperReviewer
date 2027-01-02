# Review of "Gate-tunable anisotropic Josephson diode effect in topological Dirac semimetal Cd3As2 nanowires"

| | |
|---|---|
| Paper | arXiv:2603.09676v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2603.09676v1) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a diode effect (unequal switching currents in the two bias directions) in Nb/Pd-contacted Cd3As2 nanowire junctions, its dependence on gate, field direction, temperature and length, and an interpretation in terms of topological surface states. The basic observations hold: a field-induced diode effect, tunable by gate, controlled mainly by the field component perpendicular to the wire in the substrate plane, and seen in three devices. The interpretation does not hold. Several statements that carry it disagree with the paper's own figures (the fitted bulk channel does not dominate up to 2 K, Q does not peak near 11 V, ΔIc has no peak near 1.3 K), the model described as including finite momentum, harmonics and two channels is not presented, and no measurement separates surface from bulk contributions or tests topological superconductivity.

**In plain language.** The devices let current flow more easily without resistance in one direction than the other, and this can be adjusted with a voltage and a magnetic field. That part is well shown. The paper's explanation, that special surface states of the material cause it, is not demonstrated, and some of its statements do not match its own graphs.

## 2. What the paper establishes

- A diode effect with rectification, reversing with field sign, in device A (A-02, A-03), seen also in devices B and C (A-01).
- Gate and field-direction dependence (A-04); ΔIc vanishes as the supercurrent is depleted (B-09); inner lobes of opposite sign (B-03) and an exchange of extrema at low gate (A-06), both at a few nA.
- The response to an in-plane field follows mainly the component perpendicular to the wire (C-01, C-02, C-03). Projecting the measured perpendicular-field curve reproduces the rotation of the angular maximum (C-04). This is a good, simple check.
- The supercurrent is suppressed faster by the in-plane than the out-of-plane perpendicular field at low field (C-06).
- Ic(T) of device B is described by a sum of two channels with different gap scales (D-02, D-03), as a parametrization.
- The 500 nm device has the larger Q at the three gate points shown (D-10).
- Methods done well: sweeps from zero current, so that switching currents are compared with switching currents; square-wave rectification; vector-field measurements; gate maps for several devices.

## 3. Main problems

### 3.1 Critical

#### I-1: The model that is described is not in the paper (C-05)

The introduction describes a microscopic model with finite-momentum pairing, multi-harmonic current-phase relation and surface-bulk interference that captures gate and angle dependences; the abstract and conclusion call it comprehensive. Neither the main text nor the supplement contains its equations, parameters or output. The only diode calculation is the angular remapping of measured data (Figs. 3h-l, 4f). Resolution: give the model and its predictions.

#### I-2: Surface and bulk contributions and topological superconductivity are not demonstrated (D-08, E-01, E-02)

The separation rests on a two-channel fit of Ic(T), with channel names assigned, no uncertainties, no stated procedure and no comparison with other forms; it says nothing by itself about each channel's share of the diode effect. The temperature anomaly is a local rise of Q from 3.5 % to 4.8 % in one device without error bars. No signature specific to topological superconductivity is measured. Finite pair momentum from Meissner screening currents in superconducting leads gives a diode effect without spin-orbit coupling or surface states [C-003], and an order-of-magnitude estimate puts it at the field scale seen here (B-04; about 5 rad at 15 mT for an assumed penetration depth of 140 nm, smaller by a few for the 100 nm film), whereas a Zeeman shift alone, with the bulk Landau-level g = 37 and vF = 9.79e5 m/s, gives about 0.08 rad. Resolution: channel-resolved data, a model that discriminates, and a topology-specific test or non-topological control.

### 3.2 Major

#### I-3: Text and figures disagree (B-08, D-04)

- Fig. 2f has |Q| largest near 6 V (about 22 % and 29 %), not near 11 V.
- Fig. 5a has the bulk curve above the surface curve only below about 0.35 K, and bulk Tc = 1.65 K, against "bulk channel dominates for T up to about 2 K". The "crossover" is therefore not at 1.3 K.

A smaller case of the same kind: Fig. 5b shows no maximum of ΔIc near 1.3 K, only a shoulder from 0.8 to 1.2 K (D-06, Minor). Resolution: correct the statements or the figures.

#### I-4: The Dirac point is not located (A-05, E-04)

Rn of device A is flat from 5 to 30 V and rises at low gate (Fig. 2a), while Ic peaks near 11 V. Fig. 5d uses Vg - Vd without defining Vd; its values match Figs. 2f and S2f only if Vd is about 10 V (an inference), and even then Fig. 2f has a larger Q at 6 V. The preprint of reference [30] finds a Dirac point near -1.5 V and an Ic maximum near 4 V in its long junction, and heavy electron doping by Nb contacts [C-001]. The claim that the efficiency peaks at the Dirac point, and that this is where surface states dominate, is therefore contradicted by Fig. 2f or unsupported.

Resolution: Rn(Vg) through neutrality for each device.

#### I-5: Mechanism assignments without a test (B-04, B-10, D-05, D-09)

Lobe sizes are assigned to surface and bulk states with field scales of 15 and 5 mT that come from no fit; gate trends, the high-temperature tail and the Q(T) bump are attributed to surface states or topological protection without a measurement that separates these from screening currents, transparency or doping. Resolution: as in section 8.

#### I-6: What the conclusion can claim (E-03)

The temperature and length "enhancement" amounts to a small Q(T) bump and one shorter device with larger Q (beyond the error bars of Fig. 5d). The surface-bulk interplay behind them is not shown.

## 4. Minor and cosmetic points

- B-02: [30] reports an Ic dome broadly as cited, in its preprint; [27] was not read. D-01: [30] argues for ballistic surface transport, but the quoted 600-1000 nm mean free path is not in its preprint (about 467 nm, normal-state estimate), and Ic(T) does not itself show the regime. D-12: one device per length does not establish a harmonic origin.
- B-05: the field of maximum ΔIc is not constant above 11 V in device A. B-06: tuning of spin-orbit coupling is not shown. B-07: ΔIc has a broad noisy plateau, not a pronounced peak at 11 V.
- C-07: the out-of-plane ΔIc reads about +8 nA near zero field (Fig. 4b). C-08: attribution to anisotropic spin-orbit coupling or g-factor is untested.
- D-02, D-03, D-07, D-11: see appendix A. E-06: proportion of prior reports not established; a Cd3As2 SQUID diode study [C-009] is not cited.
- No switching-current statistics, error bars on ΔIc or on Q(Vg) and Q(T) (Fig. 5d has undefined ones), data statement or description of the measurement circuit.
- Fig. S4 caption assigns lengths to devices A-E differently from the panels. Fig. S1a axis is labelled µA for nA-scale currents. Reference [33] repeats [9] with page 277 instead of 1228. The author list of [31] does not match the record for its title. "see SI for details" of the fit leads to a table only.
- Table 1: Rn of the two channels in parallel is 713 Ω against about 850 Ω in Fig. S2a; N = 4 with D = 0.9999 corresponds to 3.2 kΩ, not 3.6 kΩ, for spin-degenerate modes.

## 6. References

[30] supports a surface-carried long-junction supercurrent and an Ic dome, but its preprint gives a smaller mean free path, attributes the dome to bulk-surface dephasing and gives vF only as a range. It also argues that its 1 µm junction is ballistic for surface states. [9] gives the sin(πB/Bd) form near Tc in NiTe2 and names screening currents as a possible source. [27] could not be read. [14] offers a screening-current mechanism (it carries a correction notice, not read). [15] supports a multi-factor dependence of the diode effect. [29] supports high mobility.

## 7. Methods

Switching measurement: sound design, no statistics. Field symmetry: good for device A, offsets or noise of several nA elsewhere. Gate reference: Dirac point not identified. Ic(T) fit: follows the data, undocumented and without uncertainties. Modelling: a useful projection check, no microscopic model. Samples: three devices in the figures, one per length; no data statement.

## 8. What would settle the open questions

Items 1-3 are the smallest set for the Critical findings.

1. Publish the model with equations, parameters and predictions for ΔIc(B, angle, Vg, T).
2. Channel-resolved evidence (gate or flux dependence of the two channels) with fit uncertainties and one-channel and screening-current alternatives.
3. A topology-specific measurement, or a non-topological control junction with the same leads.
4. Rn(Vg) through the neutrality point and a stated Vd for each device.
5. Switching-current histograms, defined error bars on ΔIc and Q, repeated field sweeps with offset calibration.
6. Several devices per length, and different lead thickness or geometry to test screening currents.
7. Correct the text-figure disagreements of I-3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: We observe a pronounced gate-tunable and highly anisotropic diode response… | established |
| C-04: we capture the angular dependence of the diode effect | established (as a one-component projection of measured data) |
| C-05: We develop a phenomenological microscopic model incorporating finite-momentum pairing, multi-harmonic… | not established |
| D-08: anomalies in the temperature dependence of the diode efficiency reveal… | not established |
| E-01: through temperature-dependent measurements, disentangle the respective contributions from bulk and… | not established |
| E-02: highlighting the Josephson diode effect as a sensitive probe of… | not established |
| E-03: Our results reveal a pronounced enhancement of the JDE in… | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In this work, we present measurements of three different devices,… | 1 | Supported | none | High |
| A-02 | a clear asymmetry is observed between the critical currents | 1 | Supported | none | High |
| A-03 | obeying an anti-symmetric dependence of the applied magnetic field. | 1 | Supported | none | High |
| A-04 | We observe a pronounced gate-tunable and highly anisotropic diode response… | 2 | Supported | none | High |
| A-05 | The diode efficiency reaches a maximum near the Dirac point | 2 | Contradicted | Major | Medium |
| A-06 | we observe a gate-dependent sign reversal of the diode effect | 2 | Supported | none | Medium |
| B-01 | For positive gate voltages, the critical current Ic increases rapidly… | 1 | Supported | none | High |
| B-02 | A maximum in Ic near the Dirac point has been… | 1 | Partially Supported | Minor | Medium |
| B-03 | the sign of ∆Ic reverses multiple times as the field… | 2 | Supported | none | Medium |
| B-04 | This suggests that the larger lobe in ∆Ic belongs to… | 2 | Unsupported | Major | Medium |
| B-05 | It remains nearly constant as Vg increases beyond the gate… | 1 | Partially Supported | Minor | Medium |
| B-06 | This suggests that while tuning the Fermi level, the properties… | 2 | Unsupported | Minor | Medium |
| B-07 | Both quantities exhibit a pronounced maximum near 11 V | 1 | Partially Supported | Minor | Medium |
| B-08 | Both quantities exhibit a pronounced maximum near 11 V | 1 | Contradicted | Major | High |
| B-09 | and fall to zero at lower gate voltages. | 1 | Supported | none | High |
| B-10 | These distinctive trends are directly connected to the evolution of… | 2 | Unsupported | Major | Medium |
| C-01 | the ∆Ic under a parallel field is practically negligible compared… | 1 | Supported | none | High |
| C-02 | In general, the JDE has a mirror symmetry and a… | 1 | Supported | none | Medium |
| C-03 | When the magnitude Br is increased, the maximum ∆Ic is… | 1 | Supported | none | High |
| C-04 | we capture the angular dependence of the diode effect | 2 | Supported | none | High |
| C-05 | We develop a phenomenological microscopic model incorporating finite-momentum pairing, multi-harmonic… | 2 | Unsupported | Critical | High |
| C-06 | exhibits a more rapid decrease up to approximately 15 mT | 1 | Supported | none | High |
| C-07 | oscillate around zero in both directions | 1 | Partially Supported | Minor | Medium |
| C-08 | Given the wire’s nearly square cross-section, we attribute these features… | 2 | Unsupported | Minor | Medium |
| D-01 | this behavior is consistent with a ballistic junction regime. | 2 | Partially Supported | Minor | Medium |
| D-02 | a kink emerges in Ic (T ), suggesting a two-channel… | 2 | Partially Supported | Minor | Medium |
| D-03 | We obtain ξsbulk ≈ 300 nm and ξssurf ≈ 330… | 1 | Partially Supported | Minor | Medium |
| D-04 | The fit reveals that the bulk channel (blue solid line… | 2 | Contradicted | Major | High |
| D-05 | the surface channel persists to higher temperatures, consistent with topological… | 2 | Partially Supported | Major | Medium |
| D-06 | we observe a pronounced enhancement in both ∆Ic and the… | 2 | Contradicted | Minor | High |
| D-07 | exhibits an anomalous enhancement at elevated temperatures around 1.2 K | 2 | Partially Supported | Minor | Medium |
| D-08 | anomalies in the temperature dependence of the diode efficiency reveal… | 2 | Unsupported | Critical | Medium |
| D-09 | This suggests that as surface states begin to dominate, they… | 2 | Unsupported | Major | Medium |
| D-10 | the shortest junction (L = 500 nm) exhibits an overall… | 1 | Supported | none | Medium |
| D-11 | the 600 nm and 800 nm junctions display very similar… | 1 | Partially Supported | Minor | Medium |
| D-12 | This behavior highlights the importance of higher-harmonic contributions in the… | 2 | Unsupported | Minor | Medium |
| E-01 | through temperature-dependent measurements, disentangle the respective contributions from bulk and… | 2 | Unsupported | Critical | Medium |
| E-02 | highlighting the Josephson diode effect as a sensitive probe of… | 3 | Unsupported | Critical | High |
| E-03 | Our results reveal a pronounced enhancement of the JDE in… | 2 | Partially Supported | Major | Medium |
| E-04 | the gate and temperature ranges where the JDE is maximized… | 2 | Unsupported | Major | High |
| E-05 | Cd3 As2 is a type-I Dirac semimetal with ultrahigh mobility… | 1 | Supported | none | Low |
| E-06 | To date, the Josephson diode effect in topological materials has… | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C.-Z. Li, doi:10.1103/PhysRevB.97.115446 | full_text | confirmed |
| C-002 | B. Pal et al., doi:10.1038/s41567-022-01699-5 | full_text | confirmed |
| C-003 | M. Davydova, doi:10.1126/sciadv.abo0309 | full_text | confirmed |
| C-004 | B. Lu, doi:10.1103/PhysRevLett.131.096001 | full_text | confirmed |
| C-005 | J. Cao et al., doi:10.1038/ncomms8779 | full_text | confirmed |
| C-006 | S. Jeon et al., doi:10.1038/nmat4023 | full_text | confirmed |
| C-007 | M. N. Ali et al., doi:10.1021/ic403163d | full_text | confirmed |
| C-008 | C.-Z. Li, doi:10.1103/PhysRevLett.126.027001 | metadata | unverified |
| C-009 | W. Yu, arXiv:2406.03598 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened for the sources read; findings that rest on [30] use its preprint.
- Reference [27] could not be read. The correction to [14] was not read.
- Reference [27] is the one outside source left unverified; B-02 cites it through the paper, and no verdict of Contradicted or severity of Critical rests on it.
- Core-card benchmark sources were not cited as findings and were not separately verified.
- Values read from plots carry the reading uncertainties given in 00_extraction.md. No raw data are available.
- The estimate for screening currents is an order of magnitude; λ and the effective geometry are assumed.
