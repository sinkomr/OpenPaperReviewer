# Scrutiny, group D: Hall effect and multicarrier analysis

### D-01: linear Hall effect at high temperature

**Check.** Figs. 6b and S9a show linear, negative Rxy at 100-300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b; paper: Fig. S9a
- **Summary:** Visible in the data.

### D-02: carrier density

**Check.** The 11.4 nm film gives 1.9-2.4×10^21 cm^-3 (checked: Fig. 6b slope gives 2.4×10^21 at 300 K). The 32.5 nm film in the same panel is about 0.8×10^21.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9c; paper: Fig. 6b
- **Would settle it:** Quote both.
- **Summary:** True of one film; the other is about 2.5 times lower.

### D-03: room-temperature mobility

**Check.** From ρ = 1.05×10^-4 Ω cm and n = 2.4×10^21 cm^-3, μ = 25 cm²/Vs, as stated; Fig. S9b rises to about 700 at 100 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9b
- **Summary:** Recomputed and agrees.

### D-04: bulk film dominates at high temperature

**Claim (verbatim).** "conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role" (pp. 8-9)

**Internal evidence.** At 300 K the low mobility and high density fit a film-dominated picture. By 100 K the single-band mobility has risen from 25 to 700 (11.4 nm) and 1100 cm²/Vs (32.5 nm), a 30-fold change.

**Literature.** The paper's source finds SrTaO3 on GdScO3 nearly temperature independent, so the fall in resistance comes from the SrTiO3 side [C-001].

**Alternatives.** A second, high-mobility channel growing on cooling explains the apparent mobility rise; a linear Hall trace does not exclude it.

**Standard practice.** A two-channel fit or insulating-substrate control (P-1).

**Strongest reading.** Film conduction plausibly dominates near 300 K. It is not shown across 100-300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S9b; C-001
- **Would settle it:** Temperature-dependent transport of STA on an insulating substrate.
- **Summary:** The apparent mobility rise by 100 K points to other channels.

### D-05: multicarrier conduction

**Claim (verbatim).** "Non-linear Hall effect measurements at low temperatures reveal multi-channel conduction" (Abstract; p. 9, Fig. 6a)

**Internal evidence.** Fig. 6a is clearly non-linear below 20 K. The slope is about 0.3-0.4 Ω/T near zero field and about 0.8 Ω/T at 4-9 T at 2 K. In a Drude model carriers of one sign give a low-field slope at least as large as the high-field slope, so carriers of both signs, or a non-Drude response, are needed.

**Literature.** [28] reports the same qualitative shape and reads it the same way [C-001].

**Alternatives.** Magnetic or anomalous Hall terms and Fermi-surface curvature can bend Rxy; none indicates single-channel transport here.

**Standard practice.** Standard (P-3).

**Strongest reading.** The transport is not single-band.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-001
- **Summary:** The non-linearity is plain in the data.

### D-06: three-carrier fit is unique and meaningful

**Claim (verbatim).** "we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence." (p. 10, Eqs. 3-4)

**Internal evidence.** µSTA is fixed at its room-temperature value (25 cm²/Vs) for 2-20 K, while the paper's own Fig. S9b shows the mobility attributed to STA rising to 700 by 100 K. Zero-field test for 11.4 nm at 2 K: Σneμ = STA 0.011 S + interface (0.33×10^14 cm^-2, 3000) 0.016 S + substrate (10^16 cm^-3 over an assumed 0.5 mm, 1000) 0.08 S ≈ 0.11 S. The measured sheet conductance is t/ρ = 1.14×10^-6 cm / 3.5×10^-8 Ω cm ≈ 33 S, about 300 times larger. Independently of any thickness, parallel Drude channels obey |Rxy|/Rxx ≤ µmax B. At 9 T and 2 K, Rxy ≈ 7.5 Ω (Fig. 6a) and Rxx ≈ 0.029 Ω × 13.2 = 0.38 Ω (Figs. 3c, 4a) give 20, against µB = 2.7 for µ = 3000 cm²/Vs. So the plotted resistance, Hall data and mobility are mutually inconsistent. Eq. 4 also mixes sheet and volume densities without stating thicknesses, and no uncertainties are given.

**Literature.** The scheme follows [28], which calls it semi-qualitative with likely large errors [C-001].

**Alternatives.** Many parameter sets can fit a smooth Rxy curve; fixing three at borrowed values selects one.

**Standard practice.** Fit Rxx(B) and Rxy(B) together, report all parameters and uncertainties, test the fixed values (P-3, P-4).

A mis-scaled resistivity axis would explain part of this; the paper gives no sheet resistance to check.

**Strongest reading.** A constrained three-channel curve can reproduce Rxy. It is not unique, and does not reproduce the measured conductance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 3c; paper: Fig. 6; C-001
- **Would settle it:** A joint fit of sheet resistance and Hall resistance from the same device with all parameters reported.
- **Summary:** The fitted channels cannot give the paper's own resistance and Hall ratio together.

### D-07: hole-like interfacial gas

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG)" (Abstract; pp. 9-10)

**Internal evidence.** The hole sign is assigned to the interface by setting s2DEG = +1; no measurement locates the positive-sign carriers. No depth-resolved, gating or quantum-oscillation evidence is given.

**Literature.** [28] states there are no physical hole-like pockets, attributes the term to Fermi-surface curvature, and says the assignment to the 2DEG was chosen [C-001]. It predicts electron transfer into SrTiO3.

**Alternatives.** Hole-like response can come from curved electron Fermi surfaces in SrTiO3 or STA (STA is a 5d1 metal with a non-spherical surface), in any layer.

**Standard practice.** Gate or thickness dependence, or ARPES (P-4).

**Strongest reading.** Some positive-sign contribution is needed; its layer, dimensionality and nature are undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: p. 10; C-001
- **Would settle it:** Back-gating or an insulating-substrate comparison showing which layer holds the positive-sign carriers.
- **Summary:** The location and sign assignment are a modelling choice.

### D-08: mobility of 3000

**Claim (verbatim).** "with an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1" (Abstract; Fig. 6c)

**Internal evidence.** Fig. 6c reaches about 3050 (11.4 nm) and 2900 cm²/Vs (32.5 nm) at 2 K, without uncertainties. It is one output of the fit in D-06; the text attributes 3000 to the 32.5 nm film.

**Literature.** The same scheme gave about 3700 cm²/Vs in [28] [C-001]; reduced bulk SrTiO3 shows high mobilities too [C-009].

**Alternatives.** The value can belong to substrate carriers, whose mobility was fixed at 1000 by assumption.

**Standard practice.** Mobility spectrum or joint fit, or quantum oscillations (P-3).

**Strongest reading.** The data suggest some carriers of high mobility; neither the number nor its assignment to the interface is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 6c; C-001
- **Would settle it:** As D-06.
- **Summary:** An output of an under-determined fit that fails the conductance test.

### D-09: interface density constant

**Check.** Fig. 6d spans about 0.33-1.0×10^14 cm^-2 (11.4 nm, non-monotonic with a peak at 12 K) and 0.22-1.14×10^14 (32.5 nm): factors of 3 to 5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 6d
- **Would settle it:** Describe the variation, with uncertainties.
- **Summary:** The plotted density changes several-fold.

### D-10: substrate carrier density

**Check.** No values, temperature dependence or uncertainty are shown, and agreement with a range of four decades is a weak test. [28] obtained the same order with the same scheme [C-001].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: p. 10; C-001
- **Would settle it:** Tabulate all fitted parameters.
- **Summary:** A fit output that is not shown and weakly constrained.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
