# Group E: Point spread function and electromagnetic modelling

Passages re-read: Sec. 4 p. 8; Sec. 5 pp. 9–10; Fig. 3d,e; Fig. 4 (rendered at 100 dpi); SI 7.5, 7.7 (Figs. 10, 11), 7.8 (Fig. 12). Deep-dive [57] completed first.

### E-01: probe-flux model reproduces the line-scan trends

**Claim (verbatim).** "The resulting normalized total flux through the probe, shown as green curves in Figures 3d and e, reproduces the main experimental trends." (Sec. 4, p. 8)

**Internal evidence.** Fig. 3d: the green curve has its peak at the same y as the data, decays into the ground plane and shows the kink at the resonator edge; the local-field curve (blue) does none of this. Quantitatively the agreement is partial: on the right side of the scan the data stay at about 0.65 while the model falls to about 0.38; on the left the data tail (≈0.15) is above the model (≈0.05). Fig. 3e: close agreement along x. Normalisation hides any amplitude mismatch. Model inputs differ from the experiment: perfect conductor at 4.8 GHz (measured 4.10 GHz), tip height 100 nm (Sec. 2: 300 nm), a 2D probe surface without the SQUID (SI 7.5). No residuals or goodness-of-fit (P-23).

**Literature.** Tools [55], [66] only.

**Alternatives.** Any extended pickup region would broaden the profile; the kink at the edge and the direction of the asymmetry are specific to the lead geometry and are reproduced.

**Standard practice.** Residuals and a sensitivity test of the model to height and probe geometry would be usual; the claim is worded as "main trends", which the figures show.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; SI 7.5

### E-02: smearing at the bend confirms lead-mediated coupling

**Claim (verbatim).** "Indeed, the simulations reproduce the smearing out into the upper right corner that is seen in the experimental data, confirming that the coupling is largely mediated by the superconducting contact leads." (Sec. 5, p. 9)

**Internal evidence.** Fig. 4a (data, 0–10 µA) and 4b (model, −200 to 400 fWb) both show the strong signal extending to the upper right. They disagree in the upper-left region, where the model gives a large negative flux (dark red, about −200 fWb) and the data show ΔIc ≈ 0; the paper acknowledges this (position 1) and explains it by phase cancellation not in the model (E-03). The comparison is visual, between quantities of different kind (signed flux vs unsigned ΔIc). Only one model is tested; there is no alternative coupling model to compare against. The image "is skewed due to a piezo non-linearity" (Sec. 5), which limits point-by-point comparison.

**Literature.** None beyond the tools.

**Alternatives.** Pickup by the cantilever body or wiring rather than the Nb leads specifically; electric-field pickup along the same extended structure (B-04, D-02).

**Standard practice.** A model comparison that includes the sign discrepancy, or a second probe with different leads (P-7, P-23).

**Strongest reading.** The extended, asymmetric response at the bend is reproduced qualitatively by integrating the microwave flux over the probe's lead geometry, which makes extended lead pickup the most plausible explanation; "confirming" overstates a qualitative match with an acknowledged sign discrepancy.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Sec. 5 p. 9
- **Would settle it:** a model of the net microwave current through the SQUID (including the phase in each arm), compared with Fig. 4a pixel by pixel.

### E-03: cancellation of currents from the two arms at position 1

**Claim (verbatim).** "Under these conditions, oppositely directed microwave currents induced in different parts of the probe can cancel, yielding a negligible net microwave current through the SQUID despite the presence of substantial magnetic flux." (Sec. 5, p. 10)

**Internal evidence.** Asserted to explain a discrepancy; not calculated. The model "considers only the total flux coupled to the probe", and SI 7.7 states the simulations "do not capture interference effects between microwave currents induced in the two contact arms". A net total flux of about −200 fWb at position 1 is not, on its face, a cancelled one; the argument needs the arm-resolved flux, which Fig. 4c shows only as maps.

**Literature.** None.

**Alternatives.** The model's integration surface or field may be wrong in that region (perfect-conductor simulation, height).

**Standard practice.** A circuit model of the lead loop.

**Strongest reading.** A possible explanation, untested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5 p. 10; SI 7.7 p. 17
- **Would settle it:** the net current through the SQUID computed from the arm-resolved flux at positions 1–6.

### E-04: lead geometry, not SQUID geometry, sets the microwave PSF

**Claim (verbatim).** "Therefore, it is the contact lead geometry which determines the PSF, not the geometry of the SQUID, as is the case for DC field measurements" (Sec. 4, p. 8)

**Internal evidence.** Follows from B-03 and E-01/E-02: the response extends over tens of µm, far larger than the 0.3 µm SQUID, and follows the lead geometry. That the SQUID loop plays no part is not tested; even steps from loop flux would still be present at some level (B-02).

**Literature.** For DC fields the PSF is set by "a combination of the exact geometry of the SOL device and the properties of the superconducting film" [C-003], i.e. the SQUID and its surroundings rather than the loop alone; Rog et al. state that SOT resolution is "set only by the nanoSQUID size and oscillation amplitude" [C-001]. The contrast with DC stands.

**Alternatives.** As for E-02.

**Standard practice.** As for E-02.

**Strongest reading.** In this probe the microwave PSF is dominated by pickup over the lead geometry, on a scale far exceeding the SQUID size.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; Fig. 4; C-003; C-001
- **Would settle it:** comparing two probes with the same SQUID and different lead layouts.

### E-05: experimentally validated simulations show lead coupling dominates the PSF and limits resolution (headline H-6)

**Claim (verbatim).** "Experimentally validated electromagnetic simulations reveal that coupling through the superconducting contact leads dominates the point spread function and currently limits spatial resolution." (Sec. 6, p. 11)

**Internal evidence.** The simulations are compared with data in Figs. 3d,e, 4 and 11, all visually and after normalisation. They reproduce the peak position, edge kink, gradual decay and the direction of the smearing; they fail in sign at Fig. 4 position 1 and in tail amplitude in Fig. 3d (E-01, E-02). The simulations use a perfect conductor at 4.8 GHz, a 100 nm tip height (experiment 300 nm), a 2D probe surface without the SQUID, and total flux rather than induced current (SI 7.5, 7.7). Fig. 11's flux scale (0–4 fWb) is about 100 times smaller than Fig. 4b's (up to 400 fWb, at 13 dBm), and Fig. 11's simulated drive power is not stated. No resolution number is given for either the data or the model. "Validated" thus means qualitative agreement on one probe and one sample.

**Literature.** DC PSF work [C-003] validates its model against a measured point source with quantified agreement; that is the benchmark "validated" usually implies.

**Alternatives.** Electric-field pickup along the same leads would also follow the lead geometry (D-02); it is not modelled. Pickup by the whole cantilever is included in the model's surface, so "leads" vs "probe" is not separated.

**Standard practice.** Quantitative comparison (residuals), sensitivity of the model to height and geometry, and, ideally, a second probe geometry (P-8, P-23).

**Strongest reading.** Flux-pickup simulations over the probe's lead geometry qualitatively reproduce the broadening and asymmetry of the microwave maps, so extended lead pickup most likely dominates the microwave PSF of this probe and limits resolution to tens of µm.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d,e, 4, 11; SI 7.5, 7.7; C-003
- **Would settle it:** a quantitative fit of the model (with measured tip height and arm-resolved currents) to the maps, or a second probe with reduced lead area showing the predicted change.

### E-06: reducing contact area is a straightforward route to better resolution

**Claim (verbatim).** "These results demonstrate that the effective spatial resolution is strongly determined by the geometry of the superconducting leads. Consequently, reducing the area of the contacts provides a straightforward route toward improved spatial resolution." (SI 7.7, p. 17)

**Internal evidence.** Inferred from the simulations in Fig. 11; no probe with smaller leads is shown. If the microwave current that the SQUID detects is itself induced in the leads (B-04), shrinking the leads also reduces the induced current, so resolution would be gained at the cost of signal; the paper does not discuss this trade-off. "Straightforward" is not shown.

**Literature.** None.

**Alternatives.** A design that couples the SQUID loop directly to flux (giving even steps) might be needed instead.

**Standard practice.** A simulation of signal vs lead area, or a second probe.

**Strongest reading.** In the model, the part of the response from regions not under the SQUID shrinks when less lead area overlaps the source.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: SI 7.7 Fig. 11; Sec. 2 p. 5
- **Would settle it:** simulated (or measured) signal amplitude and PSF width versus lead area.

### E-07: fields extend to 80 µm

**Check.** Fig. 12 shows the simulated field falling below 1 % of its z = 0 value at 80 µm, as stated. This is a perfect-conductor simulation; the 1 % criterion is a choice, and the leads' pickup depends on the integrated flux rather than on this threshold.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05 (F-05)
- Registry changes made in this phase: none
