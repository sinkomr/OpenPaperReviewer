# Group A: Samples and microstructure

### A-01: Preparation route is simple, robust and reproducible

**Claim (verbatim).** "We developed a simple, robust and completely reproducible route to prepare a set of very good granular superconducting properties of the system samples Cuxwt%Nb (x = 3, 5, 15, 20)" (Sec. IV, Conclusion)

**Internal evidence.** More than 50 samples are said to have been made (Table 1 caption) but properties of only two are shown, one cooldown each, with no spread between samples. The annealing step is described as 1-2 h at 1100 C (Sec. II.I) and as 48 h "near" the Cu melting temperature (Conclusion); 1100 C is above the 1083 C melting point given in the same text. Cooling rate rests on a derivation that is not shown (A-02). Reproducibility is asserted, not shown.

**Literature.** [16] (own earlier paper) was not reachable (Phase 4, ref_16). [24] (C-002) says that homogeneous Nb distributions in Cu-Nb need a controlled, fast cooling technique, which supports the need for control but not this route's reproducibility.

**Alternatives.** Not an interpretation. The competing reading is that the two samples shown were selected from many.

**Standard practice.** Replicate samples, spread between them and a stated selection rule (P-20, P-22).

**Strongest reading.** A route that produced two samples with superconducting stripes; its reproducibility is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.I and Sec. IV, annealing time 1-2 h vs 48 h; paper: Table 1 caption, 2 of more than 50 samples shown
- **Would settle it:** Properties of several independently made samples of each composition, with the spread, and one consistent description of the annealing.

### A-02: Cooling rate of about 2800 K/s

**Check.** The final value 2800 K/s (Eq. 3) is given as a ratio of temperature differences over lengths, with no inputs for the temperature differences or lengths. The text calls sigma the "Wien constant", K a "thermal diffusivity" and gives the conductivity of Cu in J/(cm^2 C), which is not a conductivity unit. The result cannot be recomputed. A cooling rate is also not independently confirmed by the microstructure (grain data are not shown).

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1-3, inputs and derivation not given
- **Would settle it:** The inputs and the algebra, or a measured cooling curve.

### A-03: Nb grain size, spacing and shape

**Claim (verbatim).** "The precipitates of Nb that we obtained with the use of these techniques have sizes, ⟨ D m ⟩ ≈ 1 . 0475 μm, and spacing ⟨ d m ⟩ ≈ 1 . 20 μm, spheroidal shape geometry,well behaved andvery good quality." (Sec. IV, Conclusion; Sec. II.I (SEM statistics))

**Internal evidence.** The paper gives three incompatible grain sizes. Sec. II.I lists a mean grain diameter D_m > 2.2 um, a distance between grains d_m of about 1.2 um and a mean grain density of 1.785 grains/um^2. The image captions for the other sample (10-01) say the grains are "smaller than 1 μm" and the text says "sub-micrometric grains", which may refer to that sample. The Conclusion gives D_m about 1.0475 um, which is the number obtained in Eq. 62 for the junction diameter from the interference period, not an SEM result. Recomputation: for 20 wt% Nb, using bulk densities 8.57 (Nb) and 8.96 g/cm^3 (Cu), the Nb volume fraction is about 0.21. A density of 1.785 grains/um^2 then gives an area per grain of 0.116 um^2, i.e. a grain diameter near 0.38 um, not 2.2 um. A grain of 2.2 um diameter has an area of 3.8 um^2, and 1.785 of them per um^2 would cover 680 % of the plane. A centre-to-centre spacing from the density is 1/sqrt(1.785) = 0.75 um, which is neither 1.2 um nor compatible with 2.2 um grains.

**Literature.** [16] was not reachable. [14] and [24] (C-002) are about the microstructure of Cu-Nb alloys in general and do not give this sample's grain statistics.

**Alternatives.** The numbers could refer to different quantities (centre spacing, gap, area-equivalent diameter) or different samples; the paper does not say, and says "we did not find results similar to these in the literature".

**Standard practice.** One definition and one value per length, with the histogram shown (P-16, P-17).

**Strongest reading.** The SEM data as quoted are internally inconsistent; the Conclusion's grain size is a derived number presented as a measurement.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.I list (D_m > 2.2 um; d_m 1.2 um; 1.785 grains/um^2) against Sec. IV (D_m 1.0475 um) and the figure captions (< 1 um)
- **Would settle it:** The SEM images and the grain-size histogram of sample 11-02, with each length defined.

### A-04: Regular grain spacing

**Claim (verbatim).** "there is a very good regularity in the spacing between the grains of Nb in the Cu matrix" (Sec. II.I)

**Internal evidence.** The SEM images referred to are not in the PDF (their captions say "Shown in Ref. [18]", which is a fuel-cell paper). No measure of regularity (spacing distribution, coefficient of variation) is given. The only numbers are those of A-03, which disagree.

**Literature.** [16] not reachable.

**Alternatives.** Spacing could be irregular with a broad distribution; a broad distribution of loop areas would smear any single flux period.

**Standard practice.** Image plus a spacing distribution (P-18).

**Strongest reading.** Nothing can be judged; the evidence is in material not supplied.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.I, SEM images absent from the PDF
- **Would settle it:** The SEM images and the nearest-neighbour spacing distribution for the measured stripe.

### A-05: The cocoon effect determines the granular properties

**Claim (verbatim).** "Of course, the “cocoon effect” is determinant in the effective granular properties of the samples Cuxwt%Nb" (Sec. II.II)

**Internal evidence.** The paper says Nb migrates in large amounts to the outside of the melt and forms a thin Nb film around the sample. No composition map, no measurement of where the measured stripes were cut, and no statement whether the Nb-rich outer layer was removed are given. No property is related to the effect.

**Literature.** [16] not reachable.

**Alternatives.** A continuous Nb layer on the stripes would carry a bulk-Nb transition and a large critical current by itself. The paper does not exclude it, which matters for B-02, C-09, C-10 and D-01.

**Standard practice.** Compositional mapping across the measured stripe and a stated cut position (P-6, P-8).

**Strongest reading.** The authors saw Nb enrichment at the periphery of the melt; its role in the measured properties is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.I-II.II, "will be reported elsewhere"; no data shown
- **Would settle it:** EDS composition profile across a measured stripe and a statement of whether the shell was removed.

### A-06: Samples with x = 3, 5, 15 and 20 are investigated

**Check.** Data are shown only for x = 10 (Fig. 1, 2, 7, 8, 10, 11) and x = 20 (Fig. 3-6, 9, 12-18). The abstract's list omits x = 10, the sample most discussed, and lists x = 3, 5 and 15 for which no result is given. The only remark on x < 10 is that the effective granularity "differs completely from the nominal concentration", with no data. [24] (C-002) reports a critical Nb concentration of 10-12 wt% for superconductivity in Cu-Nb, which makes the x = 3, 5 samples likely not superconducting and not arrays.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: no figure or table for x = 3, 5, 15
- **Would settle it:** Data for the other compositions, or a corrected scope statement.

### A-07: Microstructure depends on cooling rate

**Check.** A citation, not a result. [24] (C-002), opened at abstract level, reports "Two distinct microstructures were observed depending on the cooling rate" in Cu-Nb alloys. The record of [14] (C-007) matches as cited; its text was not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
