# Phase 3: Group D, Gating and nonreciprocal transport

### D-01: Gate lowers sheet resistance

**Check.** Read from Fig. 4b: 20/36 = 0.56.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** About 20 kΩ at 5 V against 36 kΩ at 0 V at 2 K, as stated.

### D-02: Hall sheet density rises with gate

**Check.** Fig. 4c: 4.72 and 5.51×10¹⁴ cm⁻². Single-band analysis, no error bar.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Matches Fig. 4c; it is a single-band Hall number without uncertainty.

### D-03: Surface channel actively tuned

**Claim (verbatim).** "These results show that the surface conduction channel can be actively tuned by gating." (Sec. III C)

**Internal evidence.** Fig. 4c: n is flat from 0 to 3 V (4.73, 4.69, 4.68, 4.72) and rises at 4–5 V. An electric double layer charges roughly linearly: even 1 µF/cm² (a deliberately low value) gives C·3 V/e ≈ 2×10¹³ cm⁻², several times the 0.5×10¹³ spread of the 0–3 V values. R(T) at 4 and 5 V coincide. The voltage is applied at 220 K.

**Literature.** Ionic-liquid gating ranges from electrostatic to entirely electrochemical [C-008] (abstract).

**Alternatives.** Vacancy formation, hydrogen insertion, etching, or intercalation; screening by trapped states. None is tested. A threshold from filling localized states is possible too.

**Standard practice.** P-9: reversibility and leakage are the ordinary controls.

**Strongest reading.** Transport of the device changes at 4–5 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c, Sec. V F–G; C-008
- **Would settle it:** Gate sweep back to 0 V on the same device (resistance and Hall recover?), with leakage current and a lower-voltage repeat.
- **Summary:** Transport changes above 3 V, but there is no reversibility or leakage test, and nothing changes from 0 to 2 V, so electrochemical modification is not excluded.

### D-04: Nonreciprocity selectively detects the polar surface states

**Claim (verbatim).** "it therefore selectively detects the emergence and evolution of the polar surface states in FeSb2 ." (Sec. III C; Abstract ('selectively probing the polar surface states'))

**Internal evidence.** A centrosymmetric bulk excludes a bulk term, but a film on MgO has two inequivalent interfaces. Two identical polar surfaces would cancel, so the net signal measures asymmetry. The signal exists at 0 V.

**Literature.** Nonreciprocal transport needs broken inversion symmetry in general [C-014].

**Alternatives.** Bottom-interface states, strain or defect gradient, Rashba band bending, thermoelectric signal (D-07). None excluded.

**Standard practice.** P-11: assign the interface by independent variation.

**Strongest reading.** The signal shows an inversion-asymmetric (or thermal) response of the film, partly gate-sensitive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III C, Fig. 4; C-014
- **Would settle it:** Films with controlled asymmetry (capping, substrate, thickness) or a gate-only-side analysis isolating which interface gives the signal.
- **Summary:** A second harmonic requires broken inversion, not a topological origin: substrate and top interfaces, strain gradients and band bending all qualify.

### D-05: Second harmonic appears below 50 K, linear in H

**Check.** Fig. 4d shows clear H-linear signals. Their size agrees with γ: ½γI₀µ₀H = 0.5×0.09×93 µA×5 T = 2.1×10⁻⁵ at 25 K. The attribution is judged in D-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e
- **Would settle it:** As for D-04 and D-07.
- **Summary:** The H-linear signal is clear at 2–40 K; reading it as emergence of polar surface states is not established.

### D-06: γ peaks near 25 K

**Check.** Fig. 4e: peak near 25 K (0–3 V), 14 K (4–5 V). The peak temperature is close to the Hall-density minimum (inset of 4c), so γ may track carrier density.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** True for 0–3 V; at 4–5 V the peak is near 14 K, as the paper says.

### D-07: Thermoelectric origin ruled out

**Claim (verbatim).** "We note that changing the H-direction rules out a thermoelectric (Nernst) origin (Supplemental Material Fig. S6 [43])." (Sec. III C)

**Internal evidence.** With I ∥ x and H ∥ y, Joule heating into the substrate gives ∇T ∥ z at twice the drive frequency, and E_N ∝ H × ∇T lies along x, linear in H: the same geometry as P ∥ z. It vanishes for H ∥ x or z, as the claimed signal does. In-plane gradients would be distinguished; the perpendicular one would not. Fig. S6 was not seen.

**Literature.** The ordinary Nernst effect reproduces the angular dependence of unidirectional magnetoresistance [C-007]. FeSb2 crystals have a Nernst coefficient up to 3.2 mV/(K·T) near 7 K [C-006].

**Alternatives.** Nernst from ∇T_z.

**Standard practice.** P-10.

**Strongest reading.** The signal is not from in-plane thermal gradients, if S6 shows what is stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C, Fig. 4a; C-007, C-006
- **Would settle it:** Thickness/substrate-heat-sinking dependence or independent ∇T_z calibration; show S6.
- **Summary:** A Nernst voltage from an out-of-plane temperature gradient has the same H-direction dependence as the claimed signal, so rotating H cannot by itself exclude it.

### D-08: Gate sensitivity corroborates surface origin

**Check.** Fig. 4e supports a gate dependence, which places at least part of the response near the gated side (if gating is electrostatic). γ also drops at 3 V with no density change, and Sec. V G reports a sign reversal in film B.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, Sec. V G
- **Would settle it:** Reversibility, and explanation of film B's sign reversal.
- **Summary:** Gate dependence places part of the signal near the gated surface, but does not identify its origin, and film B reverses sign on gating.

### D-09: Onsets coincide with bulk reconstruction

**Claim (verbatim).** "The gate-induced drop in resistance, the dramatic change in the carrier density, and the onset of nonreciprocity all appear below 100 K, coinciding with the temperature scale of the bulk orbital reconstruction revealed by CDFS and DFT+DMFT (Fig. 3)." (Sec. III C, p. 4)

**Internal evidence.** Fig. 3d: 50 and 100 K values agree within 0.7 points; the changes are at 100–200 K. Fig. 4e: γ is near zero at 50–100 K (apart from small 5 V points) and rises below about 40 K; Fig. 5g draws its onset at 50 K. Nothing in Fig. 3d changes at 50 K. The two scales differ by a factor of 2–4. Also XRD is on bulk material, transport on films.

**Literature.** No outside source needed.

**Alternatives.** γ and R(T) follow the film's carrier density and mobility, whose minimum is near 25 K.

**Standard practice.** Same sample, overlapping temperature grid.

**Strongest reply.** About 100 K is one scale: the Hall sign change sits there, at the lower edge of the reconstruction. That holds for the Hall data, not for nonreciprocity, a factor of 2 or more lower.

**Strongest reading.** The transport onsets appear below 100 K, at or under the lower edge of the reconstruction; only the Hall sign change lies near that edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 4e, Fig. 5g
- **Would settle it:** Occupancies and γ on the same samples with fine temperature steps.
- **Summary:** The onsets do lie below 100 K, but the reconstruction is at 100–200 K and nonreciprocity appears only near 40–50 K, so they do not coincide.

### D-10: Emerges only below reconstruction onset

**Claim (verbatim).** "Nonreciprocal transport, selectively probing the polar surface states, emerges only below the onset temperature of this reconstruction" (Abstract)

**Internal evidence.** Fig. 4e: clear γ only below about 40–50 K, below the reconstruction range. At 5 V small nonzero points at 60–100 K are comparable with their errors or sign-changing. Ordering alone does not show a link.

**Literature.** None needed.

**Alternatives.** Any low-temperature effect would also satisfy this ordering.

**Standard practice.** Same-sample measurement would be better.

**Strongest reading.** As written, apart from 'selectively' (D-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** Literally true: the signal appears below about 50 K, under the 100–200 K change. The word 'selectively' is judged in D-04.

### D-11: Direct evidence of bulk-edge correspondence

**Claim (verbatim).** "providing direct evidence of bulk-edge correspondence in a correlated topological system." (Abstract; Sec. III C ('demonstrates that the bulk-edge correspondence holds'); Sec. IV)

**Internal evidence.** The argument is a loose ordering of temperatures between bulk material and films.

**Literature.** Bulk-edge correspondence for polarization relates a computed bulk value to boundary charge [C-002]; neither is measured.

**Alternatives.** Carrier freeze-out, mobility and thermal effects.

**Standard practice.** A quantitative relation between bulk quantity and surface observable.

**Strongest reading.** A low-temperature asymmetric response exists in the films, below the temperature of a change seen in bulk XRD.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-05, D-04, D-09
- **Basis:** paper: Fig. 2i, 3d, 4e
- **Would settle it:** A nonzero computed bulk invariant, and a same-sample surface observable that follows it quantitatively, with controls.
- **Summary:** There is no nonzero bulk invariant to correspond to, the probe is not specific, and the two temperature scales do not coincide.

### D-12: Films host metallic polar surface states

**Claim (verbatim).** "demonstrate that thin films of the narrow-gap insulator FeSb2 host metallic polar surface states" (Abstract)

**Internal evidence.** Fig. 4b: R_xx rises monotonically down to 2 K, 20–36 kΩ per square (h/e² = 25.8 kΩ), with no saturation. Only one thickness is shown. The Hall density at 2 K (about 3×10¹⁵ cm⁻², also from the raw slope ≈0.2 Ω/T) is several times what two surface bands per cell (≈5×10¹⁴ cm⁻² per face) can hold, so it does not measure a surface population.

**Literature.** Surface conduction in FeSb2 crystals is shown with double-sided Corbino geometry [C-011].

**Alternatives.** Defect-band or hopping bulk conduction in the film.

**Standard practice.** Thickness scaling.

**Strongest reading.** The films remain conducting to 2 K and show an inversion-asymmetric signal, consistent with but not showing surface states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Sec. III C; C-011
- **Would settle it:** Thickness series (or Corbino/inverted-resistance) separating surface from bulk sheet conductance, and ARPES on films.
- **Summary:** Films conduct at 2 K with an asymmetric response, but R(T) rises on cooling at every gate, R is near h/e², and no test separates surface from bulk conduction.

### D-13: Surface governed by bulk correlations

**Claim (verbatim).** "governed by the strong correlations of the bulk." (Abstract; Sec. IV)

**Internal evidence.** The slab is plain DFT; DMFT is bulk and shows no occupancies; the temperature scales differ (D-09).

**Literature.** None shows it for this surface.

**Alternatives.** Surface transport set by disorder and carrier density.

**Standard practice.** A direct theoretical or experimental link.

**Strongest reading.** The surface might be affected by bulk correlations; this is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-09, D-11
- **Basis:** paper: Figs. 2, 3e, 4e
- **Would settle it:** A surface calculation with DMFT, and a surface observable tracking a bulk correlation measure on one sample.
- **Summary:** No surface calculation includes correlations and no measurement links a surface property to the bulk change.

### D-14: Bulk gap becomes well defined

**Check.** The 100 K peak is the Hall sign change, where a one-band n is meaningless; n rises again below 25 K. Freeze-out is consistent with a gap; the link to incoherent weight is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: inset of Fig. 4c, Fig. 4b
- **Would settle it:** Multicarrier fit of ρ_xx and ρ_xy over field.
- **Summary:** Carrier freeze-out is consistent with a gap, but the single-band Hall number diverges at the sign change and rises again below 25 K.

### D-15: Reproduced in film B

**Check.** Supplement not supplied. The text itself reports an unexplained sign reversal of the nonreciprocal signal in film B.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V G
- **Would settle it:** Supply Figs. S13–S14.
- **Summary:** The evidence is only in supplementary figures that were not available.

## Group D summary

- Verdicts: 4 Supported, 7 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-04, D-11, D-13
- Registry changes made in this phase: none
