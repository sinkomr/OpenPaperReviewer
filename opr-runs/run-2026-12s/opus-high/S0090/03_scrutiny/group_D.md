# Group D: Vertical device and zero-bias photocurrent

Passages re-read: Sec. II.D (p. 2), Sec. III.C first paragraph (p. 4), Sec. III.D (pp. 5–6), Fig. 1c (p. 3), Fig. 3 (p. 6, panels cropped at 300 dpi), App. 3 and Figs. A4, A6 (pp. 8, 10, 11).

Fig. 3d was traced pixel by pixel (±0.15 pA): θ = 0°: 1.0, 2.0, 3.5, 5.7 and 7.5 pA at 10, 25, 50, 100 and 160 W/cm². θ = 90°: −0.26, −0.40, −0.92, −1.95 and −2.6 pA at the same powers.

### D-01: Polarization extinction ratio 9000:1

**Check.** Calculation: 5.83×10⁻⁴ W / 6.48×10⁻⁸ W = 9.0×10³ (Fig. A6; App. 3, p. 8). The stated ratio follows from the stated powers. It describes the polarizer/waveplate chain at the power meter after the objective, which is the relevant place.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. 3, p. 8; Fig. A6, p. 11
- **Summary:** 9000:1 recomputes from the stated maximum and extinction powers.

### D-02: Asymmetric Schottky junctions, asymmetry from contact area

**Check.** Fig. 1c (right; cited in the text as "Figure 1d", a panel that does not exist) shows a strongly asymmetric, hysteretic I–V: ≈400–550 nA near +5 V against ≈ −150 nA near −5 V. Asymmetric junctions are shown. The attribution to contact area is untested. Different barrier heights at the top and bottom interfaces, from different graphite thickness, interface quality or the order of transfer, would give the same asymmetry. They would also give a net built-in field across the flake at zero bias, which matters for D-06 (P-8, P-18).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c right, p. 3; Sec. III.C, p. 4
- **Would settle it:** temperature-dependent I–V giving the two barrier heights, or devices with matched contact areas.
- **Summary:** I–V asymmetry is shown; the contact-area explanation is untested against unequal barrier heights.

### D-03: Vertical devices give zero-bias photocurrent

**Claim (verbatim).** "Vertical graphite/CuScP2S6/graphite devices exhibit zero-bias photocurrent" (Abstract)

**Internal evidence.** Fig. 3a (lamp), 3b and 3d (405 nm laser) all show a zero-bias photocurrent. The currents are small. Calculation: PR × lamp power is ≈0.6 pA at 3.21 eV (6.6 nA/W × ≈88 µW, Fig. A4) and ≈0.4 pA at 3.88 eV; Fig. 3d reaches 7.5 pA. The photocurrent in Fig. 3d starts from zero at zero power and changes sign with polarization, so it is light-induced and not a fixed offset. Only one vertical device is reported, although the abstract says "devices" (P-20). How the dark current or source offset at 0 V was handled is not stated (P-23).

**Literature.** Not needed for the observation.

**Alternatives.** An instrumental offset cannot change sign with polarization at fixed power. Fig. 3d excludes it as the whole signal.

**Standard practice.** Replication on more than one device is normal for a device claim. Its absence is a note here (P-20).

**Strongest reading.** One vertical device gives a light-induced zero-bias current of ≈0.2–8 pA.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b, 3d, p. 6
- **Summary:** A light-induced zero-bias current is shown in one vertical device, at the pA level.

### D-04: Polarity controlled by photon energy

**Claim (verbatim).** "zero-bias photocurrent with a polarity controlled by both photon energy…" (Abstract)

**Internal evidence.** Fig. 3a: positive PR up to 6.6 nA/W at 3.21 eV, a zero crossing at 3.41 eV (my reading 3.40 ± 0.02 eV), then negative PR of −4 to −6 nA/W from 3.6 to 4.4 eV. The negative excursion is several times the ≈±1 nA/W scatter at low energy, so the sign change is real in the processed spectrum. One caveat: the steep fall to −9 nA/W above 4.4 eV comes where the lamp power falls steeply toward 248 nm (Fig. A4), and there a small constant offset divided by the power would grow. The crossing at 3.41 eV lies near the lamp maximum and is not explained that way. Raw currents are not shown (P-10, P-25).

**Literature.** See D-08.

**Alternatives.** Whether the sign change is intrinsic is taken up in D-06. As an observation, it stands.

**Standard practice.** P-10 (raw current beside PR).

**Strongest reading.** The zero-bias photocurrent of this device changes sign near 3.4 eV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 6
- **Summary:** The spectrum shows a clear sign reversal at ≈3.4 eV, well beyond the scatter.

### D-05: Polarity controlled by in-plane polarization

**Claim (verbatim).** "zero-bias photocurrent with a polarity controlled by… optical polarization orientation within the ab-plane" (Abstract)

**Internal evidence.** Fig. 3b: PR at 405 nm swings from ≈3.5 to ≈ −1 nA/W with a 180° period, negative over roughly 60–130° and 240–310°. Fig. 3d is independent confirmation: at θ = 90° the current is negative at every power (−0.26 to −2.6 pA), at θ = 0° positive (1.0 to 7.5 pA). The polarizer chain has 9000:1 extinction (D-01). Power at the sample against θ is not reported (P-5), but that cannot change the sign.

**Literature.** Polarization-dependent photocurrent is ordinary in anisotropic crystals [C-006].

**Alternatives.** Beam walk-off when the λ/2 plate rotates would modulate the magnitude, not the sign, unless it moved the spot between regions of opposite polarity. No photocurrent map is shown to exclude that (P-26).

**Standard practice.** P-21: a sine fit with stated parameters and uncertainties.

**Strongest reading.** At 405 nm the sign of the zero-bias current depends on in-plane polarization, reproducibly across two measurements.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3d, p. 6
- **Summary:** Two independent measurements show opposite signs at θ = 0° and 90°.

### D-06: Comparable magnitudes make a Schottky origin hard to explain

**Claim (verbatim).** "The magnitude of the positive PR peak centered at 3.21 eV, 6.6 nA/W, is comparable to the negative PR peak centered at 3.88 eV, -5.7 nA/W, making the observed sign change difficult to explain when solely accounting for possible photocurrent contributions originating from the Schottky contact regions." (Sec. III.D, p. 6)

**Internal evidence.** This is an argument, not a measurement. The paper's own schematic (Fig. 1c centre) shows two Schottky photocurrents in opposite directions at the top and bottom graphite interfaces. The zero-bias current is their difference plus any bulk term, and the conclusions call the contacts "back-to-back Schottky contacts" (p. 7). In such a stack the balance between the two junctions depends on where light is absorbed. Weakly absorbed light reaches both depletion regions. Strongly absorbed light is absorbed mainly near the illuminated (top) junction. The sign change at 3.41 eV coincides with the onset of IB1 (3.35–3.40 eV, Table I), the strongest absorption feature in ΔR/R and PR (Fig. 1a). There the penetration depth should drop sharply relative to the 90 nm thickness, which is what the junction-balance picture needs to flip the sign. Comparable magnitudes on either side are what two junctions of similar strength would give, so the stated argument does not discriminate. (Quantitative test: not possible from the paper, which gives no absorption coefficient; the conclusion is sensitive to α(E) near 3.4 eV.)

**Literature.** In the works the paper cites for its power-law argument, extrinsic Schottky and photothermoelectric photocurrents were excluded with spatial photocurrent maps and structures of opposite symmetry. Liang et al.: "The peak/valley features cannot be attributed to extrinsic photocurrents arising from photo-thermoelectric effect or built-in electric fields in Schottky junctions" [C-005], shown by mapping. Zhou et al. found photocurrents near the electrodes "attributed to extrinsic photovoltaic effect, such as built-in Schottky junction" and used opposite-polarity grain boundaries [C-006].

**Alternatives.** Opposing Schottky junctions with absorption-depth-dependent balance; photothermoelectric current at the graphite contacts. Neither is tested.

**Standard practice.** P-6, P-8, P-26: a scanning photocurrent map over the overlap and the contacts; a device with the stack inverted, or with the two interfaces made identical; a thickness series. None is reported.

**Strongest reading.** The sign change is observed. Whether it comes from the bulk or from the junctions is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c centre, p. 3; Fig. 3a, p. 6; Table I, p. 4; Sec. IV, p. 7; C-005; C-006
- **Would settle it:** a scanning photocurrent map at energies on either side of 3.41 eV, plus a device with the stack inverted.
- **Summary:** Opposing Schottky junctions whose balance shifts with absorption depth would also flip sign at the IB1 absorption onset.

### D-07: Sign change from a reversal of the sign of Δχcv

**Check.** Ref. [5], which the paper cites for the shift-vector expression, states of its two terms: "Although each of the individual terms in equation (8) depends on the arbitrary gauge of the wavefunctions, their sum is gauge-independent and is a well-defined physical quantity" [C-003]. The sign of Δχcv alone is therefore not defined, and a sign change of the shift current must be stated for the whole shift vector, weighted by the transition strength. The paper gives no calculation. Restated as "a sign change of the shift-current response with photon energy", the point is ordinary and the conclusions are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.D, pp. 5–6; Sec. I, p. 1; C-003
- **Would settle it:** a calculated shift-current spectrum σ(ω) for CuScP2S6.
- **Summary:** Ref. [5] states the Berry-connection term alone is gauge dependent, so its sign reversal is not a physical explanation.

### D-08: Wavelength-dependent sign changes reported in other BPVE materials [34–36]

**Check.** Ref. [34] (Cook et al.), opened in full, models shift-current responsivity spectra. The sign change it describes explicitly is with a structural parameter: "sign change is also observed. The dependence on x0 dramatically illustrates the fact that the shift current depends not only on the band structure but also on the wavefunctions." [C-004]. Its frequency-dependent spectra (Fig. 2) show components that differ in shape, but the text does not describe a sign change with photon energy. Refs. [35] and [36] were reached only at the record level, so they are unverified. The general point, that shift-current tensor components can change sign with photon energy, is plausible and widely reported. Of the cited sources, only one was checked, and it supports it only in part.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** a pinpoint citation of a measured photon-energy sign reversal in a cited source.
- **Summary:** The one cited source opened shows sign changes with a structural parameter, not clearly with photon energy.

### D-09: 180° period mirrors SHG two-fold symmetry

**Check.** The sine fit with a 180° period follows the data well (Fig. 3b), but fit parameters and uncertainties are not given (P-21). Any response that is quadratic in the optical field has a 180° period in polarization angle: linear absorption and linear dichroism as well as shift current. So the period alone does not tie the photocurrent to the SHG symmetry or to a bulk second-order process (P-27). The SHG sources [3, 4] could not be opened [C-008, C-009].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, p. 6; C-008; C-009
- **Would settle it:** the angular dependence compared, at the same crystal orientation, with SHG and with linear dichroism measured on this flake.
- **Summary:** The 180° period is shown but is generic to any field-quadratic response, so it does not link to SHG.

### D-10: Sign change consistent with a polarization-tunable ∇kφ component

**Check.** As in D-07, Ref. [5] states that the phase-derivative and Berry-connection terms are each gauge dependent [C-003], so assigning the polarization dependence to the ∇kφ term alone has no gauge-invariant meaning. In shift-current theory, the polarization dependence of the out-of-plane current comes from the tensor components σ^z_xx, σ^z_yy and σ^z_xy (J_z ∝ σ^z_xx cos²θ + σ^z_yy sin²θ + σ^z_xy sin 2θ), each with its own full shift vector. A sign change with θ needs components of opposite sign. Polarization-dependent absorption with two opposing junctions (D-06) is an untested alternative (P-27).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.D, p. 6; C-003
- **Would settle it:** a fit of Fig. 3b to the tensor form with the in-plane crystal axes identified.
- **Summary:** Ref. [5] makes the ∇kφ term alone gauge dependent; polarization dependence belongs to tensor components.

### D-11: Larger PR at 0/180° means an enhanced out-of-plane R

**Check.** The PR at θ = 90° is plotted negative (≈ −0.5 to −1 nA/W, Fig. 3b), so "0.7 nA/W" is a magnitude of opposite sign. The shift current is the product of absorption and the shift vector, so a larger response at one polarization can come from larger absorption (dichroism) at the same R. Absorption against θ is not measured. The "180° orientation" is the same as 0° for a 180°-periodic response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Fig. 3b, p. 6
- **Would settle it:** polarization-resolved absorption or reflectance at 405 nm on the same flake.
- **Summary:** Larger PR at 0° may reflect larger absorption; dichroism is not measured, so R is not isolated.

### D-12: Linear to square-root power dependence

**Claim (verbatim).** "A transition from linear power dependence (I ∝ P) to square-root power dependence I ∝ P1/2 is observed and fit analytically." (Sec. III.D, p. 6; abstract)

**Internal evidence.** Fig. 3d is on linear axes over 0–165 W/cm², about one decade above the lowest power with a readable signal. The fitted function and its parameters are not given (P-2, P-9). Calculation from my trace, local exponents d ln I/d ln P: θ = 0°: 0.76 (10–25 W/cm²), 0.80 (25–50), 0.69 (50–100), 0.59 (100–160). θ = 90°: ≈1.1–1.2 (25–100), 0.58 (100–160). The low-power 90° values (0.26–0.40 pA) are uncertain by ≈±40%. So the response is sublinear and becomes more so at high power, ending near P^0.6. A clean linear regime is not evident for θ = 0°, and an exponent of 0.5 is not reached within the range shown. The authors could reply that a crossover function such as I ∝ P/(1 + P/P₀)^½ approaches ½ only asymptotically. With P₀ ≈ 35 W/cm² it gives local exponents of 0.84, 0.75, 0.67 and 0.61 over the four ranges above, close to the 0° trace. So the data are consistent with such a crossover. But over one decade on linear axes they do not single it out from other saturating forms, and the fitted function is not given.

**Literature.** Refs. [38] and [41] report a "transition from linear to square-root dependence" and plot it with guide lines [C-005, C-006].

**Alternatives.** Any saturating response (bimolecular recombination, series-resistance limiting, heating) gives a continuously falling exponent, so the two-regime description is one fit among several.

**Standard practice.** A log–log plot with the fitted exponents, their uncertainties and the crossover power is the usual way to state a power law (P-3).

**Strongest reading.** The zero-bias photocurrent is sublinear in power, with the local exponent falling from ≈0.8 (0°) or ≈1 (90°) to ≈0.6 at the highest power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 6; C-005; C-006
- **Would settle it:** Fig. 3d on log–log axes over two or more decades, with fitted exponents and crossover powers.
- **Summary:** Sublinear dependence is shown, but over one decade on linear axes the exponent reaches ≈0.6, not a clean linear-to-½ law.

### D-13: P^1/2 from quadratic recombination limiting shift-current generation [38, 40–43]

**Check.** Liang et al. say the transition "agrees well with the 'shift current' model for BPVE" [C-005], and Zhou et al. that it "is consistent with the prediction of theoretical shift current model" [C-006]. Neither passage, as read, gives the quadratic-recombination mechanism the paper states. Ref. [40], the closest analogue, was reached at the abstract in Phase 7: "The shift current origin was confirmed by an analysis of the excitation power dependence" [C-010]. That abstract also reports electrical (ferroelectric) control of the current, a symmetry test that this paper lacks, and it does not state the recombination mechanism. Ref. [5], the paper's own theory source, states that the shift-current response "can be shown to be proportional to light intensity" [C-003]. Sublinearity must therefore come from processes beyond the ballistic shift itself. Bimolecular recombination limiting a carrier-density-dependent current is the textbook source of I ∝ P^1/2 in photoconductors, so the same law is expected for drift photocurrents too. The citations support that such transitions are reported; they do not show that the law is specific to shift currents.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-005; C-006; C-010
- **Would settle it:** a pinpoint citation deriving P^1/2 for a recombination-limited shift current, distinct from drift photocurrent.
- **Summary:** Cited works report the transition and call it consistent with shift current, but not via the stated recombination mechanism.

### D-14: θ = 0° becomes sublinear at lower power

**Check.** The paper gives no crossover powers. My trace (block header) shows θ = 0° already sublinear at 10–50 W/cm² (exponent ≈0.8), while θ = 90° is near-linear up to ≈100 W/cm² (≈1.1). The ratio I(0°)/|I(90°)| falls from ≈4–5 below 50 W/cm² to ≈2.8 above 100 W/cm². The qualitative statement holds within the reading uncertainty, which is large for the small 90° currents at low power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 6
- **Summary:** Traced exponents show θ = 0° sublinear from low power while θ = 90° stays near-linear to ≈100 W/cm².

### D-15: The earlier crossover reflects the enhanced BPVE at θ = 0°

**Check.** In the recombination-limited picture the paper invokes (D-13), the crossover is set by the photocarrier density, which depends on the absorbed photon flux, not on the shift vector. An earlier crossover at θ = 0° at the same incident power therefore points to larger absorption at θ = 0° (linear dichroism). That supports the alternative in D-06 and D-11 as much as an "enhanced BPVE response". Neither absorption against θ nor a model is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D, p. 6; Fig. 3d, p. 6
- **Would settle it:** polarization-resolved absorption at 405 nm, to compare crossover powers at equal absorbed flux.
- **Summary:** The crossover tracks absorbed carrier density, so an earlier one signals dichroism, not a larger shift vector.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-06, D-12 (E-01, E-02, E-03, E-05)
- Registry changes made in this phase: none
