# Group E: Devices

Re-read for this group: pp. 9–12, Figs. 5 and 6 (PDF pp. 24–25, Fig. 5 viewed at 250 dpi), SI S18–S20 (Figs. S16, S17). Values read from figures are approximate (±1–2 K, ±0.5 mT, ±0.5 µA).

### E-01: Devices by lift-off and by FIB; fabrication compatibility

**Claim (verbatim).** "We demonstrate devices fabricated via both lift-off and focused ion beam (FIB) patterning methods – proving the fabrication compatibility of these films." (Abstract)

**Internal evidence.** Fig. 5(b) shows four-terminal R(T)/R(130 K) of the lift-off bridge D1 and the FIB Hall bar D2 both falling to zero (D1 by ~62 K, D2 by ~55 K); further lift-off devices D3–D6 also superconduct (Figs. 5c, 6). One device per route is shown for the 15 µm comparison and no yield is given (P-54); the paper says plainly that "measurements over a statistically significant number of devices would be required" to compare the two routes (p. 10). The residual resistance below Tc is not quantified (P-24). As a demonstration that both routes can give superconducting devices from these films, the evidence is direct.

**Alternatives.** None that would mimic a zero-resistance transition in a four-terminal measurement.

**Strongest reading.** Lift-off and FIB patterning each produced at least one superconducting microbridge with Tc in the 55–75 K range; how often they do is not reported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Tc of lift-off and FIB devices differ by ~8 K

**Check.** In Fig. 5(b) the transitions are offset by about 6 K at R/R(130 K) = 0.4 (≈76 K for D1, ≈70 K for D2) and about 7 K at zero resistance, with D2 (FIB) lower. "Approximately 8 K" is within the reading uncertainty given that the Tc criterion is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Causes of the FIB suppression

**Check.** The causes are offered as plausible ("can plausibly arise") and the paper immediately says that more devices would be needed to establish them; FIB-induced Ga implantation and oxygen loss in cuprates are the standard concerns it names on p. 3. Stated as a hypothesis, the claim is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Reproducible Ic(B) oscillations with ΔB ≈ 4 mT

**Claim (verbatim).** "The resulting Ic (B⊥ ) [Fig. 5 (d)] exhibits reproducible oscillations with a characteristic field period of approximately ∆B ≃ 4 mT" (pp. 10–11)

**Internal evidence.** Fig. 5(d) is a single trace at 55 K: a central maximum of ~113.5 µA at B = 0, shoulders or weak side maxima near −3.5 and +5 mT (~110 µA) and near ±10 mT (~105.5 µA), on a background that falls steadily with |B|. The modulation of the side features is ~1 µA on ~110 µA (about 1 %) and the minima do not approach zero. The spacing of the features (≈3.5–5 mT) is consistent with "approximately 4 mT" in the loose sense, but it is not symmetric in ±B, and there is no repeat sweep, no sweep in the opposite direction and no other temperature, so "reproducible" is not shown (P-59). The Ic criterion is not stated (P-28; see E-07). Fig. S16(b) shows the same I–V–B data as smooth contours.

**Alternatives.** Field-dependent flux flow or vortex entry at the constriction edges; interference in a few intergrain loops of the granular film; drift during a single sweep. None is excluded.

**Strongest reading.** One sweep of the 55 K current at a voltage criterion shows a central peak and weak, roughly 4–5 mT-spaced shoulders on a decreasing background.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d); Fig. S16(b)
- **Would settle it:** repeated up and down field sweeps at two or more temperatures with the voltage criterion stated, and the Fourier transform of Ic(B).

### E-05: Aeff ≈ 0.52 µm² from ΔB ≈ 4 mT

**Check.** Φ0/ΔB = 2.068 × 10⁻¹⁵ Wb / 4 × 10⁻³ T = 5.17 × 10⁻¹³ m² = 0.517 µm², and Φ0/(1 µm²) = 2.07 mT (Eq. 4). The arithmetic is right; its physical meaning depends on E-04 and E-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: The active weak-link area is smaller than the optical constriction area

**Claim (verbatim).** "Thus, the measured ∼ 4 mT periodicity indicates that the electrically active weak-link area is smaller than the optically defined constriction area." (p. 11)

**Internal evidence.** The constriction width is not given; only "junction length of ≈ 1.5 µm" (Fig. 5 caption). The comparison area "1 µm²" in Eq. (4) is not tied to the device. The "optically defined constriction area" is therefore not stated, and the comparison cannot be checked (P-53).

**Literature.** For planar thin-film junctions in perpendicular field, flux focusing makes the effective area scale as the square of the width, "in contrast to the usual w(2λ+d) dependence" [C-002, abstract], which generally makes the effective area larger than a lithographic area estimate. The paper mentions flux focusing as a possible difference but does not estimate it.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Fig. 5 caption; Eq. (4); C-002
- **Would settle it:** the constriction width from SEM and the expected period with the w² flux-focusing scaling.

### E-07: Phase-coherent weak-link (Josephson) transport at 55 K

**Claim (verbatim).** "The observation of a field-modulated switching current at temperatures as high as 55 K provides evidence for phase-coherent weak-link transport in the patterned sputtered BSCCO film" (p. 11; Abstract: "via micro-bridges as well as a planar Josephson junction")

**Internal evidence.** The 55 K data do not show a switching current. In Fig. S16(a, bottom) the 55 K I–V of D3 is smooth: the voltage rises gradually from about 25–30 µA and is roughly 0.7–0.9 mV at 113 µA, with no jump. Fig. 5(c) shows R(T) of D3 still a few ohms at 55 K, not zero. The quantity plotted as Ic in Fig. 5(d) is thus a current at some unstated voltage criterion in a dissipative state (P-28, P-58). It is also larger (~113 µA) than the current at which the 2 K I–V switches (~110 µA, Fig. S16a top), whereas a critical current falls with rising temperature. The modulation is about 1 % in its side features with no minima near zero (E-04). The paper acknowledges that "an unambiguous identification of an ideal Josephson Fraunhofer response would require detailed analysis" (p. 11). No other Josephson signature is shown: no Shapiro steps under microwaves, no IcRn product, no temperature dependence of Ic.

**Literature.** Josephson behaviour in a weak link requires a single-valued, 2π-periodic current–phase relation, which longer links lose [C-001, abstract]; the constriction here is ≈1.5 µm long in a film whose own text describes it as granular and inhomogeneous (p. 9).

**Alternatives.** Flux-flow resistance whose onset current depends on field; vortex entry barriers at the constriction edges; interference in intergrain loops of the granular film (which the paper itself lists, p. 11). The data shown do not distinguish these from a single Josephson weak link.

**Standard practice.** P-58 to P-60: a stated Ic criterion, a clear zero-voltage state at the measurement temperature, a reproducible interference pattern with deep minima, and an area consistent with the geometry.

**Strongest reading.** At 55 K the current at which D3 reaches some voltage is weakly modulated by field, with features roughly 4–5 mT apart; at 2 K D3 shows a sharp switching current near 110 µA. A Josephson junction is not demonstrated.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Fig. S16(a); Fig. 5(c); Fig. 5(d); p. 11
- **Would settle it:** Ic(B) at a temperature where the zero-voltage state is clear (e.g. 2–30 K), swept both ways and repeated, with Shapiro steps under microwave irradiation.

### E-08: Tc nearly independent of bridge width; narrower bridges slightly lower

**Check.** Fig. 6 gives Tc ≈ 68, 63 and 60 K for the 100, 50 and 5 µm bridges, with the 5 µm transition the broadest (Fig. S17). The ordering is as described and the hedged attribution to edge disorder is offered as a possibility. One device per width, no uncertainty; the 50 µm device is 5 K below the 100 µm one, which "largely stable" covers only loosely.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-09: Air stability over 60 days

**Check.** Fig. 6(b) overlays Day-1 and Day-60 R(T)/R(120 K) of device D4; the transitions coincide within ~1 K. The storage conditions between measurements (air, humidity, temperature) and whether the device was cycled are not stated (P-57), and one device is shown. As an observation on D4 the claim stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-10: Advantage over exfoliated devices

**Claim (verbatim).** "This represents a significant advantage over exfoliated devices, which suffer from poor air stability owing to their much larger surface-to-volume ratio exposed to air compared to our films." (p. 12)

**Internal evidence.** No exfoliated device is measured and no stability data from the literature are quoted with numbers. The cause given (surface-to-volume ratio) is asserted. The paper's introduction cites encapsulation and cryogenic stacking work [16]–[19] as responses to the sensitivity of flake interfaces, which is consistent with the comparison but was not opened in this run.

**Strongest reading.** One 110 nm film device kept its Tc for 60 days, a useful property; the comparative advantage and its cause are not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 12; Fig. 6(b)
- **Would settle it:** the same storage test on an unencapsulated exfoliated flake of comparable Tc, or quoted degradation data from the literature.

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07 (F-02, F-03)
- Registry changes made in this phase: none
