# Group C: Finite-viscosity dynamics

### C-01: No free parameter

**Check.** App. C 2 lists the steps; no parameter is fitted. The interpolation U = (Ustr^-1 + Ugeom^-1)^-1 and the starting position are choices not derived, and no sensitivity to them is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Nothing is fitted, though the interpolation is a choice.

### C-02: Low-viscosity motion described

**Claim (verbatim).** "The motion of the sheet on low viscosity liquids is well described by combining the computed energy landscape with the Basset force" (Abstract; p. 4, Figs. 2, 3b, 10)

**Internal evidence.** With no fitted parameter, the curves reproduce the rise, peak position and slow decay. Fig. 10 gives a curve per film: the two 69 nm curves follow their data; the others peak about 10 to 40% high and lie up to about twice the data at x = 13 mm. In Fig. 3b the 1.8 cP curve falls below the data at large x, by up to a factor of about 2; the 3.5 cP curve stays close. The overdamped line fails completely.

**Literature.** Eq. 7 combines Stokes drag with the flat-plate history force; Landau & Lifshitz [C-009] was not opened. The inversion giving Eq. 8 was checked.

**Alternatives.** The linearised history force assumes small Reynolds number, but ρvW/μ is about 30 on water (about 14 at 1.8 cP, 7 at 3.5 cP; calculation from paper values), so the agreement does not show that the linear form is exact.

**Standard practice.** A quantitative measure of agreement and a statement of the Reynolds number (P-20); their absence is a note.

**Strongest reading.** As written: a parameter-free description that is good in shape and scale. The landscape used is the paper's centre-curvature one, which matches the viscous-liquid data whatever its theoretical status (B-02, B-08).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3b, 10; App. C 2
- **Summary:** A parameter-free prediction reproduces shape and scale; departures of tens of percent, more in the tails, and the Reynolds number are caveats.

### C-03: Delayed response captured

**Check.** Fig. 2 shows exactly this: the overdamped line falls to near zero by x ≈ 12 mm while data and the Eq. 7 curve persist.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The qualitative behaviour is visible.

### C-04: Dominant role of Basset force

**Claim (verbatim).** "We have determined drag laws at high and low viscosity, revealing the dominant role of the Basset force in the latter case" (p. 5)

**Internal evidence.** With the same energy, the overdamped prediction fails badly (Fig. 2, dashed) and adding the history term removes most of the discrepancy. τ = 0.22W²/ν ≈ 5 s on water, comparable to the duration of the motion.

**Literature.** Basset-type history force is textbook; [C-009] not opened.

**Alternatives.** At Re ≈ 30 on water convective inertia also acts, and the paper does not separate it from the linear history term. Persistence of speed where the force is small points to fluid memory, which a steady nonlinear drag would not give.

**Standard practice.** Different release positions would test the history dependence.

**Strongest reading.** As written, with the note that the linear Basset form is an approximation at these Reynolds numbers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; App. C
- **Summary:** Fluid memory clearly dominates the departure from overdamped motion; the linear kernel is approximate at Reynolds number about 30.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
