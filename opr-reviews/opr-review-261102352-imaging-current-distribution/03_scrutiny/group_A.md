# Group A: Devices, instrument and processing

Re-read for this group: p1–2, S1, S2, S5; Figs. 2, 4, S2, S7, S8. Sources opened: C-005 (ref. 26), C-006 (ref. 25), C-007 (ref. 30), C-008 (ref. 29).

### A-01: Direct imaging of local superconductivity and transport current in two MoAu TES designs

**Claim (verbatim).** "Using scanning superconducting quantum interference device (SQUID) microscopy (SSM), we directly image local superconducting properties and transport current in two molybdenum-gold (MoAu) X-ray TES designs." (Abstract)

**Internal evidence.** Shown, not asserted. For each device and bias point the paper gives three simultaneous maps (DR, DC flux, reconstructed |j|; Figs. 2, 4) plus AC-flux maps (Figs. S5, S6), a temperature series (Figs. S9, S10) and a 20 mK data set (Fig. 5). The images are of real, voltage-biased devices: the bias points sit on the measured ITES–Ibias curves (Figs. 1b, 3b), and their %Rn labels can be recomputed from the curves (B-03, D-04). DR panels and their linear-scale versions (Figs. 2a–d vs S3; 4a–d vs S4) are the same data on different colour scales, as stated; panels presented as different bias points differ visibly (P-6).

**Literature.** The same instrument and DR method were used on the same device family in C-005 and on AlMn TESs in C-006; the current reconstruction follows C-007 and C-008. Imaging the transport current inside a biased TES is new relative to these: C-005 says current images under bias "will be presented in a separate manuscript", which this paper appears to be.

**Alternatives.** "Directly image" is fair for the DR and flux; the current density is a regularized reconstruction (A-03), so "directly" applies to the flux data, not to every feature of |j|. Nothing suggests the images are of something other than the devices described.

**Standard practice.** Scan height, pixel size and the probe's influence on the device are not stated (P-19, P-22, P-34). These affect how finely features can be interpreted, not whether imaging was done.

**Strongest reading.** The claim as written: local DR and transport-current maps of two operating MoAu TES designs were obtained.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4, 5, S3–S10

### A-02: DR identifies superconducting regions in biased devices

**Claim (verbatim).** "We measure the local diamagnetic response to identify superconducting regions in devices voltage-biased within the transition" (Abstract)

**Internal evidence.** DR maps at each bias point (Figs. 2a–d, 4a–d) show strong screening where superconductivity is expected (Mo leads at all bias points; whole bilayer at 0 %Rn) and none in the bare Au banks or, at 62 mK, most of the Au fingers. These internal controls behave as expected. S2 states the limitations: δM is not a quantitative superfluid-density map near boundaries, and "the measured signal may be enhanced by adjacent regions with stronger screening". The field coil (radii 3.0–6.0 µm) sets the resolution, so features narrower than a few micrometres, such as the hourglass waist, are at the edge of resolution.

**Literature.** C-005 used the same method on the same device designs as a function of temperature and found agreement with Ginzburg–Landau modelling and with transport ("A finite voltage appears at ∼ 98.5 mK, consistent with the highest temperature identified from the Tcχ map…"). That supports δM as a marker of superconducting regions.

**Alternatives.** (1) Spatial blur: acknowledged; limits fine features, does not invalidate the maps. (2) Probe back-action: the field coil carries 86 µA at 277.7 Hz. If it is a single turn (not stated), the field at its centre is about µ0I/(2r) ≈ 4π×10⁻⁷ × 86×10⁻⁶ / (2 × 4.5×10⁻⁶) ≈ 1.2×10⁻⁵ T, about 12 µT. TES transitions are field-sensitive (C-001: "Our findings have implications on TES magnetic field sensitivity"). Nothing in the paper shows that the TES state, or ITES, is unchanged with the field coil on and off. This is an open question, not a demonstrated problem (P-22). (3) Device temperature under bias differs from the bath; that bears on what the DR changes mean (F-05), not on whether DR marks superconducting regions.

**Standard practice.** A careful imaging study states the probe field and shows the probe does not change the state reported (P-22). That control is missing here. The claim needs only that DR marks superconductivity, which C-005 and the internal controls support. The back-action check would strengthen the in-transition maps, but the claim does not need it to stand.

**Strongest reading.** As written, at the resolution set by the field coil, with an unquantified possibility of probe perturbation in the most field-sensitive bias states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a–d, 4a–d, S2; C-005; C-001

### A-03: Current distribution reconstructed from the Oersted-field flux

**Claim (verbatim).** "…and the Oersted field generated by the transport current to reconstruct the corresponding current distribution." (Abstract)

**Internal evidence.** S5 gives the forward model (Eq. S1), the regularized inversion (Eq. S2) and the regularizer (Eq. S3); the PSF is measured (A-08). Figs. S7 and S8 show measured flux, fitted flux, residuals and jx, jy, |j| for every main-text bias point. Residuals are a modest fraction of the signal (for example ±4 mΦ0 against about −20 to +5 mΦ0 in Fig. S7u, ±0.8 against 0–5 mΦ0 in Fig. S8c) but are structured along the device edges and leads, where the claimed edge currents are. Magnitudes scale with ITES across bias points (C-01). Not stated: scan height, pixel size, regularization strength σ and how it was chosen, and whether the integral of |j| across a lead equals ITES (Q-5, Q-7). At low signal the reconstruction shows current along image borders where there is no device (Fig. S5g, S5h top edge), which indicates edge artifacts at low signal-to-noise; the paper notes Fig. S5h is "mostly noise".

**Literature.** The method is that of C-007 (same group), which treats the current as 2D because "The sample thickness is more than an order of magnitude smaller than both the SQUID pickup loop radius and scan height." Here the TES bilayer is about 0.55 µm thick against a pickup loop radius of 0.75–1.6 µm, so that condition is not clearly met. The paper itself flags thickness as a limit for its 2D London model (S7) but not for the reconstruction. C-008 notes "A challenging aspect of imposing a prior is choosing the optimal strength", which is why σ matters.

**Alternatives.** Regularization can smooth narrow features or create ringing next to sharp edges. Edge concentrations (C-03) are broad and strong enough to show directly in the raw flux (Fig. 2e), so they are not processing artifacts. Finer features (hourglass waist, the "indentation" in Fig. 5) are more exposed to σ and PSF choices.

**Standard practice.** T-MAGNETIC-IMAGING §3 and C-PROCESSING §3 ask for stated assumptions, regularization and a check of the reconstruction (P-14, P-21). Residuals are a partial check; current-conservation (∫j across a lead = ITES) and a σ scan would complete it. Raw flux images are shown (P-13 complies).

**Strongest reading.** Current distributions are reconstructed by an established, documented method with residuals shown; coarse features are robust; fine features and absolute magnitudes carry unquantified uncertainty from σ, scan height and the 2D assumption.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S5, Figs. S7, S8; C-007; C-008

### A-04: Images map time-averaged current and DR

**Check.** S2 states a lock-in time constant of 0.3 s per pixel, far longer than TES thermal and electrical time constants, so each pixel is a time average. The statement is a description of the measurement and is consistent with S2 and C-006.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Device fabrication: 46 nm Mo, 507 nm Au

**Check.** Layer thicknesses are stated consistently in the main text and S1, cite the fabrication process of ref. 27, and match the device description in C-005 ("A 46 nm Mo bottom layer forms the superconducting leads with TcL ∼ 0.9 K, while a 507 nm Au top layer…").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Square bilayer transport Tc ∼ 98.5 mK

**Claim (verbatim).** "The bilayer has a transport transition temperature Tc ∼ 98.5 mK." (p2)

**Internal evidence.** No R(T) curve, bias current or Tc criterion is given in this paper (P-24). The value is consistent with Fig. S9: at 95.6 mK the DR is confined to the leads and the bilayer next to them, while at 90.6 mK it connects across the device.

**Literature.** C-005 reports, for what appears to be the same 50 µm device, "A finite voltage appears at ∼ 98.5 mK".

**Alternatives.** Tc of a TES depends on measurement current (C-001); the value applies to the low current used in C-005.

**Standard practice.** A Tc should come with its criterion and current. That information is in C-005, not here. It is a routine value.

**Strongest reading.** As written, with the criterion supplied by C-005.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; paper: Fig. S9

### A-07: Intrinsic bilayer Tc0 ∼ 92.8 mK

**Claim (verbatim).** See registry. (S1)

**Internal evidence.** No data in this paper; cited to ref. 26.

**Literature.** C-005: "We determine that Tc0 ∼ 92.8 mK is the intrinsic critical temperature of the bilayer by measuring the temperature dependent DR on a large area on the same chip".

**Alternatives.** A DR-onset criterion depends on the noise floor; C-005 describes a threshold criterion.

**Standard practice.** Value, method and chip agree with the cited source.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005

### A-08: PSF extracted from a vortex image

**Claim (verbatim).** See registry. (S2)

**Internal evidence.** Fig. S2b shows a teardrop-shaped vortex image, and the shape is explained by the partly unshielded leads to the pickup loop. The multi-Gaussian fit and its residual are not shown. The sample is described as a "2 mm thick superconducting sample" in the caption and a "2 mm thick superconducting film" in the text (Q-10). Whether 2 mm is meant is unclear; a vortex in a thick sample differs from one in a film (Pearl vortex), and modelling the PSF needs the right stray-field model.

**Literature.** C-007 extracts its PSF "from images of superconducting vortices acquired using a nominally identical SQUID", the same practice.

**Alternatives.** An error in the vortex field model would mis-scale the PSF and propagate into |j| magnitudes, not into the qualitative distributions.

**Standard practice.** Practice matches C-007. Showing the fit and fixing the thickness wording would complete it.

**Strongest reading.** As written; the sample-description inconsistency is cosmetic unless the thickness entered the vortex-field model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2b, S2 text; C-007

### A-09: DC-flux background is small

**Claim (verbatim).** See registry. (p2)

**Internal evidence.** No zero-current image, background magnitude or subtraction step is shown. S4 notes that DC-flux images may contain "small background magnetic field gradients", which lock-in detection of the AC flux removes. Fig. S8 DC-flux colour scales start near zero away from the device, which does not test the statement, because the background could be spatially uniform or a gradient.

**Literature.** None cited.

**Alternatives.** A background gradient comparable to the weakest signals (|ΦDC| of a few mΦ0 at 40–68 %Rn, Figs. 4g–h) would distort the reconstruction at those bias points, mostly far from the leads.

**Standard practice.** C-CONTROLS §1 and T-LOW-NOISE §2 call for the signal with the stimulus off (P-7). Here that is a zero-bias DC-flux image at the same height and temperature.

**Strongest reading.** The background is said to be small. Its size relative to the weakest DC images is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p2 col 2; S4
- **Would settle it:** a zero-current DC-flux image of each device, on the same colour scale as Figs. 2h and 4h, or the background's magnitude.

## Group A summary

- Verdicts: 8 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-08
- Registry changes made in this phase: none
