# Phase 3: Group C, Measurement artefacts and contacts

### C-01: The plateau and the switching current

**Claim (verbatim).** "This agreement demonstrates that the plateau is not an artifact of DC current biasing, such as local Joule heating or critical-current-induced switching[40, 57], but rather reflects an intrinsic low-energy transport response." (Sec. III, p. 6)

**Internal evidence.** Fig. 3(b): V2 and V3 are linear with slopes of about 0.9 and 1.4 Ω, then jump from about 0.15-0.25 mV to beyond 5 mV at |I| ≈ 0.17 mA. The flat tops of dI/dV (about 1.1 and 0.7 S) are those slopes and end at that jump. Fig. 3(c) plots the AC conductance against I_bias and ends at the same ±0.17 mA. Lock-in and numerical derivatives of one I-V curve agree whatever its origin, so the agreement cannot exclude switching. Fig. 3(e) shows the four-probe switching current of device B falling with temperature.

**Literature.** Sheet et al. show that a contact whose superconductor passes its critical current gives conductance structure and several-fold zero-bias enhancement unrelated to spectroscopy [C-004]; Gifford et al. reach a similar conclusion [C-005].

**Alternatives.** Critical-current switching of a superconducting region or weak link in series with a residual ohmic resistance: predicts a flat dI/dV = 1/R_series, sharp edges at ±I_c R_series, little thermal smearing, and disappearance when I_c goes to zero. It matches Figs. 3(b,c) and nothing in the paper excludes it. Reply from the paper: the four-probe trace V1 in Fig. 3(b) stays near zero to about 0.2 mA, and V2, V3 keep a finite slope. This places any switching element at a contact or segment outside the V1 pair; it does not exclude one. Sheet's artefact needs a non-ballistic contact, but a weak link in series switches in the same way.

**Standard practice.** P-20, P-22, P-24: no I_c(T, B) of the contacts, no field dependence.

**Strongest reading.** AC and DC methods give the same curve. That curve has the form of current-limited switching.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3(b,c); C-004; C-005
- **Would settle it:** Plot the plateau half-width in current against temperature and magnetic field, beside the four-probe switching current of the same segment; test for Shapiro steps or interference under microwaves or field.
- **Summary:** AC and DC agreement cannot exclude switching: the plateau ends where the I-V jumps, and AC data reproduce that jump.

### C-02: Lead-permutation reproducibility

**Check.** Fig. 3(f) shows this for device B. It rules out a dependence on one lead assignment, not a mechanism shared by all assignments, such as switching of the edge segment they all use (C-01). Device A (Fig. 3(b,c)) has different heights for its two configurations (1.1 and 0.7 S), as series resistance would give.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(f)
- **Summary:** Fig. 3(f) shows six overlapping curves with heights about 0.95-1.05 S.

### C-03: Effective contact size

**Claim (verbatim).** "The measured RN values correspond to effective contact sizes of approximately 10–100 nm, a regime where the resistance is dominated by the Sharvin contribution" (Sec. III, p. 6)

**Internal evidence.** The shaded range and dotted lines of Fig. 3(g) run from about 0.0027 to 0.010 µm on a logarithmic axis, i.e. 2.7-10 nm, for RN from about 500 to 40 Ω. The stated 10-100 nm is about ten times larger.

**Literature.** The Sharvin form is standard [C-006].

**Alternatives.** A different definition of size (radius against diameter) gives a factor of 2, not 4 to 10.

**Standard practice.** P-15.

**Strongest reading.** The figure indicates sizes below 10 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(g)
- **Would settle it:** Correct the text or the figure, and give the formula and constants used.
- **Summary:** The paper's own figure gives about 2.7-10 nm.

### C-04: Size argument for side injection

**Claim (verbatim).** "These results indicate that our methodology yields current injection predominantly through the side surface rather than the top surface." (Sec. III, p. 6)

**Internal evidence.** The argument is that the effective size is comparable to the 20-40 nm thickness. By Fig. 3(g) it is 3-10 nm (C-03). A few-nanometre effective size is equally consistent with pinholes through the top oxide.

**Literature.** Not applicable.

**Alternatives.** Pinholes or thin spots in the top oxide; conduction through top-surface patches: not excluded.

**Standard practice.** P-6.

**Strongest reading.** The estimate shows a small conducting area, not its position.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(g,h)
- **Would settle it:** Devices with the side surface deliberately insulated and the top contact otherwise identical, reporting zero-bias resistance.
- **Summary:** A contact size inferred from resistance does not say where on the metal-flake interface current flows.

### C-05: Oxide layer under the electrode

**Claim (verbatim).** "cross-sectional ADF-STEM measurements [Fig. 3(h) and Supplemental Materials], which reveal a residual oxidized layer separating the metallic electrode from the top surface of the Fe(Te,Se) flake, effectively suppressing direct top-surface electrical coupling." (Sec. III, p. 6)

**Internal evidence.** Fig. 3(h) shows an interfacial layer a few nanometres thick on one section. No section of a side contact is in the main text. In Fig. 4(d) the configuration with the drain on the top surface still reaches 0.5-0.67 S, and surface contacts give Andreev spectra (Fig. 4(c)), so current does pass between metal and top surface.

**Literature.** The paper's ref. 42 is cited for oxidation; not relied on here.

**Alternatives.** Imaged section not representative; leaky oxide.

**Standard practice.** P-6, P-18.

**Strongest reading.** An oxidized layer is present at the imaged top interface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(h), 4(d)
- **Would settle it:** Resistance of top-only contacts after the same process, over several devices.
- **Summary:** The layer is imaged; its electrical blocking is not measured, and the top-surface drain conducts well.

### C-06: Side-surface-dominant contacts

**Claim (verbatim).** "we engineer crystallographically sharp, continuous edges and implement side-surface-dominant contacts, as validated by contact-size analysis and cross-sectional imaging." (Abstract, p. 1)

**Internal evidence.** Edge shape is characterized by SEM and AFM. The two validations are C-04 (does not locate the current) and C-05 (oxide seen, blocking not measured).

**Literature.** Not applicable.

**Alternatives.** Top-surface conduction through the oxide.

**Standard practice.** P-6, P-11.

**Strongest reading.** Contacts were placed across sharp edges, with an oxide layer on top; the side surface is the plausible but unverified main path.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(g,h); Sec. III
- **Would settle it:** An electrical test of the side against the top path on matched devices.
- **Summary:** Sharp-edge contacts were made; side-surface dominance is not validated by either analysis.

### C-07: Small-contact devices

**Check.** The t-SPL spectra are only in the missing supplement (P-1). Would be settled by showing them with their conductance scale and RN.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III; Supplemental Materials absent
- **Summary:** No t-SPL data are in the file.

### C-08: Conductance beyond the Andreev bound

**Claim (verbatim).** "We also apply an effective contact-size analysis supported by cross-sectional STEM, which, when combined with measurements on devices with nanoscale-wide contacts, strongly argues against non-ballistic contact artifacts.[18, 43]" (Introduction, p. 3)

**Internal evidence.** Fig. 1(k): G(0) ≈ 0.63 S with RN = 276 Ω, so G(0) RN ≈ 174. Fig. 1(j): 0.21 S × 106 Ω ≈ 22. Fig. 5(a,b) colour scales reach G/GN = 43 and 36. The zero-bias resistance, about 1.6 Ω in Fig. 1(k), is far below RN/2 = 138 Ω. The paper does not discuss the Andreev bound; it notes only that the value exceeds a single boundary channel.

**Literature.** Andreev reflection at most doubles the conductance of a normal-metal/superconductor contact [C-006]. Large apparent enhancements arise from critical current in a contact that is not spectroscopic [C-004].

**Alternatives.** A resistance that vanishes at low current (supercurrent through part of the circuit) and reappears above it: fits. Edge modes: a conventional channel count would need about 1.6e4 channels of e²/h; no such count is derived.

**Standard practice.** P-13, P-21.

**Strongest reading.** The RN-based size estimate cannot show the contact is spectroscopic when the zero-bias resistance is two orders of magnitude below the resistance it was computed from.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1(k), 5(a); C-006; C-004
- **Would settle it:** Identify which element carries RN and which the zero-bias resistance, from four-probe measurements across each single contact.
- **Summary:** Zero-bias conductance is 20 to 170 times 1/RN, far beyond the factor of 2 of a spectroscopic N-S contact.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-08
- Registry changes made in this phase: none
