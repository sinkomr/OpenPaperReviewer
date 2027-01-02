# Group D: Controls and robustness

### D-01: replication at Phi = 0.08

**Check.** Evidence only in Figs. S3, S5 and S8, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The supplemental figures.
- **Summary:** Lower-density data not available.

### D-02: no vortical response without coupling

**Check.** Evidence only in Figs. S3(e) and S5. The outcome is expected, since uncoupled Brownian particles are nearly uncorrelated, but the stated simulation density is inconsistent (D-03).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** The supplemental figures and input script.
- **Summary:** Simulation results not available.

### D-03: simulation box and density

**Claim (verbatim).** "we performed four independent overdamped Langevin dynamics simulations in LAMMPS [32] for N = 4648 spheres of diameter σ = 2.2 µm at Φ = 0.12 in a cubic periodic box of side length 60σ." (p. 8)

**Internal evidence.** N (pi/6) sigma^3 / L^3 = 4648 x 0.5236 / 60^3 = 0.0113, not 0.12. Phi = 0.12 needs L = 27.3 sigma for this N, or N ~ 49 500 for this L.

**Literature.** None needed.

**Alternatives.** One of N, L or Phi is misprinted, or the control was run tenfold too dilute.

**Standard practice.** P-7, P-13.

**Strongest reading.** One of the three numbers is wrong. Phi = 0.12 is stated on p. 5 and p. 8, and particles without hydrodynamics are not expected to show a vortex at either density, so no conclusion changes if it is a misprint; the authors should confirm the run.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** The LAMMPS input file.
- **Summary:** The stated N and box give Phi = 0.011.

### D-04: Brownian motion alone insufficient

**Check.** Rests on D-02. Physically expected: without coupling, a source's displacement says almost nothing about its neighbours'. It shows that coupling is needed, not that memory is. Not marked headline: the abstract names hydrodynamic coupling only as part of its question.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** The supplemental figures with a confirmed density.
- **Summary:** Evidence is in missing figures; expected on general grounds.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: D-04 set to not headline
