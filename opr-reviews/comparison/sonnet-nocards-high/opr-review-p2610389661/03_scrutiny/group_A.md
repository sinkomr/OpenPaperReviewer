# Group A: Samples and crystal structure under pressure

### A-01: sample characterisation and common batch

**Claim (verbatim).** "Phase purity was confirmed by powder x-ray diffraction, and the chemical composition was verified by energy-dispersive x-ray spectroscopy (SEM/EDX) and scanning transmission electron microscopy (STEM/EDX)23 ... All measurements reported here were performed on samples from the same synthesis batch." (Methods, p. 6)

**Internal evidence.** Asserted only. No XRD pattern, no EDX spectrum and no composition is given in the paper or SI; the synthesis uses a nominal Fe excess (1:2.05:3) and the stated product is BaFe2S3. Neutron work used ground crystals, transport and XES used single crystals; "same batch" does not make them the same stoichiometry.

**Literature.** Sample dependence is documented for this compound: ref 9 states the electronic properties depend on synthesis, and a later study found that high-quality BaFe2S3 samples did not become superconducting under pressure at all [C-008] (abstract read). Ref 23 (the authors' own paper) holds the characterisation but could not be opened.

**Alternatives.** Fe excess or vacancies shifting the pressure of the transitions; sample-to-sample variation between the neutron powder, XES crystals and the transport crystal. Nothing in the paper excludes these.

**Standard practice.** A measured composition (with uncertainty) and the batch's TN or ambient-pressure resistivity for each sample type (P-1, P-3, P-16). Optional: ambient-pressure checks on each loaded sample.

**Strongest reading.** The authors state the samples came from one growth batch and were characterised in ref 23.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 6 (no data shown); C-023
- **Would settle it:** the EDX composition and ambient-pressure TN or rho(T) of the crystals actually loaded in each cell.

### A-02: forbidden reflections present at 0.3 GPa, absent at 1.5 GPa

**Claim (verbatim).** "the presence of reflections violating the C-centering extinction conditions (h + k ̸= 2n) of the higher-symmetry Cmcm group confirms the low symmetry of the ambient-pressure phase [Fig. 1(a)]. Upon increasing pressure to 1.5 GPa, these specific reflections vanish completely [Fig. 1(b)]" (Results p. 2)

**Internal evidence.** Fig. 1a shows weak spots at odd H (K = 0) on several L rows at 0.3 GPa; Fig. 1b, the same plane, does not. Table S1 lists 731 independent reflections and R = 0.040 in Pb21m at 0.3 GPa, and Cmcm refinements with R = 0.035 at 1.5 GPa. The maps carry no intensity scale, so "vanish completely" cannot be quantified from the figure; Fig. 1b has a higher, uneven background.

**Literature.** Ref 24 refined ambient-pressure data at 4 K in Cmcm [C-003]; weak symmetry-breaking reflections could be missed by a neutron study. This is not a contradiction of the observation.

**Alternatives.** Multiple scattering or wavelength-harmonic contamination can produce forbidden spots; these would not vanish with a change of pressure at fixed geometry, so they are unlikely. Different crystal orientation or twinning between the two runs could alter apparent intensities; several crystals were co-loaded.

**Standard practice.** A reciprocal-space map plus refinement in both space groups and an intensity profile through a forbidden position (P-18, P-19). Done in part: maps and refinements, no line cut.

**Strongest reading.** At 15 K, symmetry-forbidden (for Cmcm) reflections are present at 0.3 GPa and not seen at 1.5 GPa.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: structural transition "near 1 GPa"

**Claim (verbatim).** "Our data reveal a clear structural phase transition near 1 GPa." (Results p. 2)

**Internal evidence.** Only two pressures, 0.3 and 1.5 GPa, bracket the change (Table S1); no pressure in between was measured, so neither the transition pressure nor its order can be determined. The claim and Fig. 1 support "a symmetry change between 0.3 and 1.5 GPa at 15 K". Fig. S1 shows no discontinuity at 1 GPa in Fe-Fe distances or bond-angle variance, which vary smoothly across the whole range.

**Literature.** Ref 24 refined ambient-pressure data at 4 K and 1.3 GPa both in Cmcm and states that "the Cmcm phase is very stable" [C-003]. The authors' ref 23 says the low-temperature ambient phase is Pb21m. Sample or temperature-cycle dependence is possible; the paper does not discuss the disagreement.

**Alternatives.** A temperature-driven Pb21m to Cmcm transition shifted by pressure (the transition may be a pressure-dependent T-P boundary rather than a 1 GPa transition at all temperatures); the paper measured only 15 K.

**Standard practice.** A pressure series with several points across the transition and a temperature scan at one pressure (P-22).

**Strongest reading.** Between 0.3 and 1.5 GPa at 15 K the diffraction symmetry changes from Pb21m to Cmcm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1 (no pressure between 0.3 and 1.5 GPa); C-003
- **Would settle it:** single-crystal diffraction at 0.5-1.3 GPa in steps and one temperature scan.

### A-04: Cmcm stable to 16.5 GPa

**Check.** Table S1 gives Cmcm refinements at 1.5, 5.5, 10, 12.5 and 16.5 GPa with R(F) of 0.035-0.074 and S close to 1, and a powder diffraction study at 300 K up to 13+ GPa found no definite transition [C-001]. The gap between 5.5 and 10 GPa, where magnetic order vanishes and superconductivity appears, is unsampled (the claim says "no further transitions observed", which is true of the points measured). Checklist P-22.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: coincidence with the anomaly of ref 24

**Claim (verbatim).** "First, the transition pressure (∼ 1 GPa) coincides remarkably well with the previously reported anomaly in the pressure dependence of the Néel temperature TN and a localized jump in the ordered magnetic moment24" (Results p. 2)

**Internal evidence.** The paper's own neutron data begin at 2 GPa, so the "coincidence" compares an interpolated structural pressure (somewhere in 0.3-1.5 GPa) with ref 24's 0.95 GPa. The paper's refined moment at 2 GPa (1.4(2) mu_B) and the plotted 0 GPa point (1.3) show no jump.

**Literature.** Ref 24 does report TN rising from 105-112 K to 164 K at 0.95 GPa with the moment jumping to 1.24(5) mu_B, then decreasing with pressure [C-003]. A neutron and muon study from 2018, listed only in the SI reference list, found a gradual TN increase to 2.6 GPa and no change in the ordered moment, saying the dramatic enhancement at 0.95 GPa was not reproduced [C-004]. A local-probe Mossbauer study found TN rising continuously to 185 K at 7.5 GPa [C-006].

**Alternatives.** Sample dependence of the ref-24 anomaly; chance coincidence given the wide bracket.

**Standard practice.** To tie a structural to a magnetic transition, measure both on the same sample (P-13). Not done.

**Strongest reading.** Ref 24 reported an anomaly at 0.95 GPa that falls inside the 0.3-1.5 GPa bracket of the structural change; its reproducibility is contested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Would settle it:** diffraction and magnetic order measured on one sample through 0.3-1.5 GPa.

### A-06: straightening and increased symmetry

**Check.** The symmetry increase follows from Pb21m to Cmcm. Fig. S1a shows the FeS4 bond-angle variance falling from about 8.8 deg^2 (0.3 GPa) to about 6.6 (1.5), 3.7 (5.5), 2.2 (10) and about 0.5 (12.5-16.5), and Fig. S1b shows shorter Fe-Fe leg and rung distances. These changes are smooth and extend to 16 GPa, so they are not specific to the 1 GPa transition, but they support the descriptive statement. Checklist P-18.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: structural basis for reinforced magnetic correlations

**Claim (verbatim).** "The transition to the Cmcm phase thus provides a natural structural basis for the reinforcement of magnetic correlations observed in this pressure range, as the straightening of the Fe-S-Fe angle enhances superexchange interactions" (Results p. 2)

**Internal evidence.** Asserted. No exchange coupling, no angle-resolved analysis and no measured magnetic reinforcement are in the paper; the neutron data start above the relevant pressure. Fig. S1 shows bond-angle variance and Fe-Fe distances, not the Fe-S-Fe angle that the argument uses.

**Literature.** The reinforcement it explains is ref 24's jump at 0.95 GPa [C-003], contested by [C-004], which found a gradual change and attributed the magnetism to sensitive Fe-S bond geometry in calculations. Mossbauer data show TN rising continuously to 7.5 GPa [C-006], consistent with a smooth rather than step-like origin.

**Alternatives.** Smooth pressure-driven increase of the exchange (shrinking Fe-Fe distances, as in Fig. S1b) without any role for the symmetry change.

**Standard practice.** A calculation or fit of the exchange parameters across the transition (P-8). None.

**Strongest reading.** Shorter bonds and more regular tetrahedra plausibly raise the exchange; no evidence ties this to the transition.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 2 (no calculation or measurement of J); C-004
- **Would settle it:** DFT or spin-wave fit of J(P) from the refined structures plus magnetic data at 0.3-1.5 GPa.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02 (structure for later claims), A-03
- Registry changes made in this phase: none
