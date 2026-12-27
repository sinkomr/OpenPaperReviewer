# Group D: Mechanism

### D-01: "Hot-carrier super-diffusion driven by an interfacial electron temperature gradient"

**Claim (verbatim).** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism." (Abstract; also p. 6, p. 10)

**Internal evidence.** The evidence offered is three negatives: "barrier suppression, spatial lifetime invariance, and bias immunity" (p. 6). None measures carrier temperature, carrier energy, diffusion coefficient or the spatial spreading of carriers. A current driven by an electron-temperature gradient across a metal–semiconductor junction is the photothermoelectric (PTE) effect; the paper itself labels the fast component "PTE" (Fig. 3e axis, Fig. 4 title and panel c). "Super-diffusion" is a further claim, about transport with an enhanced diffusion coefficient over a length scale, and nothing in the paper measures a length scale or a diffusion coefficient. Fig. 2c,d shows a photocurrent of ≈100 pA, with the same ≈45 ps decay, when the pump is 4 µm inside the Au electrode, where the Fig. 2c caption places the beam on the Au electrode (no TMDC under the spot) and the Gaussian tail of a diffraction-limited spot (≈0.7 µm FWHM by my estimate; the actual spot size is not given) is negligible; the profile is ≈5 µm wide (FWHM). Either a source in the electrode or in the circuit contributes, or the real spot is several µm wide (not stated); neither is explained by a TMDC hot-carrier picture, and a wide spot would also remove the position resolution that C-01 relies on. The excitation is 680 nm (1.82 eV). The Methods call 680 nm "resonant with the A-exciton transition" (p. 12) in the pump–probe paragraph, for the probe on MoS2; if the same holds for the MoS2/Au electrical pump, photoexcited carriers have little excess energy (D-03). For the MoSe2/Ag device the paper says nothing about the energy of the excitation relative to its gap.

**Literature.** [14] could not be located (C-007); [21] resolves to a perovskite thin-film paper under a different title and journal (C-008); [11] is graphene (not opened). [10] (C-005) shows a hot-carrier-assisted PTE at MoS2–metal contacts, a known effect distinct from super-diffusion. [7] (C-003): a ps response in metal–MoS2 detectors is attributed to short recombination.

**Alternatives.** PTE in the contact region without super-diffusion; heating of the Au or Ni electrode with a Seebeck mismatch; circuit R·C; recombination-limited photocurrent; PV from residual band bending. The paper excludes none by measurement.

**Standard practice.** Photon-energy dependence of the amplitude and decay (to vary excess energy), pump-power dependence, gate dependence, and a metal-only control (P-6, P-8, P-26, P-27, P-31).

**Strongest reading.** A zero-bias, bias-independent transient photocurrent of ≈20–50 ps decay is produced at the metal–TMDC contact region and is compatible with a photothermoelectric origin; a contribution from the electrode or circuit is not excluded, and super-diffusion is not tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 6 (three indirect observations), Fig. 2c,d (signal with the pump on Au), p. 12; C-005
- **Would settle it:** a metal-only control and an excitation-energy dependence, with a direct measurement of carrier spreading.
- **Summary:** no measurement of carrier transport or temperature; electrode-side photocurrent and PTE are not excluded; "super-diffusion" is not tested.

### D-02: D_hot ≫ D_cold (citation)

**Check.** The statement is imported from [14, 21]. The paper presents no data for it. [14] could not be found under the cited title (C-007); [21] resolves to a different title and journal, on perovskite thin films, and was not opened (C-008). Whether either says what is attributed cannot be judged; the claim is therefore judged on the paper's own evidence, which is none. An order-of-magnitude enhancement for hot carriers is not inherently implausible, and this verdict does not say it is false.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 6 (no data); C-007; C-008
- **Would settle it:** a correct, opened reference reporting D_hot and D_cold for TMDCs, or a measurement.
- **Summary:** imported by citation; neither cited source could be verified and the paper shows no data.

### D-03: Non-thermalized carrier distribution

**Claim (verbatim).** "Photoexcitation generates an energetic, non-thermalized carrier distribution." (p. 6)

**Internal evidence.** Asserted. The photon energy of the electrical measurement is 1.82 eV (680 nm). The Methods state that the 680 nm probe of the pump–probe experiment on MoS2 is "resonant with the A-exciton transition" (p. 12); the same wavelength is the electrical pump, so for MoS2 devices excitation at the exciton resonance deposits little excess energy per carrier (an inference from the paper's statement, not a statement about the electrical measurement). For the MoSe2/Ag device the A exciton lies at lower energy (general knowledge, not checked in this run), so excess energy would exist there; the paper gives no information. Hot carriers could still arise at the very high excitation: the pulse energy is 12.5 pJ (1 mW at 80 MHz); for a diffraction-limited spot the peak fluence is ≈2 mJ/cm² (my estimate, uncertain by a factor of 2–3 because spot size and power at the sample are not given), i.e. ≈10¹⁵ absorbed photons/cm² per pulse (about 4×10¹⁴ for a monolayer to a few 10¹⁵ for tens of nm, from an assumed 5–60 % absorption), a regime in which Auger and exciton–exciton annihilation heat carriers [C-003 reports Auger-dominated recombination]. No power dependence is shown. Fig. 4a uses a 400 nm pump (3.1 eV), a different excitation.

**Literature.** [7] (C-003) attributes fast recombination to Auger scattering.

**Alternatives.** Carriers heated by Auger recombination rather than by excess photon energy; excitons rather than free carriers.

**Standard practice.** Excitation-energy and fluence dependence (P-26, P-31).

**Strongest reading.** The photoexcitation is near the A-exciton resonance at high pulse energy, and nothing in the paper shows the energy distribution of the carriers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 12
- **Would settle it:** the transient versus pump photon energy and fluence.
- **Summary:** asserted; for MoS2 near-resonant excitation gives little excess energy, and no energy-resolved data are shown for either material.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
