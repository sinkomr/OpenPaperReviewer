# Group E: Interpretation and mechanism

Re-read: Sec. IV pp. 5-6, Figs. 5-7, Fig. 2b; reference deep-dives for refs 38, 39, 43, 49, 70 (04_references/).

### E-01: Normal-field pattern shows several Josephson channels

**Claim (verbatim).** "Qualitatively different Ic(B) suppression pattern in normal magnetic field should be connected with non-trivial distribution of the Josephson current within the junction plane: if there are several Josephson channels between the niobium leads, normal magnetic field induces a phase shift between them, producing squid-like Ic(B) suppression pattern24,25." (Sec. IV, p. 5)

**Internal evidence.** The strongest evidence for a non-uniform current distribution is one the paper does not state: for a uniform junction of width W = 10 µm and length L = 2 µm, the perpendicular-field Fraunhofer period is Φ0/(W L) ≈ 0.1 mT, and flux focusing by the leads makes it smaller. The measured normal-field Ic(B) instead persists to about ±0.5 T, more than 1000 times that scale. So the supercurrent cannot be spread uniformly over the lead width; it must flow through paths a few nm wide or be carried by something whose interference area is tiny. This part of the claim is well supported by Fig. 5a. The specific picture of "several channels" giving a "squid-like" pattern is less secure: (i) the oscillation period is uncertain (C-01); (ii) with N channels spread over the 10 µm width the pattern would be dominated by the largest separations and scramble at sub-mT fields, so a regular 0.09 T period requires the supercurrent to be confined to a strip of order 10 nm, i.e. essentially two or a few adjacent channels; (iii) the envelope (decay by ±0.5 T) gives the width of each channel as roughly Φ0/(0.5 T × 2 µm) ≈ 2 nm.

**Literature.** Ref 24 [C-012] (abstract read) found supercurrents confined to the one-dimensional edges of quantum spin Hall wells and measured edge-channel widths of 180-408 nm from the interference; ref 25 was not opened. In that work the two channels sit at known positions, the device edges; here no such independent knowledge of channel positions exists.

**Alternatives.** Supercurrent through one or two point-like contacts where the pressed flake touches the Nb (filamentary contact), or along a step or crack on the flake face. These give the same narrow-channel phenomenology and are not excluded (P-14).

**Standard practice.** Show where the current flows: dependence on junction width, several junctions on one flake, or local imaging (P-14).

**Strongest reading.** In the normal orientation the supercurrent is carried by one or a few paths of nm-scale width, interfering over an area of order 10^-10 cm²; the channels' nature and number are not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-11, C-01
- **Basis:** paper: Fig. 5a, Fig. 6, Sec. III (10 µm lead width, 2 µm gap); C-012
- **Would settle it:** Ic(B) for several junctions of different widths on the same flake, showing whether Ic and the pattern scale with width.

### E-02: 2D Weyl surface states cannot produce the in-plane non-uniformity

**Check.** A uniform two-dimensional surface layer would carry current uniformly across the contact width and give a Fraunhofer pattern of sub-mT period in perpendicular field, so the observed pattern does require something beyond uniform surface states. The reasoning holds as a statement about uniform 2D states; it does not consider non-uniform contact of 2D states (see E-01 alternatives).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Chiral states along domain walls carry supercurrent over large distances

**Claim (verbatim).** "One-dimensional chiral edge states emerge along the domain walls40–43, they can transfer supercurrent38,39 over large distances due to the topological protection." (Sec. IV, p. 6)

**Internal evidence.** None for Ti2MnAl; this is imported.

**Literature.** Ref 43 [C-002]: in the non-collinear AFM Weyl semimetals Mn3Sn/Ge, domain walls act as internal surfaces hosting Fermi-arc states (two-dimensional states on the wall), with walls estimated at about 110 nm wide; supports in part (different material and different kind of state). Ref 39 [C-004]: chiral edge modes at the sample boundaries of a gapped chiral kagome antiferromagnet with high Chern number, producing a Josephson diode effect and anomalous Fraunhofer patterns; no domain walls; supports in part. Ref 38 [C-003]: superconductivity concentrated at altermagnetic domain walls with triplet hotspots; not chiral edge states, not long-range supercurrent; supports in part. Ref 40 (arXiv:2603.22568, record only) and refs 41, 42 were not opened. No opened source treats Ti2MnAl, a collinear compensated ferrimagnet whose Weyl points are 14 meV from the Fermi level [C-001], i.e. a semimetal, not a gapped Chern insulator in which 1D chiral modes would be the only low-energy states.

**Alternatives.** Not applicable to an imported claim, except that in a gapless bulk any wall-bound state coexists with bulk carriers.

**Strongest reading.** Theory for other materials predicts topological states at AFM domain walls and supercurrent carried by chiral edge modes; their existence along Ti2MnAl domain walls is not shown or cited.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003; C-004
- **Would settle it:** A calculation of domain-wall bound states for Ti2MnAl, or a citation that provides one.

### E-04: No phase shift in parallel field, hence Fraunhofer

**Claim (verbatim).** "Since these Josephson channels are within the Nb-Ti2MnAl-Nb plane, no phase shift could be expected in parallel fields, so the Ic(B) suppression pattern is of Fraunhofer type in Fig. 5 (b)." (Sec. IV, p. 6)

**Internal evidence.** Coplanar channels see no relative phase in an in-plane field, which is correct. But each channel then sees only the flux through its own nm-scale cross-section; by ref 63 [C-009] such narrow channels give a monotonic decay, not Fraunhofer lobes (B-10). The pattern's form in Fig. 5b is itself only "Fraunhofer-like" after smoothing (B-10). The in-plane direction relative to the walls is not stated.

**Strongest reading.** Coplanar channels predict no inter-channel interference in an in-plane field, consistent with the absence of large oscillations in Fig. 5b.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-10
- **Basis:** paper: Fig. 5b; C-009
- **Would settle it:** A model calculation of Ic(B) for the proposed channel geometry in both in-plane directions, compared with the raw data.

### E-05: Ic minimum at zero normal field from 0/π competition

**Claim (verbatim).** "In this case, the critical current minimum at zero applied field and its initial increase at finite normal fields in Fig. 6 could reflect the competition between the 0- and π- contributions73." (Sec. IV, p. 6)

**Internal evidence.** In Fig. 6 (blue) Ic at B = 0 is a local maximum (1.0 by normalization), flanked by minima of about 0.7 and 0.62 at about -0.04 and +0.07 T; the smoothed curve in Fig. 5a likewise peaks at about 52 µA at zero between dips of about 35 µA. The global maxima are at about ±0.17 T (1.12-1.15). So the "initial" change from zero is a decrease, and zero field is not a minimum of the plotted curve. The feature also depends on the unstated smoothing.

**Strongest reading.** In normal field the smoothed Ic has its largest values at about ±0.17 T, above the zero-field value.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 (blue curve near B = 0); Fig. 5a
- **Would settle it:** The raw data near B = 0 with fine field steps and error bars.

### E-06: Domain-wall dynamics cause the aperiodic variations

**Claim (verbatim).** "The domain walls dinamics71 could noticeably contribute to aperiodic variations presented in Fig. 5, similarly to stochastic variations of Ic(B) in Refs.60–62 for SFS junctions with multi domain barriers." (Sec. IV, p. 6)

**Internal evidence.** Stated as a possibility; untested. Domain-wall motion is history-dependent and would show up as differences between up and down sweeps and between cooldowns, which conflicts with the claim that the values are "perfectly stable" and "controlled by the external magnetic field" (B-07, B-08) unless the walls move reproducibly. No sweep-direction data are shown.

**Strongest reading.** A hypothesis.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-06, B-08
- **Basis:** paper: Fig. 5; Sec. III p. 4
- **Would settle it:** Ic(B) swept up and down and after field cycling beyond the magnetization's hysteresis range.

### E-07: Josephson current carried by chiral states along domain walls

**Claim (verbatim).** "From this anisotropy, long-range supercurrent and fast aperiodic fluctuations in Ic(B) we conclude that Josephson current is transferred by the chiral surface states, which emerge along the domain walls in topological compensated ferrimagnet Ti2MnAl." (Abstract; title; Conclusion)

**Internal evidence.** The three named lines of evidence:
1. *Anisotropy:* Ic(B) shapes differ (B-09 Supported). The normal-field data do show nm-scale current paths (E-01), which is the paper's strongest finding; but they do not identify the paths as domain walls rather than contact filaments (E-01 alternatives), and the regular 0.09 T period sits uneasily with randomly distributed walls (C-05).
2. *Long-range supercurrent:* a supercurrent exists (B-01), but its effective length is not shown to be 2 µm (eIcRn ≈ 1.5 mV is short-junction-like) and the argument against bulk supercurrent is unsupported (D-04).
3. *Fast aperiodic fluctuations:* observed (B-06), but their reproducibility is asserted (B-07), and undersampling or lead vortices are not excluded (B-08, D-03).
No measurement connects the transport to magnetic domains: there is no domain imaging, no magnetic characterization of the device flake or at transport temperatures (Fig. 2 is at 80-150 K on mg-scale flakes), no field-history or field-training dependence of Ic(B) that could tie it to domain configurations, no temperature dependence of the pattern, no second device and no control device (P-4, P-11, P-18). The topological character of Ti2MnAl is a prediction [C-001], not measured here or elsewhere in the opened sources (P-15). Chiral states along Ti2MnAl domain walls are not established theoretically in the opened sources (E-03). The diode-type nonreciprocity that ref 39 [C-004] predicts for chiral edge-state junctions is not looked for; the paper says critical currents are symmetric.

**Literature.** As E-03; refs 70 [C-006] and 49 [C-005] do not supply the domain-size or domain-wall evidence they are cited for (C-05, A-04).

**Alternatives.** Supercurrent through a few filamentary contacts between the pressed flake and the Nb, interfering in normal field, with irregular structure from lead vortices or undersampling: this ordinary picture accounts for all three observations and is not excluded by anything in the paper.

**Standard practice.** For a tier-3 claim, independent lines of evidence that the channels are domain walls (domain imaging, controlled domain reconfiguration changing Ic(B) reproducibly, length and width series, control devices) (P-6).

**Strongest reading.** In a pressed Nb-Ti2MnAl-Nb junction the supercurrent flows through one or a few nm-scale paths near the contacted face; their origin is undetermined.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Depends on:** B-01, B-06, B-09, C-03, C-05, D-04, E-01, E-03, E-08
- **Basis:** paper: Fig. 2 (80-150 K, mg flakes), Fig. 5, Fig. 6, Sec. IV; C-001; C-004; C-006
- **Would settle it:** A reproducible change of Ic(B) when the domain configuration of the device flake is deliberately reset (field training beyond the magnetization's hysteresis range), together with domain imaging of the contacted face.

### E-08: Magnetization supports the domain-wall conclusion

**Claim (verbatim).** "The conclusion on the domain walls is supported by magnetization data for small Ti2MnAl flakes." (Abstract)

**Internal evidence.** The magnetization flakes weigh 4.55 and 5.81 mg (Fig. 2); a device flake of about 100 µm × 100 µm × 2 µm weighs of order 0.1 µg (taking a density near 5 g/cm³), some 10^4-10^5 times less, so "small flakes" are not the device flake. The data are at 80-150 K; transport at 0.03-1.4 K. The domain-wall reading of the loop is itself unsupported (A-04). At most, the magnetization makes a multidomain state in bulk flakes plausible at 80-150 K. It says nothing about domain walls in the junction region, their spacing or their orientation relative to the leads.

**Strongest reading.** Magnetization of mg-scale flakes at 80-150 K shows a small inverted loop that is compatible with, but does not establish, a multidomain compensated state.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-03, A-04
- **Basis:** paper: Fig. 2; Sec. II; C-005
- **Would settle it:** Magnetic characterization at the transport temperature on the device flake itself.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07 (F-04)
- Registry changes made in this phase: none
