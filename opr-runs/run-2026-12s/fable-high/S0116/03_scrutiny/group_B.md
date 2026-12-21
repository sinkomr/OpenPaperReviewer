# Group B: Valence band, static ARPES and resonant photoemission

### B-01: Valence band crosses the Fermi level

**Check.** Fig. 1c and 1d show valence-band intensity reaching EF near Γ at 25 eV for both polarizations, as expected for a hole-doped crystal, and the cited hydrogenation paper describes its MST crystals as p-type [C-001]. "Strong" is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c, d show the valence band reaching EF, consistent with the known p-type character.

### B-02: Mn 3d flat band at 3.2 eV

**Check.** A non-dispersive band is visible in Fig. 1e and 1f; the EDC peak in Fig. 1g reads 3.3 ± 0.2 eV, and the resonant spectra of Fig. 2a peak at the same energy on the Mn L3 resonance, which identifies it as Mn 3d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The flat band is visible at 3.3 ± 0.2 eV in Fig. 1 and resonates at the Mn L3 edge in Fig. 2.

### B-03: Transfer of spectral weight from 8.5 eV towards EF

**Claim (verbatim).** "With the intake of H+, we observe a transfer of spectral weight from EB =8.5 eV towards the bands next to the Fermi level and at the proximity of the Mn 3d band which appears to be slightly broader." (Sec. III, p. 2; Fig. 1g)

**Internal evidence.** Fig. 1g overlays the momentum-averaged EDCs of one as-grown and one hydrogenated FM measurement. Read from the cropped panel, the hydrogenated curve is higher from 0 to about −3 eV and from −4 to −5.5 eV, and lower from −6 to −12 eV, with the largest deficit near −8.5 eV (1.1 ± 0.05 against 1.3 ± 0.05). The pattern the sentence describes is therefore in the figure. Three things limit it. The normalization of the two curves is not stated, and the sign and size of every difference depend on it; the curves coincide near −6 eV and below −12 eV, which suggests they were scaled to match. The hatched difference trace is drawn about three times larger than the difference between the curves (about −0.6 against −0.2 at −8.5 eV) without a note. And the two maps differ visibly in noise (Fig. 1e against 1f), so they were not acquired under identical conditions. Fig. 4a, a second FM comparison over 0 to −3.3 eV, shows the same sign near EF.

**Literature.** Photoemission intensity is not a direct count of states: it is "modulated by the dipole matrix element" and "weighted strongly towards atomic layers closest to the surface" [C-005]. Comparing intensities between two cleaves therefore needs a stated normalization and a control.

**Alternatives.** (1) Normalization: a different choice of matching point moves weight between regions. (2) A different inelastic background, which rises towards higher binding energy and depends on surface order; the Methods do not say a background was removed from the valence spectra. (3) Cleave-to-cleave or position-to-position variation with a 5 µm beam, including termination and surface quality. (4) Small differences in geometry or polarization purity acting through matrix elements. The paper shows no second cleave, no second position and no as-grown against as-grown comparison, so none of these is excluded.

**Standard practice.** P-22 (normalization and matrix elements), P-6 (control), P-18 (number of samples), P-8 and P-10 (processing stated and robust). The claim needs the normalization and at least one repeat; a hydrogen-released control would be the decisive addition.

**Strongest reading.** Under the paper's unstated normalization, the momentum-averaged valence spectrum of the one hydrogenated FM measurement has relatively more intensity within 3 eV of EF and relatively less between 6 and 12 eV than the one as-grown measurement. That the difference is a transfer, and that hydrogen causes it, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, f, g; Sec. II, p. 2; C-005
- **Would settle it:** the same comparison with the normalization stated, repeated on several cleaves and positions of as-grown and hydrogenated crystals, so that the hydrogen difference can be set against the cleave-to-cleave spread
- **Summary:** Fig. 1g shows a relative change in the EDC shape, but with unstated normalization and one spectrum per condition it is not shown to be a hydrogen-induced transfer.

### B-04: A1 + A2 + A3 = 0 as conservation of spectral weight

**Claim (verbatim).** "The total sum of the areas below the integrated profiles equals zero (A1 + A2 + A3 = 0), indicating the conservation of the total spectral weight in the specific region of the Brillouin zone." (Sec. III, p. 2; Fig. 1g)

**Internal evidence.** No values of A1, A2 and A3 are given, and no uncertainty. From the cropped panel the positive areas (0 to −3 eV and −4 to −5.5 eV) and the negative area (−6 to −12 eV) are of similar size, but they cannot be summed to better than about 30 % by reading. More important, the paper does not say how the two EDCs were normalized. If they were scaled to equal total area over the plotted range, or matched at points chosen to balance them, the sum is zero by construction and carries no information. If they were normalized in some independent way (photon flux and acquisition time), the paper needed to say so.

**Literature.** Even with an independent normalization, equal integrated photoemission intensity is not conservation of the number of states, because each orbital contributes with its own cross-section and matrix element [C-005].

**Alternatives.** A zero sum imposed by normalization; a difference in background that integrates to zero for the matching chosen.

**Standard practice.** P-3 (the areas with uncertainties), P-8 (normalization stated), P-10 (robustness to the matching point), P-22.

**Strongest reading.** The plotted difference trace has positive and negative lobes of comparable area under the normalization used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1g; Sec. III, p. 2; C-005
- **Would settle it:** the normalization procedure, the three areas with uncertainties, and the same sum for a normalization that does not constrain it
- **Summary:** The areas are not quantified and the normalization is unstated, so a zero sum may be imposed by the scaling and does not show conservation.

### B-05: Local modification of charge density around specific sites

**Claim (verbatim).** "This suggests that hydrogenation modifies locally the charge density around specific lattice sites, altering the hybridization between the Mn 3d and the Te/Sb p orbitals." (Sec. III, p. 2)

**Internal evidence.** The inference is drawn from Fig. 1g alone: a change in the shape of a momentum-averaged EDC along one direction, between two measurements. Such a spectrum carries no real-space information, and nothing in it distinguishes a change localized at particular sites from a uniform one. The premises are B-03 and B-04, which are not established as written.

**Literature.** The idea that hydrogen sits near Te and forms Mn–H–Te units comes from ref. [18], which bases it on XPS and DFT [C-001]. The present figure does not test it independently.

**Alternatives.** The ordinary explanations for the EDC difference listed under B-03 (normalization, background, cleave variation), and, if the difference is real, a change of the whole valence band's composition or disorder rather than of specific sites.

**Standard practice.** P-7: an alternative tested by measurement. P-11: an independent line of evidence. Neither is present at this step; the core-level data that are offered later are assessed in Group E.

**Strongest reading.** The EDC difference is not what a rigid shift of the bands would produce. It is compatible with many kinds of change, local ones among them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, B-04
- **Basis:** paper: Fig. 1g; Sec. III, p. 2
- **Would settle it:** a site-resolved probe on both samples: resonant photoemission at the Mn edge and fitted core levels for as-grown and hydrogenated crystals, on several cleaves
- **Summary:** A momentum-averaged EDC difference between two measurements cannot locate a change at specific lattice sites, and its premises are not established.

### B-06: No shift of the valence band with respect to EF

**Claim (verbatim).** "Additionally, upon H+ intake, the valance band remains intact with respect to the Fermi level EF, with no evident shift in the band positions." (Sec. III, p. 2)

**Internal evidence.** In Fig. 1g the Mn 3d peak and the 8.5 eV feature sit at the same energies in the two curves within the reading uncertainty of about 0.1 to 0.2 eV. The comparison is made at 95 eV over a 13 eV window; the high-resolution 25 eV data of Fig. 1c, d are shown for the as-grown sample only. No upper bound on a shift is given. A size estimate: with EF about 0.2 eV below the valence-band maximum, as tunnelling spectra in ref. [10] report [C-003], and one parabolic band, a hole density lower by 10, 20 or 30 % moves EF by 0.2 eV × [1 − (1 − δ)^(2/3)] = 14, 28 or 42 meV. Shifts of that size cannot be seen in Fig. 1e to g. The paper's own trARPES labels show the separation E2 − E1 falling by 20 to 30 meV on hydrogenation (C-06), which is the size and sign such a shift would have.

**Literature.** Ref. [18] reports a reduced hole density after hydrogenation, with the crystal remaining p-type [C-001]; a small shift is therefore what the prior work leads one to expect.

**Alternatives.** A shift of tens of meV hidden by the energy scale and resolution of the comparison.

**Standard practice.** P-3, P-20: a null result needs its detection limit.

**Strongest reading.** No shift larger than roughly 0.1 to 0.2 eV occurs between the two FM measurements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, f, g; Fig. 3 labels; C-003; C-001
- **Would settle it:** high-resolution EDCs near EF (25 eV or the 6.2 eV probe) for as-grown and hydrogenated crystals, with the detection limit for a shift stated
- **Summary:** No shift is visible at the 0.1 to 0.2 eV level, but the tens-of-meV shift expected from a modest change in hole density is not excluded.

### B-07: Bulk hydrogen leaves the chemical potential pinned

**Claim (verbatim).** "In contrast, H+ is distributed into the bulk and thus, no macroscopic field is built up at the surface, keeping the chemical potential pinned, consistent with the absence of any observable shift of the bands in our data." (Sec. III, p. 2)

**Internal evidence.** This is an argument, not a measurement. It explains why there is no surface band bending of the kind alkali adsorbates cause, but that is a different effect from the one at issue. A donor distributed through the bulk changes the bulk carrier density, and with it the position of the chemical potential in the bands, whether or not a surface field exists. The paper names no mechanism that would pin the potential, and its own mechanism (compensation of acceptors, F-02) implies fewer holes.

**Literature.** The two hydrogenation papers the protocol comes from report the opposite of pinning. Ref. [26]: hydrogen "donates electrons to the system and moves Fermi level EF from the bulk valence (BVB) to bulk conduction (BCB) bands" in Bi2Te3 [C-002]. Ref. [18]: "hydrogen intake also reduces carrier (hole) density" in MST [C-001].

**Alternatives.** The absence of a visible shift is explained more simply by a shift too small for Fig. 1 to show (B-06), or by little hydrogen at the probed depth (A-05).

**Standard practice.** P-7: an alternative tested by measurement.

**Strongest reading.** No surface dipole layer of the alkali type is expected for hydrogen in the bulk. That says nothing about the bulk chemical potential.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Sec. III, p. 2; C-002; C-001
- **Would settle it:** Hall data on the measured crystals before and after immersion, with a high-resolution measurement of the band position relative to EF
- **Summary:** Absence of a surface field does not pin a bulk chemical potential, and the cited hydrogenation papers report Fermi-level and carrier-density changes.

### B-08: Mn 3d partial density of states from resonant photoemission

**Check.** Fig. 2a shows the valence spectrum growing strongly as the photon energy crosses the Mn L3 maximum at 640.1 eV (Fig. 2b). On resonance the peaks read −3.3 ± 0.2 eV and −0.6 ± 0.2 eV, with a broad shoulder from about −5 to −10 eV, in line with the stated values. No off-resonance subtraction is shown and an Auger-like contribution to the broad feature is not separated, so the features are qualitative markers of Mn 3d weight.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The resonant spectra show Mn-derived features at about 0.6, 3.3 and 5 to 10 eV, as stated, at a qualitative level.

### B-09: The hydrogen-affected bands are the Mn 3d ones

**Claim (verbatim).** "Coming back to Fig. 1c, it is now clear that the bands affected by hydrogen are the ones related to the Mn 3d states." (Sec. III, p. 3)

**Internal evidence.** The figure meant is Fig. 1g. The regions that change there (0 to −3 eV and −6 to −12 eV) together cover most of the valence band, so an overlap with energies where Fig. 2 shows Mn 3d weight is unavoidable and does not select Mn. The strongest Mn 3d feature, at 3.2 eV, is the one the paper says is "not affected" (B-10). The paper itself states on p. 4 that the valence-band maximum is dominated by Te 5p states partially hybridized with Mn 3d. Resonant spectra are shown for the as-grown sample only, so the Mn-projected weight of the hydrogenated sample was not measured.

**Literature.** None needed beyond the paper's own statement of orbital character, taken from refs. [9, 30, 31].

**Alternatives.** The changed weight is Te 5p or Sb 5p in character, or is background (B-03).

**Standard practice.** P-7, P-11: the direct test is the same resonant measurement on the hydrogenated crystal.

**Strongest reading.** Mn 3d states contribute at energies where the two EDCs differ, as do Te and Sb p states.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 1g; Fig. 2; Sec. III, pp. 3 to 4
- **Would settle it:** resonant photoemission at the Mn L3 edge on the hydrogenated crystal, compared on and off resonance with the as-grown one
- **Summary:** The energy overlap does not single out Mn 3d states, the main Mn 3d peak is said to be unchanged, and no resonant data exist for the hydrogenated sample.

### B-10: The flat band at 3.2 eV is not affected by hydrogen

**Claim (verbatim).** "Interestingly, the localized states forming the flat band at -3.2 eV binding energy are not affected by hydrogen." (Sec. III, p. 3)

**Internal evidence.** In Fig. 1g the two EDCs coincide in position and height at the Mn 3d peak within reading accuracy. Against this, the earlier sentence (B-03) says the same band "appears to be slightly broader" after hydrogenation, and the difference trace has a small negative excursion at the peak energy. The two statements cannot both hold as written.

**Literature.** None needed.

**Alternatives.** The agreement at the peak may partly reflect the normalization, if the curves were matched there or nearby.

**Standard practice.** P-14: the same statement about the same feature throughout.

**Strongest reading.** The position of the Mn 3d peak is the same in the two measurements; whether its width or weight changed is not established either way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; Sec. III, pp. 2 to 3
- **Would settle it:** a fit of the Mn 3d peak position and width in both EDCs with uncertainties
- **Summary:** The peak position is unchanged, but the paper also says the band broadens, so "not affected" holds for position only.

### B-11: Increased spectral weight at V1 and V2 in both samples

**Claim (verbatim).** "For both FM and AFM samples it is evident that hydrogenation results in the increase of spectral weight in the low energy band structure below EF, particularly at the V1 and V2 regions as shown in Figs. 4(a) and (b)." (Sec. III, p. 4; Fig. 4a, b)

**Internal evidence.** Read from Fig. 4a (FM): the curves coincide near −3.0 eV and the hydrogenated one is higher from −2.7 eV to EF (2.05 against 1.85 at V1, 1.0 against 0.8 at V2, each ± 0.05). Read from Fig. 4b (AFM): the curves do not coincide at −3 eV; the hydrogenated one is lower from −2.9 to −2.0 eV (0.75 against 1.05 at −2.5 eV), higher at V1 (1.2 against 1.0) and at V2 (1.2 against 1.03), and the curves cross near −2.0 and −1.1 eV. The photon energy, temperature and normalization are not stated. In the AFM panel the sign of the change depends on where the curves are matched: matched at −2.5 eV the hydrogenated curve would be higher everywhere, matched at V2 lower elsewhere. What is independent of normalization is a change of shape: V1 and V2 gain relative to the region near −2.5 eV in the AFM pair, and V2 gains slightly relative to V1 in the FM pair (0.49 ± 0.03 against 0.43 ± 0.03).

**Literature.** As for B-03 [C-005].

**Alternatives.** Normalization, background and cleave variation, as under B-03; one spectrum per condition.

**Standard practice.** P-8, P-10, P-22.

**Strongest reading.** The shape of the momentum-integrated spectrum within 3 eV of EF differs between the as-grown and hydrogenated measurements of each composition, with relatively more intensity at V1 and V2 in the hydrogenated ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b; Fig. 4 caption
- **Would settle it:** the normalization and acquisition conditions of Fig. 4a, b, and the same curves for repeated cleaves
- **Summary:** A change of spectral shape is visible, but an increase of spectral weight depends on an unstated normalization, most clearly in the AFM panel.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-09 (F-01); B-06 (C-06, F-02)
- Registry changes made in this phase: none
