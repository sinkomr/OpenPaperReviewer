# Group A: Fabrication and structure

### A-01: Printing and batch steps

**Check.** Fig. 3a shows several trees from one build and ED Fig. 1 shows lattices on a build plate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; ED Fig. 1
- **Summary:** Many printed trees and lattices are shown.

### A-02: Vascularized monoliths across seven orders

**Claim (verbatim).** "we combine scalable additive manufacturing and self-organized porosity to vascularize freeform silicon and silica monoliths through a hydraulically connected hierarchy spanning seven orders of magnitude" (Abstract)

**Internal evidence.** Sizes run from 4.2 nm (ED Fig. 8) to centimetres (Fig. 3a): 4e-9 m to 4e-2 m is seven decades. Water uptake through printed trees shows hydraulic continuity (Figs. 4a,b); glycerol clearing and tomography support it for Silica10 (Fig. 3c).

**Literature.** Bidisperse vascular porous layers exist as thin films [C-006, C-007]; the paper says so.

**Alternatives.** Surface grooves could carry some water, but the balance data account for them (Supp. Note 4) and specimens without open grooves give similar rates.

**Standard practice.** "Scalable" and "freeform" rest on printing many parts and several geometries; oxidation and mesostructuring are shown for trees and rods only, and transport in lattices is not analysed (stated, p.3).

**Strongest reading.** As written, for the trees and rods studied; "scalable" is a design property, not a demonstrated scale-up.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-3; ED Fig. 6
- **Summary:** The levels from 4 nm mesopores to centimetre struts are shown, with liquid uptake through trees.

### A-03: Dealloying keeps the printed shape

**Check.** ED Fig. 6b shows AlSi40 cubes before and after. AlSi10Mg delaminates at a fourfold HCl excess and the excess was reduced (p.9); the limitation is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6b; Methods p.9
- **Summary:** Shape retention is shown; delamination of AlSi10Mg is disclosed and mitigated.

### A-04: Cavities and ligaments

**Check.** Micrographs show the framework. The same Si10 cavities are listed as 1.6-7.6 µm (SEM) and 419 ± 95 nm (tomography) (Supp. Table 2); the paper does not reconcile the two, which does not bear on the ligament range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Supp. Tables 2-3
- **Summary:** Micrographs support the framework; SEM and tomography cavity sizes differ without explanation.

### A-05: Oxidation to silica

**Check.** XRD shows no Si reflections after 72 h (ED Fig. 5a). The gravimetric porosity of Silica10 would correspond to a smaller mass gain than full oxidation (A-07), so a mass-gain figure should be given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 5a
- **Summary:** No crystalline Si reflection remains in Silica10; the gravimetric porosities disagree (A-07).

### A-06: Anodic etching adds area

**Check.** 7.5/5.2 = 1.44. One BET value each, no uncertainty. The 16.4 ± 5.9 nm size is quoted although the sorption data cannot resolve a pore-size distribution; the method of that measurement is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4c; Supp. Note 1
- **Summary:** 5.2 to 7.5 m2/g is +44 %; single specimens, small absolute area.

### A-07: Gravimetric porosities of the oxidized materials

**Claim (verbatim).** "Porosities were determined gravimetrically from the mass change upon dealloying and oxidation, assuming constant external dimensions." (p.10, Methods; Supp. Tables 2-3)

**Internal evidence.** Molar volumes: Si 28.09/2.33 = 12.06 cm3/mol; amorphous SiO2 60.08/2.20 = 27.31 cm3/mol; ratio 2.26. Silica40: Si40 solid fraction 1 - 0.563 = 0.437; with 72.2 % conversion the solid fraction becomes 0.437 x (0.278 + 0.722 x 2.26) = 0.84, so porosity 0.16 ± 0.02. The paper lists 0.47 ± 0.015. Silica10: Si10 solid fraction 0.113 gives silica 0.256, porosity 0.74 ± 0.03, against 0.813 ± 0.023 (about 1.8 combined standard uncertainties, so weaker on its own). The av values show the same densities: 48 x 0.263 = 12.6 (Si10) and 33 x 0.413 = 13.6 (Silica10), a mass ratio of 1.57 where full oxidation gives 2.14. One observation favours the listed Silica10 value: the balance fit, which uses porosity 0.81, agrees with thermography (Supp. Note 4), and 0.74 would raise its rate by about 19 %.

**Literature.** None needed: conservation of silicon.

**Alternatives.** The external dimensions may have grown (Silica40 would need about 58 % more volume, 16 % linear), which contradicts the stated assumption; silicon may have been lost; or the porosities or conversion are wrong. Nothing in the paper distinguishes these. Masses and dimensions are not given.

**Standard practice.** Mass and dimensions of the same specimen before and after each step (P-24).

**Strongest reading.** The Si10 and Si40 porosities agree with alloy composition; at least one of the oxidized values or the constant-dimension assumption is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p.10; Supp. Tables 2-3
- **Would settle it:** Report mass and external dimensions of the same specimens after printing, dealloying, oxidation and mesostructuring.
- **Summary:** Listed Si and silica porosities do not conserve silicon at constant external dimensions.

### A-08: Silica10Meso porosity and density

**Claim (verbatim).** "the gravimetric porosity falls from 0.813 to 0.625 and the apparent density rises correspondingly from 0.41 to 0.825 g cm−3" (Supp. Note 1, p.26)

**Internal evidence.** The synthesis is 32 mg Silica10 in CTAB, NaOH and water (p.9); no silicon is added and the template is calcined away. Silica per external volume therefore cannot increase unless the monolith shrinks. Going from 0.41 to 0.825 g/cm3 needs the external volume to halve (about 21 % linear). The paper states that the external form and coarser pathways are retained (Supp. Note 1). The text explains the change as "mesoporous wall substance now occupies volume that was previously macropore", but that moves volume inside the body and leaves its mass unchanged. At constant mass and volume the total porosity stays near 0.81 (the mesopores sit inside the walls).

**Literature.** The cited method's abstract says the transformation preserves the original morphology and macroporosity [C-003].

**Alternatives.** Large shrinkage (not reported; would contradict retained form); porosity computed with the wrong volume or mass. N2 sorption (606 m2/g, 0.53 cm3/g) is per gram and does not fix the density.

**Standard practice.** P-24.

**Strongest reading.** BET area and mesopore volume per gram are measured; the volumetric density, porosity 0.625 and everything built on them are not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods p.9; Supp. Note 1
- **Would settle it:** Weigh and measure the Meso rod or monolith before and after transformation, or give its envelope density by an independent method.
- **Summary:** Apparent density doubles in a synthesis with no silica source and with retained external form.

### A-09: BET area after mesostructuring

**Check.** The N2 isotherm with its capillary step supports the gain; single specimen, no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 8a
- **Summary:** The isotherm shows an MCM-41 type mesopore step; one specimen.

### A-10: 37-fold volumetric interface

**Claim (verbatim).** "mesostructuring raises interfacial area 37-fold" (p.8, Towards water-driven materials)

**Internal evidence.** av = BET area x apparent density. With the parent density 0.41 g/cm3: 606 x 0.41 = 248 m2/cm3, 248/13.6 = 18-fold. With the density that silicon conservation implies for Silica10 (0.56 g/cm3, A-07): 341 m2/cm3, against a parent value on the same density of 33 x 0.56 = 18.6, so again 18-fold (606/33): at constant mass and volume the factor does not depend on the density. The paper has 825 x 606 = 500 m2/cm3 and 37-fold.

**Alternatives.** A halving of external volume would restore 500, but is not reported.

**Strongest reading.** Area per gram rises 18-fold (606/33); area per volume rises by roughly that unless the body shrank.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-08
- **Basis:** paper: p.9; Supp. Note 1
- **Would settle it:** As for A-08.
- **Summary:** The factor uses a doubled apparent density; mass conservation at constant volume gives about 18-fold.

### A-11: 70 % of delivery rate retained

**Claim (verbatim).** "retains about 70% of the delivery rate" (p.8)

**Internal evidence.** 0.61/0.88 = 0.69. The 0.88 is a thermographic trunk plateau on a printed Silica10 tree; the 0.61 is an optical front on a 2.3 mm Meso rod. The mass uptake of that rod corresponds to 0.45 mm2/s because it is not saturated behind the visible front (Supp. Note 7), i.e. 51 %. ED Fig. 9d labels the same rod 0.65.

**Alternatives.** Specimen-to-specimen and method differences; the two-method spread is not included.

**Strongest reading.** The mesostructured rod's front moves at a rate of the same order as the parent tree's, 50-70 % of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 10d; Supp. Notes 1 and 7
- **Would settle it:** Measure the same specimen by the same method before and after transformation.
- **Summary:** Parent and product are different specimens read by different methods.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07, A-08
- Registry changes made in this phase: none
