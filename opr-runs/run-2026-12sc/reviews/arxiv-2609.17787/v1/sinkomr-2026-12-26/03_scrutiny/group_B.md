# Group B: levitation and lifetime

### B-01: stable levitation

**Check.** Lift-off, a lifetime series (Fig. 2b), camera tracks (Fig. 3) and resolved mechanical peaks (Fig. 4a) show a trapped object over tens to hundreds of seconds, limited by heating as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2–4
- **Summary:** Several independent observations show a trapped, free levitator.

### B-02: lift-off at 1 A, three times gravity

**Check.** No force calculation, position or data are given for the factor of 3, and the force in a quadrupole trap depends on where the object sits relative to the centre, which is not stated (P-16).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** the force-against-height calculation at 1 A with the substrate position.
- **Summary:** The force ratio is asserted without the position or calculation it depends on.

### B-03: maximum levitation about 600 s

**Check.** The only dark lifetime data (Fig. 2b) reach 175 s at 2 A, and Fig. 2(c) under light reaches 96 s. No 600 s run is shown; it may come from another device or aperture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b, c)
- **Would settle it:** the conditions and record of the 600 s run.
- **Summary:** No figure or condition supports the 600 s value.

### B-04: device-to-device variation and [29]

**Claim (verbatim).** In the registry (p. 7).

**Internal evidence.** No lifetimes for more than one device are shown (P-18).

**Literature.** Ref. [29] measures the force needed to detach metallic microparticles from engineered silicon surfaces and finds distributions of that force [C-003]. It is about adhesion before lift-off, not about lifetime once levitated; a search of the text for lifetime and levitation time found nothing.

**Alternatives.** Lifetime spread can follow from sphere deformation, position in the trap or trapped flux.

**Standard practice.** A table of lifetimes per device.

**Strongest reading.** The authors observed variation; no data show its size, and [29] does not explain it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-003
- **Would settle it:** lifetimes at fixed conditions for the devices measured.
- **Summary:** No data are shown and the cited adhesion study does not concern levitation lifetime.

### B-05: lifetime linear in pinhole area

**Claim (verbatim).** In the registry (p. 7).

**Internal evidence.** No aperture series is shown; only the 2 mm pinhole is described (P-9).

**Literature.** For an energy budget ΔE and absorbed power P the lifetime is ΔE/P [C-001]. Radiation admitted through an aperture grows with its area A, so the expected law is lifetime ∝ 1/(P_0 + kA): it falls with area, and it is not linear.

**Alternatives.** "Linear" may mean that the heating rate 1/t is linear in A. As written it says the opposite trend from the one the argument needs.

**Standard practice.** Lifetime for several diameters, with the fit.

**Strongest reading.** Aperture size affects lifetime; the form of the dependence is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; C-001
- **Would settle it:** lifetime (or its inverse) against pinhole area for at least three diameters.
- **Summary:** No aperture data are shown, and the stated linear scaling is not the one radiative heating predicts.

### B-06: room-temperature radiation dominates

**Claim (verbatim).** In the registry (p. 7).

**Internal evidence.** The only support offered is B-05.

**Literature.** A single sphere from an earlier study levitated for hours with a pinhole and no laser [C-001], which shows such a trap can have a small dark heat load but does not measure this one.

**Alternatives.** Vibration-driven motion and eddy-current or flux-motion dissipation in a field-immersed superconductor could also heat it; none is tested (P-7).

**Standard practice.** The aperture series, or a run with the window blanked.

**Strongest reading.** Thermal radiation is the leading candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p. 7; C-001
- **Would settle it:** lifetime with the 30 K aperture closed or varied, data shown.
- **Summary:** The attribution rests on an aperture dependence that is not shown.

### B-07: lifetime falls with trap current

**Check.** Seven points from 2 to 5 A fall from 175 s to 54 s, nearly linearly (Fig. 2b, read from the vector coordinates). One device and one run per current appear, with no error bars (P-18); the trend is far larger than any plausible scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** A clear monotonic trend over a factor of three in lifetime.

### B-08: field at the spheres and deformation

**Check.** Estimate: at a radius near 0.3 mm (from Fig. 1a) the radial field is b r = 12 T A⁻¹ m⁻¹ × 3 A × 3×10^-4 m ≈ 11 mT, so the spheres sit in a field that grows with current, against a lead critical field of 80 mT (803 Oe at T = 0 [C-004]). A falling transition temperature with current is therefore expected. The role of deformation is offered as a possibility ("can").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 1(a); C-004
- **Summary:** Off-centre spheres see a current-dependent field, as the argument says.

### B-09: Eq. (3) cited to [30]

**Check.** Ref. [30] measures pure monocrystalline lead and reports a strongly positive deviation from the parabolic law [C-004]. The spheres are 90Pb10Sn, which ref. [14] calls a type-II superconductor [C-007]. Eq. (3) is the textbook approximation; [30] is not a source for it for this material. It is used only qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13; C-004; C-007
- **Would settle it:** cite a source for the parabolic law and state it is an approximation for the alloy.
- **Summary:** The cited work is on pure lead and reports departures from the parabola.

### B-10: lifetime inversely proportional to power

**Claim (verbatim).** In the registry (p. 7).

**Internal evidence.** Levitator points from the vector coordinates of Fig. 2(c), as (P in nW, t in s): (42, 96), (50, 80), (60, 58), (73, 46), (87, 34), (104, 24), (125, 14), (149, 14), (179, 10). The inset adds three points beyond the main axis: (214, 8), (255, 6), (306, 4). Inverse scaling needs t·P constant; it runs 4030, 4030, 3500, 3340, 2960, 2500, 1750, 2090, 1790, 1710, 1530, 1220 nJ, a factor of 3.3. The end points (42 and 306 nW) give t ∝ P^-1.6. Adding a dark heat load makes t·P rise with P, not fall.

**Literature.** For the single sphere, t = a/(b + n) fitted well at low flux and lifetime dropped suddenly above a threshold [C-001].

**Alternatives.** Heating from light falling outside the coating as the beam position drifts, or quasiparticle effects, could steepen the dependence.

**Standard practice.** A fit of 1/t against P (P-16).

**Strongest reading.** Lifetime falls with power, faster than inversely over 40–300 nW.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** plot 1/t against incident power with repeated runs.
- **Summary:** The plotted points fall as about P^-1.6, not P^-1.

### B-11: inset shows the same data on logarithmic axes

**Claim (verbatim).** In the registry (Fig. 2 caption).

**Internal evidence.** The sphere data give a check within the paper: the main panel places the sphere points with lifetimes of 123 and 189 s at about 0.07 nW, and the inset places them at the same power only if its lower tick is 10^-3 (with 10^-2 they would be at about 0.3 nW). In the PDF's vector coordinates the inset's two x ticks, labelled 10^-2 and 10^2, are 49.9 pt apart (12.5 pt per decade). The main panel's levitator powers step by a factor 1.195, and the matching inset points step by 0.78 pt, which is 10.0 pt per decade. The labelled ticks therefore span five decades: with the 10^2 label kept, the other tick is 10^-3. On that reading the inset levitator points start at 42–43 nW, matching the main panel.

**Literature.** With 10^-3, the sphere points run from about 11 to 84 pW, matching the fluxes of ref. [15], (3–26)×10^6 photons/s, divided by 0.1 [C-001]. With the printed labels they would be up to six times higher.

**Alternatives.** The other label could be the wrong one; the agreement of both series with the 10^-3 reading rules that out.

**Standard practice.** Axis labels that agree between panels (P-17).

**Strongest reading.** The data are the same; the inset's x axis is mislabelled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c) and inset; C-001
- **Would settle it:** correct the inset tick label.
- **Summary:** The inset's lower power tick must be 10^-3 nW, not 10^-2 nW.

### B-12: "several nanowatts" for tens of seconds

**Check.** 3×10^11 photons/s × hc/λ (3.12×10^-19 J at 637 nm) = 94 nW. Fig. 2(c) shows 34 s at 87 nW and 24 s at 104 nW. "Several nanowatts" is wrong by more than an order of magnitude; the data support "about 100 nW".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 2(c)
- **Would settle it:** correct the unit or state the power.
- **Summary:** The photon rate and the figure give about 100 nW.

### B-13: resilience to light due to the coating

**Claim (verbatim).** In the registry (p. 8).

**Internal evidence.** Fig. 2(c): the levitator lasts 96 s at 42 nW; the sphere data lie below 0.1 nW.

**Literature.** Sphere data are from [15], directly illuminated, with a sudden lifetime drop at high flux [C-001]. The 10% efficiency used to convert them is an assumption; without it the sphere powers would be lower still.

**Alternatives.** On the levitator the beam also does not fall on a superconductor at all: the spheres are some 0.3 mm away, joined by silicon. Coating and separation are not separated (P-6).

**Standard practice.** An uncoated device of the same geometry.

**Strongest reading.** At comparable lifetimes of about 100 s the levitator takes hundreds of times more probe power than the directly lit sphere (42 nW against about 0.08 nW).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); C-001
- **Would settle it:** lifetime against power for an uncoated levitator of the same shape.
- **Summary:** Higher tolerance is shown; crediting the coating rather than the beam's distance from the superconductor is not tested.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 5 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06, B-13
- Registry changes made in this phase: none
