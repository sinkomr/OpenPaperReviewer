# Group E: Stress-optic analysis

### E-01: quantifying coil-stretch

**Claim (verbatim).** "we demonstrate how this device can be used to quantitatively relate the optical response of polymeric solutions to the force response at different strain rates, to quantify nanoscopic, time-evolving conformational changes (coil-stretch) in semidilute polyisobutylene." (Abstract, p.1)

**Internal evidence.** No coil extension, orientation from optics, or other conformational quantity appears. The one quantitative optical output, Fig. 6, fails the check under E-02. The retrieval of birefringence from images, said to be "in methodology", is missing.

**Literature.** See E-02 [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Calibrated inversion, stress-optic linearity and coefficient against literature (P-10, P-11).

**Strongest reading.** Optical patterns that grow with stress were recorded alongside forces: a qualitative link. No narrower quantitative form is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Figs. 5, 6; C-003
- **Would settle it:** Describe the inversion and recover a known stress-optic coefficient.
- **Summary:** No conformational quantity is derived, and the birefringence output fails basic consistency checks.

### E-02: calibration curve

**Claim (verbatim).** "Stress optic calibration curve for semi-dilute PIB solution" (Fig. 6 title, p.11; abstract)

**Internal evidence.** Digitised median of the five curves: |Δn| ≈ 1.3e-4 at Δσ = 10 Pa and 3.3e-4 at 60 Pa (± 5 %), so Δn/Δσ ≈ 1.3e-5 and 5.5e-6 Pa⁻¹. The log-log slope from 3 to 60 Pa is 0.54, not the 1 of the paper’s Eq. 1. The Δσ axis ends near 70 Pa, yet Fig. 5c (α = 5, CP) reaches N1 ≈ 8e4 Pa: a factor of about 1,000.

**Literature.** For 0.30 wt% PIB in polybutene, the PIB stress-optic coefficient from a Couette cell is (1.48 ± 0.18)e-9 Pa⁻¹ [C-003]: 3,700 to 9,000 times smaller than Fig. 6 as labelled. The solvent differs (mineral oil here), which cannot account for that.

**Cross-check with Fig. 5.** With h ≤ 0.22 mm (1° cone) and λ ≈ 550 nm (assumed), Δn = 1.3e-4 gives δ = 4πhΔn/λ ≈ 0.7 rad, a strong pattern, at Δσ = 10 Pa. Fig. 5d shows almost none at 1.10 s, when N1 is already thousands of Pa.

**Alternatives (hypothesis).** The axis may be in kPa. That would match Fig. 5c and cut the discrepancy with [C-003] to about 4 to 9 times, but the curve would still be sublinear. The paper notes departures from linearity in strong flows (p.3), so under that reading the slope alone is not decisive. A faulty inversion (Eqs. 3-4 applied to the linear leakage signal of Eq. 30) is also possible. Neither can be tested without the procedure.

**Standard practice.** Retarder calibration, blank subtraction, linearity and literature comparison (P-10, P-11).

**Strongest reading.** A monotonic optical signal rises with stress above a few units of the plotted axis. As plotted it is not a usable calibration.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6, Fig. 5c, Eq. 1; C-003
- **Would settle it:** State the stress units and the image-to-Δn procedure; calibrate with a known retarder; refit C.
- **Summary:** As labelled, the curve conflicts with Fig. 5c stresses by 1,000, is not linear, and implies C thousands of times too large.

### E-03: collapse at large strain

**Check.** Digitised ratio of largest to smallest rate at 10 to 60 Pa is 1.14 to 1.31. This is agreement of the plotted signal; its identification as birefringence is judged in E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Above 10 Pa the five curves agree within about 1.3 times.

### E-04: projection removes rate dependence

**Claim (verbatim).** "Using this method, the rate-dependence of the material is significantly collapsed, and the response appears approximately independent of the flow strength." (Results, p.11; Fig. 6b)

**Internal evidence.** Digitised ratio of largest to smallest |Δn| across α at Δσ = 0.2, 0.3, 0.5, 0.7, 1 Pa: before (6a) 3.9, 3.3, 3.6, 2.7, 1.7; after (6b) 3.0, 3.0, 3.8, 2.8, 1.8. Between 10 and 60 Pa: 1.14-1.31 before, 1.16-1.33 after. The curves already agreed at high stress and still disagree at low stress. The projection multiplies each point by (7/5)/|cos 2θ|, which rescales the curves almost equally at a given Δσ.

**Literature.** Not needed.

**Alternatives.** The visual impression comes from the wider vertical range of panel b (three decades against two).

**Standard practice.** Quantify collapse with a spread measure.

**Strongest reading.** Rate independence holds above about 3-10 Pa with or without projection; the projection shows no improvement.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6a, 6b
- **Would settle it:** Plot the ratio between rates before and after projection.
- **Summary:** The spread between shear rates is essentially the same before and after projection.

### E-05: non-monotonic feature and tumbling

**Claim (verbatim).** "We note the possibility that the observed non-monotonic and rate-independent early-time feature in Fig. 6b could feasibly be reflective of collective molecular tumbling at a particular stress." (Results, p.11)

**Internal evidence.** The paper words the idea as a possibility, says it "requires further investigation" (p.11) and that noise dominates near instrument resolution. The feature is not rate independent: at 0.5 Pa the curves differ 3.8-fold. Where it falls in time is unclear, because the Fig. 6 stress axis conflicts with Fig. 5c (E-02): read as Pa, points below 1 Pa at α = 5 belong to the first milliseconds of start-up; read as kPa, they do not.

**Literature.** The paper cites single-molecule tumbling studies (refs. 83-85; ref. 84 [C-011] read as abstract); collective, optically visible tumbling is not shown in the paper.

**Alternatives.** Optical noise floor (the apparent signal is flat there) divided by |cos 2θ|; start-up transient; force noise; camera-rheometer timing offset. None excluded.

**Standard practice.** Newtonian start-up control, repeats, noise floor (P-3, P-9, P-12).

**Strongest reading.** An unexplained structure exists in the processed data below a few Pa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 5c
- **Would settle it:** The same analysis on a Newtonian solvent start-up at the same rates.
- **Summary:** A hedged speculation on a rate-dependent, noise-level structure; no control separates it from artefacts.

### E-06: early-time noise

**Check.** The traces are visibly noise dominated below about 0.1 Pa. The extent of the unreliable range may be larger (E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Scatter is large at the lowest stresses.

### E-07: projection algebra

**Check.** σxx − σzz = N1 + N2, tan 2θ = 2σ/N1 and Δσ = (N1² + 4σ²)^½ were re-derived and give Eq. 11. It assumes the stress-optic law with coaxial tensors, so it cannot also test that law's coaxiality.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The rotation algebra is correct, given the stress-optic law.

### E-08: N2/N1 assumption

**Claim (verbatim).** "we additionally consider the low-shear-rate prediction of the Doi–Edwards theory 87 for entangled polymer solutions under the independent alignment approximation, for which N2 /N1 = −2/7." (Results, p.10)

**Internal evidence.** The fluid is 0.3 wt% PIB, described as a left-over Boger fluid; the choice of an entangled theory is not justified.

**Literature.** The authors’ cited companion works model this fluid with upper-convected Maxwell or Oldroyd-B forms, which have N2 = 0 [C-004, C-009]. The Doi–Edwards source (ref. 87 [C-013]) was not opened.

**Alternatives.** N2 = 0 (Eq. 12) is the natural choice.

**Standard practice.** Justify N2 or show both.

**Strongest reading.** |Δn| carries a factor uncertain between 1 and 7/5. This rescales Fig. 6b and changes no rate comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-009
- **Would settle it:** Use N2 = 0 or justify −2/7 for this fluid.
- **Summary:** An entangled-polymer ratio is applied to a dilute-type Boger fluid without justification.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: E-02, E-07
- Registry changes made in this phase: none
