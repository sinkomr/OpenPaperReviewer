# Group C: Momentum shifts and the lattice contraction

### C-01: both branches move out

**Claim (verbatim).** "both branches shift away from X̄ following excitation." (p. 7)

**Internal evidence.** Fig. 4d and Fig. S4d: the MDC peaks at Eb = 0.19 eV separate, by about +3.8 and −4.6×10⁻³ Å⁻¹ at 1.1 ps, and recover over several ps. The time structure is well above the point scatter. No error bars or repeat runs are shown. Above the Dirac point (MDC 1, Fig. S4c) the expected outward shift of about 4×10⁻³ Å⁻¹ is not resolved: one branch shows a hint, the other scatters by more than the shift.

**Literature.** None needed.

**Alternatives.** Fit bias from changing linewidth and intensity would also move peaks; not tested.

**Standard practice.** Fit examples and uncertainties (P-11, P-13).

**Strongest reading.** As written, for the MDC at 0.19 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. S4c-d
- **Summary:** The outward shift at 0.19 eV is clear in the data.

### C-02: ∆k as a proxy

**Claim (verbatim).** "all data collapse onto a universal linear dependence, indicating that ∆k serves as a direct proxy for the lattice constant." (p. 7)

**Internal evidence.** Fig. 4b shows a good overall trend. Recomputed residuals of the printed fit against the points of Fig. S3a (read to about ±0.0005 Å⁻¹), with a from Eq. 1: rms 0.0016 Å⁻¹, largest 0.0039 Å⁻¹, equivalent to 0.42 pm, about the size of the claimed signal. Deviations are systematic near ac (x = 0.37 and 0.27 below the line, 0.30 above).

**Literature.** Ref. 26 attributes about half of the temperature dependence of the gap in lead salts to electron-phonon interaction, not dilatation [C-001].

**Alternatives.** Under a pump, electronic temperature, carrier screening and non-equilibrium phonons can move the Dirac point with a fixed. No measurement excludes this.

**Standard practice.** An equilibrium calibration used out of equilibrium needs an independent structural check (P-19).

**Strongest reading.** In equilibrium, ∆k varies roughly linearly with a(x, T) to within about 0.4 pm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. S3a; C-001
- **Would settle it:** time-resolved diffraction of a under the same pump, compared with ∆k(t).
- **Summary:** An approximate equilibrium correlation is not a proven out-of-equilibrium gauge.

### C-03: X̄ shift and Brillouin-zone expansion

**Claim (verbatim).** "X̄ itself shifts toward larger momentum, corresponding to an expansion of the SBZ and, consequently, a contraction of the lattice." (p. 7)

**Internal evidence.** The midpoint (δk− + δk+)/2 is about −4×10⁻⁴ Å⁻¹ (Fig. S3d). That is smaller than the stated momentum resolution of 0.001 Å⁻¹ (which does not by itself limit the precision of a fitted centroid) and comparable to the point scatter of about ±3×10⁻⁴, although the points between 1 and 3 ps do dip below zero, by more than the fitted curve. The surface Brillouin zone is set by the in-plane lattice constant. The pump excites a thin layer of a bulk crystal over a spot far wider than that layer. Estimate: with sound velocity about 3 km/s (assumed), sound crosses 3 nm in 1.1 ps but needs about 17-33 ns to cross 50-100 µm. In-plane strain is therefore clamped on the measured times. The conclusion does not depend on the spot size, which the paper does not give: even a 1 µm spot needs about 0.3 ns. Nor does it depend on the origin of the stress: an electronically driven in-plane stress that is uniform across the spot gives no net force on atoms away from its edges.

**Literature.** The paper's own ref. 28 states that lateral strain is restricted to the time sound needs to cross the pump footprint, so strain is primarily out-of-plane [C-003]; a review of ultrafast strain says the same [C-004].

**Alternatives.** Pump-induced lateral fields or space charge (a deflection of about 0.02° would suffice, for an assumed work function near 4.5 eV); MDC fit bias from unequal intensity and broadening changes on the two branches. None is excluded by a measurement.

**Standard practice.** A zone-size change is normally checked at two opposite zone points, where it moves both outward, whereas a deflection or offset moves them the same way (P-18).

**Strongest reading.** The fitted midpoint of the two MDC peaks moves by a few 10⁻⁴ Å⁻¹ after excitation. It cannot be an in-plane lattice contraction.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Methods p. 12 (pump on bulk crystal), p. 9; C-003; C-004
- **Would settle it:** time-resolved grazing-incidence diffraction of an in-plane reflection under the same pump.
- **Summary:** In-plane lattice spacing cannot change within 1 ps under a wide pump spot.

### C-04: ∆a ≈ −0.45 pm

**Claim (verbatim).** "it drives an ultrafast lattice contraction of ∆a ≈ −0.45 pm within less than 1 ps" (abstract)

**Internal evidence.** 0.0042 Å⁻¹ divided by the slope 0.9363 Å⁻² gives 0.45 pm: the arithmetic is right. The 0.0042 is the half-difference (δk+ − δk−)/2, a change of peak separation, not a zone-size change: a 0.45 pm contraction moves X̄ by only 5×10⁻⁴ Å⁻¹ and alters the contour radius by far less. The conversion rests wholly on C-02. The maximum is at 1.1 ps, not below 1 ps. No uncertainty is given. The text states "a reduction of the in-plane lattice constant" (p. 9).

**Literature.** In-plane strain is clamped on these times [C-003, C-004].

**Alternatives.** Electronic or phonon renormalization of the Dirac-point position at fixed a; energy shift of the bands relative to the MDC energy (about 11 meV would give 0.004 Å⁻¹ at an estimated velocity of 2.7 eV·Å, while Fig. S4a bounds the Dirac-point energy to a few meV at four delays, which limits but does not remove this); change of the low-temperature surface distortion of ref. 27 [C-002]; out-of-plane strain near the surface.

**Standard practice.** A structural number normally comes from a structural probe (P-7, P-8).

**Strongest reading.** The equilibrium-calibration equivalent of the observed change in ∆k is 0.45 pm. The authors could reply that the abstract does not say in-plane and that a thin surface layer can move out-of-plane within 1 ps; the paper's evidence and p. 9, however, are about the in-plane constant, and no out-of-plane change is measured. Such a change is not excluded but is not shown.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: p. 9, Fig. S3b; C-003; C-004
- **Would settle it:** time-resolved X-ray or electron diffraction of in-plane and out-of-plane spacings.
- **Summary:** The number converts a band shift into a strain that geometry forbids in-plane.

### C-05: two independent estimates

**Claim (verbatim).** "The close agreement between these independent estimates … confirms that the lattice response is indeed a contraction." (p. 9)

**Internal evidence.** Both come from the same two fitted curves: one from their half-difference, one from their half-sum. They differ: 0.45 and 0.35 pm (recomputed from δX̄ = −0.42×10⁻³ Å⁻¹ and kX̄ = √2π/a: 0.35 pm). The SI expects the second to underestimate. Both assume the shifts are structural. The two conversions differ (an equilibrium calibration for one, zone geometry for the other), so their agreement in sign and order of magnitude is a consistency check within that assumption; it does not test the assumption.

**Literature.** None.

**Alternatives.** Any effect that changes both peak separation and midpoint gives two nonzero numbers; their rough agreement in size is not a test.

**Standard practice.** Independent methods fail in different ways (P-8).

**Strongest reading.** The two features of one data set give values of the same order under the structural assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, SI p. 23, Fig. S3
- **Would settle it:** a second probe of a.
- **Summary:** Both estimates share one data set and one assumption.

### C-06: photovoltage exclusion

**Claim (verbatim).** "Thus, for SPV, no moemtnum (k) shift is expected." (SI p. 24)

**Internal evidence.** The stable Dirac-point energy (Fig. S4a) argues against a large rigid shift. The SI also argues from timescale that the signal is sub-picosecond, but the observed recovery is 7-9 ps.

**Literature.** To first order the photovoltage appears as a rigid energy shift [C-006]. Pump-induced fields outside the surface do act on emitted photoelectrons [C-005].

**Alternatives.** For a laterally uniform field normal to the surface, parallel momentum is conserved. Lateral fields from a finite spot, surface steps or pump-induced space charge are not covered.

**Standard practice.** Negative-delay scans and fluence or spot-position dependence (P-18).

**Strongest reading.** A uniform normal photovoltage field would not shift parallel momentum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI pp. 23-26; C-005; C-006
- **Would settle it:** the X̄ midpoint at two opposite X̄ points and for two spot positions.
- **Summary:** Holds for a uniform field; other pump-induced fields untested.

### C-07: competing nonthermal mechanism

**Claim (verbatim).** "the absence of the expected thermal expansion indicates that the lattice response is dominated by a competing nonthermal mechanism." (p. 8)

**Internal evidence.** No in-plane thermal expansion is expected either on 0-10 ps, by the same clamping. Its absence in the surface Brillouin zone therefore needs no competing mechanism.

**Literature.** [C-003], [C-004].

**Alternatives.** Clamping accounts for the absence.

**Standard practice.** An estimate of the strain expected from heating in this geometry (P-17, P-20).

**Strongest reading.** No in-plane expansion is seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: p. 8; C-003; C-004
- **Would settle it:** out-of-plane diffraction under the same pump.
- **Summary:** In-plane expansion was not expected on these times.

### C-08: why no transition occurs

**Claim (verbatim).** "counteracts thermal expansion and prevents the system from reaching ac . The optical excitation therefore pushes the system deeper into the topological phase, providing a direct explanation" (abstract)

**Internal evidence.** At 120 K the sample is 1.45 pm below ac (Eq. 1), equivalent to 130 K of equilibrium heating. The paper never estimates the lattice temperature rise, so it does not show that heating would reach ac without a contraction. Estimate, ∆T = F(1−R)/(C·d), with F = 0.5 mJ/cm², C ≈ 1.5 J/cm³K (Dulong-Petit), R = 0.3-0.5 (assumed) and penetration depth d unknown:

| d (nm) | 15 | 20 | 50 | 100 |
|---|---|---|---|---|
| ∆T (K) | 112-157 | 84-117 | 34-47 | 17-23 |

Only a very shallow depth approaches 130 K. For d of 20 nm or more the estimate stays below 130 K. It is a rough upper-end figure for the lattice (it puts all absorbed energy into the lattice), and it cannot replace a measurement. In-plane the lattice is also clamped (C-03), so any heating expansion on these times is out-of-plane.

**Literature.** Ref. 28 found no gap in undoped films at about six times the fluence [C-003].

**Alternatives.** The transition is absent because the transient state is simply not at equilibrium, the in-plane lattice cannot expand, and deposited energy is small. None of these is addressed.

**Standard practice.** An absorbed-energy and lattice-temperature estimate (P-20).

**Strongest reading.** No transition is observed (B-03).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 2e, Methods p. 12; C-003
- **Would settle it:** absorbed fluence, penetration depth and measured lattice strain at these conditions.
- **Summary:** No heating estimate, and the invoked contraction is not established.

### C-09: tight-binding reproduction

**Claim (verbatim).** "we reproduce the observed asymmetric momentum shifts of the k− and k+ branches by assigning a specific value of a to each pump–probe delay." (p. 9)

**Internal evidence.** In Fig. S5h the calculated shifts at 1.1 ps are about +1.4 and −2.4×10⁻³ Å⁻¹ (±0.3), against measured +3.8 and −4.6×10⁻³: 35-55% of the observed size. The sign and direction of asymmetry agree. The per-delay value is taken from the experimental X̄ fit (Fig. S5f), so that curve is input. The model is for the telluride, with composition x as a stand-in for a.

**Literature.** Parameters from ref. 38, not opened.

**Alternatives.** Changing x also changes hopping and spin-orbit parameters, not only a.

**Standard practice.** Strain the lattice at fixed composition (P-2).

**Strongest reading.** A fitted model gives the same signs at about half the size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5f, h
- **Would settle it:** a calculation for the selenide with a varied alone.
- **Summary:** Signs agree; magnitudes are roughly half the measured ones.

### C-10: the model as a link to contraction

**Claim (verbatim).** "This directly links the measured electronic band-structure dynamics to a transient lattice contraction." (p. 9)

**Internal evidence.** The lattice constant is assigned so as to follow the measured X̄ curve (Fig. S5f), so the contraction is the input. The separately calculated branch shifts are an output that could disagree, and in size they do: they are about half the measured ones (C-09). Their sign follows from using higher x, deeper in the inverted phase, as the proxy for smaller a.

**Literature.** None.

**Alternatives.** Any parameter change that widens the cone separation would serve.

**Standard practice.** A test the assumption could fail (P-8).

**Strongest reading.** The data are not incompatible in sign with a smaller-lattice band structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: SI pp. 28-29, Fig. S5f
- **Would settle it:** an independent structural measurement.
- **Summary:** The contraction is the model's input; the predicted shifts fall short.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: the former C-09 split into C-09 and C-10
