# Group B: Transient X-ray absorption

### B-01: Pre-edge gain and main-peak loss

**Claim (verbatim).** "We observe a clear increase in intensity at the pre-edge (P) and a small decrease in intensity at the main peak (M)." (p. 2; Fig. 1b,c)

**Internal evidence.** Fig. 1(c): ≈ +0.095 at 707.6 eV and ≈ −0.035 near 709.7 eV with error bars ≈ 0.008. Both appear at time zero in Fig. 1(d),(e).

**Literature.** No outside source needed.

**Alternatives.** Pump light on the photodiode: the 705 eV subtraction and the energy structure argue against it. A yield-detection or self-absorption change would still be a real pump-induced signal; its interpretation is B-02.

**Standard practice.** Fluence dependence and a damage check are not shown (P-12, P-13); optional for the sign of the change.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b-e
- **Summary:** Difference spectrum and delay traces show both changes well above scatter.

### B-02: Transfer from delocalized to localized states

**Claim (verbatim).** "In the pumped X-ray absorption spectra following excitation with 1 µm photons, we observe a transient transfer of absorption intensity from the delocalized states at the main absorption peak to the localized molecular orbital states at the pre-edge." (Abstract)

**Internal evidence.** Gain over 706–708.2 eV is ≈ 0.10 arb.·eV and the loss over 709.2–712 eV ≈ 0.08 (summed from Fig. 1c); the loss continues at 712 eV, so no sum rule over the edge is tested. The M trace reaches its extremum near 0.4 ps while P peaks near 0.1–0.2 ps (Fig. 1d,e), which a direct transfer does not predict, although the M errors are large.

**Literature.** [17] links the pre-edge to Raman-like states and the main peak to continuum states [C-001]; it does not address pumped spectra. Its temperature data show the low-energy resonance moving to lower incident energy between 30 and 300 K [C-001].

**Alternatives.** (a) Absorption into photo-created valence holes (single-particle state filling): not excluded. (b) A redshift or broadening of the edge, for instance from heating: a rigid shift alone does not fit (the difference is near zero at 708.2 eV, where the slope is large), but a shift of part of the spectrum is not excluded; the paper itself mentions a "slight shift" (p. 4). (c) Changes of fluorescence yield or self-absorption: detection mode is not stated.

**Standard practice.** A transfer claim normally rests on an integral over the edge and a decomposition of the difference spectrum (P-5, P-14).

**Strongest reading.** After pumping, absorption rises on the low-energy side of the edge and falls above about 709 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b-e; C-001
- **Would settle it:** Pumped spectra over the whole L3 (and L2) edge at several fluences, decomposed into shift, broadening and new weight.
- **Summary:** A pre-edge rise and main-peak fall are shown; a transfer between delocalized and localized states is not.

### B-03: Flat loss above 709.5 eV

**Check.** Points from 709.5 to 712 eV lie between −0.012 and −0.038 with errors ≈ 0.008: negative and roughly flat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Values scatter around one negative level within errors.

### B-04: Spectral weight moves from fluorescence to Raman states

**Claim (verbatim).** "which suggests that the fluorescence features in this energy range transfer absorption spectral weight to the Raman-like molecular orbital states at P." (p. 2)

**Internal evidence.** The only evidence is the sign of the difference spectrum. No integral balance is tested and no calculation connects the two.

**Literature.** None cited for the transfer.

**Alternatives.** Independent loss (Pauli blocking of states filled by photo-electrons) and gain (new holes), or an edge shift, give the same signs; nothing excludes them.

**Standard practice.** Sum-rule or model analysis (P-5, P-6).

**Strongest reading.** The paper says only "suggests": the data are compatible with a redistribution of weight; they do not identify source and destination.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** An integrated-weight analysis over the full edge with a model that predicts both parts.
- **Summary:** The signs are compatible with a redistribution of weight; source and destination states are not identified.

### B-05: Resolution-limited onset at P and M

**Check.** P is at its maximum by ≈ 0.1 ps. M is ≈ −0.09 at about 0.15 ps and ≈ −0.22 at about 0.4 ps (errors ≈ 0.06). The instrument resolution and fitted Gaussian width are not given, so "resolution-limited" cannot be checked, least of all for M (P-13).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e
- **Would settle it:** The fitted rise widths with errors for P and M, and an independent measure of time resolution.
- **Summary:** P rises within about 0.1–0.2 ps; M reaches its extremum near 0.4 ps; no time resolution is stated.

### B-06: Fast recovery times

**Check.** The fitted curves follow both traces; P halves its excess over the plateau by roughly 0.5–0.7 ps, consistent with τ1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d,e
- **Summary:** The fits follow the data and the quoted errors are of reasonable size.

### B-07: Persistent metastable state

**Claim (verbatim).** "Thus, we characterize the secondary response as a persistent metastable state." (p. 2)

**Internal evidence.** Plateaus of ≈ 0.075 (P) and ≈ −0.058 (M) are seen to 31 ps; the data cannot fix a time constant above 1 ns (the text says the fit errors are large).

**Literature.** Heating alone moves the low-energy resonance of FeSb2 to lower incident energy and raises its peak [C-001]. NiO data leave heat and electronic screening open for a similar long-lived signal [C-002].

**Alternatives.** Lattice heating. Estimate (assumptions in Topic 1): absorbed energy from [25] optics gives a temperature rise of hundreds of kelvin or more at 30.8 mJ/cm2; heat diffuses only of order 10 nm in 50 ps. Phonon bottleneck and metallization are mentioned on p. 5 but not tested.

**Standard practice.** Temperature estimate, fluence dependence and comparison with static heated spectra (P-11, P-12, P-15).

**Strongest reading.** The narrower statement holds: a long-lived pump-induced change persists for at least 30 ps in XAS. Calling it a distinct metastable state, beyond a slowly cooling excited layer, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,e, p. 5; C-001; C-004
- **Would settle it:** Fluence dependence of the plateau compared with static spectra at elevated temperature in the same geometry.
- **Summary:** A plateau to 31 ps is what a heated lattice also gives; no thermal analysis separates the two.

### B-08: Response persists at least 30 ps

**Check.** P stays ≈ 0.07–0.08 (errors ≈ 0.025) out to 31 ps; M stays negative, less significantly, point by point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d,e
- **Summary:** Both traces stay offset to the last point at 31 ps.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
