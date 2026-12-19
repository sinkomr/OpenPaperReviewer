# Group F: Mechanism and significance

### F-01: Prior predictions suggest low k from complex structure, anharmonicity, lower velocities

**Claim (verbatim).** "Our experimental observations are supported by prior predictions, which suggest that the low thermal conductivity of κ-Ga2 O3 results from its complex crystal structure, which leads to increased anharmonicity and lower phonon group velocities relative to other polymorphs." (Abstract; p. 4)

**Internal evidence.** The sentence is about what prior predictions suggest; the paper reports no measurement of group velocity or anharmonicity. The text of p. 4 cites [22] for distorted polyhedra, larger third-order constants and Grüneisen parameters, [24] for participation ratios, [38] for a narrower frequency spectrum and lower group velocities.

**Literature.** [C-001] (abstract): "κ-Ga2O3 exhibits pronounced phonon anharmonicity due to its complex polyhedral configurations and weak bonding, resulting in significantly lower lattice thermal conductivity compared to β- and α-Ga2O3." [C-006] (abstract): the lower k "stems from its restricted low-frequency phonons up to 5 THz", i.e. a narrower spectrum, consistent with the paper's use; the abstract does not mention group velocities, and the method is machine-learned-potential molecular dynamics, not first principles as p. 4 says. [C-006] predicts 4.0 ± 0.1 W/m·K along [001], about twice the measured k at 689 nm, so the "support" is in the ordering κ < β, α and in the mechanism, not in the magnitude. [24] (C-017) was read at abstract level in Phase 7: it reports ε(κ)-Ga2O3 at 26.4% of the β conductivity and links low k to a low-symmetry, high-atomic-number cell; it does not mention participation ratios, so that use could not be checked.

**Alternatives.** The statement does not claim a mechanism established by this work.

**Strongest reading.** The cited predictions say that κ-Ga2O3 has lower k than β and α because of anharmonicity and a narrower phonon spectrum; the measurements agree in ordering.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-006
- **Summary:** The cited predictions say what the sentence says (abstract level); the magnitude of [38] is about twice the measured k.

### F-02: The low k is attributed to polyhedral distortion, reduced velocities, anharmonicity

**Claim (verbatim).** "which we attribute to its highly distorted polyhedral network, reduced group velocities, and strong anharmonicity that lead to short phonon MFPs." (p. 5)

**Check.** This attribution goes beyond F-01: the paper itself neither measures nor computes the velocities, Grüneisen parameters or MFP spectrum (the calculation of D-01 would give them but they are not shown), and the measured k is an effective value including a transition layer (B-04). The paper also invokes defects and the transition layer for the 7–12% discrepancy (D-04), and the in-plane domains (A-05) are a further extrinsic scatterer. Extrinsic scattering is not excluded as a contributor to the low k.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4–5; C-001; C-006
- **Would settle it:** show the calculated velocities, anharmonicity and accumulation function for κ and β in the paper, and a defect-content comparison of films.
- **Summary:** The attribution rests on cited calculations; extrinsic scattering is not excluded.

### F-03: Thermal management strategies may be required

**Claim (verbatim).** "Thermal management strategies, such as integration with high-thermal-conductivity substrates, may thus be required to mitigate self-heating for κ-Ga2 O3 -based electronic devices." (Abstract; p. 5)

**Check.** Order of magnitude: a 500 nm κ layer at 2 W/m·K has an areal resistance of 2.5×10^−7 m²K/W, i.e. 250 K at a heat flux of 10^9 W/m² (100 kW/cm², my assumption for a power-device hot spot) against about 25 K for β-Ga2O3 at 20 W/m·K. The cross-plane k of 1.8–2.3 W/m·K therefore makes a thermal-management need credible; the sentence is hedged ("may") and the need depends on device geometry, which the paper does not model. Sensitivity: the conclusion holds for any flux above about 10^7 W/m² at this thickness.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The measured k makes the need credible and the sentence is hedged; no device model is shown.

### F-04: Growth on diamond or SiC substrates

**Claim (verbatim).** "when thermal management is critical, the low thermal conductivity of κ-Ga2 O3 can be complemented by growing it on high thermal conductivity polycrystalline diamond or SiC substrates." (p. 4)

**Check.** [39] [C-009] (abstract): κ-Ga2O3 films "were grown for the first time on polycrystalline diamond free-standing substrates"; it reports structural and photoelectronic properties and no thermal data. [40, 41] (C-012, C-013; abstracts opened in Phase 7) concern single-crystalline β-Ga2O3 transferred onto SiC (effective boundary resistance 7.5 m²K/GW; a quarter of the diode temperature rise) and a β-Ga2O3/4H-SiC composite wafer (about 4.3× lower junction-to-package resistance in simulation), not κ. The sentence is a suggestion; it is supported for diamond by growth and for SiC only by analogy with β.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-012; C-013
- **Would settle it:** a κ-on-SiC example or a thermal measurement of a κ-on-diamond stack.
- **Summary:** κ on diamond is shown by [39] for growth only; the SiC references concern β.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01 (F-02), F-03 (F-04)
- Registry changes made in this phase: none
