# Group B

### B-01: The 10 nm statement

**Check.** The sentence has no citation, although Shapiro et al. 2014, Hitchcock 2015 and Pfeiffer 2018 precede it. Finizio et al. 2026 (C-002, full text) states that for ptychography 'spatial resolutions routinely below 10 nm at soft X-ray energies could be achieved', and Butcher et al. 2025b (C-001) records that ptychography 'surpasses that of STXM'. Shapiro 2014, Hitchcock 2015 and Pfeiffer 2018 were not opened (C-016, C-030, C-017). The second half ('is expected to further improve') is an expectation, hedged as such. The missing citation is a Cosmetic point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established in the literature by the opened review; the sentence lacks its own citation.

### B-02: Resolution set by the maximum scattering angle

**Check.** A textbook property of ptychography, attributed to Pfeiffer 2018 (not opened, C-017). Finizio et al. 2026 (C-002) and Butcher et al. 2025b (C-001) describe the same dependence on the 2D detector and the resolution advantage over zone-plate STXM.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard property of the method, consistent with the opened reviews.

### B-03: Capability of ptychography: 10 nm and the dipolar exchange length

**Claim (verbatim).** "Owing to the capability of ptychography to reach or exceed 10 nm spatial resolution, of acute relevance for nanomagnetism as comparable with the dipolar exchange length" (Abstract, p. 2; Sec. 1.2, p. 3)

**Internal evidence.** The claim concerns the method's capability, not the paper's own images. The relevance to nanomagnetism is a recomputable quantity: the dipolar exchange length is Δd = √(2A/(µ0 Ms²)). With the permalloy parameters used in the companion paper (A = 13 pJ/m, Ms = 800 kA/m, C-007) this gives √(2×13×10⁻¹² / (4π×10⁻⁷ × 6.4×10¹¹)) = 5.7 nm; for A = 21 pJ/m and Ms = 1.7 MA/m (iron, recalled values) 3.4 nm; for the round numbers A = 10⁻¹¹ J/m and Ms = 10⁶ A/m, 4.0 nm. The paper's '3 nm to 7 nm' (p. 3) is consistent. A resolution of 10 nm is therefore 'comparable' to Δd within a factor of 2–3, as written. The paper's own images carry no resolution estimate (see B-04).

**Literature.** Finizio et al. 2026 (C-002) supports 'routinely below 10 nm' for soft X-ray ptychography. Shapiro 2014, Pfeiffer 2018 and Hitchcock 2015 (cited; C-016, C-017, C-030) were not opened for this claim.

**Alternatives.** None needed: this is a statement about method capability.

**Standard practice.** Established in the literature opened; whether this beamline reaches it is a different claim (B-04).

**Strongest reading.** Ptychography can reach or exceed 10 nm in soft X-ray work, and 10 nm is of the order of the dipolar exchange length of common 3d ferromagnets.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 1.2 p. 3; C-002; C-007
- **Summary:** Soft X-ray ptychography reaching below 10 nm is confirmed by an opened review; Δd = 3–6 nm recomputed.

### B-04: 10 nm length scale in the time-resolved implementation

**Claim (verbatim).** "This opens opportunities for addressing unexplored aspects of magnetization dynamics at the 10 nm length scale." (Synopsis, p. 2)

**Internal evidence.** Sec. 2.1 gives a zone plate with 50 nm outermost zones, a camera of 2048 × 2048 pixels of 11 µm and a 1.5 × 1.5 µm² scan with 30–50 % overlap. It gives no sample-to-detector distance, scan step, exposure per point, reconstruction pixel size or resolution estimate, and no figure carries one. The finest features in the dynamic images that I could measure are the modulation spot of Fig. 4 (FWHM across the wire about 45–55 nm, along the wire 50–150 nm, from the embedded image at 2.0 nm per pixel, uncertainty about ±10 nm), and the spin-wave period of 170 nm in Fig. 5d. These bound the resolution from above only. As an order-of-magnitude check, a camera of 22.5 mm width at a distance d resolves λd/W; at 707 eV (λ = 1.75 nm) 10 nm needs d ≈ 130 mm, a geometry the paper does not state. Sec. 4.2 itself says that 'achieving nanometer-scale resolution becomes practically viable' with fourth-generation sources (p. 19), which is not a statement that it is routine now.

**Literature.** Finizio et al. 2026 (C-002) places static ptychography below 10 nm and notes that frequency-locked time-resolved ptychography is possible; it gives no time-resolved resolution. Butcher et al. 2025b (C-001) shows time-resolved ptychography images but reports its resolution advantage over STXM (about 25 nm) only qualitatively.

**Alternatives.** Photon budget per delay point, drift over the long acquisitions of a delay series, a stroboscopic average of imperfectly reproducible dynamics (the paper notes non-reproducibility, p. 12) and the 50 nm zone plate geometry can each limit the achieved resolution below the method's capability. None is quantified.

**Standard practice.** A careful instrument paper reports the achieved resolution in the mode claimed (Fourier ring correlation or edge profile; P-23). This is a need of the claim here because the synopsis presents the 10 nm length scale as the opportunity.

**Strongest reading.** Time-resolved XMCD ptychography at HERMES shows magnetic structure at the 50 nm scale and finer detail is possible in principle; a resolution at the 10 nm scale in the time-resolved mode is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1 p. 6; Fig. 4; Sec. 4.2 p. 19; C-002
- **Would settle it:** A Fourier ring correlation or edge-profile resolution estimate for the delay-resolved images of Figs. 3–5, with the detector distance and reconstruction pixel size.
- **Summary:** No resolution is estimated for the dynamic images; the finest feature measured is about 50 nm, and the outlook says 10 nm becomes practical with newer sources.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
