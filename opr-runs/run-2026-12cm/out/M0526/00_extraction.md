# Extraction

## 1. Bibliographic header

- **Title:** Selective coupling and spectral evolution of topological domain-wall states under local perturbations
- **Authors (as printed):** Ricardo Y. Díaz-Bonifaz, Edna M. Hernández, Carlos Ramírez
- **Server:** arXiv, cond-mat.mes-hall. **Identifier:** arXiv:2611.17607v1 (submitted 13 Nov 2026; PDF dated 16 Nov 2026). Publicly available. 26 pages, 9 figures.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2611.17607v1), opened in this run. No ancillary files listed.
- **Scope check (batch):** the paper reports new impedance measurements on a 27-node RLC circuit (Figs. 6, 7), so it is in scope.

## 2. Abstract (verbatim; the listing's abstract has the same wording)

"In this work we investigate the spectral evolution of topological domain-wall states in a one-dimensional structure described by the Su-Schrieffer-Heeger (SSH) model. We show that a local potential applied to the domain wall induces a selective coupling between a topological state and specific bulk states. Moreover, by increasing the gate potential, we observe that the domain wall state energies asymptotically reach a bulk band, whereas new domain wall states appear on the opposite side of the band. As a consequence, the domain-wall-state spectrum evolves through a sequence of localized states that remain separated from the bulk continuum. These effects are also reflected in transport calculations, where the conductance peaks follow the evolution of the energy spectrum. To experimentally verify these phenomena, we realize an RLC topo-electrical circuit and perform impedance spectroscopy measurements. We find that the impedance matches the local density of states, exhibiting resonances at frequencies associated with the bulk energies that selectively couple to the domain wall topological state."

## 3. Figures, tables and equations

- **Fig. 1 (p. 4):** schematic of the two-domain chain; DW site has two v bonds.
- **Eqs. 1, 2 (p. 5):** Hamiltonian; v=1, w=1.5, gate eps_G on DW sites, on ends if delta_GB=1.
- **Fig. 2 (p. 8):** spectra vs eps_G, N=7, N_DW=1, ungated (a) and gated (b); |psi|^2 of selected states (c-e). Text: E ≈ 2.64 for the top state at eps_G=1.3 (p. 7).
- **Fig. 3 (p. 9):** N=20, N_DW=5 (235 sites), gated ends; (b) gap states at eps_G=1 (blue: ends; red: DWs) and top states (magenta).
- **Eq. 3, Fig. 4 (pp. 10-11):** spectra and conductance maps, ungated ends. Lead hopping t_C is not given. In 4(c) one bright curve crosses the gap; no vertical line at E=0.
- **Fig. 5 (p. 13):** circuit schematic. As drawn, the DW node (red circle) is joined by C2 to both neighbours, and each end node by C2 to its neighbour and by C1 to ground.
- **Eq. 4 (p. 13):** eps_G = C3 + C1 - C2. **Eq. 5 (p. 14):** |Z| from divider voltage ratio. **Eq. 6 (p. 14):** LDOS with eta = 1e-8.
- **Fig. 6 (p. 15):** measured |Z| (a, c) at edge (node 0), bulk (node 7), DW (node 13) for C3 = 33 nF and 10 nF, 0-250 kHz; LDOS (b, d). No LDOS overlaid on data; no error bars. Peak positions digitised in this review (600 dpi render; reading uncertainty about ±1 kHz below 120 kHz, ±5 kHz above, where the sampling is coarse):
  - (a) DW: 22.8, 46.9, 55.1, 71.9, 107, about 220 (weak). Bulk: 16.0, 39.3, about 51, 66.0, 97.0, about 190.
  - (c) DW: 28.2, 37.2, 45.3, 53.6, 69.7, 106.5, 215. Edge: 21.8. Bulk: 16, 38.6, 44.2, about 51, 63.2, 70.2, 94.3, about 185, 224.
- **Fig. 7 (p. 16):** C3 = 1 µF, DW node: single measured peak about 90 Ω at about 5 kHz; |Z| about 10 Ω below 1 kHz; LDOS (b); eigenfrequencies (c).
- **Figs. 8, 9, Eqs. A1-A11 (pp. 19-23):** graph rules; E = 1/(omega^2 L), Heff.

## 4. Methods

Samples (one circuit, three settings of C3):
- p. 12: "a chain with Nsites = 27 sites"; "NDW = 1 and N = 7".
- p. 13, Fig. 5 caption: C1 = 10 nF ± 10%, C2 = 47 nF ± 10%, L = 1 mH ± 10%, R = 1 Ω ± 1%.
- pp. 14-16: C3 = 33 nF ± 10% and 10 nF ± 10% (Fig. 6, three nodes), 1 µF (Fig. 7, DW node).
- Conclusion (pp. 17-18): "a topo-electrical RLC circuit realization of the multi-domain SSH chain", no values.

Instruments: Tektronix AFG320 generator, Rigol DH924 oscilloscope, reference resistor 220 Ω ± 10% in series; amplitude and phase of Vout relative to the input; Eq. 5.

Left unstated: whether component values were measured; inductor series resistance and self-resonance; generator output impedance and where Vin is sampled; probe type and capacitance; drive amplitude; frequency step; repeat readings; uncertainty on |Z|; board layout; t_C for Fig. 4.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A potential at the DW induces selective coupling between a topological state and specific bulk states (abstract). Tier 2.
2. Gap-state energies reach a bulk band asymptotically while new DW states appear on the other side (abstract). Tier 2.
3. The DW-state spectrum evolves through a sequence of localized states separated from the continuum (abstract). Tier 2.
4. Conductance peaks follow the spectrum (abstract, Sec. III). Tier 1.
5. DW-site impedance resonates at the bulk energies that couple to the DW state (abstract, Sec. IV). Tier 2.
6. This is direct experimental evidence of the selective bulk-topological coupling (Sec. IV, V). Tier 2.
7. The impedance resonances accurately reproduce the theoretical LDOS (abstract, Sec. V). Tier 2.
8. The emergence of a localized DW state outside the gap was observed, confirming the spectral evolution (Sec. V). Tier 2.

## 8. Open questions

- Q-1: Does Fig. 5 show C1 and C2 in the places the text (p. 12) gives them? (p. 13)
- Q-2: Is eps_R = i/(omega R) the term a series resistor produces? (p. 13)
- Q-3: Does eta = 1e-8 reproduce the peak widths of Fig. 6(b, d)? (p. 14)
- Q-4: Does R = 1 Ω account for the measured widths and heights, e.g. 90 Ω in Fig. 7? (pp. 13, 16)
- Q-5: Which of the Fig. 3(b) gap states, DW or end, have the higher energy? (p. 9)
- Q-6: Is the detached top state specific to a topological DW, or would a potential on any interior site produce it? (pp. 9, 10)
- Q-7: How much of the trace shift goes to the top state at moderate eps_G? (pp. 6, 17)
- Q-8: Do the DW-site band peaks move between C3 = 33 and 10 nF as the model predicts? (p. 15)
- Q-9: Is the odd/even alternation at the DW a mirror-symmetry selection rule, independent of topology? (pp. 6, 16)
- Q-10: Do the gap states all appear in the conductance, as the spectrum is said to be reproduced? (pp. 11, 18)
- Q-11: Is Ref. 34's title consistent with its volume and article number? Is Ref. 35's volume right? (p. 26)
