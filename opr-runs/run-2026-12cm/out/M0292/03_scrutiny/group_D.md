# Group D: stress results

Readings used below come from the embedded figure images. Loads (±0.5 N): at 0 mm, pure mechanical 0, run c −8.2, run a off-centred −2.5, run a centred −5.0; at −10 mm, −30.0, −50.7, −35.5, −40.3. Stresses in Fig. 5d (±0.001 N/mm²). The pure-mechanical curve of Fig. 5d equals load/(area × λ) of Figs. 3–4 to within reading error (area 506.7 mm²: −0.055 both at λ = 0.70), which fixes the stress measure.

### D-01: starting stress

**Claim (verbatim).** "In all three magnetic scenarios, the stress stretch curves originate at approximately -0.02 N/mm2 due to the presence of magnetic interactions at the reference configuration." (Sec. 6, p. 11)

**Internal evidence.** Fig. 5d curves start at −0.011 N/mm². Figs. 3–4 start at −8.2 N, which is −0.016 N/mm². The text agrees with Figs. 3–4 (to one digit) and not with Fig. 5d.

**Strongest reading.** All magnetic curves start at the same non-zero compressive value, −0.011 (Fig. 5d) or −0.016 (Figs. 3–4).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d, Figs. 3d, 4d
- **Would settle it:** the numerical data behind Figs. 3–5.
- **Summary:** Fig. 5d starts near −0.011, not −0.02.

### D-02: off-centred stress at 40%

**Claim (verbatim).** "This scenario reaches a stress of approximately -0.11 N/mm2 at 40% compression." (Sec. 6, p. 11)

**Internal evidence.** Fig. 5d gives −0.109. The point it is built from, −35.5 N (Fig. 3d), gives 35.5/(506.7×0.6) = 0.117 N/mm². The same mismatch affects the other magnetic curves: for run c, Fig. 5d is lower in magnitude than Figs. 3–4 by a nearly constant 3 N (2.8 N at λ = 1, 3.0 N at 0.70, 3.3 N at 0.605), while the mechanical curve agrees.

**Alternatives.** An extra baseline or tare correction applied to the magnetic curves of one figure only would look like this; the paper mentions none.

**Strongest reading.** −0.11 matches Fig. 5d; Figs. 3–4 imply −0.12. No uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d, Figs. 3d, 4d
- **Would settle it:** state which data are correct and what differs between the two figure sets.
- **Summary:** The magnetic curves of Fig. 5d sit about 3 N below the loads in Figs. 3–4.

### D-03: 10% and 20% increases

**Claim (verbatim).** "At 40% compression, scenario one exhibits an approximately 10% increase in stress relative to the mechanical baseline, while scenario two shows an increase of approximately 20%" (Sec. 6, p. 11)

**Internal evidence.** Fig. 5d: 0.109/0.099 = 1.10 and 0.122/0.099 = 1.23, as stated. Figs. 3–4 at −10.16 mm (mechanical ≈ 30.4 N): 35.5/30.4 = 1.17 and 40.3/30.4 = 1.33. The two figure sets give 10/23% and 17/33%.

**Strongest reading.** Both constant-gap curves exceed the mechanical one, the centred more; the percentages are uncertain by at least the figure disagreement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 4d, 5d
- **Would settle it:** reconcile the figures and give run-to-run spread.
- **Summary:** The percentages follow Fig. 5d but Figs. 3–4 give about 17% and 33%.

### D-04: effect of a 5 mm offset

**Claim (verbatim).** "Using the centered configuration (scenario two) as an idealized reference, a vertical offset of only δc = 5 mm in the specimen position results in an approximate 10% reduction in stress at 40% compression." (Sec. 6, p. 11)

**Internal evidence.** 1 − 0.109/0.122 = 11% (Fig. 5d); 1 − 35.5/40.3 = 12% (Figs. 3–4), so the figure disagreement matters little here. The two runs behind the 40% points have the same total shim thickness, so the same magnet separation at every displacement and the same empty-gap correction: a baseline error cancels. The raw runs differ already at zero strain (−2.5 against −5.0 N). The offset at this point is 5.08 mm. A second pair shows the same sign: the b runs (8/0 against 4/4 shims, same magnet gap, offset 2.54 mm) read about 40.5 against 44.5 N at 40% (9% lower) and 4.4 against 6.1 N at zero strain (Figs. 3d, 4d).

**Alternatives.** Differences between the off-centred and centred series from remounting, seating contact, conditioning state or zero drift (no repeat is shown, P-16). A position-dependent magnetic body force on the specimen changes what the lower load cell reads without any change in the material's constitutive response (05_methods.md, Topic 2).

**Standard practice.** Repeat each configuration, ideally with the specimen also offset upward (sign test) (P-7, P-16).

**Strongest reading.** With one specimen and one run per configuration, the load at 40% was about 12% lower with the specimen 5 mm toward the lower magnet, and about 9% lower at 2.5 mm. This is a difference of measured load, not shown to be a difference of material stress.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, 4d, 5d
- **Would settle it:** repeated runs centred, offset down and offset up, with scatter.
- **Summary:** One run per position; a load difference that may be a body-force effect, not material stress.

### D-05: increasing-field stiffening

**Claim (verbatim).** "The yellow curve, corresponding to a centered specimen subjected to a continuously increasing magnetic field as the magnets approach during compression, exhibits an approximately 60% increase in stress relative to the mechanical reference" (Sec. 6, p. 11)

**Internal evidence.** Fig. 5d at λ = 0.6: about 0.158/0.099 = 1.59. Figs. 3–4: 51.0/30.4 = 1.68. This curve depends fully on the unshown baseline: the estimated empty-gap force rises from about 21 to 44 N during the stroke (B-03).

**Alternatives.** Incomplete baseline subtraction would add load that grows as the magnets approach, which has the same shape as the effect.

**Strongest reading.** The corrected load with the closing gap is substantially (roughly 60–70%) above the mechanical curve, for one run, if the baseline subtraction is accurate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Figs. 3d, 5d, Sec. 4.3
- **Would settle it:** the empty-gap curve and the unfilled-silicone run with magnets, processed identically, showing a null.
- **Summary:** Size differs between figures and rests on a baseline that is not shown.

### D-06: why position matters

**Claim (verbatim).** "When the specimen is placed closer to one magnet, it experiences a stronger magnetic field and steeper field gradients. The MR effect increases nonlinearly with magnetic field strength; therefore, even a relatively small shift in position within the field can lead to a noticeable change in stiffness." (Sec. 6, p. 11)

**Internal evidence.** No field-versus-position data. The argument predicts a stronger average field for the offset specimen (by symmetry the midplane is a stationary point), yet the offset specimen shows the lower load. A stronger field giving lower load needs an explanation the paper does not give; magnetic body forces are one.

**Strongest reading.** Position changes the field and gradient at the specimen, and the measured load changed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 6, Fig. 5d
- **Would settle it:** FEMM or coupled FE of both positions, giving field average and net magnetic force.
- **Summary:** The stated mechanism does not by itself give the sign observed.

### D-07: differences attributed to magnetic effects

**Claim (verbatim).** "Because all three scenarios share identical mechanical compression histories, the differences in the load responses can be attributed directly to magnetic effects." (Sec. 5, p. 9)

**Internal evidence.** Platen motion is the same; specimen and protocol are the same. The differences are several N, ordered consistently with magnet gap in Figs. 3–4. Run order and repeatability are not reported.

**Strongest reading.** The gap-ordered differences are very probably magnetic; small differences between single runs are not separated from repeatability.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3–4
- **Would settle it:** the same configuration repeated at the start and end of the series.
- **Summary:** Plausible for the large differences; repeatability is not shown.

## Group D summary

- Verdicts: 0 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
