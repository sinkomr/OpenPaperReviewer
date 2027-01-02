# Group C

### C-01: Mobility-independent free-carrier threshold

**Claim (verbatim).** "The diffusivity and mobility cancel: Eth is set entirely by the device geometry and the temperature, with no dependence on the carrier mobility." (p. 7, Eq. (1))

**Internal evidence.** Eq. (1) follows from equating (d/2)^2/D with (d/2)/(mu E) and using D = mu kB T/q. With d = 5 um and 20 K it gives 2(1.72 mV)/5 um = 0.69 mV/um.

**Literature.** For a photoexcited electron-hole population the relevant coefficients are ambipolar. The ambipolar diffusivity is Da = 2 kT mu_n mu_p/(q(mu_n+mu_p)) for an undoped non-degenerate plasma [C-004], while a neutral packet without background carriers has zero drift velocity [C-003].

**Alternatives.** Standard drift-diffusion with densities n and p gives Da/mu_a = (kT/q)(n+p)/(n-p) (textbook result; derived here, not taken from a source). Then Eth = (2kT/qd)(n+p)/|n-p|. The mobility still cancels only when one species dominates. A 2% imbalance, |n-p|/(n+p) = 0.02, would give the observed factor of about 48 with free carriers only.

**Standard practice.** A careful comparison states the dark densities and the injection level (P-20). Neither is given.

**Strongest reading.** For one species of non-degenerate charge carrier obeying the Einstein relation (for example a dilute minority carrier in a doped channel), Eq. (1) holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), p. 7; C-003; C-004
- **Would settle it:** Dark n0 and p0 of D1 and the steady-state excess density.
- **Summary:** Holds for a single species, not for a near-compensated electron-hole population.

### C-02: 2D free-carrier simulation

**Check.** Fig. 1e: simulated curves for 1e2 to 1e5 cm2/Vs cross 0.5 below about 2 mV/um, consistent with Eq. (1) in scale and weakly dependent on mobility. The simulation describes one carrier species; details are in the missing Supporting Information.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Summary:** Plotted simulation agrees in scale with Eq. (1) for a single species.

### C-03: Threshold about 47 times the benchmark

**Claim (verbatim).** "suppression of the photocurrent requires a transverse electric field nearly 50 times larger than that needed to deflect free carriers" (Abstract; p. 7; p. 17)

**Internal evidence.** 33 mV/um divided by 0.69 mV/um is 48 (the paper says 47, from the rounded 0.7: agrees). This is the largest of five devices: 11 to 33 mV/um gives 16 to 48, if the others share d = 5 um and 20 K, which is not stated. For D2 at 25 K, Eth about 18 mV/um against 0.86 gives 21; at 150 K, 8.8 against 5.2 gives 1.7 (Fig. 3b, assuming the same d).

**Literature.** No outside source needed for the arithmetic.

**Alternatives.** The benchmark assumes one carrier species (C-01) and that the field in the ribbon is Vt/d. Neither the potential drop at the side contacts nor the channel potential was mapped (P-22).

**Standard practice.** The abstract gives one number with no uncertainty and no device spread (P-3, P-18).

**Strongest reading.** In D1 at 20 K the half-suppression field is about 48 times the single-species estimate; across the reported devices the factor is about 16 to 48.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 1e, Fig. 3b
- **Would settle it:** Eth and d for all five devices, and a measured channel field.
- **Summary:** The factor near 50 is the largest device; the spread is about 16 to 48.

### C-04: No free-carrier explanation possible

**Claim (verbatim).** "A discrepancy of this magnitude cannot be reconciled with any free-charge-carrier picture" (p. 8)

**Internal evidence.** The argument is that mu and D cancel in Eq. (1), so no free-carrier parameter remains.

**Literature.** A neutral electron-hole packet without background carriers does not drift [C-003].

**Alternatives.** Ambipolar transport: Eth = (2kT/qd)(n+p)/|n-p|, so the background densities are a free parameter, and near compensation suppresses drift without any bound state. Also unexamined: a field in the ribbon smaller than Vt/d (P-22), and screening by puddles of both carrier types. None is tested by a measurement in the main text. Against the alternative: in a strongly n-type channel at low injection, minority holes would drift and Eq. (1) would apply; whether D1 is in that limit is not reported.

**Standard practice.** P-7 and P-20 are needed for this claim.

**Strongest reading.** The data exclude independent single-species carriers that feel a field Vt/d.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), p. 8; C-003
- **Would settle it:** Dark carrier densities, and a gate sweep of Eth: ambipolar transport predicts Eth peaking at charge neutrality, single-species transport does not depend on density.
- **Summary:** Ambipolar free carriers, which the argument does not address, can move without drifting.

### C-05: Comparable to the dissociation field

**Claim (verbatim).** "yet comparable to the expected exciton dissociation field" (Abstract; p. 8)

**Internal evidence.** Recomputed: 3 meV/(e x 110 nm) = 27 mV/um. D1's 50% field is 33 mV/um; the text calls 27 consistent with the onset (p. 8), but the onset is given as about 10 mV/um (p. 7). Other devices go down to 11 mV/um. The paper itself calls Eb and aB unknown and the estimate rough. The fit of Fig. 2c is incompatible with Eb = 3 meV (D-05).

**Literature.** The main text of ref. [13] does not contain 3 meV or 110 nm; its supplement could not be fetched [C-001].

**Alternatives.** Any mechanism that sets in at tens of mV/um would also be 'comparable' to an order-of-magnitude estimate; heating and ambipolar separation are not excluded.

**Standard practice.** An independent Eb measurement, or a predicted threshold with an uncertainty, would be needed to discriminate.

**Strongest reading.** D1's threshold is of the same order as a rough theoretical estimate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 7-8; C-001
- **Would settle it:** A measured exciton binding energy for these ribbons (optical or transport).
- **Summary:** Agreement is order-of-magnitude with unmeasured inputs and does not discriminate.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05
- Registry changes made in this phase: none
