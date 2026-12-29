# Group D

### D-01: end-weighted zero-bias profile

**Check.** Fig. 4b: maxima 1.15 and 0.93 × 10⁻¹² A/V with a central minimum near 0.22, a ratio of 4–5, and each maximum about 10 Å wide at half height above the centre level. Fig. S5a "No RF" matches. The wording "compact end-localized modes" describes the profile; it does not identify the states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. S5a
- **Summary:** The measured profile is strongly end-weighted.

### D-02: J gradient reproduces the asymmetry

**Check.** Fig. 4d: right-to-left peak ratio about 0.78 (0.20/0.26), against 0.81 measured (0.93/1.15). The gradient was chosen to do this, as S3 says ("to show that a small linear perturbation ... could already explain").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, S3
- **Summary:** A tuned gradient reproduces the imbalance.

### D-03: sufficiency of a small variation

**Check.** As a statement about the model, a 6% gradient in J is enough to give the observed imbalance (Fig. 4d). Sufficiency is not identification: tip path, end-atom potential or strain are not tested, and S6 offers strain only as a possibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, S3, S6
- **Summary:** Shown in the model as one sufficient mechanism.

### D-04: Value of the reopened gap

**Claim (verbatim).** "we estimate a reopened low-energy gap of ∆topo = 204 ± 50 µeV." (p. 2; S7)

**Internal evidence.** Fig. S3 maxima at about −0.23 and +0.27 mV give a half-separation of 0.25 ± 0.03 mV, consistent with 204 ± 50 µeV at its upper edge. S7 defines the gap as "the smallest gap about zero energy between in-gap states" but gives no procedure that yields 204, no origin for ±50, no deconvolution, and one mid-chain spectrum. The pristine-surface subtraction drives the blue curve negative and does not change the peak positions. Zero-bias conductance stays finite.

**Literature.** No outside source needed.

**Alternatives.** The dip may be the spacing of two finite-chain levels; calling it topological presupposes F-02.

**Standard practice.** State the fit or criterion, the resolution and the scatter across sites and chains (P-2).

**Strongest reading.** At mid-chain there is a soft dip with in-gap maxima near ±0.25 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, S7
- **Would settle it:** Fitted peak energies at all central atoms, with the fit model and uncertainty budget.
- **Summary:** An energy scale of about 0.2–0.25 meV is seen; its extraction and topological meaning are not established.

### D-05: RF response at the chain end

**Check.** Fig. S4a (atom 3): the maximum stays at zero up to VRF of about 0.3 mV, then weakens and drifts. In the Tien–Gordon description [C-010] the driven map follows from the zero-drive spectrum and the transferred charge, so by this review's reasoning it does not tell the origin of a zero-bias peak. The main text cites Fig. S5 for what is in Fig. S4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4a; C-010
- **Summary:** The data show it at small drive.

### D-06: Symmetry of the RF maps

**Claim (verbatim).** "These results show that the RF vs DC behavior is rather symmetrical with respect to the zero DC bias." (Fig. S4 caption)

**Internal evidence.** Fig. S4c (atom 6) is close to symmetric. In Fig. S4a the weight moves toward negative bias above VRF of about 0.3–0.4 mV, while the Tien–Gordon panel S4b is symmetric.

**Literature.** Ref. 39 [C-010] shows that resonant Andreev processes, studied with a superconducting tip, can give asymmetric sidebands, unlike simple Tien–Gordon.

**Alternatives.** Background or drift could also tilt the map.

**Standard practice.** Quantify the asymmetry and subtract the background.

**Strongest reading.** Symmetric at small drive and at atom 6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4a,b; C-010
- **Would settle it:** Line cuts of S4a at several drive amplitudes.
- **Summary:** The end-site map leans to negative bias at higher drive.

### D-07: RF redistribution consistent with broadening

**Check.** Fig. S5a: with drive, end values fall (about 1.15 to 0.85) and the centre roughly doubles (0.22 to 0.45). With 44 GHz the photon energy is 182 µeV, so weight from the ±0.22 mV maxima reaching zero bias is expected, as in Fig. S4c,d. The text's "consistent with" is met if broadening means this redistribution; it does not test the topological character.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4c,d, Fig. S5a
- **Summary:** The qualitative redistribution is measured.

### D-08: Zero-energy character under the gradient

**Claim (verbatim).** "while preserving the zero-energy character of the end state [18, 31]." (p. 3)

**Internal evidence.** Fig. 4d and Fig. S1e show only the LDOS at zero energy. No spectrum of the perturbed chain is shown, so whether the end level stays at zero is not displayed.

**Literature.** The cited refs. 18 [C-008] and 31 [C-009] concern trivial states: end states of antiferromagnetic chains that split under local defects, and partially separated Andreev states that mimic Majorana signatures. They support the need for such a test, not its outcome here.

**Alternatives.** A level split by less than the broadening would still show zero-energy weight.

**Standard practice.** Show energies of the end levels against the gradient, at small broadening (P-13).

**Strongest reading.** The zero-energy LDOS keeps end peaks under the gradient.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d, S3; C-008; C-009
- **Would settle it:** Spectrum of the perturbed chain at 5 µeV broadening.
- **Summary:** No spectrum shows that the perturbed end states stay at zero.

### D-09: Simulated broadening against RF data

**Claim (verbatim).** "The agreement between experiment and simulation indicates that GHz bias modulation acts as a dynamical broadening probe of the compact zero-energy modes" (Fig. S5 caption)

**Internal evidence.** At the ends both Fig. S5a and S5b fall. At the centre the data roughly double, while the simulated profiles for 40 to 70 µeV change by about 0.01 /eV or less near 33–45 Å. The simulation therefore misses the central rise.

**Literature.** Photon-assisted tunnelling shifts copies of the spectrum by multiples of ħΩ/e with Bessel weights [C-010]; it is not a Dynes broadening.

**Alternatives.** Sidebands of the gap-edge maxima explain the central rise (Fig. S4c,d).

**Standard practice.** Simulate the RF profile with Tien–Gordon from the measured zero-drive spectra (P-16).

**Strongest reading.** Broadening mimics the loss of end intensity only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5a,b; C-010
- **Would settle it:** Tien–Gordon simulation of the full profile.
- **Summary:** Agreement holds at the ends, not at the centre.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: D-08 split from D-03; D-09 added (Fig. S5 caption); D-04 headline flag set to no, as the abstract does not name the gap value.
