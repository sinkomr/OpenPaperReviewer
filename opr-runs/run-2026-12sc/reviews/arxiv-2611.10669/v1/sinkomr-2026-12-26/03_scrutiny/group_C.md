# Phase 3: Group C, Critical current and diode effect

### C-01: inflection near 0.3 T

**Check.** Fig. 2b shows the derivative extrema or shoulders at 0.2–0.35 T and Fig. S7 the same for the other polarity. The derivative method is not described. The axis unit, GA cm⁻² T⁻¹, cannot be right: Fig. S7 slopes are a few hundred kA cm⁻² T⁻¹, which is a few GA m⁻² T⁻¹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. S7
- **Summary:** Visible as shoulders or extrema of the derivative at 0.2–0.35 T.

### C-02: two regimes

**Claim (verbatim).** "This reproducible anomaly defines a characteristic magnetic field scale separating two distinct regimes of critical current behavior." (Sec. II, p. 4)

**Internal evidence.** A change of curvature, smooth, at low temperature.

**Literature.** The same platform shows polarity reversal with field [C-004].

**Alternatives.** Entry or rearrangement of in-plane vortices in a 120 nm film gives a weakly temperature-dependent field of order 0.1 T (see C-09).

**Standard practice.** A second observable at that field, such as a thickness dependence (P-7).

**Strongest reading.** Jc(B) changes curvature near 0.25–0.3 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Thickness series: a vortex-geometry field scales strongly with d.
- **Summary:** A change of slope at a reproducible field is shown; two distinct regimes or phases are not.

### C-03: sharp diode signal near Bc2

**Claim (verbatim).** "We identify a sharply enhanced SDE emerging near Bc2 , accompanied by nonreciprocal responses in Tc ." (Abstract, p. 1; Figs. 2c, 2d, S8)

**Internal evidence.** Fig. S8: peaks near the resistive boundary from 2.2 to 3.2 K, mostly with opposite-sign partners at −B (8.6/−6.8 at 3.0 K, 7.2/−5.8 at 2.8 K). A field offset of 1.3 mT on a slope of about 350 kA cm⁻² T⁻¹ gives only 2δB·dJc/dB ≈ 0.9 kA/cm², far below the peaks. Fig. 3 shows ΔTc of tens of mK with matching signs. At 1.8 K the boundary lies beyond the 1.5 T range, so the statement rests on higher temperatures.

**Literature.** Field-induced sign changes in this platform are reported in [C-004]; whether that work saw this peak could not be checked (abstract only).

**Alternatives.** Heating or step-size noise would not be expected to give odd-in-B partners; out-of-plane rectification is addressed in E-05.

**Standard practice.** Repeated sweeps, step size and error bars are absent (P-10, P-2); peaks are one to three points wide.

**Strongest reading.** As written, for one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; paper: Fig. 3
- **Summary:** Peaks near the boundary recur at several temperatures with roughly odd field parity and are too large for a small field offset.

### C-04: distinct from vortex contribution

**Claim (verbatim).** "Importantly, both components are measured under the nominally in-plane magnetic field and are physically distinct from the angle-antisymmetric, out-of-plane-vortex-induced contribution discussed in connection with Fig. 1(d)." (Sec. II, p. 4)

**Internal evidence.** Low field: Fig. S9 at −0.2 T gives 1.3, 1.7, 2.8, 3.5, 4.9 kA/cm² for −1°, −0.5°, 0°, +0.5°, +1°. The θ-odd slope is about 1.8 kA cm⁻² per degree, so 0.1° of error changes ΔJc by about 0.2 kA/cm², small against 2.8. High field: Fig. 1d does not probe it (B-03). Fig. S9 has only ±0.5° steps, far coarser than the 0.1° over which Ic changes by 20–28% at 1.4 T (Fig. S2), and states no temperature for the tilted curves.

**Literature.** [C-001].

**Alternatives.** An odd-in-Bz response confined within |θ| < 0.5° would be missed.

**Standard practice.** Angle sweep at the high-field peak (P-12).

**Reply from the paper, weighed.** The high-field peak is largest at the calibrated zero and keeps its sign at ±0.5° (Fig. S9; E-05). Sec. III claims only that the high-field response is "diﬀicult to explain solely by out-of-plane vortex rectification" and states that "vortex-related and other orbital mechanisms cannot be excluded". The conclusions therefore carry the limit that the firmer wording here omits, so the finding is a caveat on this sentence.

**Strongest reading.** The low-field component at θ = 0 is not an alignment artefact; the high-field peak is largest near the calibrated zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9; paper: Fig. S2; paper: Fig. 1d; paper: Sec. III, p. 5–6
- **Would settle it:** ΔJc(θ) at the high-field peak in 0.1° steps on both sides of zero.
- **Summary:** Bounded for the low-field component; for the high-field one it is not shown by the critical-field decomposition and rests on a coarse tilt test.

### C-05: low-field component and reversal

**Claim (verbatim).** "The low-field component exhibits a nearly temperature-independent magnitude and undergoes a polarity reversal near 0.3 T at all temperatures below Tc , consistent with previous reports on Nb/V/Ta superlattices [4]." (Sec. II, p. 4; Fig. S8)

**Internal evidence.** Fig. S8 (1.8–3.2 K): the lobe at 0.15–0.2 T is 2–3 kA/cm² at all temperatures and crosses zero near 0.25–0.3 T. At 3.4 K, Fig. 2a shows Jc vanishing by 0.3 T, so no reversal can be established; Fig. S8, described as the full temperature range, omits it.

**Literature.** Kawarazaki et al. report a sign reversal with field [C-004] (abstract).

**Alternatives.** Not applicable to the observation.

**Standard practice.** State the temperature range (P-9).

**Strongest reading.** Reversal near 0.3 T from 1.8 to 3.2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; paper: Fig. 2a; C-004
- **Would settle it:** Show the 3.4 K curve and limit the statement to 1.8–3.2 K.
- **Summary:** Holds for 1.8–3.2 K; no reversal can be seen at 3.4 K, which is below Tc and missing from Fig. S8.

### C-06: reversal coincides with inflection

**Check.** Zero crossings (0.25–0.3 T) and derivative shoulders (0.2–0.35 T) overlap within the 0.05 T spacing. This is a coincidence of position, not a shown common cause, and the paper calls it a phenomenological correlation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. S8
- **Summary:** Both lie at 0.2–0.35 T within the point spacing.

### C-07: suppression by 0.5 degree tilt

**Claim (verbatim).** "the high-field diode signal exhibits extreme angular sensitivity and is strongly suppressed by an out-of-plane field tilt of only 0.5◦" (Sec. II, p. 5; Fig. S9)

**Internal evidence.** Fig. S9: 8.6 kA/cm² at 0.5 T (0°, 3 K); at −0.5° a 4.0 peak at 0.4 T, at +0.5° 3.3 at 0.35 T. The SM says the sharp effect "does not appear"; the data show it roughly halved and moved, or a different low-field lobe. Temperatures of the tilted curves are not given.

**Literature.** None needed.

**Alternatives.** A temperature difference between data sets, or a shift of the boundary at high current with tilt.

**Standard practice.** Same temperature, stated (P-9).

**Strongest reading.** A 0.5° tilt reduces the largest peak by about half.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9
- **Would settle it:** State the temperature of the tilted sweeps and extend them past the boundary.
- **Summary:** At ±0.5° a smaller peak (3–4 against 8.6) remains at lower field; the temperature of the tilted data is not stated.

### C-08: no superfluid density gradient

**Claim (verbatim).** "superlattice is periodic and lacks a macroscopic thickness gradient that would induce a superfluid density gradient" (Sec. II, p. 5)

**Internal evidence.** Only the nominal stack. No depth-resolved characterization. The paper itself notes inequivalent vacuum and substrate interfaces.

**Literature.** Levichev et al. [C-011] show that a gradient of superconducting density across the thickness gives the effect, and expect it in structures with "artificial or intrinsic inhomogeneities".

**Alternatives.** MgO-interface disorder, Ta surface oxidation, strain relaxation over 120 nm.

**Standard practice.** Depth profile, or inverted stacking order (P-5).

**Strongest reading.** No gradient was designed in.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 5; C-011
- **Would settle it:** STEM/EELS depth profile, or films with inverted stacking and capping.
- **Summary:** Nominal periodicity does not exclude a top-to-bottom asymmetry from substrate, surface oxide or strain; none is measured.

### C-09: screening mechanism and field scales

**Claim (verbatim).** "the screening-current mechanism alone does not straightforwardly account for the characteristic field scales observed here" (Sec. II, p. 5)

**Internal evidence.** The text compares the few-oersted out-of-plane scale of Hou et al. with in-plane features at 0.3 T and above. For a parallel field the flux enters across the thickness d = 120 nm: Φ0/d² = 2.07×10⁻¹⁵ / (1.2×10⁻⁷)² = 0.14 T, and Φ0/(dξ) with ξ(1.8 K) ≈ 18 nm = 0.96 T. These are order-of-magnitude scales, not a model, and 0.3 T and the higher peaks fall in or near that range.

The paragraph also gives a second argument that does not depend on the scale: in the barrier-rectification picture the sign is set by field direction and barrier asymmetry, so the reversal near 0.3 T and the sharp enhancement are not expected. That holds for the single-barrier picture of [9].

**Literature.** Hou et al. [C-001] report that the out-of-plane scale applies to their perpendicular-field effect. Sundaresh et al. [C-002] propose field-generated screening currents, with Josephson vortices and non-monotonic field dependence, for multilayers and name Nb/V/Ta work; they also report non-monotonic nonreciprocity with sign changes (in InAs/Al nanowires), so a reversal alone does not exclude screening currents in a multilayer.

**Alternatives.** Screening currents with in-plane vortex entry; edge or surface barriers.

**Standard practice.** Estimate the in-plane scales and test with thickness (P-13).

**Reply from the paper, weighed.** The sentence is hedged ("alone", "not straightforwardly"), it opens with "while vortex-related contributions cannot be excluded", and Sec. III repeats that "vortex-related and other orbital mechanisms cannot be excluded". No conclusion needs narrowing beyond that.

**Strongest reading.** The single-barrier rectification of [9] does not naturally give a sign reversal with field; the field-scale comparison does not bear on screening currents driven by the in-plane field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 5; C-001; C-002
- **Would settle it:** London or GL calculation for a 120 nm film in parallel field with asymmetric surfaces, and a thickness series.
- **Summary:** The sign argument holds against the single-barrier picture only; the scale comparison uses an out-of-plane scale, while in-plane scales for 120 nm are about 0.1–1 T.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-05, C-06, C-07
- Registry changes made in this phase: none
