# Group F: Citations imported from the literature, background and significance

### F-01: Earlier (-201) films have nearly composition-independent κ of about 4 ± 1 W m⁻¹ K⁻¹ up to 50% Al

**Check.** Ref [28] (C-002): the record matches (Crossref and OpenAlex); no abstract was available, so its content was not read. Ref [29] (C-003): no record with the printed title could be found in Crossref or OpenAlex, and the printed reference has "A. Et." for authors and no volume or pages, so nothing about it was checked. Fig. 4a plots [28] at x = 0, 0.10 and 0.20 only, at about 3.5-4.2 W m⁻¹ K⁻¹ (± 0.3), consistent with "about 4 ± 1" up to x = 0.2 but not showing 50%. The claim about homoepitaxial growth on (-201) substrates [29] is not checkable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4a; C-002; C-003
- **Would settle it:** The full texts of [28] and [29].
- **Summary:** Neither source's content could be reached; Fig. 4a agrees up to x = 0.2.

### F-02: For (010), phase separation seen above x = 0.2

**Check.** Ref [26] (C-010, abstract read): STEM finds γ-phase inclusions between nucleating β islands at 500-600 °C growth temperature in undoped MBE (Al,Ga)2O3, and the γ-layer thickness is most strongly correlated with growth temperature. The abstract names no Al fraction at which phase separation begins. Ref [34] (C-005) gives a phase-stability limit below about 18% at 600 °C. The paper's own films at x = 0.206 are single-phase by XRD at 700-750 °C, which shows the threshold is not fixed at x = 0.2 but depends on growth conditions. "Above x = 0.2" as a fixed threshold for (010) is not in the abstracts; the body of [26] was not read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010; C-005
- **Would settle it:** The text of [26] on the composition dependence.
- **Summary:** Abstracts show a growth-temperature dependence, not a fixed x = 0.2 threshold.

### F-03: Hot-spot formation in sub-10 nm 2DEG channels from inelastic electron-phonon scattering

**Check.** Ref [27] (C-014, abstract read) measures the cooling length of hot electrons in a GaAs-based 2DEG at 1.8-5 K in a 60 μm channel and derives an inelastic time (360 → 180 ps) consistent with acoustic-phonon scattering. The physics (electron energy relaxation to phonons) is the same; the system (GaAs, cryogenic, 60 μm), the dimension (sub-10 nm) and the material ((AlGa)2O3/Ga2O3) differ from the sentence. The paper cites it only for background.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-014
- **Would settle it:** A source on self-heating in Ga2O3 MODFETs at room temperature (ref [30] is one).
- **Summary:** [27] studies a GaAs 2DEG at 1.8-5 K; the mechanism is the same, the system is not.

### F-04: Standard atomic masses taken from ref [40]

**Check.** The two values (Ga 69.723 u, Al 26.9815385 u) are the standard atomic weights as I recall them (not opened here: recollection). Ref [40] (C-012, abstract read) is a derivation of precision for least-squares thermoreflectance fits; it is not a source for atomic masses, though it is cited for the Monte Carlo method on p. 6. A mis-citation, with no effect on any value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-012
- **Would settle it:** Citing an atomic-weight table.
- **Summary:** Values are standard; the cited source is a thermoreflectance uncertainty paper.

### F-05: The findings are an important step towards device design

**Check.** The paper gives κ(x = 0.137, 0.206), two lower bounds at low x, and G(x), for films 82-130 nm thick on semi-insulating Fe-doped substrates, cross-plane only. These are useful inputs for thermal models of MODFETs; the barrier layers of real devices are not described in the paper, no thickness dependence is measured and the thermal consequences are not simulated here (the TCAD in ref [30] is cited for the 12% temperature-rise figure, which was not checked). "Important step" is a judgement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 10
- **Would settle it:** κ in films of device-relevant thickness and a device simulation using the paper's values.
- **Summary:** The data are device-relevant inputs; the step to device design is not shown.

### F-06: (Al,Ga)2O3/β-Ga2O3 transistors are an emerging candidate

**Check.** A background statement in the first sentence of the abstract, standard in the field; refs [14]-[16] were not opened (not checked in Phase 1), so this rests on general knowledge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Standard background, not checked against its references.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
