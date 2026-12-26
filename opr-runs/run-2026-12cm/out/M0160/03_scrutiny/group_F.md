# Phase 3: Group F: Partitioning and conclusions

### F-01: Unbound carriers at 3 K

**Claim (verbatim).** "even at 3 K, where the thermal energy is more than an order of magnitude smaller than the exciton binding energy, a substantial fraction of photoexcited carriers remains unbound" (Abstract)

**Internal evidence.** kT at 3 K is 0.26 meV, 12 times below 3.1 meV. At 500 ps rho_X/(rho_X+rho_eh) is 0.61 (Fig. 2d); particle conservation limits the bound fraction to about 0.65. Positive imaginary conductivity below resonance requires free carriers.

**Literature.** Two-component analyses of this kind are established [C-004].

**Alternatives.** Ionisation by the probe field itself (B-08: up to about 2.2 kV/cm inside the crystal, against a hydrogenic threshold of 0.8-1.9 kV/cm) would create free carriers only while they are measured. Carriers hotter than the lattice would also raise the unbound fraction, but they would still be unbound.

**Standard practice.** Field-independence should be shown (P-10).

**Strongest reading.** Under the measurement conditions, including a 4 kV/cm probe, about 40% of the pairs respond as free carriers at 3 K lattice temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2; C-009
- **Would settle it:** The probe-field series of B-08.
- **Summary:** A Drude component persists during probing, but the control for probe-induced ionisation is missing.

### F-02: Fractions below equilibrium

**Claim (verbatim).** "The measured exciton fractions fall well below thermodynamic equilibrium predictions" (Abstract; p. 12)

**Internal evidence.** The paper's own map (Fig. 4e) puts the equilibrium value above the measured symbols at every temperature (about 0.5 against 0.1 at 26 K). Saha estimate at 4.6e16 cm^-3, E_b 3.1 meV (mu = reduced mass in m0; degeneracy factors ignored): with mu = 0.68 it gives 1.00, 0.85, 0.52 and 0.39 at 3, 10, 20 and 26 K; with mu = 3, 1.00, 0.62, 0.17 and 0.09. Measured: about 0.55 at 3 K and 0.1 at 26 K (colour reading).

**Literature.** Saha comparison is established practice [C-004]. Band masses in the opened theory papers give mu of about 0.6 [C-001] to 0.7 [C-003], for which the gap holds and the map is reproduced approximately.

**Alternatives.** Much heavier (polaronic) masses would remove the gap near 26 K, not at 3 K. A carrier temperature of about 15 K would give an equilibrium fraction near 0.6 at 3 K, which is itself a departure from lattice equilibrium. Probe ionisation (B-08) would lower the measured fraction.

**Standard practice.** The paper states that reported masses differ substantially (p. 7) but gives none for the map (P-11).

**Strongest reading.** The fractions measured with this probe lie below lattice-temperature Saha values for band masses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01, B-02
- **Basis:** paper: Fig. 4e; C-001; C-003; C-004
- **Would settle it:** A probe-field series, and the mu, E_b and degeneracy used for the map.
- **Summary:** The paper's map and band masses show a gap, but the measured fractions depend on the unshown probe control and the line assignment; map inputs are unstated.

### F-03: Nonequilibrium kinetics governs partitioning

**Claim (verbatim).** "revealing the crucial role of nonequilibrium kinetics in governing the partitioning of photoexcited species between dark excitons and free carriers in rutile TiO2" (Abstract)

**Internal evidence.** The population clearly evolves over hundreds of picoseconds, so it is not in equilibrium early on.

**Literature.** In GaAs wells formation was described by a Saha equilibrium following carrier cooling [C-004].

**Alternatives.** Probe ionisation (B-08) is not excluded in the material supplied. Carrier heating (no carrier temperature is measured) would be another nonequilibrium effect, not a return to equilibrium, though distinct from formation-dissociation kinetics. The k_d(0) term is left unexplained by the paper itself.

**Standard practice.** An independent temperature or field control (P-10, P-11).

**Strongest reading.** Partitioning departs from lattice-temperature equilibrium, provided the measured fractions are not set by the probe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-02
- **Basis:** paper: Figs. 3-4
- **Would settle it:** A probe-field series, and an independent carrier temperature to name the kinetic cause.
- **Summary:** A departure from lattice equilibrium follows only if the measured fractions are right, which needs the unshown probe control and the line assignment.

### F-04: Unbound at room temperature

**Check.** At 300 K and 4.6e16 cm^-3 the Saha estimate gives a bound fraction of a few per cent or less for mu 0.3-3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** kT of 26 meV far exceeds the binding energy, so Saha gives a small bound fraction.

### F-05: Population set by competing processes

**Claim (verbatim).** "population of bound excitons in rutile TiO2 is governed by the competition between exciton formation, dissociation and carrier trapping" (p. 13)

**Internal evidence.** The coupled equations follow the trends (Figs. 3a, 4a) with 10-15% misses at the maxima.

**Literature.** Such rate equations are standard.

**Alternatives.** Other rate laws were not compared.

**Standard practice.** -

**Strongest reading.** A minimal model in which these three processes describe the trends.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Figs. 3a, 4a
- **Would settle it:** As for B-02 and F-03.
- **Summary:** The rate model describes the trends with systematic misses at the maxima; calling the population excitons depends on the unsettled assignment.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02, F-03
- Registry changes made in this phase: none
