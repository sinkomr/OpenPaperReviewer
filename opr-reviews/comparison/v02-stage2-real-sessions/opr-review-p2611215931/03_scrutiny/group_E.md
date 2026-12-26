# Group E: simulations and mechanism

### E-01: calculated α responds oppositely to the two gate geometries

**Check.** Fig. 4a and Fig. S5c show α between 6 and 12 meV nm with the three marked values 7.1 (V_BG ≈ −1.4 V, V_PG ≈ −0.15 V), 8.5 (V_BG ≈ −0.4 V, V_PG ≈ −0.15 V) and 10.3 meV nm (V_BG ≈ −0.4 V, V_PG ≈ −0.8 V; marker positions read from Fig. 4a and Fig. S5, ±0.05 V): α rises by about 20% from raising V_BG and by about 20% from lowering V_PG, so the stated opposite responses are what the maps show. The maps have horizontal banding and a horizontal stripe near V_PG ≈ −0.6 V (dark in α, bright in h_ex and Δ, Fig. S5), a sign of discrete subband and charge-state changes, which the text does not discuss. The method is the authors' Schrödinger–Poisson (Thomas–Fermi) code of [30, 37]; [37] was read in full: it uses the same Rashba formula as SM Eq. (S3) and computes gap, exchange and minigap against gate, but neither it nor [30] validates a gate-dependent effective α against measurement [C-009]. The geometry is scaled (Table I: InAs 80 nm, Al 10 nm, EuS 4 nm against 100, 20 and 2 nm in the device), the simulated V_BG range (−1.5 to 0 V) and V_PG range (−1 to 0 V) do not overlap the measured ones (−7 to 10 V; −5 to 5 V), and the paper says the scales "are not intended to match experiment quantitatively" (E-10). α is an LDOS-weighted average over the lead cross-section, not the value in the junction. So the result stands as a qualitative trend of a scaled model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The opposite α trends are shown in a scaled, unvalidated model of the leads.

### E-02: why α changes with each gate

**Check.** The LDOS maps (Fig. 4b–d) show the states moving away from the Al for higher V_BG and towards the InAs/EuS/Al corner for lower V_PG, so the descriptions match the maps. The explanation uses two factors in opposite directions (reduced hybridisation raises α with V_BG; a stronger interfacial field raises α for V_PG although the states approach the Al); no decomposition into local field and semiconductor weight is shown, so which factor dominates in each case is asserted. As an account of the model output it is reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The LDOS maps match the description; the split between field and weight is not shown.

### E-03: the simulated α follows the measured gate dependence

**Claim (verbatim).** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response" (Abstract)

**Internal evidence.** The correspondence is two signs on device 1: lower V_BG lowers both α and δφ0; lower V_PG raises both. If the sign of each simulated trend were independent of the measured one, two matches would occur by chance one time in four (calculation, with the assumption of independence). Against this: (i) the paper's own SM says the calculated h_ex falls as V_BG rises, "opposite to the measured trend in δφ0" (SM p. 4), and Δ also changes with gate (190 → 140 → 170 μeV, Fig. S5b); (ii) on device 2 the V_PG response has the opposite sign to the model (C-06), with no simulation; (iii) the simulated and measured gate scales do not map (E-01); (iv) amplitude: α changes by about 45% between the marked points 7.1 and 10.3, while δφ0 changes by a factor of four across V_BG; the End Matter model has |φ0| rising steeply with α (about α^3.6 between 5 and 25 meV nm at W = 100 nm, from the plot, a power I fitted from a log axis, ±factor 2), so a factor of four from 45% is not excluded, but no amplitude comparison is made. The main text mentions neither (i) nor (ii); only the SM does.

**Literature.** [37] and [30] are method sources and do not validate the trend [C-009].

**Alternatives.** h_ex, Δ, lead-versus-junction mismatch, channel number and transparency all change with these gates (C-04).

**Standard practice.** Show the competing parameters' trends and why they cannot explain δφ0; run the model on both devices (P-31, P-33).

**Strongest reading.** On device 1 the simulated α changes in the same direction as δφ0 for both gate sweeps; the exchange field trends the opposite way, and the correspondence is not tested on device 2 or quantitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 4a; SM p. 4 (Fig. S5); SM p. 2; C-009
- **Would settle it:** the Fig. 4 calculation repeated for device 2's orientation, with h_ex, Δ and α (and a computed φ0) plotted against V_BG and V_PG next to Fig. S2.
- **Summary:** Two sign agreements on one device; the exchange-field trend and device 2 are opposite and the abstract omits them.

### E-04: α plays a central role in the electrostatic control

**Claim (verbatim).** "the calculated gate dependences of α and their correspondence with the measured trends in δφ0 suggest that electrostatically controlled spin–orbit coupling plays a central role in the anomalous Josephson phase response." (p. 4)

**Internal evidence.** Rests on E-03 and E-05. First-principles checks. Symmetry: for a field along the wire axis, [14] finds a φ0 only if there is a field component along the spin–orbit axis, which is transverse to the wire, and only 0 and π states in a single channel with an axial field [C-001]; the End Matter model needs By ≠ 0 (E-06), and the electrostatic model of Figs. 4 and S5 has the exchange along x only (Eq. S1), so it cannot by itself generate a φ0. The source of the transverse component is a cited hypothesis (E-07). Size: the End Matter model gives |φ0| of about 0.12π at α = 25 meV nm, and about 10⁻³–10⁻² π at α ≈ 7–10 meV nm (read off a log axis, ±factor 2), while the measured excursion is about π per saturated state (δφ0 ≈ 2π) and [14] finds 0.1–0.3π away from 0 and π; the model value is therefore 2 to 3 orders of magnitude below the measurement for the α range the electrostatic simulation produces. Direction of the argument: the model's own result that the lead/weak-link chemical-potential mismatch changes φ0 from −0.12π to −0.02π (p. 8) is a second gate-dependent route that does not involve α.

**Literature.** [14] supports the mechanism sentence (E-09), not the axial-field case; α enters [14]'s φ0 non-monotonically for the single-channel case [C-001]. [14] itself closes by arguing that a real wire's spin–orbit axis need not be fixed, so that its discussion "can be extended" and "the anomalous Josephson effect is observed for arbitrary direction of magnetic field" [C-001]; that is a conjecture without a calculation, and it is the authors' strongest reply to the symmetry point above. It does not give the size, and it does not remove the size gap.

**Alternatives.** h_ex(V), the lead/junction mismatch, Δ, channel number and transparency, and combinations; none is tested.

**Standard practice.** An attribution of the kind "central role" needs the competing parameters shown not to account for the trend (P-7, P-11, P-33), and a model that reaches the order of magnitude of the data.

**Strongest reading.** α is one gate-dependent quantity of the leads whose simulated trend has the same sign as δφ0 on device 1 and could contribute; its central role is not established, and the models shown reach neither the measured size nor, for the electrostatic one, the symmetry needed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; p. 8; SM p. 4 (Eq. S1, Fig. S5); Fig. 7c; C-001
- **Blocked by:** E-03, E-07
- **Would settle it:** a calculation of φ0 itself on the gated cross-section with the exchange field direction taken from a measured magnetisation, compared in size and in gate dependence with Fig. 3 on both devices.
- **Summary:** A hedged attribution resting on two sign agreements, with symmetry, size and competing-parameter gaps.

### E-05: |φ0| grows with α and with width in the model

**Check.** Fig. 7c shows |φ0|/π rising with α for every width from 20 to 100 nm, and higher for wider wires, on a log axis from 10⁻⁴ to 10⁻¹ (at W = 100 nm roughly 3×10⁻⁴ at α = 5 meV nm and 0.1 at 25 meV nm; at W = 20 nm 1–2.5×10⁻⁴). This is one parameter set (B = (0.1, 0.1, 0) meV, μN = 2 meV, μS = 10 meV, two hard-wall modes) for a 100 nm junction; the SM adds that the second lead subband lies below μS only for W = 80 and 100 nm, so the width trend also changes the number of lead modes. [14] finds a non-monotonic dependence on the Rashba strength for a single channel [C-001]; these are different models, not a conflict. As a model trend it is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown for one parameter set; the width trend is mixed with the number of lead modes.

### E-06: the model needs an exchange component along y

**Check.** The statement is a stated condition of the End Matter model, consistent with [14]'s finding that a field along the spin–orbit axis is needed [C-001]. The model uses B = (0.1, 0.1, 0) meV, so By ≠ 0 is in every run shown; a run with By = 0 is not shown, so "is required" is asserted from the model structure and [14]. It is consistent with [14], and it has an implication the paper does not draw: the electrostatic simulation's exchange is along x only (Eq. S1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with [14]; the By = 0 case is not shown.

### E-07: noncollinear EuS magnetisation could supply the component

**Claim (verbatim).** "Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]." (End Matter, p. 7)

**Internal evidence.** None beyond the citations. Both were read in full: [44] proposes noncollinearity as the likely origin of a transverse exchange component with a phenomenological model, without measuring the texture, and in its current version cites [43] for it; [43] reports axial multidomain textures with unresolved walls and transverse domains only under a large perpendicular field, no junctions and no noncollinear magnetisation at axial field, so it does not support the use (Medium confidence; its Supplemental Material was not available) [C-004, C-005]. The two are not independent. [35] gives an axial easy axis for the EuS wires [C-008]. A domain wall is a place where the magnetisation rotates, so the axial domain walls imaged in [43] and the rotation "in the region separating neighboring domains" that [44] expects are consistent with a local transverse component; what neither shows is its size, its direction relative to the spin–orbit axis (y in the model), or its presence in the "approximately saturated" ±40 mT states at which δφ0 is measured, which should be close to single-domain (reasoning from [35] and [43], not a measurement). For an axial-field experiment the transverse exchange is the necessary ingredient of the mechanism (E-04), and it is neither measured nor computed.

**Strongest reading.** Noncollinearity is a hypothesis in [44] that the paper adopts; neither source provides evidence for it at axial fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-004; C-005; C-008
- **Would settle it:** a measurement or a micromagnetic calculation of the transverse exchange component of these EuS shells at axial field (for example magnetometry or MFM of the shell, or the phase measurement repeated with a transverse field).
- **Summary:** A hypothesis, supported by neither citation as evidence, that the mechanism needs.

### E-08: φ0 depends on the lead electronic structure

**Check.** The End Matter reports φ0 of about −0.12π for μS = 10 meV, μN = 2 meV, and about −0.02π for μS = μN, at otherwise equal parameters. This one pair shows a strong dependence on the lead/junction mismatch; there is no scan. "Consistent with the gate-tuned lead simulations in Fig. 4" is loosely true in that the leads' structure matters, but Fig. 4 computes α of the leads and not their chemical potential or mode count. The result also supplies an explanation of the V_BG/V_PG contrast that does not need α or a transverse effect (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One parameter pair shows strong sensitivity to lead/junction mismatch; no scan.

### E-09: the mechanism sentence attributed to [14]

**Check.** [14] was read in full: the sentence matches its mechanism (spin-dependent Fermi velocity from transverse Rashba mixing; a field along the spin–orbit axis gives φ0). [14] treats a Zeeman field, not an exchange field, and a field orientation transverse to the wire; for an axial field in a single channel it gives only 0 and π, and the multichannel axial case is not calculated [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sentence states [14]'s mechanism; its conditions bear on E-04, not on this citation.

### E-10: the simulation geometry is scaled and not quantitative

**Check.** Table I confirms the scaling (InAs 80 nm, Al 10 nm, EuS 4 nm against 100, 20 and 2 nm; HfO2 12 nm against 13 nm) and SM p. 5 repeats the limitation. This is a stated limitation, consistent with Figs. 4 and S5 and with the unmatched voltage ranges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated and consistent with Table I.

## Group E summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04 (F-02)
- Registry changes made in this phase: none
