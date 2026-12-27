# Group F: THz spectroscopy

Re-read before this group: Sec. II.C (THz paragraph), Sec. III.E, Fig. 7 (viewed at 300 dpi). Deep-dives for refs. 33 and 34 were written first.

### F-01: Spectroscopic transition near 14 K in both regions

**Claim (verbatim).** "The onset of these two spectroscopic responses occurs near 14 K, indicating a superconducting transition temperature of Tc ≈ 14 K in both regions." (Sec. III.E; abstract)

**Internal evidence.** In Fig. 7(a-d) the curves approach |ET/EN| = 1 and zero phase at the yellow (~14-14.5 K) end of the colour scale, and Fig. 7(e) shows ρs vanishing between ~13.8 and ~14.5 K in both regions. The THz film (ZEP6, 6.5 nm) has no transport TC given; the HSQ films have resistive midpoints of 12.2-12.9 K (Fig. 5, 6), and zero resistance near 12 K. Since ρs → 0 should correspond to the zero-resistance end rather than the onset, a 14 K value is ~1.5-2 K above the transport values of the other films; the paper does not comment (Q-10, P-24). This does not undermine the statement about ZEP6, where both regions are measured in one cryostat run and compared directly; the absolute temperature calibration of the THz cryostat is not described (P-51).

**Literature.** Epitaxial NbN on sapphire from the same growth is reported with high TC (ref. 7 abstract) [C-009].

**Alternatives.** Thermometer offset between the THz cryostat and the sample: would shift both regions equally, so the "both regions" comparison stands.

**Standard practice.** TC criterion stated ("onset"), done; transport on the same chip would be good to have.

**Strongest reading.** As written, for the THz sample.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a-e)

### F-02: 2Δ ≈ 4 meV at 9 K, in line with 3.5 kBTc

**Check.** 1 THz corresponds to hf = 4.14 meV; 3.5 kB x 14 K = 4.22 meV; both "≈ 4 meV". The comparison sets a T = 0 BCS value against 9 K data (T/TC ≈ 0.64, where the BCS gap is roughly 0.9 of its zero-temperature value, giving ~3.8 meV; reviewer's estimate), still within the stated "≈". The identification of the |ET/EN| maximum with 2Δ rests on ref. 33 (G-04). Agreement is at the 10-20% level the paper claims.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-03: Gap maxima differ by ≤15%; gap at most modestly changed

**Check.** Reading Fig. 7(a,b), the lowest-temperature maxima are near 1.0 THz (pristine, coarse frequency points) and near 0.9 THz (patterned), a ~10% difference, within the stated 15% and comparable to the pristine point spacing. The hedged conclusion follows.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-04: Superfluid stiffness from ω Im[1/r] averaged over 0.3-0.6 THz

**Claim (verbatim).** "the superfluid stiffness ρs = h̄²nsd/4m is obtained directly as ρs ∝ ω Im[1/r(ω)], averaged over 0.3–0.6 THz where this product is frequency independent." (Sec. III.E)

**Internal evidence.** With r = (1+n+Z0GN)/(1+n+Z0Gs) and a real GN, Im[1/r] = Z0G2/(1+n+Z0GN), so ω Im[1/r] is proportional to ωG2 and hence to d/µ0λ², as stated; the derivation is correct. The frequency independence over 0.3-0.6 THz is asserted but ω Im[1/r] is not plotted (P-36), and 0.3 THz is near the low edge of the stated >40 dB range (0.2-3 THz). The normal-state reference temperature, substrate-echo handling and beam spot size are not stated (P-35).

**Literature.** The thin-film transmission formula and the direct extraction of σ1 and σ2 from THz-TDS without Kramers-Kronig analysis are the methods of refs. 33 and 34 (abstracts) [C-004], [C-005].

**Alternatives.** A frequency-dependent σ2 within the band (for example from quasiparticle contributions near TC) would make the average band-dependent; the effect on the low-temperature ratio is likely small but not shown.

**Standard practice.** Show ωσ2(ω) and the averaging band; state the reference and echo treatment (P-35, P-36). Partly done.

**Strongest reading.** As written; a standard extraction, with the flatness over the band not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.E; C-004; C-005

### F-05: Patterned-region superfluid stiffness ~62% of pristine

**Claim (verbatim).** "At the lowest measured temperatures, the superfluid stiffness of the nanopatterned region is approximately 62% of the pristine value." (Sec. III.E; abstract)

**Internal evidence.** Fig. 7(e) at 9.2 K: pristine 1.00 (by normalization), patterned about 0.64; the reduction persists at every temperature below ~13 K and both curves vanish near 14 K. The difference (~36-38%) is far larger than the point-to-point scatter of the curves. The text says the prefactor 1+n+Z0GN "differs by 5% between them"; 0.64/1.05 ≈ 0.61, so the quoted 62% may include that correction while the plot does not; the paper does not say which (P-3). One chip, one cooldown, no uncertainty (P-18, P-20, P-46). The THz spot size relative to the 2 mm x 2 mm patterned area is not stated; at 0.3-0.6 THz (wavelength 0.5-1 mm) a spot of order a millimetre could include some unpatterned film or the stitching strips, which would make the measured reduction smaller than the true one, not larger.

**Literature.** Method as F-04 [C-004], [C-005].

**Alternatives.** Different film thickness or quality between the two regions: they are regions of the same 6.5-nm film, so this is unlikely to account for 38%. Beam spill-over: biases toward no difference.

**Standard practice.** An uncertainty on the ratio and a second sample would be good to have; the reduction is visible without them.

**Strongest reading.** The patterned region has a substantially lower superfluid stiffness, about 61-64% of the pristine value at 9.2 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(e), Sec. III.E

### F-06: The reduction is far larger than the area reduction

**Claim (verbatim).** "This reduction is far larger than the estimated area reduction from the nanopatterned holes." (Sec. III.E)

**Internal evidence.** The estimate is not given. With 30-nm holes at 100-nm pitch, the hole area fraction is f = π(15)²/100² = 7.1%. A superfluid stiffness, like a sheet conductance, is reduced by insulating inclusions more than by their area fraction: for dilute circular holes in two dimensions the effective-medium factor is (1 - f)/(1 + f) ≈ 0.87 (reviewer's estimate from the standard two-dimensional dilute-inclusion result; no source checked in this run). That is still well above 0.62, so the claim holds if the holes are 30 nm. But the 30 nm diameter is uncertain (B-04): if the holes in the NbN were as large as the 47-52 nm mask openings, f ≈ 0.20 and (1 - f)/(1 + f) ≈ 0.67, close to the observed ratio. Etch or edge damage around each hole would act like a larger effective hole. The claim therefore turns on a hole size the paper has not established for ZEP6.

**Literature.** None cited.

**Alternatives.** Geometric current crowding with larger effective holes (above); edge damage from RIE or the 4-hour NMP strip at 70 °C; intrinsic suppression of pairing. Nothing in the paper separates them.

**Standard practice.** State the estimate and its model (area fraction or effective medium) and measure the hole size on the THz chip (P-9, P-21).

**Strongest reading.** The stiffness reduction exceeds both the area fraction and an effective-medium estimate for 30-nm holes; for holes of the mask size it would not.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Sec. III.E, Fig. 3(d), Fig. 7(e)
- **Would settle it:** AFM or TEM measurement of the hole diameter (and any damaged rim) on ZEP6, with an effective-medium estimate of the expected stiffness ratio.

## Group F summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05 (G-01)
- Registry changes made in this phase: none
