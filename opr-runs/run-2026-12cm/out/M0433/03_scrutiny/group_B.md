# Group B: characteristics before and after

### B-01: degraded forward conduction and higher on-resistance

**Claim (verbatim).** "Following irradiation, the devices exhibited degraded forward conduction, increased specific on-resistance" (Abstract)

**Internal evidence.** Figs. 2b and 2d show, for one device, current at 5 V falling from about 108 to 100 A/cm² (−7%) and minimum Ron,sp rising from 29.8 to 32.7 mΩ·cm² (+9.7%). Turn-on moves from 0.9 to 1.0 V. These are clear in the plotted curves. Only one device is evident (p. 3: "on the same device"), against "devices" in the abstract. Each state has an up and a down sweep (Fig. 2b); their hysteresis (about 4 A/cm² near 3.5 V, Fig. 2e) describes one session. No repeat on a separate occasion, and no unirradiated neighbour, shows how much Ron,sp changes over 24 h or after handling.

**Literature.** Heavy-ion studies report on-resistance increases at far higher fluences [C-001]. In Ai et al., 5×10⁷ cm⁻² of 2096 MeV Ta left Ron at 2 V at 3.83 mΩ·cm² (before: 3.82–3.88) and n at 1.02 [C-001]. Their epilayer is doped 1.8×10¹⁶ cm⁻³, about 15 times higher than the C–V value here, so the same number of removed carriers is a much smaller fraction there; the comparison does not exclude the present change.

**Alternatives.** Contact or bond-wire resistance change, surface change in air, or residual trapped charge; none is tested. An order-of-magnitude check does not exclude damage: a drift resistance t/(qμN) with t ≈ 10 µm, N ≈ 1.2×10¹⁵ cm⁻³ and μ ≈ 150 cm²/V·s (assumed) is about 35 mΩ·cm², so a 10% loss of carriers would give about the observed change.

**Standard practice.** Several devices per condition and a control (P-5, P-14, P-20).

**Strongest reading.** One diode showed about 10% higher Ron,sp and slightly lower forward current 24 h after irradiation; the link to irradiation rests on a single before/after pair.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 2d; paper: p. 3; C-001
- **Would settle it:** the same before/after sweeps on several irradiated diodes and several unirradiated ones from the same bar.
- **Summary:** A 10% change on one diode, with no repeatability or control.

### B-02: ideality factor and barrier height

**Check.** Fig. 2c prints n 1.04 → 1.08 and ΦB 1.15 → 1.14 eV, matching the text. The fit window, Richardson constant and uncertainties are not given (P-3, P-4), so the small ΦB change cannot be told from fit scatter; the text already calls it slight.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values match the figure; extraction details are not given.

### B-03: enhanced reverse leakage

**Claim (verbatim).** "enhanced reverse leakage current" (Abstract)

**Internal evidence.** Two measurements agree. Fig. 2f: before irradiation the current sits at a floor near 10⁻⁸ A/cm² out to −200 V; 24 h after, it is about 2.4×10⁻⁵ A/cm² at −100 V (17 nA on the anode; digitized). Fig. 3: at −100 V the current is about 0.012 nA before and about 8 nA at the end of the record. The rise is more than two orders of magnitude, far beyond sweep-to-sweep variation. The 24 h value is twice the value 16 min after beam-off, which was still falling; the paper does not discuss this.

**Literature.** Leakage increase after heavy ions is reported [C-001, C-003, C-004].

**Alternatives.** Surface or fixture leakage created in the beam would also raise the current; a second diode on the bar, unbiased or unirradiated, would test it. Damage during the excursion to the 100 nA limit is a further route (see D-04). Neither removes the observation that leakage rose.

**Standard practice.** One device (P-14).

**Strongest reading.** As claimed, for the diode measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2f, 3; C-001; C-003
- **Summary:** Orders-of-magnitude rise seen in both the sweep and the time record.

### B-04: R² ranking of the three conduction fits

**Check.** Digitizing Fig. 2f, the TAT curve gives R² = 0.99 on log current from −50 to −146 V (paper 0.9897); the PF and VRH curves give 0.93 and 0.90 over the parts that stay inside the plot (to −134 and −128 V; paper 0.964 and 0.959, fit range not stated). The ranking is reproduced. Expressions, parameters and fit range are not given (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ranking reproduced from the plotted curves.

### B-05: support for trap-assisted tunneling

**Claim (verbatim).** "Within the bias range investigated, this better agreement supports a contribution from trap-assisted tunneling to the enhanced leakage current." (p. 5)

**Internal evidence.** The TAT form follows the data better than the other two as fitted (B-04). No fitted parameters (trap depth, effective mass) are given, so it cannot be checked that the TAT fit is physical.

**Literature.** A change from Poole–Frenkel to trap-assisted tunneling after 473 MeV Kr irradiation has been reported, with traps identified [C-003, abstract]. Another study separated mechanisms with temperature-dependent I–V [C-009, abstract].

**Alternatives.** Thermionic-field or Fowler–Nordheim tunneling, barrier lowering, and surface leakage are not fitted or tested.

**Standard practice.** Temperature-dependent I–V and physical parameter values (P-19).

**Strongest reading.** The plotted TAT form describes the curve better than the plotted PF and VRH forms; this is compatible with TAT and does not single it out.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-003; C-009
- **Would settle it:** I–V at several temperatures with the fitted TAT parameters reported.
- **Summary:** A one-temperature R² ranking with unreported parameters.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
