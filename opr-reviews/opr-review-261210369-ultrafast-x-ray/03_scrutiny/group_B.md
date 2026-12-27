# Group B: Field-odd and field-even rocking-curve response

Re-read: pp. 5–7, Fig. 2 (p. 25), Suppl. Notes 1–2 (pp. 29–33), Fig. S1 (p. 48).

### B-01: Opposite peak shifts for ±E, "linear" in E

**Claim (verbatim).** "Under a negative terahertz electric field ETHz = −0.14 MV/cm, the peak shifts towards lower φ (blue circles and line). The inset of Fig. 2b reveals a linear shift in the Bragg peak position with ETHz (black line)." (p. 5; Fig. 2b)

**Internal evidence.** Fig. 2b shows the red (+E) and blue (−E) curves displaced to opposite sides of the zero-field peak; the fitted peak positions in the inset are about 31.3732°, 31.3724° and 31.3717° for +0.14, 0 and −0.14 MV/cm. The opposite shifts are clearly shown. The "linear" dependence rests on three points, two of them at the same field magnitude; three points on a line through zero test only oddness in E, not linearity. No uncertainty is given on the fitted peak positions (P-3) and the delay at which the curves were taken is not stated (Q-1).

**Literature.** Not applicable.

**Alternatives.** A drift of the angular scale between scans would shift all three curves the same way; opposite shifts for opposite polarity exclude that if the scans were interleaved, which is not stated.

**Standard practice.** A field series at several magnitudes is the usual test of linearity (P-25). Here the delay scan at 0.42 MV/cm is a fourth magnitude but at a single angle.

**Strongest reading.** The Bragg peak shifts by about ±0.0007° in opposite directions for opposite field polarity at 0.14 MV/cm; the response is odd in E. Linearity is not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b inset (three field values)
- **Would settle it:** Rocking-curve peak positions at four or more field magnitudes of each sign, with fit uncertainties.

### B-02: Derivative model with Δφ0 = 5 × 10⁻⁴

**Check.** Fig. 2c shows I_Odd with the green derivative model tracking its negative-then-positive shape; Δφ0 = 5 × 10⁻⁴ (degrees, by consistency with the inset, about half of the 0.0015° separation between ±E) is consistent with B-01. The unit is not printed and no uncertainty is given (P-3, P-16).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Transient c-axis lattice strain ~10⁻⁵ (headline)

**Claim (verbatim).** "The corresponding relative change in the c-axis lattice constant is estimated from Bragg's law using ∆c/c = −cotφ∆φ0, yielding a lattice strain on the order of ~10−5." (p. 6; Abstract: "We observe a transient lattice deformation along the polar axis")

**Internal evidence.** Recomputed: cot(31.3724°) × (5 × 10⁻⁴° = 8.73 × 10⁻⁶ rad) = 1.43 × 10⁻⁵, as stated. The reciprocal-space map (Fig. 2d) shows paired ± features along Qz, consistent with a Qz shift of order 10⁻⁴ Å⁻¹ (Suppl. Note 1). So a field-odd shift of the (0012) reflection along Qz is shown. Reading it as a change in the c-axis lattice constant of the probed volume is the step at issue. The delay of the rocking curves is not stated (Q-1); the delay scan (Fig. 3a) shows the response follows E(t) within a fraction of a picosecond, and the paper describes the deformation as "prompt" and "on subcycle timescales" (p. 10).

**Literature.** A homogeneous stress applied by a THz field produces a lattice-spacing change only on the time sound takes to cross the strained layer: Chen et al. [14], which the paper itself cites, find a Bragg shift with "the observed time scale … determined by the sample thickness divided by the longitudinal sound velocity (90 nm / 6000 m/s = 15 ps)" [C-010]. LiNbO3's longitudinal sound velocity is about 7 km/s (from the elastic compliance s33 reported by Yamada et al. [38], C-006; reviewer's conversion), i.e. about 2 nm in 0.3 ps, a half cycle at 1.7 THz. The X-ray-probed depth is not stated, but any Bragg-diffraction depth (≥ 0.1 µm) is far larger. The paper does not address this.

**Alternatives.** (1) Inertially clamped crystal: a field-driven ionic (optical-mode) displacement changes the (0012) structure factor, and the THz-induced polarization changes the X-ray refractive correction, neither of which is a lattice-constant change; whether either can produce a derivative-shaped I_Odd is not examined. (2) A strain confined to the top few nanometres near the surface, which would be far too thin to shift the Bragg peak of a micron-scale probed volume. (3) The rocking curves taken at a late delay where strain had time to develop; the delay is not stated. Nothing in the paper excludes (1).

**Standard practice.** Ultrafast diffraction papers that report strain normally state the probed depth and the delay, and reconcile strain onset with acoustic propagation (P-38, P-41). Neither is done.

**Strongest reading.** At an unstated delay, ±0.14 MV/cm shifts the (0012) rocking curve by ±5 × 10⁻⁴°, which would correspond to Δc/c ≈ 1.4 × 10⁻⁵ if it were a uniform change in lattice spacing. That it is a lattice deformation (strain) rather than a structure-factor or refraction effect, on a sub-ps timescale, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 2b–d, p. 10 ("prompt lattice response"); C-010; C-006
- **Would settle it:** Rocking curves at several delays across the first picosecond (and at tens of ps), together with a calculation of the probed depth, showing whether the peak shift follows E(t) or grows on the acoustic timescale; and a structure-factor calculation for the A1 displacement.

### B-04: Effective d33 ≈ 1 pm/V (headline)

**Claim (verbatim).** "From the experimentally determined ∆c/c, we obtain an effective d33 of approximately 1 pm/V." (p. 6; Abstract)

**Internal evidence.** Recomputed: 1.43 × 10⁻⁵ / (0.14 MV/cm = 1.4 × 10⁷ V/m) = 1.02 pm/V, as stated. The field used is the one "measured at the sample position" by EO sampling in GaP (Methods p. 15; Fig. 1 caption), i.e. the free-space incident field. The paper nowhere converts it into the field inside LiNbO3 (P-37, Q-2). For the z-cut sample the c-axis is the surface normal and the THz arrives at about 58.6° (Suppl. Note 5). Continuity of the normal component of D at the surface limits the internal c-axis field to at most 2 sin(58.6°)/ε33 of the incident amplitude: about 0.06 with ε33 = 28.6 [C-006], or about 0.10 with ε ≈ 17.7 implied by the paper's own k = 1.5 × 10³ cm⁻¹ at 1.7 THz (n ≈ 4.2). The effective d33 per internal field would then be roughly 10–17 pm/V instead of 1 pm/V. No uncertainty is given (P-3, P-4).

**Literature.** The static d33 values the paper compares with are per internal field (B-05).

**Alternatives.** The value also inherits the interpretive question of B-03.

**Standard practice.** THz-field-driven coefficients are normally quoted per internal field, with the Fresnel and refraction correction stated (P-34, P-37).

**Strongest reading.** Δc/c ≈ 1.4 × 10⁻⁵ per 0.14 MV/cm of incident free-space field, i.e. ≈ 1 pm/V per incident field. As a material coefficient comparable with d33, the number is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: p. 6; Methods p. 15; Suppl. Note 5 (58.6°); C-006
- **Would settle it:** The internal c-axis THz field for the z-cut geometry, calculated from the measured incident waveform with the THz dielectric tensor and incidence angle, and d33 recomputed from it with an uncertainty.

### B-05: Effective d33 smaller than static 6 and 16 pm/V

**Claim (verbatim).** "This value is smaller than the reported static values of approximately 6 pm/V [37] and 16 pm/V [38]" (p. 6)

**Internal evidence.** The comparison is arithmetically true for 1 pm/V. But B-04 shows the 1 pm/V is per incident field; per internal field it could be 10–17 pm/V, inside or above the static range. The two static values themselves differ by a factor 2.7, which already shows the spread (P-52).

**Literature.** Yamada et al. [38] give d33 = 48.7 × 10⁻⁸ statC/dyn at 20 °C [C-006], which converts to 16.2 pm/V, as the paper says. Warner et al. [37] (C-001, abstract) describe the method but the abstract gives no value; the 6 pm/V is not verified here.

**Alternatives.** Field normalization (B-04) alone can account for the difference. Clamping on sub-ps timescales (B-03) would also make the response differ from a free-crystal static d33.

**Standard practice.** P-37, P-52.

**Strongest reading.** Per incident field, the response is smaller than static d33; whether the material response per internal field is smaller is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: p. 6; Suppl. Note 5; C-006
- **Would settle it:** The internal-field correction of B-04.

### B-06: Linear field dependence consistent with converse piezoelectricity

**Check.** Oddness in E is shown (B-01); a converse piezoelectric strain is one response that is odd in E, but so are the structure-factor and refraction effects listed under B-03, and none of them is tested. The sentence says "consistent with", which is true of oddness; the linearity part rests on three points.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2b inset
- **Would settle it:** A field series (B-01) and a delay series (B-03).

### B-07: Lattice tilt ≈ 0.0016°

**Check.** Recomputed: ΔQy/Q = 3 × 10⁻⁴ / 5.276 = 5.7 × 10⁻⁵ rad = 0.0033°; half is 0.0016°, as stated. The printed expression "∆Qy/Q ≈ 5.276 × 10−4 ~ 5.7 × 10−5" garbles the ratio but the result is right. Fig. 2e,f show paired features displaced transversely. The displacement (3 × 10⁻⁴ Å⁻¹) is about half the rocking-curve width in Q (6.4 × 10⁻⁴ Å⁻¹, from 0.007°), so it is resolved as a centroid shift. Suppl. Note 1 refers to the Qx–Qy projection as "Fig. 2e"; it is Fig. 2f. Same delay question as B-03; the claim is an observation of a field-odd transverse shift and holds as such.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: Field-even response: intensity increase and narrowing

**Check.** Fig. S1a and Suppl. Note 2 show that I_Even is not reproduced by the second-derivative term of a pure shift (blue curve) but is reasonably described by a peak-intensity change from 1 to 1.08 and a width change from 0.007° to 0.006° (orange). The scatter from satellite peaks is large, and no fit uncertainty is given; the observation as stated is shown. The Fig. S1 caption labels the map panels "(d–f)" while the Note calls them S1b–d (cosmetic).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: Satellite peaks likely from periodically domain-inverted gratings

**Claim (verbatim).** "several weak satellite peaks are discernible around the main Bragg reflection, likely associated with periodically domain-inverted (PDI) gratings in LiNbO3 [36]." (p. 5)

**Internal evidence.** Fig. 2a shows small sharp features on the rocking curve. The crystal is described only as commercial and optically polished (A-01); nothing says it is periodically poled.

**Literature.** Lyford et al. [36] (C-015, abstract) studied deliberately periodically domain-inverted crystals (LiNbO3 with a 5-µm period) and found satellites "as a consequence of the PDI structure". Their samples were engineered gratings, not ordinary single-domain plates.

**Alternatives.** Mosaic blocks, growth striations, surface damage from polishing, or multiple-beam (Renninger-type) diffraction can all produce weak satellites. None is excluded.

**Standard practice.** Domain imaging (etching, PFM or X-ray topography) would identify a domain grating.

**Strongest reading.** Weak satellites are present; their origin is not established. The paper hedges ("likely"), and no conclusion rests on it beyond explaining the sharp features in I_Odd and I_Even.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Methods p. 14 (sample description); C-015
- **Would settle it:** The domain state of the crystal (manufacturer specification or domain imaging) and the satellite spacing compared with any grating period.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05
- Registry changes made in this phase: none
