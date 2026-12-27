# Group F: Significance and framing

### F-01: Phonon engineering is established as a viable paradigm and blueprint

**Claim (verbatim).** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices." (Abstract, last sentence)

**Internal evidence.** No device in the paper has an engineered phonon spectrum. The paradigm rests on the thickness correlation (E-06, E-07) and on the MoS2/MoSe2 comparison (E-10), neither of which establishes that phonons set the speed. The super-diffusion mechanism it would act through is not established (D-01). "Self-powered" operation is not characterized (no zero-bias responsivity or power output; F-05).

**Literature.** Not applicable beyond the claims it depends on.

**Alternatives.** The speed differences may come from thickness-dependent heat dissipation, recombination, contact metal or RC (E-07, E-10).

**Standard practice.** A device whose phonon spectrum is changed while everything else is held fixed (P-14).

**Strongest reading.** The paper proposes phonon engineering as a hypothesis for controlling photoresponse speed.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Depends on:** D-01, E-07, E-10
- **Basis:** paper: Abstract; Results p. 10; Fig. 4c; Fig. 1
- **Would settle it:** A controlled phonon manipulation (e.g. substrate or isotope change at fixed thickness and contact) that changes the response time as predicted.
- **Summary:** No phonon spectrum is engineered, and the mechanism the paradigm rests on is not established.

### F-02: Response time can be deterministically tailored via phonon spectra

**Claim (verbatim).** "the response timescales of optoelectronic conversion can be deterministically tailored by manipulating lattice vibrational spectra, atomic mass disparities, and acoustic-optical phonon bandgaps [5,6,24]" (Discussion, p. 11)

**Internal evidence.** As for F-01; no manipulation of phonon spectra is performed.

**Literature.** [5] and [6] (C-001, C-002) are MoS2 transport calculations; [24] (C-009) a III–V hot-phonon transport model. None tailors response times.

**Alternatives.** As for F-01.

**Standard practice.** As for F-01.

**Strongest reading.** A proposal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-07, E-10
- **Basis:** paper: Discussion p. 11; C-001; C-002; C-009
- **Would settle it:** As for F-01.
- **Summary:** No phonon manipulation is performed; cited sources do not address response-time tailoring.

### F-03: Typical TMDC photodetector responses are limited to µs–ms [7,8]

**Claim (verbatim).** "carrier channel-transit times and the slow trapping/de-trapping dynamics associated with interfacial defect states limit the response times of typical TMDC photodetectors to the microsecond or even millisecond regime [7,8]" (Introduction, p. 2)

**Internal evidence.** Background statement.

**Literature.** Ref. [7], Wang et al. (C-003, full text), reports the opposite for its devices: "monolayer molybdenum disulfide photodetector can have intrinsic response times as short as 3 ps implying photodetection bandwidths as wide as 300 GHz". Slow responses are common in gain-dominated phototransistors such as [8] (record only), so the statement may hold for "typical" devices; but [7] cannot be cited for it.

**Alternatives.** Not applicable.

**Standard practice.** Cite sources that report what they are cited for.

**Strongest reading.** Many TMDC phototransistors respond slowly; ps-scale intrinsic responses in MoS2 were already reported by [7].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction p. 2; C-003
- **Would settle it:** Replace [7] by a source reporting µs–ms responses, and cite [7] as prior ps-scale work.
- **Summary:** Ref. [7], cited for µs–ms responses, reports 3 ps intrinsic responses in MoS2 photodetectors.

### F-04: TMDC hot-carrier extraction dynamics were an experimental blind spot

**Claim (verbatim).** "Intertwined, these obstacles have rendered the non-equilibrium hot-carrier extraction dynamics at TMDC interfaces an experimental blind spot." (Introduction, p. 3)

**Internal evidence.** Novelty statement, without a survey of prior time-resolved electrical work.

**Literature.** Time-resolved electrical measurements of carrier extraction in TMDC devices were reported before: picosecond photocurrent correlation in monolayer MoS2 (C-003) and "a photoresponse time as short as 5.5 ps" in graphene/WSe2/graphene, tuned by bias and thickness (C-004), the latter cited by the paper ([15]) for the opposite point, that "purely optical techniques cannot probe" extraction. Neither study claims hot-carrier extraction at a lateral TMDC/metal contact, so a narrower novelty remains.

**Alternatives.** Not applicable.

**Standard practice.** Position the work against prior time-resolved photocurrent studies of TMDCs (P-14).

**Strongest reading.** On-chip THz sampling of lateral TMDC/metal contact photocurrents at zero bias appears new; ps time-resolved photocurrent in TMDCs is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction p. 3; C-003; C-004
- **Would settle it:** A comparison with C-003 and C-004 stating what this measurement adds.
- **Summary:** Prior ps photocurrent measurements on TMDCs exist ([7], [15]); only a narrower novelty holds.

### F-05: Multi-GHz bandwidth with vanishing dark current and self-powered operation

**Claim (verbatim).** "delivering multi-GHz intrinsic bandwidths under zero bias while simultaneously satisfying demands for ultrafast speed, vanishing dark current, and self-powered operation [1,7,12]" (Discussion, p. 11)

**Internal evidence.** Multi-GHz zero-bias response is shown (B-02, at ≈ 3 and 5 GHz at half power). Dark current, responsivity, quantum efficiency and output at zero bias are not reported. At zero bias the dark current is trivially zero, but "satisfying demands" for a device needs responsivity and noise, which are absent.

**Literature.** [12] (C-011) reports a 150 µs response; it does not bear on this device.

**Alternatives.** Not applicable.

**Standard practice.** Responsivity, noise-equivalent power and linearity at zero bias (P-14).

**Strongest reading.** Multi-GHz zero-bias photoresponse.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Discussion p. 11; Fig. 1c
- **Would settle it:** Zero-bias responsivity and noise data for the devices.
- **Summary:** Bandwidth is shown; dark current, responsivity and self-powered operation are not characterized.

### F-06: Cross-validation confirms the super-diffusion mechanism

**Claim (verbatim).** "Quantitative cross-validation between bias-dependent electrical sampling and femtosecond pump-probe spectroscopy confirms that this bias-immune, position-independent photoresponse is governed by hot-carrier super-diffusion driven by an interfacial electronic temperature gradient [11,14,21]." (Discussion, p. 10–11)

**Internal evidence.** The pump-probe data (Fig. 4) concern a time constant, not diffusion; they do not test super-diffusion or an electron-temperature gradient. The "cross-validation" is the three-point agreement of E-06, which depends on per-flake choice of fit component (E-05).

**Literature.** [11] (Gabor et al., graphene; record only) concerns graphene; [14], [21] not found (C-012, C-013).

**Alternatives.** As for D-01.

**Standard practice.** P-13: independent lines that test the same mechanism.

**Strongest reading.** Two measurements give similar time constants in three flakes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** D-01, E-06
- **Basis:** paper: Discussion p. 10–11; Fig. 4; C-012; C-013
- **Would settle it:** As for D-01.
- **Summary:** Pump-probe lifetimes do not test diffusion; the "cross-validation" is a three-point time-constant match.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
