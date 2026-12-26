# Group B: Polarization-dependent XAS

### B-01: Polarization geometry

**Check.** At a grazing incidence angle theta = 15 deg, the sigma field lies entirely in the ab plane, and the pi field makes an angle of 15 deg with the surface normal, so the c-axis component carries cos^2(15 deg) = 93% of the pi intensity and the in-plane component about 7% (my calculation from the stated geometry, S2-S3). "Dominant c-axis component" is correct; the in-plane admixture in pi light is small but nonzero and is not mentioned (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated geometry gives sigma purely in-plane and pi about 93% along c.

### B-02: O K pre-edge shift of about 0.2 eV

**Check.** In Fig. 2b (read at 400 dpi) the pi pre-edge peak is at about 529.43 eV and the sigma peak at about 529.67 eV (+/- 0.05 eV each), a shift of about 0.24 eV; the same shift is seen in TEY and TFY in Fig. S2c,f (the line shape also differs: sigma is sharper). Agreement with "approximately 0.2 eV" within the reading uncertainty. The shift is a relative energy between two polarization settings; no check of the energy scale between the two settings is described (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The pre-edge peak shift read from Fig. 2b is about 0.24 +/- 0.07 eV, in both detection channels.

### B-03: Ni L3 shift of about 0.2 eV

**Claim (verbatim).** "The Ni L3 edge shows a corresponding energy shift, with two broad spectral components more clearly resolved for π polarization and displaced together by approximately 0.2 eV to lower energy." (p. 3)

**Check.** In Fig. 2a (read at 400 dpi) the pi Ni L3 main peak is at about 856.0 eV and the sigma main peak at about 856.3 eV (+/- 0.05 eV each): a peak shift of about 0.3 eV, against "approximately 0.2 eV" in the text; the leading edge is shifted by about 0.2 eV. The same main-peak shift appears in TEY and TFY (Fig. S2a,d). The numerical statement is a rounding of a 0.2-0.3 eV shift (a cosmetic imprecision, listed in the synthesis). The sentence also says that the two broad components are "displaced together". In Fig. 2a and Fig. S2a,d (enlarged to 400-500 dpi) only the main peak and its leading edge move; the second component, the shoulder near 857 eV, and the whole high-energy side coincide for sigma and pi (in Fig. S2d the pi shoulder is, if anything, slightly sharper and not at lower energy). So the shift of the main peak is shown, and a rigid displacement of both components is not. Phase 7 correction: this claim was first judged Supported on the peak shift alone. The Ni L2 edge shows no visible shift (Fig. S2b,e), which the paper describes as "less anisotropic".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. S2a,d
- **Would settle it:** a fit of the Ni L3 line shape for both polarizations with energies and widths of the two components tabulated.
- **Summary:** The main Ni L3 peak shifts by 0.2-0.3 eV in TEY and TFY; the second component does not shift with it.

### B-04: Common anisotropy of the hybridized Ni-O states

**Claim (verbatim).** "The similar polarization-dependent shifts at both the Ni L3 and O K edges indicate a common anisotropy of the hybridized Ni–O states" (p. 3)

**Internal evidence.** B-02 and B-03: shifts of the same sign and similar size (0.2-0.3 eV) at two edges 330 eV apart, in two detection channels. No calculation of the polarized spectra is shown.

**Literature.** Ref. 31 [C-001] reports that La4Ni3O10 has "relatively small difference in intensity between the two incident x-ray polarizations" and weak orbital polarization, which is a statement about intensities, not energies.

**Alternatives.** (i) An energy offset between the sigma and pi settings of the monochromator and undulator that is the same at both edges: not excluded by an independent reference in the paper, but weakened by the absence of a visible shift at the Ni L2 edge in the same data set (Fig. S2b,e), though the L2 line is broad, and by the coincidence of the shoulder and the high-energy side of the L3 edge for the two settings (B-03), which a rigid offset would also have shifted. (ii) Saturation or self-absorption in TFY at grazing incidence: TEY and TFY agree, so unlikely to be the cause (see Achkar et al. [C-011] on FY saturation). (iii) A crystal-field energy difference between unoccupied x2-y2- and 3z2-r2-derived states, which is what a "common anisotropy of the hybridized Ni–O states" means and is not an alternative to the claim.

**Standard practice.** A same-day check of the energy scale for the two polarization settings (e.g., a reference foil or a core-level edge) is the usual safeguard for shifts of this size (P-23, P-24); it is not described.

**Strongest reading.** The unoccupied Ni-O states excited by E parallel to c lie 0.2-0.3 eV below those excited by E perpendicular to c at both edges (the Ni L3 main peak and the O K pre-edge), in both detection channels, with the Ni L2 edge showing no such shift; the interpretation as a common anisotropy is reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. S2; C-011
- **Summary:** Same-sign shifts at two edges and in two detection channels, with no shift at L2; no explicit energy-scale check between settings is described.

### B-05: Broader pi profiles and interlayer-hybridized molecular orbitals

**Claim (verbatim).** "the slightly broader π-polarized profiles are consistent with interlayer-hybridized molecular orbitals involving innerapical O 2pz hopping" (p. 3)

**Internal evidence.** Fig. 2 shows broader pi lines at both edges (a broader low-energy side at O K, an extended shoulder at Ni L3); widths are not quantified. No calculation accompanies it.

**Literature.** Refs. 13 and 31 describe the molecular-orbital picture in calculation; I did not open Ref. 13 (a DFT paper) [C-015, unverified]. The picture predicts that several bonding, nonbonding and antibonding states contribute; broader pi lines are expected under it, as they are under any picture with more than one pi-accessible final state.

**Alternatives.** Different crystal-field-split final states for pi (x2-y2 and 3z2-r2 hole states with different energies and widths), lifetime differences, TFY distortion, and polarization-dependent normalization. The paper excludes none.

**Standard practice.** A polarization-resolved calculation (DFT plus multiplet) of the XAS lineshape would show whether the molecular-orbital picture reproduces the difference (P-7, P-17).

**Strongest reading.** The pi profiles are slightly broader; this is not inconsistent with the molecular-orbital picture but does not discriminate it from simpler explanations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2, p. 3
- **Would settle it:** polarization-resolved XAS calculated from the trilayer molecular-orbital electronic structure, compared with the measured widths.
- **Summary:** The broadening is seen but is equally consistent with simpler explanations; the molecular-orbital attribution is not tested.

### B-06: Polarization dependence resolves distinct planar and out-of-plane Ni-O hybridization channels

**Claim (verbatim).** "polarization-dependent measurements at the Ni L- and O K-edges resolve distinct planar and out-of-plane Ni–O hybridization channels" (Abstract; also "directly distinguishes", p. 3)

**Internal evidence.** The sigma and pi XAS differ at both edges: peak shifts of 0.2-0.3 eV (B-02, B-03), line-shape differences (Fig. 2, S2), a larger dd response for pi (C-02), and a charge-transfer redistribution at the O K edge (C-06). The O K pre-edge is by construction the ligand-hole (O 2p-Ni 3d hybridized) states, so a sigma/pi difference there is a difference between in-plane (2px,y) and out-of-plane (2pz) oxygen-hole states. TEY and TFY agree (Fig. S2). The effect is modest in size: shifts of 0.2-0.3 eV against line widths of about 1.5 eV, and a pi/sigma peak-height ratio of about 1.1 at Ni L3 (Fig. 2a).

**Literature.** The assignment of sigma/pi O K pre-edge and Ni L-edge dichroism to in-plane and apical orbital character is standard in nickelates (Refs. 5, 6, 30, 31, cited). Ref. 31 [C-001] finds weak linear dichroism in La4Ni3O10 and states that holes are distributed across both eg orbitals; the present paper's modest differences agree with that.

**Alternatives.** An instrumental offset between polarization settings (B-04; weakened by the Ni L2 result), saturation (excluded by TEY/TFY agreement), and the interpretation of "hybridization" strength, which the paper does not quantify. The claim is that the channels are distinguished spectroscopically, not that their hybridization strength is measured. B-03 is judged Partially Supported only for the "displaced together" detail (the main peak shifts, the shoulder does not); the shifts at O K and of the Ni L3 main peak, the dd and charge-transfer differences, and the L2 null result carry B-06.

**Standard practice.** Polarization-dependent XAS of a single crystal at fixed grazing incidence, in two detection channels with both edges, is the standard way to do this; what is missing is an explicit energy-scale check between settings and a calculation (P-23, P-7).

**Strongest reading.** Sigma and pi spectra at the Ni L3 and O K edges differ in energy and line shape in a way that identifies in-plane and out-of-plane unoccupied Ni-O states as spectroscopically distinct; the strength of the hybridization in each channel is not quantified. This is the claim as worded (the polarization dependence "directly distinguishes" the channels; the abstract says the measurements "resolve" them).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 3, Fig. S2, S3; C-001
- **Summary:** Spectra for E parallel and perpendicular to c differ at two edges in two channels, as expected for distinct in-plane and apical hybridization channels.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06 (E-07)
- Registry changes made in this phase: none
