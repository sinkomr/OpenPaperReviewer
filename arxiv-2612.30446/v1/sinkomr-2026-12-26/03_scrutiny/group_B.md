# Group B: Energy landscape and models

### B-01: Master curve

**Check.** Read from Fig. 3c: about 1.8 nJ at x ≈ 4 mm to about 3 pJ at x ≈ 10.4 mm, with scatter below a factor of about 2 (215 cP lowest).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Range and collapse are as stated.

### B-02: Agreement with plate theory

**Claim (verbatim).** "At small interface curvatures, the energy is consistent with previous theory for a stretching-dominated regime" (Abstract; p. 3, Fig. 3c)

**Internal evidence.** Eq. 2 with K at the sheet centre follows the data from x ≈ 8 to 10.4 mm (reproduced: 88 pJ at x = 8 mm, 5.8 pJ at 10 mm). But K is far from uniform over the sheet: ℓc ≈ 2.3 mm, the diameter is 9.2 mm, and the footprint average of K is about 3.4 times its centre value. The reviewer's calculation (methods, Topic 3) keeps the actual meniscus and lets the sheet wrinkle and the liquid surface yield to it. It gives 228, 80 and 24 pJ at x = 8, 9 and 10 mm, against about 80, 28 and 6 pJ measured. The force is about 2.7 times the measured one at 8.5 and 9.5 mm. The interface yielding and wrinkling matter: a sheet forced onto the bare meniscus would give 527, 125 and 31 pJ. All theory curves use one thickness and radius, so the Y and W^6 dependence is untested.

**Literature.** Aharoni et al. analyse migration in a curvature gradient [C-002; abstract only]. Barakat & Squires derive the same stretching force for uniform mean curvature under σ ≫ SR^2|K| ≫ B/R^2 [C-001]. Here YW^2|K|/γ is about 7 at x = 8 mm and 1.8 at x = 10 mm, so the second inequality quoted on p. 3 (YW^2|K| ≪ γ) is not met; the same source reports the K^2 scaling persisting up to a ratio of 10 with a different prefactor.

**Alternatives.** A drag coefficient about 2.5 to 3 times larger than the one used (A-07) would raise the measured energies to meet the calculation; this is not excluded, though nothing shows it. Otherwise the centre-curvature match is partly fortuitous.

**Standard practice.** A sheet small compared with ℓc (noted by the paper as future work), or theory evaluated with the measured field, and a second t or W (P-18, P-4).

**Strongest reading.** Eq. 2 evaluated at the centre curvature matches the measured energy between about 8 and 10 mm for one thickness and radius. That this confirms plate theory for this geometry is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; App. B 1; Fig. 3c; C-001
- **Would settle it:** Repeat with W much smaller than ℓc, or with t and W varied, and calibrate the drag.
- **Summary:** The match relies on the centre-curvature value; with the actual meniscus the reviewer's calculation gives about three times the measured force.

### B-03: Gradients assumed harmless

**Claim (verbatim).** "we proceed by assuming that our large curvature gradients do not upset the leading-order energy" (p. 3)

**Internal evidence.** App. B 1 states the approximation is expected to hold if curvature varies little over the sheet and that this is not strictly met. No estimate of the error is given.

**Literature.** No cited source supports the approximation for gradients on the scale of the sheet.

**Alternatives.** The reviewer's calculation (B-02, methods Topic 3) with the actual curvature gives 2.6, 3.6 and 4.2 times the centre-value plate energy at x = 8, 9 and 10 mm, after allowing wrinkling and yielding of the interface.

**Standard practice.** An estimate of the correction from numerics with the measured curvature field (P-18).

**Strongest reading.** The assumption is a working approximation that happens to follow the data; as a statement about the theory it is not accurate at the factor-of-two level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B 1
- **Would settle it:** Compute both energies with the non-uniform curvature field, independently of this review.
- **Summary:** No support is given, and the reviewer's calculation with the actual curvature field departs from it by a factor of three or so.

### B-04: Mean-curvature term omitted

**Claim (verbatim).** "Taking it into account reverses the force so that it points towards the meniscus; this seems unphysical so we choose not to retain it" (p. 3)

**Internal evidence.** The paper gives neither the term nor its size.

**Literature.** The main text of Barakat & Squires [C-001] derives the stretching-limited force for uniform mean curvature (∇H = 0). The meniscus here has non-uniform H because of gravity. Its main text does state that the bending-limited force follows the gradient of H^2 − K, a term involving mean curvature, but that force is attenuated by the squared ratio of the bending radius to the sheet radius, which is very small here (bending radius a few micrometres, reviewer's estimate). Any mean-curvature term in the stretching-limited force for ∇H ≠ 0 is not in the main text; the Supporting Information was not opened.

**Alternatives.** The term may be incorrect, inapplicable with gravity-induced H gradients, or cancel against another; the paper does not say which.

**Standard practice.** Show the term and why it does not apply; 'unphysical' because it contradicts the observed direction is not such a reason.

**Strongest reading.** The paper chose to omit it; whether the source implies a reversal here could not be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3; C-001
- **Would settle it:** Write out the term from the source and state the physical condition that removes it.
- **Summary:** The source's Supporting Information was not read.

### B-05: New regime at large curvature

**Claim (verbatim).** "At large interface curvatures, we uncover a new regime in the energy" (Abstract; p. 3, Fig. 3c)

**Internal evidence.** Read from Fig. 3c, the logarithmic slope of U changes from about 1.5 per mm (x = 8.5 to 10 mm) to about 0.7 per mm (x = 4 to 6 mm), seen across five viscosities.

**Literature.** No outside source is needed for the observation.

**Alternatives.** Extra drag near the rim would flatten the inferred U at small x (A-07), but the change starts near x = 7.5 mm, where the sheet edge is about 3 mm from the pinned edge, and it is large. A change in K(x) alone does not produce it, since ln K falls smoothly.

**Standard practice.** An independent force measurement would strengthen it; not needed for the existence of the change.

**Strongest reading.** The measured energy changes slope near x ≈ 7.5 mm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** The change of slope is visible across viscosities.

### B-06: Coincides with wrinkles

**Claim (verbatim).** "which coincides with the appearance of wrinkles" (Abstract; p. 3; App. A 7, Fig. 7)

**Internal evidence.** Fig. 7: radial wrinkles at x = 6 mm, shorter at 7.5 mm, absent at 9 mm, against a slope change near 7.5 mm. One sheet (t = 127 nm, W = 4.73 mm, 52.5 cP), held by a probe in a separate run; the authors report that small indentation did not alter the pattern.

**Literature.** King et al. describe wrinkling of a sheet on a drop with increasing curvature [C-006; abstract].

**Alternatives.** Probe-induced stresses; addressed by the authors' indentation test.

**Standard practice.** Images of a freely moving sheet, or of a second sheet, would be good to have.

**Strongest reading.** Wrinkles appear over the same range of x as the change in U.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Imaging places wrinkle onset where the energy changes slope.

### B-07: Geometric-limit energy

**Check.** Checked: the negative-curvature limit (κy²/6) and isotropic limit (H²/20) follow algebraically, and an independent implementation of Eqs. B6–B62 reproduces the dashed curve of Fig. 3c (about 0.95 nJ at x = 5 mm). Fig. 9 compares with Surface Evolver. The shape solution is in [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The limits and the plotted curve were reproduced.

### B-08: Geometric model captures the data

**Claim (verbatim).** "is captured by a model assuming the sheet to be inextensible yet free to compress via wrinkling" (Abstract; p. 3, Fig. 3c)

**Internal evidence.** The dashed curve follows the data from x ≈ 4 to 7 mm with no fitted parameter; reproduced by the reviewer. The model takes uniform curvatures equal to those at the centre and neglects gravity, although W ≈ 4.6 mm exceeds ℓc ≈ 2.3 mm and the footprint average of K is about 3.7 times the centre value at x = 6 mm. The reviewer's calculation with the actual meniscus, gravity, finite stretching modulus and wrinkling (methods, Topic 3) gives about 1.4 nJ at x = 6 mm and 580 pJ at 7 mm, against about 500 and 240 pJ measured. An inextensible sheet on the same meniscus can only cost more.

**Literature.** Schrecengost et al. solve the shape for uniform curvatures and attribute interior crumples in their experiment to gravity [C-003].

**Alternatives.** The agreement may depend on where K is evaluated, or the drag coefficient may be low by a factor of 2.5 to 3 (A-07).

**Standard practice.** Numerics that include the measured meniscus and gravity (P-18).

**Strongest reading.** A uniform-curvature, gravity-free wrinkled-sheet energy evaluated at the sheet centre matches the data over 4 to 7 mm. That the data are explained by that model is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. B 1; Fig. 3c
- **Would settle it:** An independent numerical solution on the measured meniscus, including gravity, with a calibrated drag.
- **Summary:** The parameter-free match is real but uses centre curvature; with the actual meniscus the reviewer's calculation lies well above the data at 6 to 7 mm.

### B-09: Anisotropy factor

**Check.** Recomputed f(1)/f(0.2) = 2.05 from Eqs. B6–B62, and κy/κx = 0.17 to 0.20 at x = 4 to 6 mm from the Young–Laplace solution. This is a property of the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed value agrees.

### B-10: Unwrinkled region

**Check.** At x = 6 mm the dashed circle sits near the inner ends of the visible wrinkles on part of the boundary; it is one image and the agreement is judged by eye. The following sentence ('instead we see the unwrinkled core grow') is garbled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** One image is consistent with the prediction.

### B-11: Cited validity of Eq. 2

**Check.** The source states the two conditions and that its stretching force agrees with Aharoni et al. for planar disks [C-001]. It assumes uniform mean curvature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source says this.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-08
- Registry changes made in this phase: none
