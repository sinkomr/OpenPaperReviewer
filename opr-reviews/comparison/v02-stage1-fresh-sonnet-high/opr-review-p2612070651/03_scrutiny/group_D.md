# Group D: Nanosecond dynamics and the claimed hierarchy

### D-01: Synchrotron Δq of (0 0 9)

**Check.** Fig. 2d and SI Fig. 5c: Δq reaches about -1.3 × 10-3 Å-1 at about 0.2 ns, sits at about -1.15 × 10-3 Å-1 from 0.5 to 1 ns, and recovers to about -0.25 × 10-3 Å-1 at 100 ns. "Gradually and continuously" describes the recovery after 1 ns; between 0.2 and 1 ns the trace is nearly flat (it loses about 12% of its extremum). The statement is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, SI Fig. 5c
- **Summary:** extremum near 0.2 ns, near-plateau to 1 ns, recovery to 100 ns, as stated.

### D-02: Superlattice maximum suppression near 1 ns

**Check.** Fig. 2e and SI Fig. 5b: ΔI/I about -0.6 from about 0.5 to 1 ns (SI Note 3 gives -0.65 by about 1 ns), recovering to about -0.27 at 100 ns. The instrument response is about 100 ps, so the approach to the extremum (about 0.3 to 0.5 ns) is resolved. Accurate as read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, SI Fig. 5b
- **Summary:** the superlattice falls to about -0.6 by about 1 ns and partly recovers by 100 ns.

### D-03: Charge-order and lattice responses are "not correlated"

**Claim (verbatim).** "Together, these observations show that the … and lattice responses evolve on fundamentally different timescales that are not correlated with one another" (Results, p. 15)

**Internal evidence.** The first part is shown: the (0 0 9) shift peaks near 15 to 16 ps and the superlattice drop continues to about 1 ns (Figs. 2a, 2b, 2e). "Not correlated" is not tested; there is no correlation analysis, and the two traces share features on the longer scale. In the SR data both the lattice and the superlattice responses reach an extremum between 0.2 and 1 ns and both recover over 1 to 100 ns (Δq to about 20% of its extremum, ΔI/I from -0.6 to -0.27). At the time the superlattice is most suppressed (1 ns) the lattice shift is still at about 88% of its maximum. The paper's XFEL trace (Fig. 2a) shows partial recovery to -0.75 × 10-3 Å-1 by 50 ps, whereas the SR trace has -1.3 × 10-3 at 0.2 ns; the two data sets differ in pump geometry, so which describes the lattice at 50 to 200 ps is not clear.

**Literature.** Not applicable.

**Alternatives.** A common slower driver (the heating of the film, D-05) would produce two responses on a similar slow timescale that are correlated through that driver but not through the acoustic strain.

**Standard practice.** A correlation claim is shown by comparing the two traces on one time axis from one experiment (P-8, P-19).

**Strongest reading.** The (0 0 9) shift peaks about 15 ps after excitation and the superlattice continues to fall until about 1 ns, so the strain pulse does not set the superlattice timescale. Correlation between the two on the 1 ns to 100 ns scale is not excluded and is suggested by their common recovery.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2b, 2d, 2e, SI Fig. 5
- **Would settle it:** the two traces from one experiment on one time axis, with the transient temperature estimated.
- **Summary:** different early timescales are shown; "not correlated" is not, and both responses recover together over 1 to 100 ns.

### D-04: The "central result": lattice maximum near 15 ps, charge order maximum near 1 ns

**Claim (verbatim).** "the lattice distortion reaches its maximum and begins to relax within ~15 ps, more than an order of magnitude before the charge order reaches its maximum suppression at ~1 ns" (Discussion, p. 23)

**Internal evidence.** The times are read correctly from the XFEL trace (maximum at 16 ps) and the SR trace (superlattice maximum at about 0.5 to 1 ns): 1 ns / 15 ps = 67, so "more than an order of magnitude" holds. But "begins to relax within ~15 ps" conflicts with the SR data at the same nominal fluence. Fig. 2a has Δq at about -0.75 × 10-3 Å-1 at 50 ps. Fig. 2d has Δq at -1.3 × 10-3 Å-1 at 0.2 ns and -1.15 × 10-3 at 1 ns, 1.5 to 1.7 times larger than the XFEL value at 50 ps. A 100-ps response cannot make an extremum larger than the true maximum of -1.1 × 10-3 at 16 ps, so either the lattice shift grows again after 50 ps or the two data sets have different excitation densities (pump angle 1° against 15°, different spot sizes; C-09). The text (p. 14) says that by 0.2 ns the response "has already entered the relaxation regime", which the SR trace does not show: at 1 ns, when the superlattice is at its maximum suppression, the lattice shift is about 88% of its extremum.

**Literature.** Not applicable.

**Alternatives.** Quasi-static thermal expansion of a heated 100-nm film on a substrate persists until heat leaves the film (the 100-ns recovery in Fig. 2d); an acoustic pulse that has crossed the film does not by itself give a recovery.

**Standard practice.** Agreement of overlapping delays between two experiments before they are merged into one timeline (P-19).

**Strongest reading.** The first maximum of the c-axis strain (about 16 ps, XFEL) precedes the maximum superlattice suppression (about 1 ns, SR) by a factor of about 60. Whether the lattice shift has begun to relax before the superlattice maximum is not settled by the two data sets, which disagree at 50 to 200 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2d, SI Fig. 5c, Results pp. 14-15
- **Would settle it:** one data set that covers 10 ps to 10 ns for both reflections under the same geometry and fluence.
- **Summary:** the 15 ps and 1 ns maxima are read correctly, but the SR lattice shift is still near its maximum at 1 ns and exceeds the XFEL value at 50 ps.

### D-05: The superlattice "continues to independently decay" over about 1 ns

**Claim (verbatim).** "the superlattice intensity continues to independently decay over a timescale of ~1 ns" (Abstract)

**Internal evidence.** The decay itself is shown (Figs. 2b, 2e; D-02). "Independently" means independent of the lattice response; that rests on D-03 and D-04. The one quantity the paper supplies that bears on the origin is the static temperature dependence of this very reflection (SI Fig. 2b): about 11.5 × 10³ (arb.) at 300 K, 4.8 × 10³ at 340 K, 0.2 × 10³ at 390 K. A drop of -0.6 corresponds to an intensity of 4.6 × 10³, i.e. a temperature of about 341 K (interpolated between 340 K and 350 K; ± 5 K reading), a rise of about 40 K; a drop of -0.27 (the value at 100 ns) corresponds to about 318 K, a rise of about 18 K. As an energy check, with seven atoms per formula unit (3R each, about 175 J mol-1 K-1; an assumption I recalled, not a measured value) and 85.8 Å3 per formula unit from the paper's lattice parameters, the volumetric heat capacity is about 3.4 × 10⁶ J m-3 K-1; 40 K in 100 nm needs about 14 J m-2, i.e. 1.4 mJ cm-2, about 38% of the 3.7 mJ cm-2 incident. A thermal explanation is therefore of the right size. The lattice gives a consistent check: Δc/c at 1 ns is about 5.1 × 10-4, i.e. an expansion coefficient of 1.2 × 10-5 K-1 for 40 K, and about 1.1 × 10-4 at 100 ns for 18 K (6 × 10-6 K-1); both are of the order expected for an oxide (recalled, not checked). The paper does not estimate the temperature rise or the absorbed energy, gives no absorption depth, and does not discuss heating. It also shows in the same figure that both signals recover over the same 1 to 100 ns span, as film cooling would produce.

**Literature.** Ref. 25 [C-002] reports that in bulk YbFe2O4 the SHG intensity "exhibits a minor change between 300 and 400 K", the range over which the superlattice peak of SI Fig. 2b falls from 11.5 to about 0.2 (arb.). A thermal rise would therefore weaken the superlattice while leaving the SHG nearly unchanged, which is the pattern in Figs. 2b and 2c.

**Alternatives.** (1) Lattice heating, as above: it reproduces the size, the recovery over 1 to 100 ns and the SHG insensitivity, with no extra mechanism; the energy estimate does not predict the 1 ns rise time, which would be set by the kinetics of the ordering. (2) The slow decay is a charge-order kinetics process, such as the hopping proposed (D-07), launched by electronic excitation; the data shown cannot separate it from (1) because the transient temperature is not estimated or compared. (3) Fluence dependence of the ns decay is not shown (C-04); a thermal origin is nonlinear in fluence through the static curve (about -0.6 at 40 K) whereas the fast response is linear.

**Standard practice.** Before a slow signal is called non-thermal, estimate the temperature rise and compare with the static temperature dependence (P-28; unverified judgement); measure the signal at more than one fluence (P-8).

**Strongest reading.** The superlattice intensity keeps decreasing for about 1 ns, long after the strain pulse has crossed the film (about 16 ps), so the acoustic strain does not set that timescale. Independence from the lattice as a thermal bath is not established, and the size of the signal is what a roughly 40 K temperature rise of the film would give.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2e, SI Fig. 2b, SI Fig. 5; C-002
- **Would settle it:** the SR superlattice trace at several fluences and base temperatures, compared with the static curve, with the absorbed energy density estimated.
- **Summary:** the decay to 1 ns is shown and the strain wave does not set it, but a roughly 40 K film heating accounts for its size and recovery, and "independent" is untested.

### D-06: "The lattice cannot rate-limit charge-order melting"

**Claim (verbatim).** "Because the electronic pathway continues to evolve on its own timescale, well after the lattice distortion has begun to relax, the lattice cannot rate-limit charge-order melting." (Discussion, p. 23)

**Internal evidence.** The premise "well after the lattice distortion has begun to relax" is the one that D-04 finds not secured: in the SR data the lattice shift is near its maximum at 1 ns, when the superlattice is most suppressed. The only lattice coordinate measured is the c-axis strain. Optical phonons and the lattice temperature are not measured. That the superlattice continues to fall after the strain pulse has crossed the film shows that the acoustic strain wave does not pace it; it does not show that no lattice degree of freedom does. The superlattice structure factor is also sensitive to the intra-W-layer displacement (p. 11), a lattice coordinate.

**Literature.** The V2O3 comparison (ref. 51, abstract [C-010]) concerns a transition whose front moves with the strain wave; the contrast is fair for that case. It does not bear on other lattice degrees of freedom.

**Alternatives.** Thermal (phonon-bath) control, D-05; optical-phonon or polaronic distortion, which the 1.4 THz coherent mode itself shows is excited at the earliest times.

**Standard practice.** A statement about "the lattice" is limited to the lattice coordinates measured (P-14).

**Strongest reading.** The c-axis acoustic strain wave does not rate-limit the superlattice decay. "The lattice" in general, in particular its temperature and the intra-layer displacement, is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2d, 2e, p. 11, p. 23; C-010
- **Would settle it:** the same data resolved with the temperature rise, plus a measure of the intra-layer displacement separate from η (resonant diffraction).
- **Summary:** shows the acoustic strain wave is not rate-limiting; the premise of a relaxing lattice is not secured and other lattice coordinates are unmeasured.

### D-07: "Suggesting charge hopping" between the sheets

**Claim (verbatim).** "suggesting charge hopping between the Fe3+-rich and Fe2+-rich sheets within each bilayer" (Abstract)

**Internal evidence.** The inference is from the superlattice intensity alone (D-08). The paper says the intensity "alone cannot distinguish a disordered arrangement from a genuinely homogeneous Fe2.5+ state" (p. 22) and lists resonant scattering, X-ray absorption and diffuse scattering as future work. No measurement of hopping, charge transfer between the sheets or local valence is made. The decay constant (~1 ns) has no hopping rate to compare with.

**Literature.** Ref. 25 [C-002] describes the high-temperature phase as having the same local order with randomized correlation along c, which is the equilibrium analogue the paper cites; that analogue supports a disordered end state and equally a thermal origin of that state (D-05).

**Alternatives.** Heating, with no hopping mechanism needed (D-05); amplitude reduction of η without layer-to-layer randomization; loss of long-range order through domain formation.

**Standard practice.** A mechanism proposed for a slow process comes with a measurement that discriminates it from the alternatives (P-13).

**Strongest reading.** The superlattice intensity falls over about 1 ns; a hopping-driven randomization of the sheet registry is one possible account, among others that the data do not exclude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** paper: p. 22 (the authors' own statement of what the data cannot distinguish); C-002
- **Would settle it:** femtosecond-to-nanosecond diffuse scattering or resonant Fe K-edge scattering, as the paper proposes, together with the thermal estimate.
- **Summary:** the mechanism is argued from one intensity trace and the paper itself says that trace cannot discriminate.

### D-08: The continued decay "must" involve a degree of freedom invisible to in-plane SHG

**Claim (verbatim).** "This continued decay must therefore involve a degree of freedom to which in-plane SHG is insensitive: the progressive randomization, from one W layer to the next, of which sheet is Fe3+-rich" (Discussion, p. 21)

**Internal evidence.** Fig. 2b falls from about -0.075 (3 ps) to -0.16 (50 ps) while the SHG (Fig. 2c) is flat at about -0.25 over the same window. The SHG was measured at 3.2 mJ cm-2, where it is already saturating (SI Fig. 6c), at a different depth sampling and not beyond 50 ps. The step from "a degree of freedom to which in-plane SHG is insensitive" to one particular candidate is not shown; the intermediate possibilities include any quantity that reduces the superlattice intensity without changing d11 (e.g. a thermal amplitude reduction).

**Literature.** Ref. 25 [C-002] reports that bulk SHG correlates with the correlation length along c, "rather than with the crystal symmetry itself", and explains SHG loss at high temperature by cancellation between W layers whose polarization orientations are randomized along [001]. That is the mechanism the paper proposes for the superlattice decay, and in ref. 25 it reduces the SHG, so the claim that the proposed randomization is invisible to in-plane SHG is in tension with the paper's own source. Ref. 25 also shows SHG nearly flat from 300 to 400 K [C-002], consistent with insensitivity to a thermal reduction of the superlattice instead.

**Alternatives.** Heating (D-05); saturation of the SHG response; depth sampling.

**Standard practice.** Show that the candidate degree of freedom alters the superlattice and not the SHG, for example by a calculation of both (P-8, P-27).

**Strongest reading.** Over 3 to 50 ps the superlattice decays further while the saturating SHG response does not change; this fits several mechanisms, one of which is the authors'.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c, SI Fig. 6c; C-002
- **Would settle it:** the SHG at a fluence below saturation, to ns delays, with a calculation of the SHG and superlattice responses to the proposed randomization.
- **Summary:** "must" is not shown; the same flat SHG fits several mechanisms, and the cited bulk work ties SHG to the c-axis correlation the paper invokes.

### D-09: Disordered rather than homogeneous Fe2.5+ at 1 ns

**Claim (verbatim).** "The superlattice intensity alone cannot distinguish a disordered arrangement from a genuinely homogeneous Fe2.5+ state, but we consider the disordered picture more likely." (Discussion, p. 22)

**Internal evidence.** The authors state the data cannot decide. The preference rests on the equilibrium high-temperature analogue (ref. 25) and on the SHG remaining finite (about -0.25) at the plateau (SI Note 4 says "a large ab-plane SHG response survives"), which fits a state that retains polar order locally but equally a partial reduction of η. No measurement is offered.

**Literature.** Ref. 25 [C-002] supports the equilibrium picture for the high-temperature phase, not for the photoexcited state.

**Alternatives.** A homogeneous or partially averaged valence state; a thermally disordered state.

**Standard practice.** Resonant or spectroscopic evidence of local valence (P-13), which the authors name as needed.

**Strongest reading.** The photoexcited state at 1 ns has lost most of its periodic charge correlation, and which of the disordered or averaged states it is, is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 22, SI Note 4; C-002
- **Would settle it:** Fe K-edge resonant scattering or X-ray absorption at 1 ns delay.
- **Summary:** a preference stated while the paper says the data cannot decide; supported only by analogy.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05 (F-03), D-08 (D-07), D-06
- Registry changes made in this phase: none
