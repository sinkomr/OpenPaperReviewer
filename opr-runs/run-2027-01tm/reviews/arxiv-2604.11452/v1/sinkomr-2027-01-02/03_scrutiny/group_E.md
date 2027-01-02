# Group E: size, origin and significance

### E-01: order of magnitude larger than conventional magnets

**Claim (verbatim).** "In Co3Sn2S2 devices, the Hall magnetoresistance was an order of magnitude larger than that of conventional magnetic materials" (Abstract)

**Internal evidence.** Table 1: 50.80 Ω against 0.09 to 1.95 Ω, ratios 26 to 560. No figure, temperature or thickness is attached to 50.80 Ω; Fig. 4 peaks near 44 Ω and its Hall saturation is 40.5 Ω, so the value presumably comes from Fig. 1(a) (about 50 Ω). A resistance in ohms scales as ρ/t, so it depends on film thickness and temperature.

**Literature.** 0.09 Ω matches the [Co/Pt]4 jump in Cheng et al. (80.876 to 80.967 Ω) [C-001]. The preprint of Su et al. shows at most about 0.16 Ω, against a Hall amplitude of 0.28 Ω; 0.77 Ω was not found there [C-002]. The 1.20 and 1.95 Ω values could not be checked from abstracts [C-006] [C-007]. Fe3GeTe2, counted as "conventional", is a candidate nodal-line semimetal with large Berry-curvature Hall response [C-008]. Fujiwara et al. had reported, for Co3Sn2S2, a thickness-normalized ratio ρasym/ρxx more than an order of magnitude above other materials [C-003].

**Alternatives.** Thinness alone raises R. For Co/Pt, ρ estimates still favour Co3Sn2S2: 0.09 Ω × 18.4 nm = 0.17 µΩ cm against 40.5 Ω × 17.4 nm = 70 µΩ cm (using the total Pt/[Co/Pt]4/Pt stack, a rough bound).

**Standard practice.** Compare a normalized quantity with temperatures and thicknesses (P-17, P-13).

**Strongest reading.** The raw resistance here is far above the four tabulated values, and Co3Sn2S2 gives a much larger effect than Co/Pt even after thickness scaling. The normalized comparison of Fujiwara et al. [C-003] makes it likely that the conclusion survives for this material, but the paper neither cites it nor gives the quantities for its own devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-001; C-002; C-003; C-008
- **Would settle it:** Table of ρasym/ρxx with thickness, temperature and source figure for each entry.
- **Summary:** Holds for raw ohms; the comparison is not size-independent, its class of "conventional" is loose and one value was not found.

### E-02: correlation with Berry phase

**Claim (verbatim).** "this Hall magnetoresistance originates from an additional electric field distribution induced by the transverse giant AHE through the domain wall, which can be directly correlated to the Berry phase of topological Weyl bands" (Abstract)

**Internal evidence.** The signal is tied to the Hall resistance (Fig. 4, D-02). No measurement here separates intrinsic from extrinsic Hall contributions.

**Literature.** The anomalous Hall conductivity of Co3Sn2S2 is attributed to intrinsic Berry curvature, from its insensitivity to temperature and conductivity and from calculations [C-009]; the same link to antisymmetric MR is drawn in [C-003].

**Alternatives.** Extrinsic scattering in thin flakes could add to the Hall signal. This would change the share, not the existence, of a Berry-phase contribution.

**Standard practice.** A ρyx against ρxx scaling on the devices used would be good to have.

**Strongest reading.** As written, relying on the literature for this material.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** R* follows the Hall signal, whose Berry-curvature origin in this compound is established in the cited work.

### E-03: topology raised the effect tenfold

**Claim (verbatim).** "The topologically-enhanced Berry phase in Co3Sn2S2 elevated the Hall magnetoresistance by an order of magnitude." (p. 7)

**Internal evidence.** No comparison isolates topology: materials, thicknesses and temperatures all differ, and the measure is raw resistance (E-01). The effect is set by ρAH/t.

**Literature.** A large Hall angle in Co3Sn2S2 is established [C-009]. Fe3GeTe2 in the comparison also has a Berry-curvature Hall response [C-008], so the table does not split topological from non-topological materials. Fujiwara et al. attribute the large normalized value to the large Hall angle from intrinsic AHE [C-003].

**Alternatives.** Smaller thickness, higher resistivity.

**Standard practice.** Normalize by size and compare Hall angles (P-17, P-8).

**Strongest reading.** R* is large because the anomalous Hall resistance of these flakes is large, and that compound's AHE is Berry-curvature driven.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-008; C-009
- **Would settle it:** Hall angle or ρAH/ρxx side by side for all materials in Table 1.
- **Summary:** A large Hall response explains the size; the table does not isolate topology or a tenfold gain from it.

### E-04: multi-resistance-state application

**Claim (verbatim).** "providing a giant Hall magnetoresistance effect for multi-resistance-state modulation in future spintronics applications" (p. 7)

**Internal evidence.** Fig. 4(c,d) shows several R* values during one reversal at 162.2 K. No test of holding a level with the field removed, of repeatability or of write and read is shown (P-10). The effect in field cooling is confined to about 155-176 K (Fig. 1).

**Literature.** Step-engineered devices with three states are reported [C-007].

**Alternatives.** Transient intermediate states of a sweep.

**Standard practice.** Remanent states and cycling.

**Strongest reading.** Intermediate resistance values occur during reversal near TC, which motivates a device study.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 4
- **Would settle it:** Set several R* levels, remove the field, and cycle.
- **Summary:** Multiple values are seen during a sweep; their stability and repeatability are not tested.

### E-05: what is new relative to earlier studies

**Claim (verbatim).** "These studies provided fundamental understanding on the similar magnetic field-dependent behaviors in ferromagnetic state. However, in our study, R* occurs in multi-domain wall states." (p. 6)

**Internal evidence.** The paper's own data are in multi-domain states. The contrast drawn is that [20-25] are not.

**Literature.** Cheng et al. [20] report antisymmetric MR in [Co/Pt]n multilayers with several bubble domains before turning to a single-wall sample [C-001]. Su et al. [24] study it explicitly in multidomain textures, with simulations, and say it arises with single or multiple walls [C-002]. Fujiwara et al., not cited, varied the number of walls in Co3Sn2S2 and found the same Hall-equals-antisymmetric-MR relation [C-003].

**Alternatives.** The distinction may be meant as "an analytical relation for uncontrolled walls"; that relation is the circuit identity of D-02.

**Standard practice.** State prior work on the same material (P-10).

**Strongest reading.** The effect is shown here with spontaneous domains near TC in a thin CVT-grown nanoflake, without engineered walls.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** A revised statement of novelty that cites and compares with these works.
- **Summary:** Earlier works, two of them cited here, already treat multi-domain states; a same-material study is not cited.

### E-06: prior Co/Pt studies

**Check.** [20] is a Co/Pt study [C-001]. [21] is a 1961 study of conductivity discontinuities in n-type InSb [C-004], not Co/Pt; it is relevant theory for a Hall discontinuity. Also, [25] calls its effect unidirectional magnetoresistance [C-005], not antisymmetric magnetoresistance as the next sentence implies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-001; C-004
- **Would settle it:** Cite [21] as InSb theory.
- **Summary:** One of the two references cited for Co/Pt is an InSb study.

### E-07: an effective formula for multi-wall cases

**Claim (verbatim).** "Through our concise calculations, we provide an effective formula that directly relates R* to anomalous Hall voltage in multi-domain walls cases" (p. 6)

**Internal evidence.** The formula is not written (D-01). The relation that holds for any wall pattern is the difference identity (D-02); splitting it equally between edges fails in the intermediate state (D-05).

**Literature.** The antisymmetric-part relation is stated as a sum rule in [C-003].

**Alternatives.** Not applicable.

**Standard practice.** State validity conditions (P-15).

**Strongest reading.** R*(CD) − R*(AB) can be obtained from the two Hall signals without knowing the domains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4; C-003
- **Would settle it:** The formula with its conditions.
- **Summary:** Only the edge difference is general, and it is a circuit identity.

### E-08: distinct from two earlier effects in Co3Sn2S2

**Check.** [9] reports field- and magnetization-antisymmetric MR attributed to Weyl-node tilt and the chiral anomaly [C-013]; [15] reports a linear bowtie MR from the conductivity-tensor form of the AHE in uniform samples [C-012]. The present signal vanishes in saturation (Fig. 2), unlike both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The signal disappears in saturation, unlike the two cited effects.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: E-04 set to headline no (an outlook that the abstract does not depend on)
