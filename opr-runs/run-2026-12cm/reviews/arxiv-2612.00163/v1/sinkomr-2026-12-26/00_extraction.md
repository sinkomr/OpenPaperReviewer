# Extraction

## 1. Bibliographic header

- Title: Graphene Flexure Drives Rotational Self-Alignment of Pb Nanoislands
- Authors as printed: Roberto Carrasco, Oscar Gutiérrez-Varela, Beatriz Viña-Bausá, Pierre Mallet, Jean-Yves Veuillen, Juan J. Mazo, Iván Brihuega, J. G. Vilhena
- Server: arXiv, cond-mat.mes-hall. Identifier arXiv:2612.00163, version v1 (30 Nov 2026). Publicly available.
- Notices on the arXiv abstract page (https://arxiv.org/abs/2612.00163v1), opened in this run: none found.
- 70 pages: 13 of main text and references, then the Supplemental Material (57 pages, 16 figures, 3 tables).
- Scope check: the paper reports new STM measurements, so the review proceeds.

## 2. Abstract (verbatim)

"The twist angle governs the properties of stacked materials, yet what selects it when an interface is free to equilibrate remains unresolved. For a rigid 3D crystal on a 2D sheet, in-plane elasticity offers no selection mechanism, and when the sheet is taken as the compliant partner it predicts a finite misalignment. Here we show that Pb(111) nanoislands on graphene instead lock to zero twist. Using low-temperature scanning tunneling microscopy and lateral manipulation, we find that all islands lie within 1° of the local graphene zigzag direction. The alignment is recovered after manipulation at 4.5 K, and islands pushed across a grain boundary rotate to match the zigzag direction of the new domain. Molecular dynamics simulations trace this selection to picometer-scale out-of-plane moiré corrugations of the graphene. Suppressing this flexure flattens the rotational energy landscape, even though in-plane relaxation remains free. The aligning energy grows in proportion to the contact area, the interfacial gain is twice the elastic cost paid by the sheet, and misaligned islands relax through weakly damped sub-gigahertz oscillations. The observed realignment bounds the rotational friction within the range of structural superlubricity, at least 30 times below that of frictional metal--graphite contacts. A continuum model condenses these results into a single scaling law: the aligning energy per unit area is proportional to V1'^2/(κq^4), where V1' is the interfacial corrugation strength, κ the bending stiffness of the sheet, and q the moiré wavevector. This is a flexural analogue of the Novaco--McTague mechanism, except that here the sheet, not the adsorbate, is the layer that relaxes. None of these ingredients is specific to Pb or graphene, so substrate flexure should be a general route to orientation selection for rigid crystals on two-dimensional materials."

The quotation is from the arXiv listing. The PDF reads "three-dimensional" for "3D" and "The realignment observed in experiment" for "The observed realignment".

## 3. Figures, tables and equations

- Fig. 1 (p. 3): registry model, atomic-resolution images, twist-angle histogram (59 configurations, 42 islands, 38 domains, 239 measurements), twist against size and thickness (ρ = −0.29, p = 0.06; ρ = −0.23, p = 0.14). Δθ lies between −1° and +0.67° (island averages, read ± 0.05°).
- Fig. 2 (p. 4): pushes within a domain and across grain boundaries; island rotation against domain misorientation (slope 0.999 ± 0.006, R² = 0.9993).
- Fig. 3 (p. 6): (a) model; (b) energies against θ, System 1: interface ≈1.05 eV, total ≈0.58 eV at 30°; (c) height maps; (d) RMSDz 2.74 → about 2.70 pm; (e) k = 100 N/m: total rises from 0 to about 0.14–0.16 eV; (f) interface energy and ΔRMSDz against k: ΔRMSDz ≈1.40 pm at k = 0, ≈0.47 at 3, ≈0.09 at 8 (±0.05 pm).
- Fig. 4 (p. 7): damped oscillation from 14°; 60° rotation after a tip strike; torque maps; torque against radius; f ∝ A^(−0.65±0.03).
- Eq. (1) (p. 8): E_flex/A ≃ −(3/4) V1'²/(κq⁴).
- Figs. S1–S6 (SI pp. 7–16): alignment and manipulation images, statistics. Fig. S7 (p. 18): 5 K and 77 K interface energies; two 77 K images of one island.
- Figs. S8–S11: models, larger systems, k = 100 N/m for System 3 (total rises 0 → ≈0.33 eV), twisted substrate.
- Figs. S12–S16: height, force and torque maps, oscillator fits.
- Table S1: island dimensions. Table S2: I, f, K/A. Table S3: friction stresses (≲15–30 kPa; 1.04 MPa; ≈2.5 MPa; ≈0.13 MPa; ≲0.05 MPa).

## 4. Methods

- Sample: multilayer graphene on 6H-SiC(000-1), ~1600 °C, ~1 bar Ar, ~30 min; Pb at room temperature, 0.5–2.0 ML/min, ≈2 ML (p. 9).
- STM: home-built, sample ≈4.5 K (and 77 K), W, PtIr and Pb tips; manipulation with loop open, bias ~0, ~100 nm/s (p. 9).
- Angles: manual edge fits; zigzag by line fit and FFT; integer-degree angle tool; repeatability 0.39° (SI S5).
- Exclusions: 45 of 284 (p. 9; SI S5).
- MD: LAMMPS; three AB graphene layers; REBO, Pb EAM, 12–6 LJ; bottom layer tethered at 100 N/m and thermostatted; 1 ns + 200 K anneal + 5 ns quench + 2.5 ns + 2 ns production; total energy corrected for kinetic excess (pp. 9–10; SI S8, S9).
- Sample lists: "42 islands over 38 crystallographically distinct domains in nine samples (239 measurements in total)" (Results); the same in SI S5; simulations: five island sizes, contact areas 156–396 nm².
- Left unstated: scanner calibration uncertainty; how zigzag directions were obtained from the graphene–graphene moiré; how many islands were studied at 77 K; push distances during crossings.

## 5. Supplementary material

The SI is in the PDF. Movies S1–S6 were not opened. Ancillary files: none listed.

## 6. Data and code availability

Zenodo, https://doi.org/10.5281/zenodo.24540468 (opened in this run: STM angle tables, LAMMPS inputs, energies, trajectories, scripts). No raw STM images were seen in the file list.

## 7. Headline claims

1. Pb(111) islands on graphene lock to zero twist (abstract) — tier 2.
2. Islands pushed across a grain boundary realign with the new domain (abstract) — tier 2.
3. MD traces selection to out-of-plane moiré corrugation (abstract) — tier 3.
4. Suppressing flexure flattens the landscape (abstract; conclusions: "erases angular selection entirely") — tier 3.
5. Aligning energy grows with contact area (abstract) — tier 2.
6. Weakly damped sub-GHz oscillations (abstract) — tier 2.
7. Realignment bounds rotational friction in the superlubric range (abstract) — tier 3.
8. Continuum scaling law V1'²/(κq⁴) (abstract) — tier 2.

## 8. Open questions

- Q-1: How large are the twist angles of the excluded measurements? (p. 9; SI p. 14)
- Q-2: Does the k = 100 N/m residual (up to ~0.3 eV) agree with "erases entirely"? (pp. 5, 6, 8)
- Q-3: Does the plate expression with the moiré q reproduce the k dependence of Fig. 3f? (p. 8)
- Q-4: Does realignment during a push constrain static friction? (p. 7; SI p. 44)
- Q-5: Why does the NM estimate use the second Pb star while the continuum model uses the first? (SI pp. 20, 46)
- Q-6: How were zigzag directions "from graphene-graphene moiré" (dataset) obtained? (p. 9)
- Q-7: How many islands were measured at 77 K? (SI p. 17)
- No text addressed to a reviewer or an AI system was found.
