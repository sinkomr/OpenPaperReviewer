# Group C: Thickness validation

### C-01: Subregion thicknesses increase downwards

**Check.** Each value comes from one optimization; optima are sharp (Fig. S8a-b). No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, S8a-b
- **Summary:** Three optima, monotonic as for a wedge.

### C-02: Agreement of local variation with EELS

**Claim (verbatim).** "Applied to a wedge-shaped silicon lamella, the optimization reproduced similar local thickness variation measured by electron energy loss spectroscopy (EELS), with an offset of 10–17%." (Abstract; Sec. 3.1; Fig. 3)

**Internal evidence.** The offsets recompute: 16.8, 14.6, 9.9% from 23.2/27.9, 24.5/28.7, 26.5/29.4. Both series rise from top to bottom. The sizes of the rise differ: t* changes by 3.3 nm (14% of the top value), EELS by 1.5 nm (5%), a factor of 2.2. The ratio t*/t_EELS goes 0.83, 0.85, 0.90. A wrong mean free path multiplies all EELS values by one factor and so cannot produce a varying ratio; the difference in offsets (4.7, 4.2, 2.9 nm) is not constant either, so a constant additive surface term alone does not explain it. EELS values were checked against the Fig. 3d curve (+/-0.2 nm).

**Literature.** Malis et al. quote +/-20% on lambda [C-007], which covers the mean offset but not its variation.

**Alternatives.** (a) The EELS line and the 4D-STEM subregions are not at the same positions: registration between the two instruments is not described. (b) Surface-plasmon or other thickness-independent loss [C-013] would raise EELS by a fixed amount, not by one that falls with depth. (c) BO thickness carries a thickness-dependent bias. Nothing in the paper separates these.

**Standard practice.** A trend comparison would give both slopes with uncertainties and the registration (P-2, P-14). Three points from one lamella.

**Strongest reading.** Both methods find thickness increasing downwards across one 2 kV field, with BO 10-17% lower; they do not agree on how fast it increases.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; Fig. 3b, 3d
- **Would settle it:** EELS and 4D-STEM on fiducially registered positions over a wider thickness range, with the two slopes and their uncertainties.
- **Summary:** Same sign of trend, but BO changes by 3.3 nm and EELS by 1.5 nm; the offset is not a constant factor.

### C-03: t* as physical thickness

**Claim (verbatim).** "its ability to reproduce the local thickness variation within a single lamella, together with its robustness against the reconstruction settings tested above, supports the interpretation of t* as an estimate of the local specimen thickness" (Sec. 3.1, p. 10; Sec. 5)

**Internal evidence.** t* is reproducible (B-04), stable against regularization (B-08) and tracks the sign of the wedge (C-01). The quantitative slope does not match EELS (C-02). Sec. 3.1 and 4 state that EELS is uncertain and that the elastic model, single probe mode and periodic layer regularization may bias t*; Sec. 5 says "within the systematic uncertainties of the present model and the EELS reference".

**Literature.** Xin et al. [C-013] describe a surface-plasmon bias of EELS thickness, which favours the paper's t* being closer than the raw offset suggests.

**Alternatives.** The error minimum can be displaced by model mismatch (no thermal diffuse scattering, depth wrap-around), which robustness to the same model's settings cannot detect.

**Standard practice.** A simulated dataset of known thickness with amorphous faces, run through the same pipeline, is the usual way to bound this (P-13). None is shown.

**The paper's reply.** Sec. 4 and Sec. 5 qualify t* by the model's and EELS's systematic uncertainties. They do not mention the different size of the variation, which the claim offers as support, or the absence of a known-thickness test with amorphous faces, so the finding stands.

**Strongest reading.** t* is a repeatable thickness estimate, within about 2% for one flat crystalline membrane and 10-17% below EELS for the Si lamella. Its bias with amorphous faces is unknown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Sec. 4
- **Would settle it:** Run the pipeline on simulated Si with amorphous faces of known thickness, with thermal displacements and the experimental dose.
- **Summary:** t* is a reproducible, approximate thickness; on amorphized Si its bias is not bounded better than 10-17%.

### C-04: BaTiO3 accuracy

**Claim (verbatim).** "We confirmed its accuracy using a freestanding BaTiO3 membrane of known thickness, showing the BO-optimized thickness in good agreement within 2% error." (Abstract; Sec. 2.5, 3.1; Fig. 4)

**Internal evidence.** t* = 20.4 nm; reference about 20 nm (49-50 unit cells): 0.4/20 = 2.0%. The cross-section is of "a membrane from another film grown under the same conditions" (Sec. 3.1), so the measured film's thickness is inferred, not measured. No uncertainty is given for the reference, and 2% is about one unit cell (0.4 nm), so film-to-film differences and interface placement in the cross-section are of the same order. One membrane, one region, one BO run.

**Literature.** Not needed.

**Alternatives.** The agreement could partly be fortuitous within the reference uncertainty.

**Standard practice.** An accuracy figure needs a reference measured on the same specimen with its uncertainty, or several thicknesses (P-14, P-10).

**Strongest reading.** For one unmilled crystalline membrane, t* agrees with the nominal growth thickness to about 2%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.5; Fig. 4a
- **Would settle it:** Cross-section the measured membrane at the 4D-STEM position, or repeat on several films of different, separately measured thickness.
- **Summary:** One measurement against a nominal ~20 nm from a different film; 2% is agreement, not an established accuracy, and says nothing about amorphized Si.

### C-05: BaTiO3 iteration count

**Check.** epsilon drops from about 0.595 at 100 to about 0.579 at 150 and 0.578 afterwards (+/-0.001). The onset was judged at the optimum only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** Fig. 4e flattens near 150-170 iterations.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
