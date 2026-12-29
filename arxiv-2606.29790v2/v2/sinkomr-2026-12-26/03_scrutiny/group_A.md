# Group A: Motivation and CPW platform

### A-01: Lumped designs are compact and reject harmonics

**Check.** Standard filter theory: elements much smaller than a wavelength give no periodic passbands until parasitics matter. Fig. 5 shows no second passband below 350 GHz for the quasi-lumped designs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Standard behaviour, consistent with the paper's simulations.

### A-02: Limits of microstrip filters

**Check.** A general statement about common topologies; series gap or parallel-plate capacitors and shorted stubs in microstrip usually need a patterned ground connection or a second layer. Suzuki et al. describe a two-layer parallel-plate capacitor and shorted stubs in their microstrip filters [C-002]. Read as a description of usual practice, not a theorem.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. I; C-002
- **Summary:** Matches usual microstrip practice.

### A-03: CPW 350 GHz filters were demonstrated

**Check.** The abstract of [10] reports two 350 GHz CPW stepped-impedance-resonator filters in Nb, measured cryogenically and matched to simulation [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** The cited abstract reports this.

### A-04: Easy integration into large arrays

**Claim (verbatim).** "we present the design of on-chip bandpass filters based on coplanar waveguide geometry, which can be easily integrated into large-format multi-band detector arrays." (Abstract; also Sec. I and Sec. V)

**Internal evidence.** Sec. I argues that CPW needs one metal layer and fewer process parameters. That holds for the filter elements as laid out (Figs. 2, 4; 2 µm minimum feature). No array, pixel, antenna or detector coupling is designed or built. The triplexer is a circuit model with ideal junctions (Sec. III-B). The text never mentions ground-plane crossovers, and the paper's own test chip needed a second (β-Ta) metal and a backside Nb layer (Sec. IV-B), though that chip is a scaled test structure.

**Literature.** CPW circuits with asymmetries or discontinuities excite a slot-line mode, suppressed by ties between the ground planes, such as air bridges [C-005]. A CPW filter-bank design for submillimetre astronomy reports that air bridges across its filters are required [C-006]. A CPW array would likely need that extra process.

**Alternatives.** A symmetric in-line filter fed symmetrically may work without ties, so the need arises mainly at bends and at the manifold junctions of Fig. 6a. Nothing in the paper excludes slot-line excitation there.

**Standard practice.** An integration claim normally shows the junction and crossover design, or a full-wave result showing none is needed (P-15).

**Strongest reading.** The filter elements can be patterned in a single superconducting layer with 2 µm lithography. Ease of integration into multi-band arrays is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. I; Sec. III-B; Fig. 6a; C-005; C-006
- **Would settle it:** Full-wave EM of the manifold layout with and without ground crossovers, and the resulting process flow.
- **Summary:** Single-layer filters shown on paper; array integration and junction ground ties are not addressed.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
