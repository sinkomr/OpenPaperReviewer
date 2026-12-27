# Group C: Domains and scanning NV magnetometry

### C-01: PFM shows 71° stripe domains

**Check.** Fig. 2a is a lateral PFM image with alternating bright/dark stripes and arrow overlays (no scale bar, no phase/amplitude scale). Stripe domain patterns of this kind are typical of BFO on DyScO3 (110) (field knowledge, not opened here). The 71° character is assigned from the in-plane projections drawn, not measured from the image.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows stripe domains typical of 71° walls in BFO/DSO(110); no scale bar or angle measurement, so the angles are assigned.

### C-02: SNVM "directly visualizing the magnetic moment distribution and rotation behavior"

**Claim (verbatim).** "The NV center magnetic imaging results in Fig. 2b demonstrates stray field mapping of a part of BFO region in Fig. 1a, directly visualizing the magnetic moment distribution and rotation behavior within individual 71◦ ferroelectric domains." (p. 3)

**Internal evidence.** Figs. 2b and 3a are scalar maps, pixel ≈ 13 nm (from the 100 nm bar), values 0.80-0.95. Diagonal stripe-like modulations with different orientations are visible by eye in the two domains, in line with q ∥ <110> and <11̄0>. But: (i) the cycloid wavelength is not stated or extracted; with λ ≈ 63 nm (my conversion from the paper's q) and NV stand-off d = 47.7 ± 1.3 nm, a harmonic of period λ is attenuated by exp(−2πd/λ) ≈ 0.9 % at the NV (0.8-1.0 % for λ = 62-64 nm and d = 46-49 nm; a longer period in a strained film, [27] abstract, C-009, would give somewhat more, e.g. ≈ 2 % at 75 nm; derivation), and the paper gives no field amplitude, noise or acquisition parameters (P-27); (ii) the colour bar of Fig. 2b is "Stray field (Gauss)" over 0.8-0.95, while the identical-looking colour bar of Fig. 3a is a dimensionless "Iso-B signal" 0.8-0.95, so the units are inconsistent (P-16, P-18); (iii) a scalar map with one NV axis does not show the sense of rotation of the moments; the arrows for σ⊥ and q are drawn, not measured; (iv) the cross-reference "Fig. 1a" should be Fig. 2a.

**Alternatives.** Contrast could also reflect domain-wall, surface or tip effects; no control (a non-cycloidal film, a second NV axis) is shown.

**Strongest reading.** Iso-B maps of two 71° domains show orientation-dependent stripe-like modulation consistent with the expected cycloid propagation directions. The wavelength, the amplitude and the sense of rotation are not extracted.

**Defence check (Phase 7).** The authors can reply that the NV map is used for stripe contrast and q direction, and that the σ⊥ and handedness arrows come "based on the symmetry analysis of Fig. 1a" (p. 3) and from the DMI locking, not from the map; that NV imaging resolves the BFO cycloid in real space is reported in [26] (abstract opened, C-008). That is correct, and it means the paper's conclusions do not rest on the map showing the sense of rotation; the sentence "directly visualizing ... rotation behavior" is an overstatement of what the image shows, to be reworded. The handedness consequence is judged in C-03 and C-04, which keep their ratings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3a, Methods p. 12, p. 3
- **Would settle it:** a quantitative analysis of the maps (Fourier transform, line cuts with wavelength and amplitude, noise estimate) and a measurement that distinguishes handedness (e.g. a second NV orientation or a reconstruction of the moment direction).
- **Summary:** The maps show orientation-dependent stripes; wavelength, amplitude and rotation sense are not extracted, and the colour-bar units differ between Figs. 2b and 3a.

### C-03: Handedness flips on polarization reversal

**Claim (verbatim).** "cycloid’s rotational direction (handedness) is flipped from clockwise to counterclockwise (or vice versa) upon polarization reversal and the effective spin-splitting undergoes a 180◦ reversal" (p. 5)

**Internal evidence.** The arrows for P, q and σ⊥ in Figs. 2b and 3a are overlays. P is taken from the PFM geometry and the assumed 71° switching; q is read from the stripe orientation; handedness is not a property that appears in a scalar stray-field map from one NV axis. Fig. 2b's caption states the chirality as clockwise in one domain and counter-clockwise in the other without saying how it was determined. So handedness is assigned by the DMI-locking rule (B-02), not measured. This means the measurement that Fig. 3a shows is, at most, a change in the q orientation and the P assignment, and the handedness flip rests on B-02's unverified sources.

**Alternatives.** P and q change with the same 71° domain switching; the chirality reversal follows only if B-02 holds for the switched state.

**Strongest reading.** After the field pulse the SNVM maps are drawn with q rotated by 90°, P reoriented and net P reversed; the cycloid handedness flip is inferred from the locking rule.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3a, p. 3, p. 5
- **Would settle it:** a measurement that senses handedness directly (a spin-sensitive method such as spin-polarized or resonant scattering, or full vector reconstruction of the moment direction from NV data), done on the switched and unswitched states.
- **Summary:** Handedness is not visible in the scalar SNVM maps; it is assigned from P by the DMI-locking rule, so the flip is inferred and not measured.

### C-04: 71° reorientation of P and 90° rotation of q

**Claim (verbatim).** "we find that the ferroelectric direction within each ferroelectric domain undergoes a 71◦ reorientation (corresponding to a 90◦ in-plane rotation), accompanied by a 90◦ rotation of the q vector." (p. 5)

**Internal evidence.** Fig. 3a shows three SNVM maps with arrows; P is not imaged after switching (no PFM, no polarization map), so P's reorientation is inferred from q and the locking rule (B-02), while q's rotation by 90° must be read from noisy stripe patterns. In the middle map (after the pulse) stripes are harder to see by eye than in Fig. 2b, and no quantitative orientation analysis is given. The domain wall also moves between maps. The geometry is self-consistent: [1 1̄ 1] → [111] is 70.5° and q [110] → [11̄0] is 90° (I checked).

**Strongest reading.** Fig. 3a is consistent with a 71° switching event between two states, with the wall shifting; the orientation change of q is not quantified and P is inferred.

**Defence check (Phase 7).** The authors can reply that Fig. 3a shows three maps (before, after the pulse, and after switching back) with P, q and σ⊥ drawn in a geometry that is exactly self-consistent (70.5° for P, 90° for q), that the hysteretic loop in Fig. 3d shows that a polarization-sensitive state switches, and that the abstract of [26] (C-008, opened) reports that the propagation vector changes only in specific switching events. This is right: the geometry is consistent and the switching itself is shown by Fig. 3d (E-01); what is missing, PFM after poling and a quantified stripe orientation, is a caveat on a descriptive statement, and the consequences for handedness are judged in C-03. Severity lowered from Major to Minor on that ground (Fig. 3a, 3d; p. 5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3a, p. 5
- **Would settle it:** PFM maps of the same region before and after poling, plus a quantitative measurement of the stripe orientation in each SNVM map.
- **Summary:** The 71°/90° geometry is self-consistent, but P is not imaged after switching and the stripe orientation is not quantified.

### C-05: "a full and reversible flip of the ferroelectric polarization P"

**Check.** The paper's evidence for switching is Fig. 3a (SNVM, inferred) and the hysteretic I_CPGE loop (Fig. 3d); there is no P-E loop, no PFM after poling, no coercive field and no electrode gap, so the field in the film is not known (300 kV/cm is nominal). A "full flip" of P would be a 180° reversal; the text itself says 71° reorientation with net P reversed. The hysteretic photocurrent shows that a polarization-sensitive state changes reversibly, which is the narrower statement the data support.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,d, p. 4-5
- **Would settle it:** PFM before and after poling and a P-E (or PUND) loop on the same device.
- **Summary:** A reversible, hysteretic polarization-sensitive change is shown; the "full flip" of P is not imaged and no polarization loop is given.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
