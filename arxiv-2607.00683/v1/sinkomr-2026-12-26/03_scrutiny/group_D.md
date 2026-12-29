# Group D

### D-01: exponential I_c(T)

**Claim (verbatim).** "All three junctions exhibit this exponential temperature dependence." (p. 6, Fig. 3d)

**Internal evidence.** Dev 2 follows the line over its whole range. Dev 1 lies below it at 15 mK (45.5 against about 64 nA). Dev 3 is flat below 220 mK and follows the line only from 260 to 460 mK. The caption says the fits are to the high-temperature regime. No fit values or errors are given (P-2).

**Literature.** Saturation at low temperature is expected for long junctions [C-008].

**Alternatives.** Not an interpretive claim.

**Standard practice.** Report fit ranges and slopes.

**Strongest reading.** I_c falls roughly exponentially over the upper part of each temperature range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Quote fit ranges and T_0 per device.
- **Summary:** Exponential only over part of the range for two devices.

### D-02: long ballistic regime

**Claim (verbatim).** "In the long ballistic junction limit, the discrete level spacing δE of the Andreev bound states sets the relevant energy scale, and the supercurrent therefore follows a thermally activated dependence" (p. 6)

**Internal evidence.** No L, coherence length, v_F or delta E is given. Reviewer fits to the values read from Fig. 3d give delta E = 2 pi² k_B T_0 of about 190, 140 and 220 µeV. With the Al gap taken as about 180 µeV, L/xi = pi Delta/delta E is about 3 to 4 (Al devices). With gap lengths read from the SEM images (0.45, 0.3, 0.17 µm), v_F = delta E L/(pi hbar) is about 2 to 4e4 m/s.

**Literature.** The exponential law is the long-ballistic result used by Borzenets et al. [C-008]. Magneto-infrared bulk velocities are 6.9e5 m/s along a and 4.1e5 m/s along c [C-004], 10 to 30 times larger. Surface velocities could differ; the paper gives none.

**Alternatives.** A diffusive long junction has a nearly indistinguishable law (D-03).

**Standard practice.** Show T_0 scaling with 1/L and a v_F consistent with an independent measurement (P-12).

**Strongest reading.** The formula describes the shape of the data with a fitted energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-004; C-008
- **Would settle it:** Several lengths on one flake, showing delta E proportional to 1/L.
- **Summary:** Applicability of the long ballistic limit is assumed, not shown.

### D-03: ballistic, high transmission

**Claim (verbatim).** "The exponential temperature dependence of the critical current and triangular interference lobes provide signatures of ballistic transport due to high-transmission topological channels." (abstract; p. 6)

**Internal evidence.** Only the shape of I_c(T) is offered for this part. (i) The diffusive long-junction form T^1.5 exp(-sqrt(T/T*)) fits the values read from Fig. 3d about as well: rms residual in ln I_c 0.10 against 0.13 (Dev 1), 0.14 against 0.075 (Dev 2), 0.038 against 0.037 (Dev 3, 260-460 mK); its high-temperature validity condition holds only for the upper points. The exponential fits Dev 2 clearly better, so the data do not favour diffusion either; the point is that shape over this range cannot decide. (ii) E_J = Phi_0 I_c/(2 pi) corresponds to 24 mK per nA, so E_J/k_B T is about 0.3 at 300 mK (Dev 1) and 0.1 at 250 mK (Dev 2): thermal phase fluctuations can suppress the measured switching current in exactly the fitted range. (iii) I_c R_N, with R_N from the high-temperature slopes of Fig. 3a-c, is about 1.6, 1.3 and 1.5 µV, under 1% of the Al gap voltage.

**Literature.** Dubos et al. [C-005] state that the diffusive long-junction expression is numerically very close to a simple exponential over a limited temperature interval. Phase diffusion has been observed in graphene proximity junctions, with the switching current at or below the true critical current [C-010].

**Alternatives.** Diffusive long junction; phase diffusion; shunting bulk conduction (which would explain small I_c R_N but leaves transparency of the superconducting channels unmeasured). None is tested.

**Standard practice.** Length dependence, I_c R_N, excess current or multiple Andreev reflections, or a direct CPR measurement (P-6, P-12, P-13). No transparency is extracted.

**Strongest reading.** The temperature dependence is consistent with a ballistic long junction; it does not select it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-005; C-010
- **Would settle it:** I_c(T) for several lengths, switching-current statistics, and a transparency from excess current or a CPR measurement.
- **Summary:** An exponential-looking I_c(T) does not separate ballistic from diffusive or fluctuation-suppressed junctions.

### D-04: excludes diffusive transport

**Claim (verbatim).** "the ballistic nature of the supercurrent, as evidenced by the exponential temperature dependence of Ic (Fig. 3d), is incompatible with a trivial diffusive transport scenario." (p. 7)

**Internal evidence.** The only evidence is the exponential shape in Fig. 3d.

**Literature.** Dubos et al. [C-005] show experimentally and theoretically that diffusive long S-N-S junctions give a quasi-exponential I_c(T) and say that the resemblance to the ballistic law is accidental.

**Alternatives.** The premise of the claim is the thing in question.

**Standard practice.** See D-03 (P-12).

**Strongest reading.** Exponential I_c(T) is compatible with both ballistic and diffusive long junctions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Length dependence or a fit that discriminates the two forms.
- **Summary:** Diffusive junctions also give quasi-exponential I_c(T).

### D-05: bulk mean free path

**Check.** The estimate is only in Supplementary Note 2, not supplied; no mean free path, mobility or junction length is in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6 (Note 2 not supplied)
- **Would settle it:** Supply the mobility, carrier density, mean free path and junction lengths.
- **Summary:** The estimate that removes bulk transport is not available.

### D-06: sawtooth CPR

**Check.** A sawtooth CPR for long transparent ballistic channels at low temperature is standard and is what Murani et al. describe [C-009]; [44] was not opened. The simulations (Fig. 5e,f) show the stated difference in lobe shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard expectation, reproduced by the shown simulations.

### D-07: triangular lobes as ballistic signature

**Claim (verbatim).** "The sharp lobes observed in Fig. 5b,c indicate that the supercurrent is carried by ballistic channels." (p. 7; abstract)

**Internal evidence.** Only Dev 3 shows pointed lobes (Fig. 5b). The Al maps (Fig. 4a,b) show rounded lobes. In Fig. 5c the central lobe is pointed but the side lobes are rounded. No I_c(B) curve is extracted from the colour maps and no sinusoidal-versus-sawtooth fit is made (P-5).

**Literature.** A sawtooth CPR would be a property of long transparent ballistic channels [C-009].

**Alternatives.** Lobe shape in a colour map depends on the switching criterion, rounding, the envelope and the current profile; SQUID asymmetry and field offsets also change it. The Al devices, for which the abstract also claims ballistic transport, do not show it.

**Standard practice.** Extract I_c(B) with a stated criterion and fit CPR harmonics, or measure the CPR in an asymmetric SQUID (P-6).

**Strongest reading.** The NbN junction shows pointed maxima in B_z that are suggestive of a skewed CPR.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a,b, 5b,c
- **Would settle it:** Extracted I_c(B) with fits of both CPR forms for all three devices.
- **Summary:** Pointed lobes appear in one configuration and are not quantified.

### D-08: comparison with simulations

**Check.** A slowly falling envelope as in Fig. 5b resembles the W = 0.5-1.0 rows. The comparison is qualitative, and is offered only as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Qualitative resemblance holds.

### D-09: merged edge channels in B_y

**Claim (verbatim).** "the experimentally observed interference pattern (Fig. 5c) is similar to the simulations for W = 0.2-0.3, which corresponds to two edge-localized supercurrent channels that are partially merged." (p. 7)

**Internal evidence.** Fig. 5c: central lobe zeros near ±0.23 T, side lobes about 0.35 T wide peaking near 65 nA against 145 nA. This lies between a uniform junction (central lobe twice the side width, first side lobe about 0.2) and a two-path SQUID (equal widths). No fit is made. Dividing Phi_0 by the B_y period needs the flake thickness, not given. Field alignment is not described: a tilt of only 0.04 degrees adds one full B_z period (0.72 mT) over 1 T.

**Literature.** None cited.

**Alternatives.** Out-of-plane field from tilt; suppression of the NbN gap or of coherence with in-plane field; non-uniform thickness; a uniform profile with a field-dependent envelope. The paper tests none (P-4, P-7).

**Standard practice.** State alignment and compensate tilt; fit candidate profiles.

**Strongest reading.** The B_y pattern has a broad central lobe and differs strongly from the B_z pattern.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** B_y sweeps with measured and compensated B_z tilt, plus a quantitative fit with the flake thickness.
- **Summary:** A qualitative match to one simulation does not establish two merged channels.

### D-10: hinge states

**Claim (verbatim).** "A plausible microscopic origin of these conducting edges is the emergence of higher-order topological hinge states" (p. 7)

**Internal evidence.** Offered as a possibility; the text says interference cannot separate hinge modes from surface states.

**Literature.** [25], [26] are theory on hinge states; not opened.

**Alternatives.** Trivial edges and the alternatives of D-09.

**Standard practice.** A hinge claim would need a probe that separates hinge from surface.

**Strongest reading.** It is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Spatially resolved or orientation-resolved measurement on a thicker flake.
- **Summary:** Speculation, and labelled as open by the paper.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-07
- Registry changes made in this phase: none
