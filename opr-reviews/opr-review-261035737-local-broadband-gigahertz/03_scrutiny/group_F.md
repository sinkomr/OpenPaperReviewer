# Group F: Conclusions, comparisons and significance

Passages re-read: Abstract; Sec. 1 pp. 2–3; Sec. 6 pp. 10–11. Deep-dives [11] and [32] completed first; abstracts of [36]–[38] read in this phase.

### F-01: detection sensitivity limited primarily by probe temperature (headline H-7)

**Claim (verbatim).** "...microwave spectroscopy through its Shapiro response, where the current detection sensitivity is limited primarily by the probe temperature." (Sec. 6, p. 10)

**Internal evidence.** The only basis is Sec. 2's statement that below −31.8 dBm "the critical current is determined by thermal fluctuations" (B-06), itself inferred from the mismatch with a noise-free RSJ in Fig. 1d. No measurement varies the probe temperature, no noise spectrum or switching statistics are shown, and no estimate links 2.9 K to the observed threshold. "Current detection sensitivity" is not given a number.

**Literature.** [49]–[51] were not opened (they concern escape dynamics and phase slips).

**Alternatives.** Electronic noise reaching the SQUID through 1 kHz filters, PID/lock-in noise, coupling efficiency (the threshold was taken on a probe self-resonance, B-05), or rounding from a non-sinusoidal current–phase relation could set the threshold.

**Standard practice.** A threshold-vs-temperature series or noise-inclusive RSJ simulation (P-24, P-9).

**Strongest reading.** Detection has a threshold below which Ic is not visibly suppressed, and that threshold is not explained by the noise-free RSJ model; its cause is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 1d; Sec. 2 p. 5; Sec. 6 p. 10
- **Would settle it:** the detection threshold measured at two or more probe temperatures with the same coupling.

### F-02: microwave spectroscopy, nanoscale magnetic sensing and topography in one tapping-mode SOT (headline H-8)

**Claim (verbatim).** "Here, we combine microwave spectroscopy, nanoscale magnetic sensing, and topographic imaging in a single tapping-mode SQUID-on-tip microscope." (Abstract)

**Internal evidence.** One instrument records Shapiro-step microwave spectroscopy (Fig. 2), a flux-sensitive channel (Figs. 1b, 3c,f) and AFM topography (Figs. 3a, 4a). The SQUID's effective area is 0.08 µm² (A-01), so the magnetic sensor is nanoscale; the static images shown are at micrometre pixel size, but the claim is about sensing, not image resolution. The microwave channel's resolution is tens of µm (E-05); the sentence does not claim otherwise.

**Literature.** The tapping-mode SOT with nanoscale magnetic and topographic imaging is established in [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Adequate for a combination claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3a–c; Sec. 2 p. 3; C-001

### F-03: prior SQUID microwave implementations lack simultaneous topography

**Claim (verbatim).** "Crucially, these implementations do not combine microwave detection with simultaneous topographic imaging, limiting the ability to correlate microwave signals with local device structure." (Sec. 1, p. 3)

**Internal evidence.** Rests on [36]–[38].

**Literature.** Abstracts opened: Black et al. image RF and microwave fields with a liquid-nitrogen-cooled scanning SQUID at about 15 µm resolution, detecting by rectification in the SQUID's nonlinearity [C-009], and at frequencies up to 200 GHz at about 30 µm [C-010]; Talanov et al. image RF fields from 50 to 200 MHz with wideband readout [C-011]. None of the abstracts mentions topographic imaging. Abstracts cannot prove absence, so the confidence is Medium.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** As written, as far as the cited works' abstracts show.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009; C-010; C-011

### F-04: a platform for correlating microwave dynamics with local structural and magnetic environment (headline H-8)

**Claim (verbatim).** "Together, these capabilities establish a platform for correlating microwave circuit dynamics with the local structural and magnetic environment of superconducting devices." (Abstract)

**Internal evidence.** The paper shows simultaneous channels (D-03) but no case where a microwave feature is correlated with a structural or magnetic feature, e.g. a vortex or defect changing the local microwave response. The microwave PSF is tens of µm (E-05), whereas the vortices of Fig. 3f are a few µm apart, so the current probe cannot correlate microwave response with individual vortices; the paper says resolution is "currently" limited. One probe and one sample (P-11).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A demonstration that a known local perturbation (vortex, defect, flux line) produces a detectable, co-located change in the microwave map.

**Strongest reading.** The instrument acquires microwave response, topography and static-flux maps together, a necessary step towards such correlation; the correlation itself is not yet shown, and the microwave resolution is coarser than the static features.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 3; Sec. 5; Sec. 6 p. 11
- **Would settle it:** a map in which a vortex or fabrication defect is seen in both the static channel and the microwave channel at the same position.

### F-05: could enable local spectroscopy of individual resonators in dense circuits

**Claim (verbatim).** "Looking ahead, the demonstrated technique could enable local spectroscopy of individual resonators in densely integrated superconducting circuits ... this approach could help identify frequency collisions, parasitic coupling, and fabrication defects." (Sec. 6, p. 11)

**Internal evidence.** An outlook. The paper's own results bear on it in both directions: the probe resolves a resonator's line shape (C-04), but it also picks up a resonance hundreds of µm away (C-07) with a lead-limited PSF of tens of µm (E-05), whereas MKID arrays cited [58] have a 150 µm pitch. As written, the statement is not testable from this paper.

**Literature.** [58]–[60] were not opened; used only for context.

**Alternatives.** Not applicable.

**Standard practice.** Would become testable with a measurement on two neighbouring resonators of different frequency, resolving which one responds.

**Strongest reading.** The technique might extend to such uses if the non-local pickup is reduced.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 7.3 Fig. 8; Sec. 5; Sec. 6 p. 11
- **Would settle it:** spectroscopy of two adjacent resonators with distinct frequencies, showing which one is local to the tip.

### F-06: standard microwave measurements do not resolve local fields

**Check.** S21 and similar measurements are global by construction; this is the standard motivation, and the paper's own Fig. 2c is such a measurement. [6]–[10] were not opened; [11] was [C-008] and is only loosely related to this statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: F-01 quotation trimmed to the sensitivity clause; the nanoscale-sensing part is judged under F-02
