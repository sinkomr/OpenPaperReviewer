# Group D: Spin or orbital origin (detector and underlayer dependence)

### D-01: ΔV is suppressed with Ni81Fe19

**Check.** Fig. 5d reads, for Ti/Ni81Fe19 against Ti/Ni, 0.26 ± 0.03 against 0.69 µV at 10 mA and 0.37 ± 0.03 against 1.09 µV at 12 mA, so the NiFe signal is 0.38 ± 0.05 and 0.34 ± 0.05 of the Ni signal: a reduction by a factor of about 2.7 to 2.9. Fig. 5c shows the NiFe step at 10 mA (≈ 0.27 µV), consistent with the 0.26 µV of Fig. 5d. The reduction is clear but modest; each type is one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5d shows the NiFe signal at 0.34 to 0.38 of the Ni signal.

### D-02: Spin Nernst ΔV expected larger with Ni81Fe19

**Claim (verbatim).** "Thus, ∆V arising from the spin Nernst effect is expected to be larger in the Ti/Ni81Fe19 device than in the Ti/Ni device." (p. 5)

**Internal evidence.** The argument uses Eq. (1) with literature values: comparable spin diffusion lengths of Ni and Ni81Fe19 (refs 51, 52), a larger spin polarization of NiFe (ref. 53) and "a lower conductivity". No P, λ or σ of the sputtered 8 nm films is reported; Eq. (1) has no interface resistance, spin memory loss or conversion efficiency term.

**Literature.** Bose et al. [C-005] used Ni detectors with Joule heating on Pt in the same scheme; I could not locate Eq. (1) in their arXiv preprint (earlier version, different title), so its form is unchecked. Refs 51 to 53 were not opened.

**Alternatives.** The expected ordering depends on interface transparency and on the actual P, λ and σ of the 8 nm films; the parameters of thin sputtered films can differ from the literature values the paper uses (not checked in a source in this run). Either could reverse the expected sign of the change.

**Standard practice.** Measured σ of the two films, and ideally a reference spin-injection device with the same detectors (P-26). Neither is shown.

**Strongest reading.** In a spin-current model with transparent interfaces and literature P, λ and σ, the spin-Nernst signal would not drop when Ni is replaced by NiFe; the films' own parameters are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Eq. (1); C-005
- **Would settle it:** the measured resistivity, spin polarization and spin diffusion length of the Ni and NiFe films used, or a spin-Hall reference signal (for example from Pt) with both detectors.
- **Summary:** the direction rests on literature parameters and a model without interface terms.

### D-03: The spin Nernst effect is not the dominant origin

**Claim (verbatim).** "This detector dependence therefore indicates that the spin Nernst effect is not the dominant origin of the observed signal." (p. 5)

**Internal evidence.** D-01 and D-02, plus the Cr/Ni argument of D-07 and D-08. The paper itself states that extrinsic spin Nernst and interface contributions "cannot be fully assessed" (p. 7).

**Literature.** Ref. 30 [C-001] and ref. 35 [C-004] support a small intrinsic spin Hall conductivity for Ti, so an intrinsic spin Nernst source is small (A-05). Extrinsic and interface sources are not covered by either.

**Alternatives.** An extrinsic spin Nernst effect in Ti (not calculated), or spin currents generated at the interface, with spin detection that is weaker in NiFe for reasons not in Eq. (1).

**Standard practice.** An independent spin-Hall reference (P-26).

**Strongest reading.** An intrinsic spin Nernst origin in Ti is disfavoured by the calculated conductivity and by the NiFe ordering under a transparent-interface model; extrinsic and interface sources are not excluded, as the paper states.

- **Headline:** no (the abstract's attribution is carried by F-02)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 5, p. 7; C-001; C-004
- **Would settle it:** the NiFe and Ni film parameters of D-02, and a calculation or estimate of the extrinsic spin Nernst contribution.
- **Summary:** intrinsic spin Nernst is disfavoured; extrinsic and interface sources are left open by the paper itself.

### D-04: Ni has the strongest orbital-to-spin conversion among 3d ferromagnets

**Check.** Lee et al. [C-006] write that orbital torque "should be most pronounced in Ni, which is also consistent with Ni's having the strongest spin-orbit correlation R_FM among the FM materials" (Fe, Co, Ni, CoFe in that work). The statement is a prediction of that source, as cited. The paper's own wording "orbital-to-spin conversion" is slightly wider than that source's "orbital torque" and "spin-orbit correlation", which is the usual shorthand for it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ref. 32 predicts the strongest spin-orbit correlation, and so the largest orbital torque, in Ni among Fe, Co, Ni.

### D-05: Fe doping suppresses the spin-orbit correlation of Ni

**Check.** Ref. 56 (Lee and Lee, Curr. Appl. Phys. 67, 60 (2024)) was not opened in this run, and I did not confirm its record. The statement cannot be judged, and it is a theoretical claim the paper leans on for the NiFe argument.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** opening ref. 56 and reading its result for Ni(1−x)Fe(x) near x = 0.19.
- **Summary:** ref. 56 was not opened.

### D-06: The detector dependence is key evidence for an orbital Nernst origin

**Claim (verbatim).** "By contrast, this detector dependence provides key experimental evidence for an orbital Nernst origin." (p. 5)

**Internal evidence.** D-01 (NiFe signal 0.34 to 0.38 of Ni), D-04 and D-05, and the precedent of Gao et al. (ref. 54). The paper does not state what size of suppression an orbital origin predicts; the observed factor is 2.7 to 2.9.

**Literature.** In Gao et al. [C-002], the signal with Ni81Fe19 is "at least one order of magnitude smaller" than with Co25Fe75 or Co50Fe50 in a nonlocal reciprocal orbital Edelstein device. That is a different geometry and a different effect, and the suppression is much larger than here. Liu and Zhu [C-003] report that Ni single layers themselves produce a large self-induced signal in spin-torque ferromagnetic resonance (a different measurement), which makes a Ni-only control relevant: a Ni-specific signal is not by itself evidence of an orbital current from the underlayer.

**Alternatives.** Any signal that depends on Ni properties (spin polarization, conductivity, anomalous Hall or Nernst coefficient, interface transparency, orbital-to-spin conversion) should differ between Ni and Ni81Fe19. The comparison does not separate an orbital current from Ti from these, except the specific spin-injection case of D-02.

**Standard practice.** A FM series with a known ordering of orbital-to-spin conversion (Ni, Co, Fe, NiFe), and a Ni-only control on a non-orbital underlayer (P-25, P-26). One alloy is shown.

**Strongest reading.** The signal depends on the detector alloy, in the direction expected for orbital-to-spin conversion and opposite to a transparent-interface spin-injection model. It is consistent with an orbital origin, and it does not single one out.

- **Headline:** no (the abstract's attribution is carried by F-02)
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: p. 5, Fig. 5d; C-002; C-003
- **Would settle it:** a ferromagnet series (Ni, Co, Fe, Ni81Fe19) in the same Ti device, and Ni on a non-orbital underlayer under the same heating.
- **Summary:** the dependence is consistent with orbital-to-spin conversion and also with any Ni-property dependence.

### D-07: Spin Nernst would predict a stronger response in Cr/Ni

**Claim (verbatim).** "A dominant intrinsic spin Nernst contribution would therefore predict a stronger response in the Cr/Ni device than in the Ti/Ni device." (p. 6)

**Internal evidence.** The calculated values α_SNE^T = −0.0605 (Cr) and 0.0165 (Ti) (ħ/e) A K⁻¹ m⁻¹ (p. 6) give a ratio of −3.7, and Cr has the larger Seebeck coefficient (21.8 against 7.6 µV/K, p. 7). The calculation is in Supplementary Note 1, not supplied. The prediction assumes the same spin detection efficiency in the two stacks (see C-02).

**Literature.** Ref. 30 [C-001] shows a spin Hall conductivity in Cr larger than in Ti (Fig. 2a of ref. 30 shows excursions of about ±0.1 × 10³ for Cr against about ±0.05 × 10³ (ħ/e)(Ω cm)⁻¹ for Ti within ±2 eV of E_F, read ± 0.05 × 10³).

**Alternatives.** Cr is antiferromagnetic with a spin-density wave near room temperature in the bulk, and its Cr/Ni interface may not transmit spin as the Ti/Ni one does; the paper does not discuss it.

**Standard practice.** Same as D-02.

**Strongest reading.** Under equal detection efficiency and the paper's calculated values, an intrinsic spin Nernst source would give a larger signal in Cr/Ni, and of opposite sign (the calculated α_SNE^T has opposite signs for Cr and Ti, while the calculated α_ONE^T has the same sign for both).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 7; C-001
- **Would settle it:** Supplementary Note 1 and a stated sign of ΔV for both devices.
- **Summary:** follows from the quoted values under equal detection efficiency in the two stacks.

### D-08: The Cr/Ni result is contrary to a spin Nernst origin

**Claim (verbatim).** "The experimentally observed strong suppression in the Cr/Ni device is contrary to this prediction, providing additional support for the conclusion that the spin Nernst effect is not the dominant origin of the signal in the Ti/Ni device." (p. 6)

**Internal evidence.** Fig. 4c: Cr/Ni is 0.28 ± 0.04 of Ti/Ni at equal gradient (C-01, C-02). The comparison has the same stack-matching limitation as C-02, and the observed sign is not stated in the text.

**Literature.** As D-07.

**Alternatives.** As C-02: a difference in the detection efficiency of the Cr/Ni stack would suppress any spin or orbital signal, including an orbital one.

**Standard practice.** As D-07.

**Strongest reading.** At equal gradient the Cr device gives 0.28 of the Ti device, against a calculated spin-Nernst ratio of 3.7 in magnitude, which argues against a dominant intrinsic spin-Nernst source if the detection efficiency is similar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: p. 6, Fig. 4c
- **Would settle it:** the same as for C-02, with a Cr-based reference device that shows the Cr/Ni stack does detect a known spin current.
- **Summary:** contrary to a dominant intrinsic spin Nernst source if the two stacks detect equally.

### D-09: In-plane gradient induces y-polarized accumulation in Ni

**Claim (verbatim).** "These observations indicate that the temperature gradient along the x axis induces spin accumulation polarized along the y axis in the Ni layers" (pp. 3–4)

**Internal evidence.** The observations are: a step odd in M ∥ y (Fig. 3a), none for M ∥ x (Fig. 3c), and ∝ I_DC² (Fig. 3b). The picture assigns the voltage between the Ni electrodes to opposite-sign orbital polarizations injected at the two junctions, which needs the two Ni wires to be magnetized in the same direction. The paper does not test this symmetry: the single-junction measurement is "not extracted reliably" (Methods, p. 8), the step is read between saturated plateaus (20 to 60 mT, p. 8), where the two wires are parallel by construction, so only the parallel state is measured and no antiparallel state is shown (the switching spikes in Fig. 3a occur within a few mT of zero for both), no measurement heats one junction only, and the spin accumulation itself is not measured. The sign of the signal is not compared with the calculated sign (Fig. 2b states the sign is "assumed").

**Literature.** Not applicable beyond Group E.

**Alternatives.** Any Joule-heating effect odd in M_y gives the same three observations. The ones that differ from the claim in how they depend on geometry include: an effect of the out-of-plane gradient on the Ti/Ni stack (the vertical gradient is not measured; the anomalous Nernst channel of the Ni is, C-03); a thermally injected spin or orbital current from Ni into Ti converted into a voltage in Ti, with a polarization along M; and the effect of the total temperature rise on a Ni/Ti interface property. These could give a voltage between the electrodes whatever the sign of the in-plane gradient.

**Standard practice.** A symmetry test that changes the predicted sign: the signal should vanish for antiparallel Ni magnetizations and for heating of one junction only (P-27, P-28).

**Strongest reading.** The data show a thermal signal with the symmetry of a voltage odd in M_y and even in H ∥ x null; they do not select the in-plane gradient, the orbital character, or the two-junction mechanism.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4, p. 8, Fig. 3
- **Would settle it:** the signal for antiparallel as well as parallel magnetization of the two Ni wires (wires with different coercive fields), and for heating of one junction only.
- **Summary:** the data give an M_y-odd thermal voltage; the in-plane-gradient and two-junction picture is not tested.

### D-10: Ti-thickness dependence of the normalized step

**Check.** The only evidence is Supplementary Note 3, which was not supplied. The main text says the normalized step "tends to increase" with thickness, without values or a figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Summary:** the data are in a supplement that was not supplied.

### D-11: Thickness dependence supports a bulk origin

**Check.** It rests on D-10, which could not be evaluated. A bulk dependence of a ΔV normalized to heating power would also have to account for the Ti thickness changing the current distribution, the heating and the gradient.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** D-10
- **Summary:** depends on the missing thickness series.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-09
- Registry changes made in this phase: none
