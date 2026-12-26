# Group A: Devices and methods

### A-01: Comparison on one platform

**Claim (verbatim).** "Three distinct encapsulation approaches are applied on an identical device platform, allowing for a statistical analysis of Dirac voltage, hysteresis, and carrier mobility." (Abstract)

**Internal evidence.** Fig. 1b shows one gate stack and contact metal for E1–E3, and Figs. 2, 3 and 5 give distributions for all three. Encapsulation was done 'at the chip level' (p. 3); how many chips, wafers or graphene transfers each recipe used is not stated, so the independent unit of the comparison is unknown.

**Literature.** None needed.

**Alternatives.** Chip-to-chip or wafer-position differences could mimic recipe differences; nothing in the paper excludes it.

**Standard practice.** The number of chips per recipe and their wafer positions would normally be given (P-16). This limits the claims built on the comparison (B-04, C-02, D-04, D-06) more than the statement itself.

**Strongest reading.** Three recipes were applied to devices of one design and process, and the three quantities were analysed statistically.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Common gate stack and graphene process; three recipes; statistics shown for all three.

### A-02: Representative device population

**Claim (verbatim).** "By implementing multiple encapsulation strategies on an identical device platform, we enable a systematic, quantitative comparison of their impact … across a statistically representative set of devices." (§1, last paragraph)

**Internal evidence.** 135 devices were measured per encapsulated recipe (p. 4). Accepted for VDirac: E1 133 (98.5%), E2 110 (81.5%), E3 108 (80.0%); unencapsulated 53 of 60 (88%). For hysteresis: E1 131 (97%), E2 93 (69%), E3 87 (64%), although p. 3 says 'the same set of GFETs'. For E1 versus E2 VDirac acceptance, a two-proportion estimate that treats devices as independent gives z ≈ 4.7; if devices cluster by chip the significance is lower. The paper does not report which criterion rejected devices, why the hysteresis set is smaller, or what the mobility counts (27, 20, 22) are.

**Literature.** The authors' earlier platform paper reports 98% yield for a run with a 1 nm Al seed and ALD Al2O3 (different gate stack, wafer-level; stricter on/off and leakage limits but a far looser resistance limit, 1 MΩ channel resistance against 10 kΩ sheet resistance here) [C-001]. It therefore does not show what yield to expect under the present cuts.

**Alternatives.** The lower seeded counts could be process damage from the e-beam Al step, a property of the particular chips, or measurement dropouts. None is tested.

**Standard practice.** Yield per condition and exclusion counts by criterion are expected when recipes are compared (P-18, P-25).

**Strongest reading.** The statistics describe the devices that passed the cuts, about 64–98% of those measured depending on recipe and quantity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 (135 per condition); Fig. 2e and Fig. 3b legends; p. 3 (acceptance criteria)
- **Would settle it:** A table per recipe of devices measured, rejected by each criterion, and analysed for each quantity, with chip identities; and the distributions with no cuts.
- **Summary:** Seeded recipes lose 19–36% of devices from the statistics against 1–3% for direct ALD, unexplained.

### A-03: Seed promotes nucleation

**Check.** Ref. 23's abstract reports pinhole-free ALD Al2O3 on graphene with an oxidised Al seed [C-004], and ref. 20 shows that unfunctionalised graphene nucleates ALD only at edges and defects [C-003]. The paper shows no AFM, SEM or TEM of its own films, so film continuity on E1–E3 is not established by this study.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established practice; film morphology is not shown here.

### A-04: Platform from earlier work

**Claim (verbatim).** "The fabrication flow, including the gate stack, dielectric integration, and graphene patterning, was developed and demonstrated in our previous work." (§2, p. 3, ref. 25)

**Internal evidence.** The present gate dielectric is 7 nm Al2O3 + 3 nm HfO2 (p. 3).

**Literature.** The preprint of ref. 25 uses 50 nm Al2O3 (Runs 1–6) and 17 nm Al2O3 + 3 nm HfO2 (Run 7, not encapsulated), with Ti/Au lift-off gates and PMGI/AZ5214 patterning [C-001]. The published version was not opened.

**Alternatives.** The thin stack may be documented in the published version.

**Standard practice.** Say what differs from the cited flow (P-3).

**Strongest reading.** The contact, patterning and ALD modules come from the earlier work; this gate stack is not shown there in the preprint.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State which run and which parts of ref. 25 the present wafers follow.
- **Summary:** Ref. 25 demonstrates the modules, but not the 7 nm Al2O3 + 3 nm HfO2 gate stack used here.

### A-05: Capacitance from CV

**Claim (verbatim).** "The resulting voltage-dependent capacitance values were converted to capacitance per unit area and subsequently used for more accurate carrier concentration and mobility extraction." (§2, p. 3–4)

**Internal evidence.** The CV method is described (400 × 250 µm capacitors, 10 kHz, 0.1 V) but no Cg is reported, and it is not stated whether the three recipes gave different Cg. µ scales as 1/Cg. p. 7 states that each strategy's own CV data were used, so the gap is that the values cannot be checked.

**Literature.** Ref. 25 reports its Cg value and stresses measuring it [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Report Cg per condition with spread (P-23).

**Strongest reading.** Capacitors were measured and used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2; no capacitance value or curve anywhere; C-001
- **Would settle it:** Plot Cg(V) for E1, E2, E3 and give the number of capacitors and their spread.
- **Summary:** No capacitance value or curve is given, for any recipe.

### A-06: Mobility formula

**Claim (verbatim).** "Based on the Drude transport model, the gated-TLM mobility was then calculated from the extracted sheet resistance and carrier concentration according to" (§2, p. 4, Eq. (3))

**Internal evidence.** Eq. (2) defines n as a number density (the integral is divided by e). Eq. (3) gives µ = 1/(Rsh n), with units 1/(Ω m-2) = m2 A V-1, not m2 V-1 s-1. The correct form is µ = 1/(e n Rsh). The quoted values have the size the correct form gives (Rsh ≈ 2.3 kΩ at n = 1e12 cm-2 gives 2700 cm2 V-1 s-1), so this looks like an error in the printed formula only.

**Literature.** Ref. 25, Eq. (2), writes 1/Rsh = µen [C-001].

**Alternatives.** None.

**Standard practice.** P-4.

**Strongest reading.** The relation intended is the usual Drude one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (2) and (3), p. 4
- **Would settle it:** Print µ = 1/(e n Rsh).
- **Summary:** Eq. (3) omits the elementary charge and is dimensionally wrong.

### A-07: Extraction away from the Dirac point

**Claim (verbatim).** "Consequently, the reported carrier mobilities were determined at carrier concentrations of -1 × 1012 cm-2 for the hole branch and 1 × 1012 cm-2 for the electron branch." (§2, p. 4)

**Internal evidence.** The choice is stated. A rough reading of Fig. 4 with the E3 mean mobilities (Rsh = 1/(e n µ) ≈ 2.3 kΩ holes, 2.6 kΩ electrons, against the slope between the L = 5 and 45 µm curves) places n = 1e12 cm-2 near |VGSO| ≈ 0.3 V (±0.1 V), still on the flank of the resistance peak. This uses one representative set and means from other sets, so it is indicative only.

**Literature.** Ref. 26 states that a constant-mobility Drude form is not applicable at small gate voltage and models a residual density n0 [C-002].

**Alternatives.** A recipe-dependent n0 would shift the extracted µ between recipes.

**Standard practice.** Show µ(n), or repeat at a second density (P-15).

**Strongest reading.** Mobilities are defined consistently at one nominal density for all recipes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** Show µ versus n for each recipe and state n0 from the transfer-curve width.
- **Summary:** The chosen density is still on the Dirac peak; its sensitivity to residual density is not examined.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
