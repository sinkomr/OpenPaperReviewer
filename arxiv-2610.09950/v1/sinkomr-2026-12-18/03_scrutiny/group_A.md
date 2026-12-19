# Group A: Samples and magnetic characterization

### A-01: Crystalline quality from RHEED

**Check.** Fig. S1 shows bright, streaky RHEED patterns for the Fe and MCA surfaces, which supports ordered, flat epitaxial surfaces. RHEED is a surface probe taken during growth. There is no X-ray diffraction, no thickness calibration, no Fe/MCA interface characterization and no pattern for the Pt cap, so "good crystalline quality" holds for the two layers' surfaces only. The claim as written does not go further.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** streaky RHEED for Fe and MCA (Fig. S1) supports epitaxial surfaces; no diffraction data on the bulk or interfaces.

### A-02: Layer anisotropies

**Claim (verbatim).** "The Fe layer exhibits IMA, whereas the MCA layer maintains perpendicular magnetic anisotropy (PMA) originating from c-axis lattice distortion [41,42]." (p. 4)

**Internal evidence.** Fig. 1(b): the in-plane loop is square with remanence near 0.9 Ms, so Fe is in-plane. The out-of-plane loop is slanted and saturates near 25 to 30 kOe (±3 kOe) with a remanence of M/Ms near 0.12 (±0.03) and a low-field step of 0.05 to 0.1 (inset). Fig. 1(c): saturated AHE span of about 1.37 Ω (±0.05) and low-field steps of about 0.05 Ω (±0.02), present on the [1-10] and [110] curves. The whole-stack loop does not separate the layers, and the slanted part is what an in-plane Fe film gives when it is pulled out of plane (the saturation field of bulk Fe is of order 20 kOe; recalled, not opened in this run). The PMA of MCA is therefore shown only by the small low-field step and by the SOT switching itself. The c-axis distortion is not measured here (no X-ray data); it is taken from [41,42].

**Literature.** [42] (abstract only, C-002) reports distortion-induced PMA in epitaxial MCA. It concerns MCA with Pt, not the Fe/MCA/Pt stack. [41] could not be read beyond its record (not in the citations table).

**Alternatives.** The out-of-plane step could in principle come from Fe canting or from a few switching regions of MCA; nothing in Fig. 1 separates these. The SOT switching of Rxy at zero field does require a perpendicular component of some layer.

**Standard practice.** An element-selective or layer-resolved measurement (a reference MCA/Pt film grown without Fe, or MCA anisotropy field and Ms for this stack) is normal when the anisotropy of one layer in a bilayer is stated (P-12, P-14). Not needed for the claim at the level of "has some PMA"; needed for the model parameter Hk = 4 kOe (see D-01).

**Strongest reading.** Fe is in-plane; the stack has a small switchable perpendicular magnetization at low field, which is attributed to MCA (remanent M/Ms of order 0.1). The strength of the PMA of MCA in this stack is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b),(c); C-002
- **Would settle it:** the M-H or AHE loop of an MCA/Pt reference film grown the same way without Fe, with Ms and the anisotropy field.
- **Summary:** Fe in-plane is shown; PMA of MCA in this stack is shown only as a small low-field step, with no layer-resolved anisotropy.

### A-03: Anisotropy fields of Fe

**Check.** The PHE-based method (HK(φH) = H sin(φH − φM), Eq. 1) is standard for in-plane anisotropy, and the fit curve follows the data in Fig. 1(d) lower panel within about ±30 Oe except near 270° to 330°, where residuals reach about 50 Oe. The stated uncertainties are 3.97% of HKU (4.77/120.3) and 4.00% of HK4 (11.93/298.3), so both are about 4% of the value, which looks like an assumed fractional error and not a fit covariance; the way they were obtained is not given (P-3, P-23). The energy expression in SI Eq. (4) (sin² and sin⁴) does not match the standard cubic form that goes with Eq. (3) (Q-13); this does not affect the fit parameters. The values are plausible for 5 nm Fe on GaAs, and the claim is a fit result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** fit of PHE angular data gives HKU and HK4; the quoted uncertainties are a fixed 4% with no stated basis.

### A-04: Easy-axis ordering

**Claim (verbatim).** "The primary easy axis lies along the [100] orientation, while the [010] direction serves as a secondary easy axis." (p. 5)

**Internal evidence.** The only source is the fit of S3: φku = 2.16° and φk4 = 43.83° (angles measured from φH = 0, where the field is along the current of the [110] bar; text p. 4). A uniaxial term with its axis at 2° from the current direction (along [110] in that device) is symmetric about both ⟨100⟩ directions, which lie at 45° and 135° from it. Two such directions would then be equivalent, not "primary" and "secondary". The polar plot of Fig. S3(d) shows unequal lobes along the two ⟨110⟩ directions, not along [100] and [010]. Nothing shown distinguishes [100] from [010] in energy. The text does not say which Fe state was the "primary" in the switching data; all four ⟨100⟩ states are preset and used with comparable results (Fig. 2e).

**Literature.** None cited for the ordering.

**Alternatives.** The ordering may be a labelling choice; or the bar orientation convention in S3 may differ from what is read here.

**Standard practice.** Naming primary and secondary axes needs a field-angle fit with the uniaxial term at 45° to the bar, or a magnetometry loop along [100] and [010] (P-16, P-18).

**Strongest reading.** Fe has a fourfold anisotropy with easy axes along ⟨100⟩ and a uniaxial term; the data shown do not rank [100] above [010].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: S3 (φku = 2.16°), Fig. S3(d)
- **Would settle it:** magnetometry or PHE loops along [100] and [010] on the same film.
- **Summary:** the fit parameters in S3 do not distinguish [100] from [010]; the ordering is asserted; no effect on the later results.

### A-05: Origin of the uniaxial anisotropy

**Claim (verbatim).** "The fourfold anisotropy originates from the cubic crystal structure of Fe, whereas the uniaxial anisotropy arises from the surface reconstruction of the GaAs substrate [43]." (p. 5)

**Internal evidence.** Asserted. The fourfold part is standard for bcc Fe. For the uniaxial part the paper gives only the citation.

**Literature.** [43] could be checked only at record level (C-005): its title, "Uniaxial magnetic anisotropy in Fe/GaAs(001): Role of magnetoelastic interactions", names magnetoelastic interactions. Whether it assigns the anisotropy to the substrate reconstruction cannot be told. See `04_references/ref_43.md`.

**Alternatives.** Interface bonding, magnetoelastic coupling to anisotropic strain or reconstruction-related steps are all discussed for this system in general terms; the paper does not choose among them by measurement.

**Standard practice.** An attribution of this kind is background; no measurement is expected (P-8).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5; C-005
- **Would settle it:** the text of [43] and its statement of the mechanism.
- **Summary:** the cited source was not readable in this run; its title emphasises magnetoelastic coupling, not reconstruction.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02 (for B-02, D-01), A-03 (for A-04)
- Registry changes made in this phase: none
