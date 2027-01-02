# Scrutiny, group D: Thermal Hall response

### D-01: Sign change of kappa_xy

**Claim (verbatim).** "The low-ﬁeld slope of κxy (H) is negative below ∼ 3 K, crosses through zero near T ≈ 3.3 K, and becomes positive at higher temperatures" (Discussion, p. 6; Fig. 4b,d)

**Internal evidence.** Fig. 4b shows curves from 3.0 to 4.0 K in 0.1 K steps evolving continuously from negative to positive slope, and the inset of Fig. 4d crosses zero at about 3.35 K. The smooth, ordered evolution is strong internal evidence. The antisymmetrization of the thermal data is not described, which keeps confidence at Medium.

**Literature.** No outside source is needed for this check.

**Alternatives.** Longitudinal pick-up is even in H and removed by antisymmetrization; calibration differences between the two thermometers in field are not excluded.

**Standard practice.** Checklist P-2, P-5, P-17; see the close-out in 05_methods.md.

**Strongest reading.** κ_xy at low field changes sign near 3.3 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b and inset of 4d
- **Summary:** The slope changes sign smoothly near 3.3 K across eleven temperatures.

### D-02: Where kappa_xy is largest

**Claim (verbatim).** "with |κxy | largest at low temperatures and intermediate ﬁelds." (Discussion, p. 6)

**Internal evidence.** |κ_xy| reaches about 5 W/(m K) at 8 K and 3 T (Fig. 4a), against at most about 0.11 at 4 K (Fig. 4b) and less at lower T. The Results section itself places the maximum at 8-10 K.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-9; see the close-out in 05_methods.md.

**Strongest reading.** The largest values are at 8 K, which is low on the 0.5-20 K scale but not at the lowest temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a against 4b
- **Would settle it:** Say that the maximum is at 8 K.
- **Summary:** The largest values are at 8 K, about fifty times those below 4 K; 'low temperatures' is right only in a loose sense.

### D-03: Suppressed, sign-changing Lorenz ratio

**Claim (verbatim).** "We further ﬁnd a pronounced low-temperature suppression of both Lxx and Lxy and a sign-changing transverse Lorenz ratio" (Abstract; Fig. 4e,f)

**Internal evidence.** Fig. 4f gives Lxy/L0 from about -0.3 to +1 between 3 and 5 K, ordered in field. No ρ_xy or σ_xy data appear anywhere, although Methods say Hall voltage was measured and Discussion describes ρ_xy. The ratio therefore cannot be recomputed or audited. The Lxx half of the sentence is judged in C-05.

**Literature.** No outside source is needed for this check.

**Alternatives.** A sign change in σ_xy instead of κ_xy is excluded for the low-field κ_xy sign (D-01) but the ratio depends on both.

**Standard practice.** Checklist P-1, P-10, P-16; see the close-out in 05_methods.md.

**Strongest reading.** The transverse thermal signal changes sign near 3.3 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4f; Fig. 2 (no Hall data)
- **Would settle it:** Publish ρ_xy(H,T) and the conversion to σ_xy with uncertainties.
- **Summary:** The sign change of kappa_xy is shown; the ratio needs sigma_xy, which is never shown, and the Lxx suppression is not established.

### D-04: Transverse ratio near unity in region II

**Claim (verbatim).** "the normalized transverse Lorenz ratio crosses zero and approaches values of order unity" (Results, p. 6; Fig. 4f)

**Internal evidence.** Fig. 4f reads 0.85-1.08 at 5-7 K for all fields. It cannot be recomputed without σ_xy.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-16; see the close-out in 05_methods.md.

**Strongest reading.** As plotted, Lxy/L0 is about 1 at 5-7 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Show σ_xy.
- **Summary:** The plotted values are close to one at 5-7 K, but their denominator is not shown.

### D-05: Maximum of Lxy at the transition

**Claim (verbatim).** "Lxy /L0 exhibits a pronounced maximum, which reﬂects that emergent heat carriers in this regime have the same chirality as their counterparts in regime II." (Results, p. 6; Fig. 4e)

**Internal evidence.** At 8 K, 3 T: κ_xy ≈ 5 and κ_xx ≈ 30 W/(m K) (Figs. 4a, 3b), a thermal Hall angle near 0.17. Lxy/L0 = 25 implies σ_xy ≈ κ_xy/(25·L0·T) ≈ 1e6 S/m, against σ_xx ≈ 2.4e7 S/m (angle 0.04). So the thermal Hall angle is about four times the electrical one. This rests on one temperature with error bars of about a third.

**Literature.** No outside source is needed for this check.

**Alternatives.** Phonon or magnon thermal Hall effect; calibration fault at one setpoint.

**Standard practice.** Checklist P-7, P-11; see the close-out in 05_methods.md.

**Strongest reading.** κ_xy and the ratio peak at the 8 K setpoint with the same sign as at 5-7 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,e
- **Would settle it:** Repeat points at 8-10 K and show σ_xy.
- **Summary:** A large kappa_xy at 8 K is plotted; same sign does not identify the same kind of carrier.

### D-06: Non-electronic channel dominates at low T

**Claim (verbatim).** "demonstrating that the dominant low-temperature transverse channel is largely decoupled from the electronic Hall conductivity and that a non-electronic contribution plays a major role" (Results, p. 6)

**Internal evidence.** In the elastic limit, electrons obey WF band by band, so a ratio that is negative would point to a non-electronic term (neutral carriers can add a transverse signal of either sign). The premise cannot be checked: σ_xy is never shown, and the same setup gives a longitudinal ratio that would violate WF itself (C-05).

**Literature.** No outside source is needed for this check.

**Alternatives.** Instrumental offsets; an error in the sign or size of σ_xy; a phonon or magnon thermal Hall effect (allowed, not tested).

**Standard practice.** Checklist P-4, P-16; see the close-out in 05_methods.md.

**Strongest reading.** If the plotted ratio is right, a non-electronic transverse term is needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Show σ_xy, and model the multiband electronic κ_xy or isolate a lattice or magnon term.
- **Summary:** The inference is reasonable if the ratio is right, but sigma_xy is never shown and the low-temperature thermal data are not validated.

### D-07: Two contributions of opposite sign

**Claim (verbatim).** "The sign reversal reveals that at least two heat-carrying channels with opposite chiralities coexist at low temperatures" (Results, p. 6)

**Internal evidence.** Opposite-sign contributions weighted differently with T are the usual reading. In Cu(1,3-bdc) a sign reversal arises from magnon bands of one system with alternating Chern flux [C-005].

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-4; see the close-out in 05_methods.md.

**Strongest reading.** κ_xy contains terms of opposite sign whose balance changes with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-005
- **Would settle it:** Spin-wave or band calculation.
- **Summary:** A sign change indicates competing contributions, which can be bands of one kind of carrier rather than two channels.

### D-08: Two energy bands

**Claim (verbatim).** "likely coming from two diﬀerent energy bands" (Results, p. 6)

**Internal evidence.** The Author Contributions say a two-band magnon theory was developed; the paper contains no such theory, equation or comparison.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-4; see the close-out in 05_methods.md.

**Strongest reading.** No band structure or magnon calculation is shown, although a two-band magnon theory is credited in the contributions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results, p. 6; Author Contributions
- **Would settle it:** Present the two-band magnon calculation.
- **Summary:** No band structure or magnon calculation is shown, although a two-band magnon theory is credited in the contributions.

### D-09: Stripe in the kappa_xy map

**Claim (verbatim).** "a horizontal stripe between 8 and 10 K highlights a maxima in κxy at the ferrimagnetic–paramagnetic criticality" (Results, p. 6; Fig. 4c)

**Internal evidence.** Measured temperatures nearby are 7, 7.5, 8, 10 and 12 K; Fig. 4d shows the slope high only at 8 K.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-5, P-11; see the close-out in 05_methods.md.

**Strongest reading.** κ_xy is largest at 8 K among measured temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Mark measured temperatures on the map.
- **Summary:** The stripe is interpolation around one high temperature point at 8 K.

### D-10: Non-monotonic, sign-changing kappa_xy

**Claim (verbatim).** "The transverse thermal Hall conductivity κxy changes sign and evolves non-monotonically with temperature" (Introduction, p. 2; Fig. 4)

**Internal evidence.** Figs. 4a-d are mutually consistent in sign and size. The sharpness of the 8 K maximum rests on one point, but non-monotonicity also appears from the sign change and the smaller values above 10 K.

**Literature.** No outside source is needed for this check.

**Alternatives.** No separate physical alternative bears on this statement beyond what is said above.

**Standard practice.** Checklist P-9; see the close-out in 05_methods.md.

**Strongest reading.** The data show a sign change near 3.3 K and a maximum at 8 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-d
- **Summary:** The data show a sign change near 3.3 K and a maximum at 8 K.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
