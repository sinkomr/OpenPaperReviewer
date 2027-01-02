# Group E: Fabrication

### E-01: WR3 and WR6 waveguides fabricated by etching, coating and bonding

**Claim (verbatim).** "Building on the work from Raxdex, we fabricated WR3 and WR6 Si-etched waveguides. The fabrication process consists of etching … metallizing the etched surfaces, and subsequently bonding two identical wafers together to form an enclosed hollow waveguide." (§4)

**Internal evidence.** WR3: cross-sections of coated trench walls (Fig. 6); no photograph of a device, and §4 says Au WR3 waveguides "are being fabricated". WR6: one coated wafer (Fig. 8a). No bonded guide is shown; the WR6 pair is clamped with spring plungers, and its second wafer is described as lacking the irises, so the two are not identical.

**Literature.** Nie et al. etch Si by DRIE, coat with Au and close the guide with a lid; their room-temperature test device was clamped [C-009].

**Alternatives.** Not applicable.

**Standard practice.** An image of an assembled guide, or state that bonding is planned.

**Strongest reading.** WR3-recipe trenches were etched and coated; WR6 wafers were etched, coated and assembled by clamping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4, Fig. 6, Fig. 8
- **Would settle it:** an image and RF trace of an enclosed WR3 guide.
- **Summary:** Etching and coating shown; bonding and a finished WR3 guide are not.

### E-02: DRIE process values

**Check.** Stated process results with no figure for depth or rate; routine for the tool class. With selectivity 100:1 a 400 µm etch would use 4 µm of oxide against the 3 µm mask, so the actual selectivity must be at least about 133:1 (consistent with "exceeding"). WR3 half-height is 432 µm (standard 0.864 × 0.432 mm), and the paper does not say why the cavities are 400 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine values, taken as reported.

### E-03: Scallop size 140 nm

**Claim (verbatim).** "Scallop size of the optimized DRIE recipe, measurements show a surface roughness of ∼ 140 nm." (Fig. 6a caption)

**Internal evidence.** Fig. 6a labels two depths, 135 and 143 nm. These are scallop depths (peak to valley), not a roughness in the rms sense used in Fig. 3b.

**Literature.** Not needed.

**Alternatives.** Depth varies with position down a trench; the sampled position is not given.

**Standard practice.** Several positions and depths, with spread (P-7).

**Strongest reading.** Two scallops in one section are about 140 nm deep.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Would settle it:** depths at top, middle and bottom, and an rms value.
- **Summary:** A two-point scallop depth labelled as surface roughness.

### E-04: Au skin depth at 220 GHz

**Check.** Recomputed: δ = sqrt(2/(ωµ0σ)) with σ = 4.5e7 S/m gives 160.0 nm at 220 GHz and 226 nm at 110 GHz. Bulk σ is used; thin sputtered and plated films are often more resistive, which raises δ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic correct.

### E-05: Nb penetration and skin depths

**Claim (verbatim).** "For superconducting Nb, we find the skin depth is δNb,SC = 129 nm. As a more conservative estimate … we used the room-temperature conductivity of Nb to find δNb (220 GHz) = 415 nm." (§4.1)

**Internal evidence.** Recomputed: sqrt(ħ/(πµ0Δσn)) = 128.8 nm; normal-state values 414.5 nm and 586 nm. Eq. 4 is misprinted: σ2 should multiply the bracket, (σ2·[sqrt(1+σ1²/σ2²)+1])^(-1/2), not be added inside it. Eqs. 3 and 7 are correct.

**Literature.** Standard two-fluid and Mattis–Bardeen limits. ħω/2Δ ≈ 0.30 at 220 GHz, so the low-frequency form is approximate.

**Alternatives.** Film Δ and σn may differ from the assumed values; δ scales as (Δσn)^(-1/2).

**Standard practice.** Measured film Tc and resistivity would be good to have.

**Strongest reading.** As claimed, for the assumed material values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. A
- **Summary:** Results correct; one intermediate equation is misprinted.

### E-06: Electroplating metallized the sidewalls

**Claim (verbatim).** "As shown in Figure 6(b), the electroplating process successfully achieved metallization of the trench sidewalls." (§4.1)

**Internal evidence.** Fig. 6b shows a continuous Au film in one section, 142–235 nm. The process first sputters 200 nm of Au as a seed, so the image cannot show how much the plating added on the wall.

**Literature.** Koc et al. needed electroplating because sputtered metal alone left shadowed scallop undersides bare [C-010].

**Alternatives.** The wall metal may be mostly sputtered seed.

**Standard practice.** Sections before and after plating, at several depths (P-10).

**Strongest reading.** After seed and plating, the imaged wall section is covered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.1, Fig. 6b; C-010
- **Would settle it:** matched sections after seed only and after plating.
- **Summary:** The wall is covered, but the plating's share is not separated from the seed.

### E-07: Au exceeds the minimum thickness

**Claim (verbatim).** "Both Au and Nb metallization approaches exceed the minimum required deposition thickness and provide coverage of the waveguide surfaces." (§4.1; Au part, Nb thickness is E-13)

**Internal evidence.** The paper's requirement for Au in WR3 is 160 nm (§4.1, App. A.1), and it says the layer must be "sufficiently thicker" than the 140 nm scallop. Fig. 6b and its caption give 142 to 235 nm: the thinnest labelled point is below the requirement. The mean of the four labels is 204 nm. For WR6 the requirement is 226 nm and the paper says coverage is incomplete (§4.2).

**Literature.** Not needed.

**Alternatives.** A 10 % error in the SEM dimension would not close the gap at 142 nm with margin. Effect (calculation): for a metal film of thickness t on an insulator, surface resistance relative to bulk is Re[(1+j)coth((1+j)t/δ)], about 1.19 at t/δ = 0.89 and 1.09 at t/δ = 1, so the local penalty is modest.

**Standard practice.** Minimum thickness from several sections set against a margin of a few δ (P-10).

**Strongest reading.** The mean wall thickness in one section is above 160 nm; the minimum is not.

Au is the coating for room-temperature test prototypes; the final devices are to use Nb (§2.2, §4), which passes (E-13), and §4.1 gives about 200 nm at the trench bottom. A shortfall of 18 nm at one of four points calls for a correction to this sentence; the conclusion that metal of useful thickness reaches the trench walls stands. The sentence is in §4.1, not in the abstract or §5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4.1, Fig. 6b and caption
- **Would settle it:** minimum thickness over sections at several depths after a longer plating run.
- **Summary:** The paper's own thinnest Au value, 142 nm, is below its 160 nm minimum.

### E-08: Feasibility of the fabrication approach

**Claim (verbatim).** "These results demonstrate the feasibility of the proposed fabrication approach and provide confidence for the development of metal-coated vacuum waveguide structures." (§4.1)

**Internal evidence.** Single cross-sections of etched and coated walls (Fig. 6). No enclosed guide, loss measurement or coverage at the trench bottom corners and along the depth for Nb; for WR6, coverage is incomplete (§4.2).

**Literature.** The approach is feasible elsewhere: electroplated DRIE Si guides gave Qloss = 1116 [C-010], and Au-coated guides have been resonance-tested [C-009]. The same source found sputter-only coatings very lossy [C-010], which bears on the sputtered Nb and e-beam Au routes.

**Alternatives.** Columnar Nb and discontinuous WR6 Au may give high loss although metal is present.

**Standard practice.** A through-guide insertion-loss measurement (P-10).

**Reply considered.** §4.1 promises further characterization in a forthcoming paper, and the claim speaks of fabrication rather than RF performance. The approach as §4 describes it includes bonding two wafers into an enclosed guide, which is not shown, so the claim still needs narrowing.

**Strongest reading.** The etch and deposition steps put metal of roughly the needed thickness on trench walls.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4, Fig. 6, Fig. 7; C-009, C-010
- **Would settle it:** measured loss per unit length of a closed guide from each metallization route.
- **Summary:** Process steps shown; RF function of the guides is not.

### E-09: One-resonator WR6 prototype fabricated

**Check.** Fig. 8a shows one coated wafer with feedline, cavity, irises and output guide; Fig. 8b the stacked pair. No RF data yet, which the paper says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The prototype is shown.

### E-10: WR6 scallops prevent full Au coverage

**Check.** The paper's own limitation; Fig. 7a shows a wall wave of about 0.3 µm, matching "∼300 nm". The image cannot resolve where the Au is discontinuous. Whether the Fig. 8 wafers had the later smoothing step is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated limitation consistent with the image.

### E-11: Oxidation and HF smoothing

**Claim (verbatim).** "Compared to the previous image, the scalloping here is significantly reduced, allowing for a more even Au layer." (Fig. 7 caption)

**Internal evidence.** Fig. 7b looks smoother, but it is viewed at a different orientation, and no depth or thickness is given for either panel.

**Literature.** The abstract of [16] describes a multistep DRIE process and does not mention smoothing; the full text was not reached [C-014].

**Alternatives.** Tilt and imaging geometry change the apparent amplitude.

**Standard practice.** Same view, numbers before and after (P-2, P-3). The step also removes about 0.9 µm of Si per wall (2 µm oxide × 0.44): a 1.573 mm cavity shifts by about 0.08 GHz at 132 GHz, a good part of a linewidth at Q ≈ 1000, so the mask needs compensating (calculation).

**Strongest reading.** The treated wall appears smoother.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** scallop depth and Au thickness measured in matched views.
- **Summary:** Qualitative and from unmatched views.

### E-12: 20 µm alignment

**Claim (verbatim).** "The two wafers are sandwiched together, aligned with dowel pins to within 20 µm…" (§4.3)

**Internal evidence.** No measurement or tolerance stack is given.

**Literature.** Koc et al. aligned to within 2 µm using vernier marks, which is measurable [C-010].

**Alternatives.** The figure may be a design tolerance of holes and pins.

**Standard practice.** Say whether it is measured (P-2).

**Strongest reading.** Dowel alignment is designed for about 20 µm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.3
- **Would settle it:** microscope measurement of the offset of the assembled pair.
- **Summary:** An achieved tolerance stated without a measurement.

### E-13: Nb thickness

**Check.** Fig. 6c gives 654 nm and 699 nm (the latter along an oblique line), above 415 nm and 129 nm. One section; columnar growth means thickness is not the whole of film quality.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The imaged section is thick enough.

## Group E summary

- Verdicts: 6 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-07
- Registry changes made in this phase: E-07 split (Nb thickness moved to E-13); E-01 set to not headline, since the abstract's fabrication statement is carried by E-09
