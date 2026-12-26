# Phase 3: Group F, Mitigation by impurities

### F-01: dosed β values

**Claim (verbatim).** "diffusion around a defect with δ = 4λ0 =120 nm and θ =45° reduces β from 1.41 to a minimum of approximately 1.26" (Sec. III.F, p. 9)

I solved the finite-source diffusion and ∇²A = A/λ²(x,y) on a fitted finite-element mesh with Eqs. 23–24 and the stated constants: clean β = 1.395; minima 1.254 (3.5 at.% nm) and 1.169 (14 at.% nm), against 1.26 and 1.17. Mesh refinement changes these by under 0.002.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Summary:** Reproduced independently: 1.395 to 1.254; at four times the dose, 1.169.

### F-02: minimum versus diffusion length

**Claim (verbatim).** "As impurities migrate, the lengthening screening length reduces the peak magnetic field enhancement, resulting in a minimum in MFE." (Sec. III.F, p. 9)

My solution also gives a minimum near L_D ≈ 8–12 nm and a slow rise. One detail of Fig. 12 does not reproduce: its curves for all four doses coincide up to L_D ≈ 5–8 nm, whereas mine already differ at L_D = 1 nm (1.33 and 1.31) and more at 3 nm (1.28 and 1.24, against ≈1.34 plotted). The cause is not identified; it may be a setup difference on my side or a resolution or evaluation choice in the paper's solver. It does not change the minima.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Summary:** The minimum and later rise reproduce.

### F-03: substantial mitigation

**Claim (verbatim).** "we show that geometrically confined impurity distributions can mitigate nanoscale magnetic field enhancement substantially." (Abstract)

**Internal evidence.** Read as a reduction of the enhancement, β − 1, the claim holds. In my solution of the paper's finite-source model, β − 1 falls by 36–46 % at 3.5 at.% nm and 57–69 % at 14 at.% nm, for (δ, θ) from 16 nm, 13° to 120 nm, 45°, each at its best diffusion length.

**Scope.** In β itself (peak field) the change is smaller: about 3–6 % at 3.5 at.% nm for 16–30 nm grooves and 10 % for δ = 120 nm, consistent with Fig. 13 (β_min/β_clean ≥ about 0.89), which the text reports, including that shallow defects are little affected (Sec. III.F, p. 10).

**Alternatives.** β_min is taken at the best diffusion length for each geometry, so a given bake achieves this or less.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 12, 13
- **Summary:** The excess enhancement β − 1 falls by about a third or more in the model, although the gain in peak field is only a few per cent for film-sized grooves.

### F-04: gradient illustration

**Claim (verbatim).** "If magnetic field enhancement alone determines the attainable gradient, β = 1.41 reduces this gradient to 35.5 MV/m, whereas reducing β to 1.26 or 1.17 increases it to 39.7 or 42.7 MV/m, respectively." (Sec. III.F, p. 9)

50/1.41 = 35.5, 50/1.26 = 39.7, 50/1.17 = 42.7 MV/m. It is conditional and refers to a 120 nm defect that is not reported on this film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III.F
- **Summary:** Arithmetic is correct for the stated condition.

### F-05: scale dependence of β

**Claim (verbatim).** "this reasoning is valid only when all locally relevant geometric length scales are much larger than the London penetration depth." (Sec. III.F, p. 9)

Figs. 7 and 12 and my solution show β changing with λ at fixed geometry. The argument being answered is attributed to ref. [36], not opened here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, 12
- **Summary:** In London theory β depends on size over λ, so changing λ changes β.

### F-06: BCP versus EP baking

**Claim (verbatim).** "this scale dependence likely explains the differing responses of buffered chemical polished and electropolished bulk Nb cavities to low-temperature baking." (Sec. III.F, p. 9)

No BCP geometry is measured or modelled. Large-grain BCP cavities show a Q-drop that baking affects [C-010], so the response is not a simple EP/BCP split. BCP surfaces also carry sharp edges with radii that may be comparable to λ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** Model measured BCP and EP edges and predict the bake response before and after.
- **Summary:** No BCP calculation or data; baking also reduces the Q-drop on some BCP cavities.

### F-07: primary baking mechanism

**Claim (verbatim).** "these combined effects may represent the primary mechanism by which low temperature baking and nitrogen infusion improve high-field SRF cavity performance." (Sec. III.F, p. 9)

The gains rest on an assumed field-limited gradient (F-04) and a 3–9 % η_sh figure from [39, 40], of which [39]'s abstract gives no number and [40] is a talk. Other proposed mechanisms (hydride suppression, among others) are not tested. For film-like geometries the gain in peak field is a few per cent (F-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.F; C-006
- **Would settle it:** A cavity test that changes λ profile and defect geometry independently.
- **Summary:** A hedged proposal with no test against alternatives.

## Group F summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
