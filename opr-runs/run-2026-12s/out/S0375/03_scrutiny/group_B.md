# Group B: Momentum access and electron optics

### B-01: Finite momentum interval from converter position

**Claim (verbatim).** "the position is related to the scattering angle and therefore to the momentum transfer, enabling simultaneous access to a finite momentum-transfer interval" (Abstract)

**Internal evidence.** Fig. 6 is a calculated geometry; Fig. 7 is simulated imaging. Fig. 10 shows three detector regions labelled Q = 0.388, 0.416 and 0.444, vertically offset. No measured converter image, no calibration of converter coordinate against 2θ, and no measured spatial resolution are shown. Those Q values partly lie outside the 0.42–0.49 range quoted for the illuminated region on p.16.

**Literature.** Schunck et al. recorded scattering angles from 122° to 160° on an imaged converter [C-002], so the principle is demonstrated elsewhere.

**Alternatives.** A fixed mapping error, aberration-dependent energy offsets across the field, or illumination gradients could all make regions differ; nothing here tests them.

**Standard practice.** A converter image with a fiducial (grid) and a position-to-2θ calibration (P-5). The converter arm carries an alignment grid (p.10), but no grid image is shown. (P-5, P-8)

**Strongest reading.** The geometry and lens design can project a finite Q interval onto the converter; the momentum calibration on this instrument is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 10; C-002
- **Would settle it:** A grid or shadow-edge image on the converter giving the measured position-to-2θ map and resolution.
- **Summary:** The geometry gives the interval, but no measured converter image or position-to-angle calibration shows it.

### B-02: Coverage of the example geometry

**Check.** k = 930/1973 = 0.471 Å⁻¹; Q = 2k sin θ for 2θ = 146–166° is 0.90–0.94 Å⁻¹, and the in-plane values at θ = 22.5° are −0.69 to −0.81 Å⁻¹, as stated within rounding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.3
- **Summary:** Recomputed: k = 0.471 Å⁻¹, 2θ = 146–166° gives 0.90–0.94 Å⁻¹.

### B-03: Simulated spatial resolution

**Check.** Stated as ray-tracing results (900 eV, whereas Ag 3d electrons at 930 eV have about 560 eV). Arithmetic agrees. No measured resolution is shown; see B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** A simulation result, labelled as such; 4 mm/130 µm and 4 mm/200 µm agree with the counts.

### B-04: Distinction from earlier PAX

**Claim (verbatim).** "This energy-and-position-resolved detection distinguishes the present implementation from earlier PAX-RIXS approaches based on non-imaging electron analyzers" (Sec. 2.4)

**Internal evidence.** p.3 says Schunck et al. included "spatially resolved measurements that retain information on the momentum transfer", which conflicts with p.5 unless "earlier" excludes that work.

**Literature.** Schunck et al. used the transmission mode of a hemispherical analyser to resolve scattering angles 122°–160° (Q range about 24 % of the Brillouin zone) [C-002].

**Alternatives.** A narrower meaning (2D imaging against one-dimensional angle resolution) would be correct but is not what is written.

**Standard practice.** State the difference as two-dimensional real-space imaging with time-of-flight energy analysis. (P-25)

**Defence.** Sec. 4.1 (p.15) states the actual difference (such analyzers record along a line; this one captures the 2D region), and p.3 credits the earlier momentum-resolved data. The wording "non-imaging" is still wrong, but correcting it leaves every conclusion standing.

**Strongest reading.** This instrument images the converter in two dimensions with time-of-flight analysis, which the earlier angle-resolving analyzer did not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: p.3
- **Would settle it:** Rewording to the 2D-imaging and ToF difference.
- **Summary:** Schunck et al. imaged a range of scattering angles from the converter; the paper's own introduction says so.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
