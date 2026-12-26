# Group D: Magnetization models

### D-01: Calculation reproduces the measured Meissner response

**Claim (verbatim).** "The calculation reproduces the measured zero-field-cooled in-field response, with small deviations arising from geometric factors and measurement resolution." (Fig. 3 caption)

**Internal evidence.** Fig. 3b plots the total field inside an infinite cylinder, including the applied field: zero at the centre, maximal at the edge. Fig. 3c is the screening flux above a thin flake, with the applied field removed as background: largest at the centre, near zero at the edge. No subtraction, height or pickup averaging links them in Fig. 3. The paper's height calculation (Fig. S7c, minus 0.1) gives −0.017 at the centre and −0.067 near the edge: a double well, not the single bowl of Fig. 3c.

**Literature.** None needed.

**Alternatives.** A thin disc with Pearl screening does give a single bowl centred on the flake (05_methods, Topic 4), so a correct model may well reproduce Fig. 3c.

**Standard practice.** P-22, P-23 not met.

**Strongest reading.** Both cases show diamagnetic screening.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3c, S7c
- **Would settle it:** Model B_z from the screening currents of a thin film of the flake's shape at the measured height, overlaid on the data with one scale.
- **Summary:** The plotted model and data are different quantities and do not have the same shape.

### D-02: Magnetization profiles are qualitatively distinct

**Claim (verbatim).** "magnetization-induced fields generally produce spatial profiles that are qualitatively distinct from those arising from external fields." (p. 6)

**Internal evidence.** The support is Fig. 3 (fields inside an infinite cylinder) and S7. S7.2 states that the current summed for Fig. S7c and f is j_SC, the superconducting current alone; the magnetization's own bound current ∇×M is left out. A reconstruction from thin rings reproduces f from the screening current of panel d alone; adding the bound current changes it completely (05_methods, Topic 4). So f is not the field above a magnetized sample, and its likeness to c minus the applied field 0.1 (both screening currents) says nothing either way.

**Literature.** In the paper's own energy functional H and M enter as H + M. Levitan et al. treat magnetization enhanced below Tc [C-003].

**Alternatives.** With the bound current included, the reconstruction and a thin-disc calculation give profiles clearly unlike the applied-field response when the sensor is close compared with the radius: the signal is weighted to the edge. The two converge as the height approaches and exceeds the radius (05_methods). The height is not stated.

**Standard practice.** P-22, P-23, P-24 not met.

**Strongest reading.** For a uniform perpendicular magnetization and a sensor close compared with the flake radius, the profiles are distinct. This is standard magnetostatics with screening; the paper's calculations do not show it, and it does not hold at any height.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. S7, S7.2 (j = j_SC)
- **Would settle it:** Compute bound plus screening current for the flake geometry at the measured height, and fit both sources to the same data.
- **Summary:** Holds for a close sensor, but the paper's finite-height magnetization curve omits the magnetization's own current.

### D-03: Calculated magnetization profiles disagree with the data

**Claim (verbatim).** "the calculated flux distributions are qualitatively inconsistent with the measured remanent profile." (p. 7)

**Internal evidence.** Fig. 3e is the interior field of a magnetized infinite cylinder (flat, B = M). A thin magnetized disc instead has the field of an edge current loop. Fig. 3h is the interior total field, not the flux above the sample. The finite-height curve, Fig. S7f, omits the bound current (D-02). None is the measured quantity.

**Literature.** None needed.

**Alternatives.** A correct thin-disc calculation may support the conclusion for the Fig. 3 flake: at heights up to about half its radius the magnetization profile is edge-weighted, unlike the single central extremum of Fig. 3i (05_methods). At larger heights the shapes approach each other.

**Standard practice.** P-23.

**Strongest reading.** The null above Tc (Fig. 3f) against the large signal below Tc does exclude a static magnetization that is the same on both sides of Tc, by amplitude rather than shape (05_methods).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d–i, S7
- **Would settle it:** Forward-model the flux at sensor height for a thin magnetized and screened flake.
- **Summary:** The curves compared are not the measured quantity.

### D-04: Lateral size much larger than the Pearl length

**Claim (verbatim).** "In our samples, the lateral dimensions are much larger than λ𝑝, placing the system in the three-dimensional (albeit thin film) limit." (p. 8)

**Internal evidence.** The supplement states the limit as R‖/4π ≫ λp with λp = 2.5 µm. The Fig. 3 flake is about 23 µm across (R ≈ 12 µm), so R/4π ≈ 0.9 µm, smaller than λp; R would have to be far above 31 µm. The Fig. 1 flake (R ≈ 4 µm) is further from the limit. The S7 calculations also use rb = 10λ and 30λ (5 and 15 µm) for a cylinder, with screening length λ rather than λp.

**Literature.** Pearl screening is the cited framework; no source is needed for the arithmetic.

**Alternatives.** Reading 'much larger' loosely (R/λp ≈ 5, width/λp ≈ 9 for the Fig. 3 flake; about 1.6 and 3 for the Fig. 1 flake) does not meet the criterion the supplement uses, although the 4π in that criterion depends on how q is assigned to a disc.

**Standard practice.** P-10, P-24 not met.

**Strongest reading.** The flakes are wider than λp by a factor of a few: an intermediate screening regime.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, p. 20, Fig. 3c
- **Would settle it:** Solve the thin-film London equation for the measured outline, without taking a limit.
- **Summary:** The paper's own numbers do not satisfy its own condition.

### D-05: Finite thickness cannot reconcile magnetization with the data

**Claim (verbatim).** "finite-thickness corrections do not qualitatively alter the spatial structure of the response and therefore cannot reconcile the magnetization-based predictions with the observed interior flux." (p. 8)

**Internal evidence.** S7.3 argues from Eq. (23), valid only in the limit that D-04 shows is not met, that screening nearly cancels the magnetization current. Eq. (22) keeps a fraction 1/(1 + 1/(2qλp)) of the unscreened signal. With the supplement's own R ∼ 2π/q and λp = 2.5 µm that is 0.72 for R = 12 µm and 0.89 for R = 4 µm: no near cancellation.

**Literature.** Pearl 1964 is cited for the kernel; not opened.

**Alternatives.** A disc calculation finds that a screened magnetization keeps 61–93% of its unscreened signal, so there is no near cancellation. The same calculation finds that screening at this size does not turn a uniform magnetization into the applied-field shape when the height is below about half the radius (05_methods): the conclusion may be right although the argument given is not.

**Standard practice.** P-24.

**Strongest reading.** Thickness changes the strength of screening; the paper's argument does not show what it does to the shape at this size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: S7.3, Eqs. (22), (23)
- **Would settle it:** Numerical thin-film solution for the flake size and thickness.
- **Summary:** Rests on a limit the samples do not satisfy.

### D-06: Finite height cannot explain the discrepancy

**Claim (verbatim).** "the discrepancy between the theory of static internal magnetization and experimental observation cannot be attributed solely to the finite distance between SQUID and the sample." (Supp. S7.2, p. 18)

**Internal evidence.** S7.2 assumes h = λ (≈0.5 µm) without giving the real height, applies no pickup-loop average, and sums Eq. (13) over radii without a radial step in Eq. (15), so the amplitude depends on the grid as written. Its current is j_SC only, so Fig. S7f leaves out the magnetization's bound current (D-02).

**Literature.** None needed.

**Alternatives.** At heights comparable to the radius or larger, the two sources give nearly the same shape (05_methods), so whether height can explain the data depends on its value.

**Standard practice.** P-22 not met.

**Strongest reading.** For a sensor much closer than the flake radius, height alone does not turn an edge-weighted magnetization profile into the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (13)–(15), S7.2, Fig. S7
- **Would settle it:** Measure the sensor height (fit to a vortex or to the field-coil response) and repeat over its uncertainty.
- **Summary:** The height is assumed, and the magnetization curve omits the bound current.

### D-07: Inconsistent with conventional weak magnetism

**Claim (verbatim).** "the spatial profile of the flux generated by trained samples at zero field is inconsistent with conventional weak magnetism" (Abstract)

**Internal evidence.** Two arguments are available. Shape: the paper's calculations do not show it (D-01 to D-03). Amplitude: Fig. 3f shows |flux| ≲ 0.5 mΦ0 above Tc after 2 G training, against ≈60 mΦ0 peak to peak below Tc (Fig. 3i). A static magnetization unchanged through Tc would give an above-Tc signal at least as large as its screened signal below, so it is excluded by a factor of order 100, provided Fig. 3f was taken below T* at a comparable position and height (the temperature is not stated). A magnetization that appears or grows below Tc is not excluded by this. The paper does not make the amplitude argument explicitly.

**Literature.** Persky et al. already excluded conventional ferromagnetism in bulk by the normal-state null [C-001]. Liu et al. and Levitan et al. propose magnetization amplified below Tc [C-002, C-003]; Levitan et al. say their mechanism falls short of the observed size.

**Alternatives.** Magnetization that sets in or is amplified below Tc. For a uniform one, the review's disc model disfavours it on the Fig. 3 flake if the sensor height is below about half the radius (05_methods); the paper neither shows this nor gives the height. Non-uniform magnetization was not examined.

**Standard practice.** P-8, P-13: the decisive alternative for a tier-3 reading is not tested.

**Strongest reading.** A static magnetization that exists equally above and below Tc cannot produce the remanent response; a uniform one setting in below Tc is probably also at odds with the profile if the sensor is close.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, 3i, S7.2, Fig. S7; C-002
- **Would settle it:** Fit a thin-flake magnetization model (onset below Tc) and an effective-field model to the same profiles at a measured height, on flakes of several sizes and thicknesses.
- **Summary:** Static magnetization is excluded by the normal-state null; the paper's profile calculations do not establish the rest.

### D-08: Direction of the flux

**Claim (verbatim).** "Another inconsistency between the measurements and the internal magnetization scenario is the direction of the measured flux." (p. 8)

**Internal evidence.** The flake signal opposes the training field while bulk vortices align with it.

**Literature.** Persky et al. give the vortex memory following the training field [C-001].

**Alternatives.** Screened magnetization keeps the sign of M, so M parallel to the training field is excluded by the sign; M antiparallel would give the observed sign, and its below-Tc onset is not tested.

**Standard practice.** P-8.

**Strongest reading.** The sign excludes a magnetization aligned with the training field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-001
- **Would settle it:** Show whether bulk vortex polarity and flake signal coexist in one cooldown on connected thick and thin regions.
- **Summary:** Excludes aligned, not anti-aligned, magnetization.

### D-09: Profile and additivity against static magnetization

**Claim (verbatim).** "Taken together, the spatial profile and the additivity relation, Eq. (1), are difficult to reconcile with a static internal magnetization." (p. 8)

**Internal evidence.** Additivity (Eq. 1) follows from linearity for any static source, including a magnetization, so it does not discriminate. The profile argument is as in D-07.

**Literature.** None needed.

**Alternatives.** As D-07.

**Standard practice.** P-8.

**Strongest reading.** A temperature-independent magnetization is disfavoured by the null above Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), p. 8, Fig. 3
- **Would settle it:** As D-07.
- **Summary:** Additivity cannot separate the sources.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-07
- Registry changes made in this phase: none
