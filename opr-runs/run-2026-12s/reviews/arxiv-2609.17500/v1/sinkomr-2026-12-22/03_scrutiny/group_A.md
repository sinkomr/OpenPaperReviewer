# Group A: Method: double-helicity dichroism and its interpretation

### A-01: Replicas appear at the photon energy

**Check.** Replicas are visible in Figs. 2C and 4A; the Fermi-edge fits in Fig. S2A sit at 0.145 eV spacing. Consistent with Wang et al. [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Replicas are plain in Figs. 2C and 4A and match established Tr-ARPES results.

### A-02: Gaps at Dirac point, avoided crossings, replicated point

**Claim (verbatim).** "two-dimensional curvature plots (Figs. 2, B and D) reveal induced gaps at the original Dirac point, at avoided crossings between neighboring replicas, and at the replicated Dirac point" (p. 3, Fig. 2B, D)

**Internal evidence.** Fig. 2D shows breaks in the curvature map. Curvature maps are a sharpening transform; its parameters and smoothing are not given, and no EDC through the avoided crossings is shown. The Dirac-point splitting is separately supported by Fig. 4C.

**Literature.** Wang et al. measured avoided-crossing and Dirac-point gaps in Bi2Se3 under similar pumping [C-001], so their presence is expected.

**Alternatives.** Curvature processing can cut a weak or crossing band and imitate a gap; the unpumped map (Fig. 2B) is a partial control.

**Standard practice.** EDCs or MDCs through each claimed gap with the raw intensity (P-7).

**Strongest reading.** A Dirac-point splitting is resolved near time zero; gaps elsewhere are suggested by the curvature maps and are expected from earlier work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2B, D; C-001
- **Would settle it:** Raw EDCs at the avoided-crossing momenta.
- **Summary:** The Dirac-point splitting has EDC support; the other gaps rest on curvature maps with unstated parameters.

### A-03: Double difference selects the odd-odd component

**Check.** Substituting I(p,s) into [I(1,1)-I(1,-1)]-[I(-1,1)-I(-1,-1)] gives 4 I11. This assumes the four intensities are taken under matched flux, position and fluence, which the paper does not describe (see Topic 3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The four-term decomposition is correct: D = 4 I11.

### A-04: D isolates Berry curvature

**Claim (verbatim).** "this double-helicity dichroism isolates the pump-induced Berry-curvature distribution." (p. 3; abstract)

**Internal evidence.** Eq. 14 gives D_even = -(me/hbar) n lambda_z dE dOmega, so D is not Omega: it carries occupation n, an unmeasured matrix element lambda_z and the local band separation dE. The text calls D a proxy "provided that these prefactors vary smoothly" (p. 10); no measurement tests that. D is single-signed over roughly 0.02 to 0.2 eV above E_F in Figs. 2F, 3B and 4B, where Eqs. 24-26 give localized features of both signs (Fig. 3C, D); the paper does not discuss it.

**Literature.** The two-band OAM-Berry relation is established [C-003]. How circular dichroism maps to initial-state OAM is not simple in this material class: it reverses sign with photon energy on Bi2Te3 [C-008], and on Bi2Se3 similar dichroism appears in bulk bands where OAM is forbidden, attributed to the photoemission process [C-004]. Schueler et al. link dichroism to the Floquet state with a one-step photoemission theory for graphene [C-002].

**Alternatives.** (1) Floquet-Volkov interference: the amplitude is F(p)+V, so the helicity-odd part includes 2 Re[(F(+)-F(-))V*]; SM I concedes interference changes the amplitude but does not quantify it [C-006]. (2) Final-state and matrix-element effects weighting lambda_z. (3) Pump-helicity-dependent flux, fluence or alignment multiplying the probe dichroism; no normalization is described. The linear-pump control (Fig. S1) argues against a purely instrumental origin but not against (1) or (2).

**Standard practice.** One probe photon energy, one momentum cut and no model of photoemission (P-17, P-18). The linear-pump null is a sound control (P-5).

**Strongest reading.** D is a pump-helicity-odd change of the probe dichroism that appears with a circular and not with a linear pump; it is a plausible, qualitative indicator of the sign and location of light-induced orbital texture.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; abstract; C-002; C-003; C-004; C-006; C-008
- **Would settle it:** A photoemission calculation including Floquet-Volkov interference for this geometry, compared with D, or D measured at a second probe photon energy.
- **Summary:** D isolates a pump-helicity-odd dichroism; reading it as Berry curvature needs unverified matrix-element, occupation and interference assumptions.

### A-05: Pure Volkov term cancels

**Claim (verbatim).** "The Volkov contribution therefore has the same amplitude and phase for the two opposite pump helicities and cancels in the double-helicity subtraction." (SM I, p. 10)

**Internal evidence.** The slit is along x, the pump is in xz; only E_y reverses with helicity, and a photoelectron with p_y = 0 does not couple to A_y. So the Volkov-only intensity is helicity-even on this cut, for ideal polarization and alignment.

**Literature.** Consistent with the laser-assisted photoemission coupling described by Mahmood et al. [C-006].

**Alternatives.** Waveplate-dependent ellipticity or a finite angular acceptance in p_y would leave a residue; not quantified.

**Standard practice.** Covered by the linear-pump control only in part.

**Strongest reading.** As written for the pure Volkov term; it does not extend to Floquet-Volkov interference (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM I, p. 10; C-006
- **Summary:** For emission in the pump incidence plane the pure Volkov coupling does not involve the reversed field component.

### A-06: Two-band OAM and Berry curvature

**Check.** From Eqs. 5 and 6, L = -(me/hbar)(ec - ev) Omega for two bands; units kg m2/s. Matches Schueler et al. [C-003]. It concerns the Bloch-model OAM, not the matrix elements (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra and units of Eqs. 5-8 check out.

### A-07: Symmetrization removes in-plane OAM

**Claim (verbatim).** "were symmetrized with respect to kx = 0 to isolate the out-of-plane OAM contributions from in-plane OAM contributions" (Methods, p. 5; SM I, Eq. 12)

**Internal evidence.** By the paper's own mirror My, which reverses pump helicity and preserves L_y, the pump-odd difference of L_y should already vanish at ky = 0; symmetrization therefore mainly removes asymmetries from the oblique geometry, matrix elements and alignment. The crystal azimuth needed for My to be a crystal mirror is not given. All spectra shown are symmetrized.

**Literature.** Not a literature matter.

**Alternatives.** Any odd-in-kx signal is removed by construction, so the maps cannot show how large it was.

**Standard practice.** Show raw D and the odd part (P-7).

**Strongest reading.** The plotted D is the even-in-kx part of the measured signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, p. 5; SM I, Eq. 12
- **Would settle it:** Unsymmetrized D maps and the odd residual.
- **Summary:** Symmetrization imposes evenness in kx and no unsymmetrized D is shown.

### A-08: Linear pump gives no sizable signal

**Claim (verbatim).** "An analogous measurement using orthogonal linearly polarized pumps and circularly polarized probes produces no sizable corresponding two-pump dichroic signal" (p. 3, Fig. S1)

**Internal evidence.** Fig. S1D is much weaker than S1B on a shared scale, with a faint residue along the bands. Fluence is not stated and the Dirac point sits near -0.37 eV, unlike Figs. 2-4.

**Literature.** None needed.

**Alternatives.** A weaker linear-pump fluence would also give a weak map; replica intensities in S1A and C look comparable.

**Standard practice.** A real null control; the residue gives a rough noise floor that the paper does not quantify.

**Strongest reading.** As written, for that data set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. S1
- **Summary:** The linear-pump map is far weaker than the circular one on the same scale.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04, A-06
- Registry changes made in this phase: none
