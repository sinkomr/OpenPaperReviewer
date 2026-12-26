# Group C: Saturation magnetization under strain

### C-01: Ms rises under compression and falls under tension

**Claim (verbatim).** "Ms increases under compressive strain but decreases under tensile strain, as shown in Fig. 4 (a)" (p. 3; abstract)

**Internal evidence.** Fig. 4(a), in 10^5 A/m (read ±0.05): 10.22 at 0%; tensile 10.18, 9.47, 7.98 at 0.03, 0.12, 0.25%; compressive 10.05, 10.38, 11.65. Relative to zero strain: +14.0% at −0.25% and −21.9% at +0.25%. Fig. S8 shows loops for 0 and ±0.25% with saturation values that agree with these (10.4, 7.8, 11.3). No error bars; one value per strain state; the number of films is not stated (P-3, P-19).

How the data were taken matters. Table S1 and SM S7 state that the SQUID samples were made by Method 2: each film was deposited on a convex or concave mold and then flattened. The seven points are therefore seven separately prepared films (or pieces), each deposited on its own mold, not one film measured at seven strains. The MOKE data, taken on one film bent after deposition (Method 1), give no Ms.

An intensive cross-check exists: the out-of-plane saturation field in Fig. S8 (13, 8, 14.5 axis units) scales roughly with the three Ms values (B-01). For a thin film that field is about µ0Ms and does not depend on the sample volume, so the three films do appear to differ in magnetization itself, not only in the volume assumed.

Size, from first principles. The relative change per unit strain is d ln Ms/dε ≈ −88 (tensile) and −56 (compressive). The calculation the paper cites for the conventional trend finds a change of the Co2FeAl moment of less than 1% for ±1% strain, |d ln M/dε| ≲ 1 [C-003]. The measured effect is thus some fifty to ninety times larger per unit strain than that benchmark, at strains four to thirty times below the smallest non-zero strain of that calculation. An effect of this size needs either a magnetic state very close to an instability at the measurement temperature (the Curie temperature and the temperature of measurement are not given) or a non-strain cause.

**Literature.** [C-003] for the size of the conventional effect. The paper's reference [47] bends one Co2FeAl film and uses a single Ms (820 emu/cm^3) for every stress state [C-001].

**Alternatives.** (i) Film-to-film differences in thickness, area or composition between depositions on flat, convex and concave molds of radius down to about 5 mm, where the flux angle and target distance vary across the substrate; thickness was set by a quartz monitor rate, not measured per sample. (ii) Errors in the substrate subtraction or in the volume. (iii) Incomplete relaxation or damage on flattening. The out-of-plane cross-check argues against a pure volume error (ii), but not against composition or microstructure differences (i). Nothing in the paper tests (i): no repeat films, no per-film composition or thickness, and no SQUID measurement of one film before and after bending.

**Standard practice.** The same film measured flat and strained, or several films per state with measured thickness and composition (P-6, P-22).

**Strongest reading.** Among films deposited on differently curved molds and then flattened, the one from a convex mold (nominally −0.25%) has Ms about 14% above, and the one from a concave mold (nominally +0.25%) about 22% below, a flat-deposited film; the 0.03% and 0.12% films follow the same order. That strain is the cause is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); SM Table S1; SM S7; Fig. S8; C-003
- **Would settle it:** SQUID loops of one flat-deposited film measured flat, then mounted on convex and concave holders, then flat again, with moment (not magnetization) reported.
- **Summary:** Ms differs by +14% and −22% between separately prepared, flattened films; a trend with strain in one film is not shown, and the effect is far larger than known strain effects.

### C-02: The cited conventional trend

**Claim (verbatim).** "which is opposite to the behavior commonly reported in Heusler alloys [24–26]" (p. 1; the trend is stated on p. 1 as compressive strain reducing moments and tensile strain increasing magnetization)

**Internal evidence.** Citations only.

**Literature.** Each source was opened (see `04_references/`).

- [24] is a DFT study of Co2FeAl. For uniform strain it reports that "the total magnetic moment slightly increases for the positive strains" and falls for negative strains (4.76 µB at −6%, 5.10 µB at +6%, 5.0 at 0%); for tetragonal distortion the moment stays at about 4.99 µB [C-003]. It supports the stated direction for one Heusler compound, in calculation, for volume-changing strain.
- [25] studies the anomalous Nernst effect of Co/Pt multilayers on polyimide; its abstract names no Heusler alloy and says nothing about saturation magnetization [C-004] (abstract only; the full text could not be reached).
- [26] is a review of strain-decoupled flexible spintronic sensors; a search of its full text finds no mention of Heusler alloys and no statement that strain raises or lowers Ms [C-005].

So one of the three references supports the sentence, as a calculation; no experiment showing the "conventional" strain dependence of Ms in a Heusler film is cited.

**Alternatives.** Not applicable.

**Standard practice.** A benchmark claim needs sources that report the benchmark.

**Strongest reading.** A DFT calculation for Co2FeAl gives a small moment increase under uniform tensile strain and a decrease under compression.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005
- **Would settle it:** experimental references that report Ms against strain in Heusler films.
- **Summary:** Of the three references, only [24] (a DFT study of Co2FeAl) reports the stated trend; [25] concerns Co/Pt multilayers and [26] is a sensor review.

### C-03: The inversion indicates a modified magnetoelastic response in the Al-rich regime

**Claim (verbatim).** "This inversion indicates a fundamentally modified magnetoelastic response in the Al-rich regime." (p. 3)

**Internal evidence.** The inference has two steps: that the Ms differences are a response to strain (C-01, not shown), and that the response is specific to the Al-rich composition. For the second step the paper has one composition. No stoichiometric Co2FeAl film was made and measured by the same procedure, so there is no experimental "regime" to compare with (P-6). The composition itself is uncertain (A-02). The same films show an ordinary magnetoelastic anisotropy with positive λ (B-05, B-07), so the anisotropy response is not modified.

**Literature.** The benchmark for the unmodified response is a calculation [C-003], not a measurement by the same method.

**Alternatives.** If the Method-2 procedure itself changes Ms (C-01, alternative i), a stoichiometric film would show the same differences. Nothing excludes this.

**Standard practice.** A control film of the reference composition through the same deposition-on-mold and measurement procedure (P-6, P-7).

**Strongest reading.** The Ms ordering of the flattened films is opposite to the calculated trend for Co2FeAl; its cause and its link to composition are open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01, A-02
- **Basis:** paper: Fig. 4(a); SM Table S1; p. 2 (one composition); C-003
- **Would settle it:** the Fig. 4(a) measurement repeated on a stoichiometric Co2FeAl film made and strained in the same way.
- **Summary:** Only one composition was measured and no stoichiometric control exists, so attributing the Ms trend to the Al-rich regime has no experimental basis.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-07, D-10, E-03, E-04); C-03 (E-03)
- Registry changes made in this phase: none
