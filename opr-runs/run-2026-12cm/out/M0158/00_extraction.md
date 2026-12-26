# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A fermionic 171Yb clock-magic microscope enabled by matter-wave refocusing
- **Authors (as printed):** René A. Villela, Er Zu, Fabian Maier, Jeremy L. Tanlimco, Leonardo Bezzo, Ronen M. Kroeze, Monika Aidelsburger
- **Server:** arXiv (cond-mat.quant-gas), arXiv:2612.24789v2; v1 15 Dec 2026, v2 17 Dec 2026 (dated December 18, 2026 on the PDF). Publicly available.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2612.24789v2) when fetched; no journal reference or related DOI listed. No ancillary files listed. The Supplemental Material is part of the PDF (pp. 11-18).

## 2. Abstract (verbatim; the listing abstract matches apart from typesetting)

"We demonstrate site-resolved imaging of fermionic 171Yb in a clock-magic three-dimensional (3D) optical lattice with in-plane lattice constant a ∼ 380 nm. The entire preparation of ultracold fermions in a single 2D layer consists of direct laser cooling combined with matter-wave refocusing. We load the atoms from a 3D magneto-optical trap on the 556 nm intercombination line into several planes of the 3D lattice and cool them with in-lattice molasses and with clock sideband cooling along the vertical axis. Released into a tightly focused elliptical light sheet that acts as a matter-wave lens, sufficiently cold atoms refocus at its center after a quarter of the sheet's trap period. Quenching the 3D lattice back on at that instant recaptures them into a single plane, and recooling along all three axes results in a 3D motional ground-state fraction of 0.95+0.05−0.17. Fluorescence imaging on the broad 399 nm 1S0 → 1P1 transition resolves single lattice sites, with simultaneous Raman sideband cooling on the 556 nm intercombination line under near-magic conditions for the optical pumping transition. The on-site occupations are reconstructed with a fidelity of 99.82(2) % per atom by a convolutional autoencoder trained on experimental snapshots without supervision, and we measure a pinning fidelity of 98.40(3) % per 1 s exposure across a region of about 7000 lattice sites. Since the sample is cooled in the lattice rather than by evaporation, the same cooling could restore the motional ground state after imaging, so that atoms could be reused or replaced from a reservoir, paving the way to continuous fermionic quantum simulators."

## 3. Figures, tables, equations

Page numbers are PDF pages.

- **Fig. 1** (p. 2): setup; objective NA 0.70; plane spacing d = λ/(2 sin θ) ≈ 2.2 µm, θ = 9.75°; (c) one fluorescence image, near-magic.
- **Fig. 2** (p. 3): (a) side absorption image and vertical profile of the magnified layers before refocusing, average of 100 repetitions; (b) schematic; (c) the same after refocusing; (d) clock sideband spectra x, y, z, 10 repetitions each, red sidebands within the noise band; (e) sequence, single layer at 0.85 s, recooled sample at 1.35 s. Profile markers in (a) and (c) are vector objects in the PDF (94 per panel; OD ticks 0 and 4 are 9.54 pt apart), so they can be digitized to about the marker precision.
- **Eq. (1)** (p. 3): σz = sqrt(2n̄z+1) (1/ωLS) sqrt(ħωz/2m).
- **Fig. 3** (p. 5): (a) autoencoder; (b) bottleneck histogram, 1200 images; (c) eight exposures, Nsame/N0, pinned 98.40(3) %, loss 0.83(3) %, hop 0.77(2) %; 89.7(2) % on initial site at exposure 8; (d) measured and network PSF.
- **Fig. 4** (p. 6): (a) level scheme; (b) sketch of OP frequency across the plane; (c) single images at δ = −2π×32.4, 31.6, 30.8 MHz in the non-magic configuration (filled centre, ring, larger ring).
- **Fig. S1** (p. 12): timing; light sheet 1.33 kHz; rounds of 336 and 346 ms.
- **Fig. S2** (p. 14): (a) centre-of-mass slosh aligned/misaligned; (b) width oscillation giving ωLS = 2π×1.33(1) kHz; (c) sheet potential; (d) calculated refocused size.
- **Fig. S3** (p. 14): (a) profile at 125 µs; (b) central-layer fraction vs refocusing time: 32 % (0), 70 %, 83 %, 95 % (188 µs), 69 %, 77 %.
- **Eqs. S.1-S.5** (pp. 13-14): sheet potential; five-Gaussian fit with cubic positions, common width, constant offset.
- **Eq. S.6** (p. 15): training loss. **Eq. S.7** (p. 16): F from δ(Δ); δ(1) = 2.35(4) %, δ(2) = 4.35(8) %, p = 2.01(5) %, F = 99.82(2) %.
- **Fig. S4** (p. 16): pinning-fidelity maps and radial profile; near-magic region 6729 sites, semi-major axis about 49 sites; fidelity about 0.98 to r = 46, 0.97 at 50, 0.93 at 54, 0.84 at 58, 0.74 at 62 sites (read ±0.005); non-magic region 664 sites (about 18 sites), 0.945 at r = 2, 0.967 at r = 14, 0.948 at r = 18, 0.69 at r = 22.
- **Eq. S.8** (p. 17): Δχ² likelihood scan; rx = 0.005+0.126, ry = 0.034+0.115, rz = 0.009+0.041; G = 0.95+0.05−0.17.

## 4. Methods

- Atom: 171Yb (I = 1/2). Lattice 759.3 nm; x, y retro-reflected, waists ≈ 40 µm; vertical interference lattice, waists 26.6 µm × 8.7 µm, up to 5 trapped layers. All lattices polarized along z (near-magic data) or in the xy plane (non-magic data). (p. 13)
- Trap frequencies (ωx, ωy, ωz)/2π kHz: load (65, 72, -) then (152, 182, 54); CSC (69, 75, 37); release ωz = 8 (≈14 µK); imaging (188, 182, 54); non-magic (129,146,54), (147,182,54), imaging (189,182,54). (pp. 2-4, 11-12)
- Cooling: in-lattice molasses 50 ms / 10 ms; CSC vertical ≈ 200 ms per round; after refocusing 100 ms RSC and 3-axis CSC (≈ 330 ms). (p. 11)
- Light sheet: 532 nm, waists wV = 13 µm, wH = 50 µm, ≈ 1 W; ωLS = 2π×1.33(1) kHz measured, 1.29 calculated; hold T/4 = 188 µs; two refocusing rounds. (pp. 3, 13-14)
- Magnification for side imaging: tTOF = 5 ms, factor ≈ 40. (p. 4)
- Imaging: 399 nm, linear horizontal polarization, waist 1.63 mm, ≈ 6 µW/cm², about 2Γ below bare resonance, set empirically; 1 s exposures; 30 G field tilted 15° from z; OP detuning −2π×19.5 MHz; Raman beams 0.9 mW each, 1 GHz blue of F' = 3/2; qCMOS; magnification 39.940(3); Airy radius ≈ 370 nm; effective NA 0.66(1); ≈ 130 photons per atom at camera. (pp. 4, 13, 17)
- Network: convolutional autoencoder of Ref. [57]; 599 experimental images (near-magic, filling 0.5-8.1 %); non-magic 400 experimental plus 2000 simulated; failed initializations discarded. (pp. 15-16)
- Sample lists. Abstract: "about 7000 lattice sites", no sample counts. Fig. 3 caption: "1200 images (150 samples, eight exposures each)". Fig. S4: "100 shots" (at least one atom in first exposure of at least one of 100 shots) for both configurations. SI Sec. S.I: near-magic imaging data use MOT loading 60, 100 or 150 ms (200 ms for Fig. 1c); absorption images 150 ms (Fig. 2a, c) and 200 ms (other refocusing times); sideband thermometry 500 ms; alignment 1 s; non-magic pinning 50 ms. Fig. 2: 100 repetitions (a, c), 10 (d).
- Left unstated: atom number at any stage; atom-number retention through refocusing; CSC loss; which of the 150 samples (or 100 shots) enter which number; exclusion of shots; number of networks discarded; calculation behind the near-magic light-shift uniformity; field-angle scan data; molasses TOF data; the pre-refocusing sideband spectrum behind n̄z = 0.9(1).

## 5. Supplementary material

Supplied (pp. 11-18 of the PDF). No referenced supplementary item is missing.

## 6. Data and code availability

"The data that support the findings of this article are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. Site-resolved imaging of fermionic 171Yb in a clock-magic lattice (title, abstract). Tier 2.
2. Preparation of a single 2D layer by laser cooling plus matter-wave refocusing, without evaporation (abstract, Sec. II). Tier 2.
3. 3D ground-state fraction 0.95+0.05−0.17 after recooling (abstract, Sec. II, V). Tier 2.
4. Reconstruction fidelity 99.82(2) % per atom (abstract, Sec. III B). Tier 2.
5. Pinning fidelity 98.40(3) % per 1 s over about 7000 sites (abstract, Sec. III B, V). Tier 2.
6. Near-magic OP condition enables large uniform region, against about 700 sites otherwise (Sec. I, IV, V). Tier 2.
7. Recooling after imaging could enable continuous fermionic simulators (abstract, Sec. V). Tier 1 (as a possibility).

## 8. Open questions

- Q-1 (p. 2): Is the statement that refocusing "retains the atoms initially captured in the undesired layers" backed by any atom-number measurement?
- Q-2 (pp. 4, 14): How much does the central-layer fraction 95+5−6 % depend on dropping layers below 3 standard errors?
- Q-3 (pp. 4, 14): Does the total absorption signal in Fig. 2(c) equal that in Fig. 2(a)?
- Q-4 (p. 6): What data show that 15° gives the highest pinning fidelity?
- Q-5 (p. 6, Fig. S4c): Is the statement that one OP frequency maximizes pinning "everywhere" consistent with the fall-off beyond about 50 sites?
- Q-6 (p. 6): Does the near-magic versus non-magic comparison change only the magic condition (imaging sequence, MOT load, trap frequencies, network differ)?
- Q-7 (p. 16): Is the pinning-fidelity region, defined by the pinning fidelity itself, biasing the quoted value?
- Q-8 (pp. 5, 16): Do the quoted hop rate and pinning fidelity include reconstruction errors (p = 2.01 % against loss + 2×hop = 2.37 %)?
- Q-9 (p. 5): What does 99.82 % measure, given errors repeated in every exposure are invisible and no ground truth is used?
- Q-10 (p. 17): How is the 3D ground-state lower error combined, and does the fit describe the x spectrum between carrier and blue sideband?
- Q-11 (p. 11): Do the stated horizontal depths (270, 340 Erec) give the stated 65 and 72 kHz?
- Q-12 (p. 16): Does the non-magic radial profile "fall one percentage point below its central value at the edge"?

No text addressed to a reviewer or AI system was found.
