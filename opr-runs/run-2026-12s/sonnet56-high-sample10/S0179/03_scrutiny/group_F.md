# 03 Scrutiny, group F: Mechanism and conclusions

### F-01: Reversal is not an SHC sign change

**Claim (verbatim).** "the reversal of SOT polarity does not originate from a sign change of the SHC" (Abstract; p. 11)

**Internal evidence.** Within the model the conductivity is positive at all four c. The model is an ordered, uniformly strained Mn1.5Co1.5Ga cell; the 3 nm film has half the M_s of the 6 nm film and is called more disordered by the paper.

**Literature.** A single Co2MnGa layer reverses its torque sign with current axis [C-001]; FeTb reverses with composition near compensation [C-005].

**Alternatives.** Sign change of the conductivity from composition or disorder at 3 nm; a different current axis; an interface torque of opposite sign [C-004]; ferrimagnetic compensation. None is excluded by measurement.

**Standard practice.** Calculations with the measured composition and disorder; experimental tests of the alternatives. (P-4, P-11, P-15)

**Strongest reading.** Uniform tetragonal distortion of the modelled alloy does not reverse its intrinsic conductivity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); C-001; C-005; C-004
- **Would settle it:** A torque measurement that varies c at fixed thickness and interfaces.
- **Summary:** Holds for the calculated strain series only, not for whatever differs in the 3 nm film.

### F-02: Phenomenological strain profile

**Claim (verbatim).** "We describe this behavior using a phenomenological lattice distortion profile" (p. 11; Eqs. (3), (4); Fig. 1(f))

**Internal evidence.** Eq. (4) is the correct average of Eq. (3). A refit with the quoted t_s, t_r passes the five points with 0.009 Å rms and needs c0 ≈ 0.65 Å, c∞ ≈ 5.73 Å, neither reported. But Eq. (3) sets c(0) = c∞: the layer at the GaAs interface is the least distorted at every thickness, and every film shares one profile c(z), so upper layers never relax what lies below. The fitted c∞ is also below the 5.77 Å of cubic Co2MnGa.

**Literature.** Epitaxial strain from a substrate is usually set at the interface; related films show relaxation that depends on growth mode [C-013].

**Alternatives.** A uniform c in each film that differs between films (composition, order, relaxation) fits the same five numbers. XRD averages cannot separate these.

**Standard practice.** Depth-resolved strain (for example 4D-STEM or nano-beam diffraction). (P-5, P-14)

**Strongest reading.** The function interpolates the thickness-averaged c; it is not evidence for a depth profile.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (4), Fig. 1(f); C-013
- **Would settle it:** Measured c(z) in one thick film.
- **Summary:** A fit to five averages, assuming an unstrained substrate interface that nothing measures.

### F-03: Build-up and relaxation lengths

**Claim (verbatim).** "the fitting yields ts≈1.61 nm and tr≈41.4 nm, indicating that lattice distortion is established within the first few nanometers of growth, whereas strain relaxation becomes dominant at much larger thicknesses." (p. 11)

**Internal evidence.** Four parameters on five points, no uncertainties. A refit keeping rms below 0.008 Å and c∞ at 5.5 Å or above allows t_s from 1.0 to 2.8 nm and t_r from 28 to 88 nm, so the point where ∂c/∂z = 0, z* = t_s ln(1 + t_r/t_s), lies from 4.3 to 6.7 nm, a range that straddles 6 nm. Shorter t_s also fits the points, but only with an implausibly small c∞. The paper's values give rms 0.009 Å and z* = 5.3 nm.

**Literature.** Not needed.

**Alternatives.** Other two-scale functions.

**Standard practice.** Uncertainties and covariance. (P-2, P-5)

**Strongest reading.** The data require a fast rise and a slow fall; the lengths are poorly determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(f), Eq. (4)
- **Would settle it:** Quote intervals; measure more thicknesses between 3 and 10 nm.
- **Summary:** Poorly constrained: four parameters, five points, no uncertainties.

### F-04: Gradient changes sign between films

**Claim (verbatim).** "The calculated gradient is positive for the 3 nm film but becomes negative for thicker films" (p. 11; Eq. (5))

**Internal evidence.** With t_s = 1.61, t_r = 41.4 nm, ∂c/∂z > 0 for z < 5.3 nm and < 0 above, in every film thicker than 5.3 nm. So the statement is true only of the slope at the top face, z = t (positive at 3 nm, negative at 6, 10, 20 nm). The film-average slope [c(t) − c(0)]/t is positive for all thicknesses, and in the 6 nm film the slope is positive over 88 % of the depth. Eq. (5) prints t where z belongs in its second term. The authors' best reply is that the gradient is meant at z = t: there the stated signs are reproduced (+0.071, −0.007, −0.018, −0.015 c0/nm at 3, 6, 10, 20 nm). The 6 nm sign depends on the poorly fixed z* (F-03).

**Literature.** Not needed.

**Alternatives.** Not applicable: a calculation.

**Standard practice.** Say at which z the gradient is evaluated, and why that depth sets the torque. (P-7, P-14)

**Strongest reading.** The local slope at the top surface changes sign between the 3 and 6 nm films, for these parameters; the film as a whole does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(5), p. 11
- **Would settle it:** State the quantity that enters the torque and compute it for each film.
- **Summary:** True only for the slope at the top surface; the average gradient is positive at every thickness.

### F-05: Spin-current source moves from top to bottom

**Claim (verbatim).** "a negative gradient indicates that the larger lattice distortion shifts toward the substrate interface. Consequently, the dominant contribution to spin current generation changes from the top region of the film to the bottom region, leading to a reversal of the effective bulk SOT polarity." (p. 11)

**Internal evidence.** Eq. (3) has its minimum at the substrate (c(0) = c∞) for every t, so c(t) − c(0) > 0 at all thicknesses. With the refitted c0, c∞: c(0) = 5.73 Å against c(t) = 6.24, 6.27, 6.23, 6.13 Å at 3, 6, 10, 20 nm. Averages of c(z) − c∞ over the upper and lower halves (in units of c0): 3 nm 0.70 / 0.34; 6 nm 0.83 / 0.52; 10 nm 0.82 / 0.64; 20 nm 0.70 / 0.73. The upper half is the more distorted at 3, 6 and 10 nm, so no transfer to the bottom occurs where the torque sign flips (between 3 and 6 nm). Only near 20 nm do the halves become equal.

**Literature.** In the gradient model for self-induced torque in a Heusler layer, the net torque follows spin Hall angle times interface absorption at one face minus the same at the other [C-001]. With equal absorption and a conductivity that rises with c, as claimed, that difference keeps one sign here.

**Alternatives.** Authors' reply: the maximum of c (z* ≈ 5.3 nm) lies below the surface in thicker films, moving in relative terms toward the substrate (0.88, 0.53, 0.26 of t at 6, 10, 20 nm). At 6 and 10 nm it is still in the upper half. Unequal absorption, if the same in all films, does not help: c at the top is lower at 20 nm (6.13 Å) than at 3 nm (6.23 Å), so a positive torque at 20 nm implies a positive one at 3 nm. That assumption may fail at 3 nm, near the spin diffusion length. A torque set only by the top-surface slope would follow F-04, but the paper gives no such model.

**Standard practice.** A spin-diffusion calculation of the torque from σ(z). (P-7, P-14)

**Strongest reading.** The model predicts, if anything, the same torque sign for the 3, 6 and 10 nm films; it does not produce the observed reversal.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (3), (5), Fig. 4(b), p. 11; C-001
- **Would settle it:** Compute the net torque from σ_SH(c(z)) with spin diffusion for each thickness.
- **Summary:** The paper's own profile keeps the more distorted material near the top where the torque sign flips.

### F-06: Reversal from distortion-induced symmetry breaking

**Claim (verbatim).** "we demonstrate that the reversal of SOT polarity does not originate from a sign change of the SHC, but rather from lattice distortion induced symmetry breaking that modifies the conversion of spin current into a net bulk SOT, thereby controlling its polarity." (Abstract; Conclusion)

**Internal evidence.** The first half is judged in F-01. For the second, no torque is calculated from the profile, no depth profile is measured, uniform distortion breaks no z symmetry (D-17), and the gradient argument fails for the paper's own parameters (F-05). Order-of-magnitude check: within the gradient model, with equal absorption at the two faces, the net efficiency is at most |σ(c(t)) − σ(c(0))|·ρ. With Δσ ≈ 300 Ω⁻¹cm⁻¹ at 20 nm and ρ ≈ 220 µΩ cm (a Co2MnGa film value [C-012]; ρ of these films is not reported), that is 0.07 (ħ/2e units) to 0.13 (ħ/e), against 0.33 measured. ρ of 0.6-1.1 mΩ cm would be needed. If only one face absorbed, the bound would be σ(c(t))·ρ ≈ 0.11-0.22, still below 0.33.

**Literature.** Interface torques at epitaxial ferromagnet/GaAs are sizeable [C-004].

**Alternatives.** Competing interface and volume torques, composition gradient, compensation effects, current axis: none excluded by data in the main text.

**Standard practice.** An experiment that changes the proposed cause alone. (P-3, P-4, P-12, P-14)

**Strongest reading.** The torque sign changes with thickness and the calculated uniform-strain conductivity does not; the cause of the reversal is unknown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-05
- **Basis:** paper: Eqs. (3)-(5), Figs. 3(d), 4(b); C-004; C-012
- **Would settle it:** Films with the strain gradient reversed or removed at fixed thickness, composition and interfaces.
- **Summary:** No calculation or experiment links the reversal to symmetry breaking, and the gradient model offered fails.

### F-07: Strain-controlled reversal

**Claim (verbatim).** "achieve lattice strain-controlled reversal of SOT polarity." (Abstract)

**Internal evidence.** Only thickness was varied. Thickness changes c, M_s, K_U, order, interface weight and heating together, and the torque does not track c (D-16).

**Literature.** Strain can reverse self-induced torques in Co2MnGa in combination with current axis [C-001].

**Alternatives.** Any other thickness-dependent quantity.

**Standard practice.** Vary strain at fixed thickness (buffer, substrate, piezoelectric). (P-3, P-4, P-14)

**Strongest reading.** The torque polarity reverses between the 3 nm and the thicker films of a thickness series.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(f), 3(d); C-001
- **Would settle it:** Two films of equal thickness on buffers with different lattice constants.
- **Summary:** Thickness-controlled reversal is shown; strain as the control variable is not.

### F-08: The ultrathin film is strongly strained

**Claim (verbatim).** "with the switching polarity reversed between the strongly strained ultrathin regime and thicker films." (Abstract)

**Internal evidence.** By the paper's measure of distortion the 3 nm film is the least distorted (c = 6.05 Å against 6.16-6.21 Å at 6-20 nm, and 6.13 Å at 40 nm), and p. 4 says strain accumulates from 3 to 10 nm. In-plane strain is not measured. The polarity reversal itself is C-03, which is why this descriptor is not flagged as a headline claim of its own.

**Literature.** Not needed.

**Alternatives.** A large in-plane strain at 3 nm would be possible but is not reported and would contradict the accumulation account.

**Standard practice.** Consistent use of 'strained'. (P-7)

**Strongest reading.** The reversed polarity occurs in the ultrathin film. Authors' reply: 6.05 Å is 5 % above cubic Co2MnGa, so the film is strained in absolute terms, and its unmeasured in-plane strain could be large; neither shows it is more strained than the thicker films. The Conclusion states the reversal as a thickness dependence without the adjective, so removing it leaves the conclusions as they are.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, p. 4, Fig. 1(f)
- **Would settle it:** In-plane lattice constant of the 3 nm film.
- **Summary:** The 3 nm film has the smallest c of all five, so it is the least distorted by the paper's own measure.

### F-09: Distortion enables the switching

**Claim (verbatim).** "we demonstrate the tetragonal lattice distortion enables bulk SOT-driven magnetization switching in MCG single layer with different thicknesses." (Conclusion)

**Internal evidence.** Switching is seen in tetragonally elongated films with perpendicular anisotropy. There is no film without distortion, so no control shows the distortion enables the torque; uniform distortion does not by symmetry allow a net torque (D-17).

**Literature.** Distortion can provide the perpendicular anisotropy that such switching uses [C-013].

**Alternatives.** Distortion gives the perpendicular magnetization; the torque has another origin.

**Standard practice.** A cubic or in-plane control. (P-3)

**Strongest reading.** Current-induced switching occurs in distorted, perpendicularly magnetized MCG films; distortion likely supplies the anisotropy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(f), 2(c); C-013
- **Would settle it:** Torque in a film of the same composition with a different c/a.
- **Summary:** Switching in distorted films is shown; that distortion enables the torque is not tested.

### F-10: A new control of bulk SOT

**Claim (verbatim).** "These results establish strain-controlled structural symmetry as an additional degree of freedom for tuning bulk SOT in magnetic single layers." (Abstract; Conclusion)

**Internal evidence.** The general claim rests on F-06 and F-07. One composition, one film per thickness, one sample of negative sign.

**Literature.** Polarity control of self-generated torque by structural engineering is already claimed by works the paper cites, for example [19] (in Co/Pt multilayers) [C-024], and strain- and axis-dependent sign in a Heusler single layer is reported [C-001].

**Alternatives.** As for F-06.

**Standard practice.** A demonstration in which strain alone is varied. (P-3, P-6)

**Strongest reading.** In this series, film thickness changes the sign and size of the current-induced torque.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-06
- **Basis:** paper: Figs. 2, 3; C-001; C-024
- **Would settle it:** Strain-only control at fixed thickness.
- **Summary:** Only a thickness dependence is established; strain-controlled symmetry as a tuning knob is not.

## Group F summary

- Verdicts: 0 Supported, 7 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
