# Group G: Significance, outlook and background claims

### G-01: Si-on-SiC is established as a scalable, foundry-compatible platform for spin-photon interfaces

**Claim (verbatim).** "These results establish Si-on-SiC as a scalable, foundry-compatible platform for telecom-wavelength spin-photon interfaces." (Abstract; p.8)

**Internal evidence.** What is demonstrated: cavity-coupled optical access to an ensemble (Sample A) and to two single emitters (Sample B, SE1 and SE2), through a single fibre, with charge recovery. For "scalable": devices are made by serial flip-chip transfer of blocks of 70–80 cavities with < 2 µm placement accuracy and, as the SI states, "the success rate ... is critically dependent upon the SiC surface roughness"; "the device yield for our non-implanted samples ... can be up to 95 %" (SI p.5). The yield on the implanted and annealed Sample B, which carries the single-emitter result, is not given, and no device-to-device statistics (Q, wavelength, coupling) are shown. Each cavity is tuned to the emitter by N₂ condensation (SI p.7), and emitters had to be located by scanning the inhomogeneous distribution (Fig. 3a). For "foundry-compatible": the Si nanobeams are written by e-beam lithography in a user facility (SI p.4), and compatibility with foundry processes is asserted, not tested. DeVault et al. [33] (abstract opened; C-010) show wafer-scale bonded Si-on-SiC with CMOS-compatible fabrication, a different route from the stamped cavities used here. For "spin-photon interfaces": no spin measurement is made; the paper lists spin control, sub-100 mK operation with a magnetic field and suppression of spectral diffusion as remaining milestones (p.8).

**Literature.** [33] supports the general compatibility of Si-on-SiC with Si-compatible fabrication.

**Alternatives.** Not applicable; this is a statement of significance.

**Standard practice.** A scalability claim normally rests on yield and uniformity statistics over many devices, on the actual sample type, and a "spin-photon interface" claim on optically addressed spin states.

**Strongest reading.** The paper demonstrates a hybrid Si-on-SiC platform that gives fibre-coupled, cavity-enhanced optical access to V dopants in commercial SiC, made from commercial wafers with standard Si nanofabrication and a transfer step, with a path to spin-photon interfaces that is not yet demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI p.5 (yield), SI p.7, Fig. 3a, p.8 (remaining milestones); C-010
- **Would settle it:** yield and Q/wavelength statistics for a block of cavities on an implanted, annealed substrate; an optically addressed spin measurement on a cavity-coupled emitter.
- **Summary:** An optical interface is demonstrated; scalability, foundry compatibility and the spin-photon function are not.

### G-02: Most optical front-end requirements already satisfied

**Check.** The three items named in the sentence (resonant single-emitter addressing, ZPL single-photon collection, fibre-coupled charge management) are shown (D-02, F-01, C-01). The sentence's wider claim, "most optical front-end requirements for a telecom O-band quantum network node", includes photon indistinguishability, which the paper itself calls "a necessary challenge" with the linewidth 465 times the limit (p.7), spin-selective optical addressing, which is not resolved at zero field, and coexistence with C-band traffic, which is not tested here. The paper lists these as remaining.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, p.8
- **Summary:** Three requirements are met; the paper itself lists indistinguishability and spin addressing as open.

### G-03: A 20-fold increase in Purcell factor from moving the dopants from 150 nm to 15 nm

**Claim (verbatim).** "a reasonable reduction in the depth of the V dopants (or ALE to bring deeply embedded V-dopants closer to the surface) from 150 nm to 15 nm should achieve a roughly 20-fold increase the maximum Purcell factor" (p.7)

**Check.** The Purcell factor scales with the field intensity at the emitter. The paper's own numbers (p.3): F_P ≈ 980 at the interface and ≈ 135 at 150 nm depth, and an intensity decay length of 75 nm. 980/135 = 7.3, a decay length of 150/ln 7.3 = 75.7 nm, consistent with 75 nm. Moving the emitter from 150 nm to 15 nm gives exp(135/75) = 6.05 (or 980 × exp(−15/75.7)/135 = 6.0), a factor of about 6, not about 20. A 20-fold gain would need a decay length of 135/ln 20 = 45 nm. Even an emitter at the interface would gain only 980/135 = 7.3, so 20 times 135 = 2700 exceeds the paper's own maximum of 980. An increase of the cavity Q is a separate item in the paragraph.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3 (F_P ≈ 980 and 135, decay length 75 nm), p.7
- **Would settle it:** the simulated F_P at 15 nm depth.
- **Summary:** The paper's own F_P values and decay length give about 6×, not about 20×, for a depth of 15 nm.

### G-04: O-band quantum signals coexist with classical C-band traffic

**Check.** Thomas et al. (abstract read in the review run, full text opened in Phase 7; C-011) report teleportation over a 30.2 km fibre carrying 400 Gbit/s C-band traffic, using "optimal O-band quantum channels" and filtering "to protect quantum fidelity from spontaneous Raman scattering noise". This supports the statement; the full text (arXiv 2404.10738) was opened in Phase 7 and says the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited work shows O-band quantum channels coexisting with C-band traffic.

### G-05: Previous single-V measurements collected only PSB photons

**Check.** Wolfowicz et al. detect "the phonon sideband" with a 1300 nm long-pass filter (C-001); Cilibrizzi et al. use long-pass filters and "collect only the phonon sidebands" (C-002). Both are as the paper says. "All previous measurement" cannot be checked beyond these two; no other single-emitter V work was searched.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both cited works detected only the PSB.

### G-06: Spin relaxation times up to 28 s at millikelvin temperatures

**Check.** Ahn et al. (arXiv v1 abstract; C-008) report T₁ from 57 ms to "above 27 s", falling four orders of magnitude from 100 mK to 2 K; Astner et al. report up to 25 s at about 100 mK (C-006). The paper cites [16, 17, 21] for the sentence; of these only [17] (C-008) gives a value (above 27 s in the preprint; the journal abstract says T₁ "can exceed 20 seconds"), [21] quotes "in excess of 20 s" from other works (C-013), and Astner et al. is the paper's [18], used here only as corroboration. The value "28 s" itself was not found in any source opened; "above 27 s" is consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cited works report 25 s and above 27 s at about 100 mK.

## Group G summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-01
- Registry changes made in this phase: none
