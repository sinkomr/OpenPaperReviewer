# Group D: Arrhenius analysis and vortex interpretation (90 Å film)

Re-read before this group: Sec. III C (p. 5), Figs. 4 and 5, S1 (sheet current), S2, S5.

### D-01: The tail is approximately Arrhenius

**Claim (verbatim).** "In Fig. 4(a), ln R is approximately linear in 1/T. The fitted points span 0.7 to 1.9 decades of resistance, with 3 to 6 temperatures per field." (Sec. III C, p. 5)

**Internal evidence.** Fig. 4(a) shows straight-line fits through the filled points at 10–40 mT; the points lie close to the lines within the window 10⁻³ < R/Rn < 0.2 and R > 3 mΩ, and the open points outside the window curve away, as expected at the top of the transition. The limits of the evidence are stated in the paper: 3–6 temperatures per field, less than two decades, temperature steps of 20 mK. No residuals are shown (P-43). The dashed shift-only curves in Fig. 4(a), which contain no activated vortex motion by construction, are themselves close to straight over the same window. Approximate linearity in ln R vs 1/T therefore does not distinguish activated motion from a shifted distribution of local Tc; the paper does not claim that it does, and uses the field dependence of the slope (D-03) for that purpose.

**Alternatives.** Any steep, smooth tail looks linear in ln R vs 1/T over two decades and 3–6 points: a power law in (T − Tc,local), a percolative tail from a Tc distribution, or a tilted-barrier creep law. The observation as worded ("approximately linear") holds regardless.

**Standard practice.** P-41 (model justified, parameters matched to data): two parameters fitted to 3–6 points is within what the data can carry. P-43 (residuals) not shown.

**Strongest reading.** As written: over the fitted window the tail is approximately linear in ln R vs 1/T. This alone is not evidence for a mechanism.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)

### D-02: U0/kB from 319 K at 5 mT to 140 K at 45 mT, robust to the window

**Check.** Fig. 4(b) filled points run from about 320 K at 5 mT to about 140 K at about 45 mT, with small error bars. A rough reading of the 10 mT line in Fig. 4(a) (R from about 0.33 Ω at 1/T ≈ 0.4875 to about 3 × 10⁻³ Ω at 0.505 K⁻¹) gives U0/kB ≈ ln(110)/0.0175 ≈ 270 K, the same order as the plotted 235 K; reading a log axis by eye cannot do better. S5 states the ≤3% window dependence and the field-independent conclusion for cutoffs 0.05–0.5Rn.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: The field adds dissipation beyond the shift of Tc

**Claim (verbatim).** "Between 10 and 45 mT, the apparent activation energy obtained from Eq. (5) decreases by 9%, while the measured U0 decreases by 41% [Fig. 4(b)]. ... The field adds dissipation beyond the shift of Tc." (Sec. III C, p. 5)

**Internal evidence.** Fig. 4(b): shift-only (open squares, Href = 10 mT) falls from about 235 to about 214 K (9%); measured from about 235 to about 140 K (40%). For Href = 5, 10, 15, 20 mT, the 45 mT value lies 50%, 35%, 25%, 17% below shift-only (S5), and the discrepancy shrinks as Href rises, which S5 explains by each reference curve already containing broadening. The comparison is internally fair: the shift-only curves come from measured data at the same current, interpolated and fitted the same way.

**Literature.** Not needed for the comparison itself.

**Alternatives.** (1) The shift-only baseline, Eq. (5), uses one slope S for the whole film. C-07 states that a variation of the local slope correlated with local Tc "cannot be excluded in the 90 Å film". Such a correlation would broaden the tail as the field rises with no added vortex dissipation; it is a non-uniform shift of Tc, and Eq. (5) would not capture it. Nothing in the paper separates the two in this film. (2) Field-dependent current-driven dissipation: the response is nonlinear at 1 mA (D-07), and a critical current that falls with field would broaden the tail at fixed current. This is "dissipation", but not "beyond the shift of Tc" in any sense that holds at low current; S5 itself says that whether the extra dissipation persists at low current "cannot be established from the zero-field data".

**Standard practice.** P-7 and P-9: the comparison with the shift-only model is a good control for a uniform shift; the alternatives above are argued, not tested by a measurement. P-30 (current dependence): only zero-field current data.

**Strongest reading.** At a drive of 1 mA, the low-resistance tail of the 90 Å film broadens with field beyond what a uniform shift of every local Tc with a single slope would give. Whether this is added dissipation, or a non-uniform shift (slope correlated with local Tc), is not settled by the data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Sec. III B p. 4, S4, S5
- **Would settle it:** R(T, H) tails measured at two or three lower currents (e.g. 0.01 and 0.1 mA) in field, together with field-dependent I–V curves, to separate current-driven and field-driven broadening; a local probe of Tc and its field dependence would address the slope correlation.

### D-04: Consistent with thermally activated vortex motion

**Claim (verbatim).** "The temperature and field dependence of this tail are consistent with thermally activated vortex motion." (Sec. I, p. 2; abstract)

**Internal evidence.** In favour: an approximately Arrhenius tail (D-01), an apparent barrier that falls with field roughly as ln(H0/H) with µ0H0 = 0.23 T (S5), a barrier scale of the same order as the plastic-creep estimate (D-06), and broadening beyond a uniform shift (D-03). The paper is explicit about limits: the U0 are "apparent", the drive is outside the low-current regime of Eq. (4), the logarithmic form is "not established by these data alone", and a power law fits equally well.

A further check, made in this review from the paper's own numbers: near Tc the paper uses U = U0(1 − t) (S5), so the barrier at the measured temperatures is much smaller than U0. At 10 mT the fitted points lie at about 1.98–2.05 K (Fig. 4(a), 1/T ≈ 0.4875–0.505 K⁻¹), so 1 − t ≈ 0.035–0.068 and U ≈ 235 K × (0.035–0.068) ≈ 8–16 K. The work done by the current over one vortex spacing at 10 mT is f a0/kB = KΦ0a0/kB = 0.24 A/m × 2.07 × 10⁻¹⁵ Wb × 0.455 µm / kB ≈ 16 K. At 40 mT (T ≈ 1.90–1.96 K, U ≈ 150 K × (0.078–0.105) ≈ 12–16 K) it is about 8 K. The drive is therefore comparable to the barrier itself, not only to kBT as the paper notes. In that regime the barrier is strongly tilted and the dissipation is closer to depinning than to thermally activated hopping over an intact barrier. If the relevant hop length is ξ(T) ≈ 90 nm instead, the work (about 3 K, S5) is a smaller fraction of the barrier. The estimate is the reviewer's, built on the paper's U0(1 − t) form, and carries that form's uncertainty.

**Literature.** The TAFF form, Eq. (4), is taken from [21], [22], [38]; the plastic-creep form from [41] (C-010) and Fisher [42] (C-014, abstract: flux-lattice melting in thin films and flux-flow resistance of inhomogeneous films). Ref. [22] (C-012), on thermally assisted flux flow "at small driving forces", was not opened; its title already sets the small-drive condition, which the measurement does not meet (the paper says so).

**Alternatives.** (1) Slope–Tc correlation (C-07): not excluded. (2) Current-driven depinning with a field-dependent critical current: consistent with D-07 and with the drive-to-barrier ratio above; not tested in field. (3) Flux flow of weakly pinned vortices: would broaden mainly the upper half (paper's argument); the upper half of this film widens only from 33 to 59 mK, which argues against strong flux flow, a point in the paper's favour.

**Standard practice.** P-55 (ad hoc): the small-drive condition is not met and the paper says so; it compares the drive with kBT but not with the effective barrier. P-9 and P-30: the main alternatives are argued, not measured.

**Strongest reading.** At 1 mA the field-induced tail broadening in the 90 Å film has an approximately Arrhenius form with apparent barriers of 140–320 K whose size and field dependence are compatible with vortex creep in a soft 2D vortex lattice. The data do not distinguish thermally activated creep from current-assisted depinning or from a slope–Tc correlation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5, S1, S5; C-014
- **Would settle it:** the Arrhenius analysis repeated at 0.01–0.1 mA in field (where the drive per hop is 10–100 times smaller), checking whether the apparent U0 and its field dependence stay the same.

### D-05: A 2D vortex lattice is expected

**Check.** Recomputed: a0 = (Φ0/B)^1/2 = 0.643 µm at 5 mT and 0.203 µm at 50 mT. With the dirty-limit λ(0)² = ħρ/(πµ0Δ(0)), Δ = 1.764kBTc and ρ = 9.0 µΩ cm, λ ≈ 215 nm and Λ = 2λ²/d ≈ 10 µm for the 90 Å film; for the 122 Å film (ρ = 3.8 µΩ cm, Tc = 3.189 K), λ ≈ 114 nm and Λ ≈ 2.1 µm. Both match S5. a0 ≪ Λ holds. The paper says the lattice is "expected" and that it is "not probe[d] directly by transport"; in a film with Tc inhomogeneity a disordered vortex arrangement is also possible, but the claim is stated as an expectation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: Plastic-creep barrier 70–200 K of the same order as U0

**Claim (verbatim).** "For the 90 Å film, the estimated barrier, 70–200 K, is of the same order as the measured U0/kB = 140–320 K [29]." (Sec. III C, p. 5)

**Internal evidence.** Recomputed: ε0d = Φ0²/(2πµ0Λ) with Λ = 10.3 µm gives 5.3 × 10⁻²⁰ J, or 3.8 × 10³ K; × 2.65 = 1.0 × 10⁴ K; ÷ 16π gives 200 K; ÷ 2.8 (V-layer-only sheet resistance, S2) gives about 71 K. All agree with S5. The ranges overlap.

**Literature.** The ε0d/16π dislocation-pair scale and the logarithmic field dependence are taken from [41] (C-010, not opened) and [42] (C-014, abstract only, which does not give the prefactor). The numerical prefactor is therefore not verified in this run.

**Alternatives.** "Same order" is a loose test: with a factor-of-two uncertainty in R□ (B-02), a factor-2.8 range from the Pd cap and an unverified prefactor, agreement within a factor of a few is expected for many mechanisms with the vortex-energy scale.

**Standard practice.** P-22 (propagated uncertainty) is handled by quoting a range.

**Strongest reading.** As written: order-of-magnitude consistency.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S2, S5

### D-07: Zero-field nonlinearity at 1 mA

**Check.** Fig. 5(b) shows V ∝ I^a with a = 1.98, 1.16, 1.03 at 2.125, 2.150, 2.175 K; S5 states that a ≈ 2.0 rests on two currents (0.1 and 1 mA) because the 0.01 mA point is below three times the noise. Fig. 5(a) shows curves at the three currents approaching each other above about 2.2 K, with small remaining differences. The observation is as stated, with the two-point exponent disclosed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: A hop over one vortex spacing gains 8–23 K at 1 mA

**Check.** f a0/kB = KΦ0a0/kB with K = 0.24 A/m: at 5 mT (a0 = 0.643 µm) 0.24 × 2.068 × 10⁻¹⁵ × 0.643 × 10⁻⁶ / 1.381 × 10⁻²³ = 23 K; at 45 mT (a0 = 0.214 µm) 7.7 K. With kBT corresponding to about 2 K, "several times kBT" holds. The value of K rests on the point-contact model of S1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-09: ε0d at least 4 times larger in the 122 Å film

**Check.** ε0d ∝ Tc/R□ (S2). From Table II: (3.189/3.10)/(2.125/9.98) = 4.8; S2 gives 4.9–11 (edge rows) and 4.3–6.0 (diagonal rows) depending on the Pd parallel conduction. "At least 4" covers every case.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-10: Hence a softer vortex lattice

**Claim (verbatim).** "This film has a higher sheet resistance and a lower transition temperature Tc, and hence a softer vortex lattice." (Abstract)

**Internal evidence.** The sheet resistance is higher by a factor 3.2 (edge rows) or 2.8 (diagonal), and Tc is lower (Table I, II). Through the dirty-BCS relations ε0d ∝ Tc/R□, the estimate (D-09) follows. The vortex lattice itself is not measured; the conclusions say "its estimated vortex-lattice energy is at least 4 times smaller", which is the accurate form. The abstract drops "estimated".

**Literature.** The dirty-limit penetration depth is standard (Tinkham [7], not opened; recomputed here in D-05).

**Alternatives.** The dirty-BCS λ could be wrong for a proximity bilayer (S2 brackets this with the two Pd-conduction limits); even at the extremes the ratio is ≥ 4.3.

**Standard practice.** P-11 (independent measurement): none; a direct measurement of λ (e.g. two-coil mutual inductance) would make it independent.

**Strongest reading.** By standard dirty-limit estimates, the 90 Å film's vortex-lattice energy scale is at least 4 times smaller. That is the claim's substance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II, S2, S5

### D-11: Agrees with the weak broadening of the 122 Å tail

**Check.** A stiffer lattice (D-09) and the absence of tail broadening (C-01) are consistent, and "agrees with" claims only that. Since the mechanism in the 90 Å film is not settled (D-04), this is consistency, not a test, which is how it is phrased.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 9 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (G-03)
- Registry changes made in this phase: none
