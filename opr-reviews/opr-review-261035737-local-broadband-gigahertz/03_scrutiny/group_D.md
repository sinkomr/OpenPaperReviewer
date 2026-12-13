# Group D: Spatially resolved microwave and static-field imaging

Passages re-read: Sec. 4 pp. 7–8; Fig. 3 (zoomed at 250 dpi); SI 7.7 Fig. 11; Sec. 3 p. 6 (λ/4 field distribution). Deep-dive [32] completed first.

### D-01: ΔIc largest above the shorted end

**Check.** Fig. 3b shows the largest ΔIc (about 11 µA on the colour bar) over the shorted end, inside the resonator outline, where the Sonnet field (Fig. 2b) and the current enhancement (A-05) put the maximum. Fig. 3d,e line scans agree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: the SOT is sensitive to the magnetic component of the microwave field

**Claim (verbatim).** "In the previous section, we demonstrated that the SOT is sensitive to the magnetic component of an applied microwave field, and that its critical current can serve as a probe for the field amplitude." (Sec. 4, p. 7)

**Internal evidence.** Sec. 3 placed the probe only at the shorted end, where the magnetic field is largest, and did not measure the open end, although it said the λ/4 geometry "enables distinguishing the sensitivity of the probe to electric and magnetic components". No measurement in the paper compares the two ends. Supporting evidence for magnetic coupling comes later: the flux-through-leads model reproduces the shapes of Figs. 3d,e and 4 (E-01, E-02). The previous section itself did not demonstrate the magnetic-component sensitivity it is credited with.

**Literature.** Earlier scanning-SQUID RF imaging detected the magnetic component [C-009]; it does not bear on this probe's electric pickup.

**Alternatives.** Capacitive coupling of the long leads or cantilever to the electric field, which in a λ/4 resonator is largest at the open end and also non-zero near the short in the gaps.

**Standard practice.** The test the paper itself proposed: compare response at the open and shorted ends (P-7, P-15).

**Strongest reading.** The response is largest where the magnetic field is largest, and its spatial form is consistent with magnetic-flux pickup by the leads; electric-field pickup is not excluded.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 p. 6; Fig. 2a (probe position); Figs. 3d,e, 4
- **Would settle it:** a ΔIc map at the open end of the resonator at the same drive.

### D-03: maps of microwave response with simultaneous topography, vortices and Meissner currents (headline H-5)

**Claim (verbatim).** "Spatially resolved measurements map the microwave response while simultaneously recording topography and static magnetic features, including vortices and Meissner screening currents." (Abstract)

**Internal evidence.** Fig. 3a–c are stated to be acquired simultaneously (topography, ΔIc, dV/dI) at −29 dBm; Fig. 4a likewise overlays simultaneously acquired topography. That the channels are recorded together is shown. The topography channel (Fig. 3a, 0–400 nm scale) shows the 50-nm Nb pattern only faintly, with strong line-to-line striping; it does locate the structure, which is its purpose here. The static features rest on D-05 (Meissner currents) and D-06 (vortices), each of which is identified by appearance alone, with no field-dependent or temperature-dependent control. The vortex image of Fig. 3f was taken separately, at reduced scan speed; whether microwaves were on is not stated.

**Literature.** The same probe family images vortices and supercurrents at DC [C-001], which makes identification plausible.

**Alternatives.** dV/dI at V1/2 depends on both DC flux and the local microwave amplitude (the step shape changes with drive), on scan-height variations at edges, and on PID dynamics. Contrast at resonator edges could therefore have a microwave or topographic component (P-17).

**Standard practice.** Field-cooling at two or more fields, or warming above Tc, distinguishes vortices and screening currents from other contrast (P-7, P-16).

**Strongest reading.** The microscope records microwave response, topography and a flux-sensitive dV/dI channel simultaneously; the dV/dI maps show edge contrast and dot-like features consistent with Meissner currents and vortices, but those identifications are not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05, D-06
- **Basis:** paper: Fig. 3a–c, 3f; Sec. 4 p. 8; C-001
- **Would settle it:** dV/dI maps after field cooling at two different fields showing vortex density and screening contrast scaling with field.

### D-04: washed-out features attributed to the probe PSF

**Claim (verbatim).** "However, in the experiment, these sharp features are washed out, and a non-zero change in critical current remains present even when the SQUID has moved beyond the edge of the resonator. These observations are attributed to the point spread function (PSF) of the probe." (Sec. 4, p. 8)

**Internal evidence.** Fig. 3d: simulated field (blue) has sharp edge peaks and falls to near zero in the ground plane; measured ΔIc (red) is a broad hump with tails at about 0.15 and 0.65 of maximum at the two ends of the scan. Fig. 3e similar.

**Literature.** Broadening by a sensor's PSF is the standard interpretation in scanning SQUID microscopy [C-003].

**Alternatives.** Height: the tip at 300 nm cannot broaden features by tens of µm. Lateral drift or scan smearing: would not produce the asymmetric tail. Non-local pickup from elsewhere on the chip is the PSF in this sense.

**Standard practice.** Adequate for the claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; C-003

### D-05: red and white dV/dI contrast are Meissner currents of opposite polarity

**Claim (verbatim).** "In Figure 3c, inside the T-piece a red (and white) part is present, representing an increased (decreased) differential resistance. These are Meissner currents flowing along the edge of the resonator, with the color contrast reflecting their opposite polarity." (Sec. 4, p. 8)

**Internal evidence.** Fig. 3c shows dark red contrast along the lower ground-plane edge and the T-piece, and lighter contrast near the upper resonator line. The measurements are at By = 0 mT; the field that would drive screening currents (residual field, or a field from trapped vortices) is not discussed. The dV/dI value at the PID set point depends on the microwave amplitude as well as on flux, and the microwave current is also edge-concentrated (Fig. 3d blue).

**Literature.** None specific.

**Alternatives.** Microwave-amplitude contrast in dV/dI; topographic or tip-height effects at edges; PID transients at steps in ΔIc.

**Standard practice.** Repeat with microwaves off, or with a small applied field of both signs (P-7).

**Strongest reading.** The dV/dI channel shows edge-localised contrast of both signs, consistent with screening currents.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3c, 3d
- **Would settle it:** the same dV/dI map with the microwave drive off.

### D-06: vortices in Fig. 3c,f

**Claim (verbatim).** "Despite the limited pixel density of the images, vortices can still be discerned as dots in the upper part of the panel. ... The resulting image is shown in Figure 3f, where each red and white feature corresponds to an individual vortex." (Sec. 4, p. 8)

**Internal evidence.** Fig. 3f (about 10 × 50 µm, 4.9–5.8 Ω) shows a dense pattern of red and white blobs a few µm apart. With the sensor tilted 66° and responding mainly to By (B·n = sin 66° By + cos 66° Bz, Sec. 2), the in-plane stray field of a single vortex has opposite signs on its two sides, so one vortex would appear as a red–white pair. "Each red and white feature corresponds to an individual vortex" then counts each vortex twice, or implies vortices of both polarities; neither is discussed. The implied density (one feature per ~4 µm square) corresponds to a residual field of order 0.1 mT, not discussed.

**Literature.** Vortex imaging with this probe type is established [C-001].

**Alternatives.** Periodic noise or scan artefacts in a narrow strip image; pinned flux in the film from cooldown in an uncompensated field (which would still be vortices).

**Standard practice.** Field-cooling dependence of the density (P-7, P-16).

**Strongest reading.** The ground-plane dV/dI image shows dot-like features of a size and spacing consistent with trapped vortices.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Sec. 2 p. 3 (B·n); C-001
- **Would settle it:** images after field cooling at two known fields, with the vortex count compared with B·A/Φ0.

### D-07: dV/dI at V1/2 detects DC flux under microwave drive

**Check.** Fig. 1b shows the step pattern following Ic(By) under −20 dBm drive, so dV/dI at a fixed voltage on the first step depends on DC flux. The flux sensitivity of this channel is not quantified, but the claim as worded ("allows detection of small DC magnetic features") is a method statement that Fig. 1b supports.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: ΔIc recovers to zero in the ground plane

**Claim (verbatim).** "Away from the resonator and into the ground plane, ∆Ic recovers to zero (red region)." (Sec. 4, p. 7)

**Internal evidence.** The colour bar of Fig. 3b starts at about 2.5–3 µA (ticks at 5 and 10 µA), and the darkest red pixels in the ground plane sit at that lower end. SI Fig. 11b shows Ic of about 73–75 µA in the ground plane at x ≈ −2100 µm, against 76.5 µA without microwaves, i.e. ΔIc ≈ 1.5–3.5 µA. The paper's next paragraph says "a non-zero change in critical current remains present even when the SQUID has moved beyond the edge of the resonator", and the normalised ΔIc in Fig. 3d stays at about 0.15 at the scan edge.

**Literature.** Not applicable.

**Alternatives.** If the colour scale were clipped at its lower end the map could hide zeros, but Fig. 3d and SI Fig. 11b show non-zero values directly.

**Standard practice.** Not applicable.

**Strongest reading.** ΔIc decreases into the ground plane but does not return to zero within the scanned area.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b colour bar; Fig. 3d; Sec. 4 p. 8; SI Fig. 11b
- **Would settle it:** the absolute ΔIc values along the line scans of Fig. 3d.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (F-02, F-04)
- Registry changes made in this phase: D-01 split into D-01 and D-08
