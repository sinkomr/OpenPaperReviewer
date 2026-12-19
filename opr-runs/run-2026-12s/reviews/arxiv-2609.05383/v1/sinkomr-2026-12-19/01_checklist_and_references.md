# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used by the paper: oblique-incidence sputter deposition, longitudinal MOKE, AFM, SQUID magnetometry, polarized neutron reflectometry (PNR), nuclear forward scattering (NFS) of synchrotron radiation with a ⁵⁷Fe probe layer, and micromagnetic simulation. Ad hoc items were written for PNR, NFS, anisotropy from MOKE loops and micromagnetics (the techniques that carry the headline). No user concerns (standard review, automated run).

### Core-card items (card id in brackets)

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 4, 6, 7 (raw PNR and NFS) available, and is the place stated? | C-AVAILABILITY.1 | Data statement |
| P-2 | Is the analysis described well enough to repeat (GenX and NEXUS models, constraints, starting values)? | C-AVAILABILITY.2 | Methods p. 11–12 |
| P-3 | Does every headline quantity (68°, 42°/57°/51°, Ku, 1.3 μB, 1.3 kJ/m3) carry an uncertainty, and how was it obtained? | C-UNCERTAINTY.1 | Figs. 4, 7; Table 1 |
| P-4 | Are uncertainties propagated (fit errors → total rotation; Ms → Ku; model assumptions)? | C-UNCERTAINTY.2 | Table 1; Eq. (1) |
| P-5 | Is calibration described (NFS depth–position, XRR wedge, PNR resolution, SQUID normalisation)? | C-UNCERTAINTY.3 | Methods |
| P-6 | Is there a control in which the twist should be absent (single anisotropy, parallel axes) and is it shown to be absent? | C-CONTROLS.1 | Secs. 2.2–2.3 |
| P-7 | Alternatives for the remanent twist (lateral domains, out-of-plane components, interface effects) each tested by measurement, not only argued against? | C-CONTROLS.3 | Secs. 2.2–3 |
| P-8 | Are the data processing steps (PNR sublayer model, NFS background spiral, normalisation) described and is the unprocessed data shown next to the fits? | C-PROCESSING.1–2 | Figs. 4, 6 |
| P-9 | Do the extracted angles survive reasonable changes to the model (number of sublayers, background-spiral assumption, fixed θ = 1.8°)? | C-PROCESSING.3 | Methods; Table 1 |
| P-10 | Is the strength of evidence in proportion to the claims (tunable, independent, direction)? | C-EVIDENCE.1 | Abstract; Sec. 3 |
| P-11 | Does more than one independent method support each headline claim? | C-EVIDENCE.2 | PNR and NFS |
| P-12 | Does each statement in the abstract and conclusions trace to a specific result? | C-EVIDENCE.3 | Abstract; p. 10–11 |
| P-13 | Does any value lie beyond an established limit (1.3 μB/Fe against Fe bulk 2.2 μB; 8–76× larger Ku in simulation)? | C-EVIDENCE.4 | p. 5, p. 18 |
| P-14 | Are the same samples, fields and numbers given consistently (PNR and NFS samples, field angles, channels fitted, step sizes)? | C-CONSISTENCY.1 | Throughout |
| P-15 | Can quoted numbers be recomputed (total rotation from Table 1; Ku from Hk; energy density order of magnitude)? | C-CONSISTENCY.2 | Table 1; Eq. (1); SI |
| P-16 | Do the figures show what the text says (Fig. 4i against "68°"; Fig. 7 against "gradual" and "most nearly uniform")? | C-CONSISTENCY.3 | Figs. 4, 7 |
| P-17 | Are separate measurements really separate data (Fig. 6 panels; thin/centre/thick spectra)? | C-CONSISTENCY.4 | Fig. 6 |
| P-18 | Is the number of independent samples stated for each result and what counts as one? | C-STATISTICS.1 | Whole paper |
| P-19 | Are conclusions based on effect sizes with uncertainties (differences between Pt regions against their errors)? | C-STATISTICS.2 | Sec. 3 |
| P-20 | Are analysis choices (which positions, which channels, fixed parameters) fixed in advance or disclosed? | C-STATISTICS.3 | Methods |
| P-21 | Is the scatter of the data consistent with the stated measurement (NFS counts 2–3 Hz; PNR high-q)? | C-STATISTICS.4 | Figs. 4, 6 |

Dropped as plainly not applicable: C-CONTROLS.2 (randomization/blinding of allocation: a physical-sample study with no allocation of subjects). C-AVAILABILITY and the others apply in full.

### Ad hoc items

| Id | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-22 | PNR: is the model for non-collinear magnetisation fitted to all four channels with stated χ², resolution and parameter uncertainties, and is an alternative model (non-uniform pitch, reduced moment, laterally averaged domains) compared? | ad hoc (PNR) | Fig. 4g–j; p. 11 | Blundell and Bland 1992 (doi:10.1103/PhysRevB.46.3391); Causer et al. 2023 (paper ref. 38) |
| P-23 | PNR: does the remanent moment magnitude stay equal to the saturated one, or does a reduction signal lateral averaging, out-of-plane components or model error? | ad hoc (PNR) | Fig. 4d against 4i | Blundell and Bland 1992; Causer et al. 2023 |
| P-24 | NFS: are the angles from fits of a model with all hyperfine parameters stated, is the non-enriched fraction handled, and are systematic uncertainties from the background-layer model given? | ad hoc (NFS) | Fig. 6; Table 1 | Röhlsberger et al. PRL 89, 237201 (2002) (paper ref. 14; record matches in this run) |
| P-25 | NFS probe layer: is the depth assigned to each position derived from an independent calibration with the resolution (layer thickness, beam footprint) stated? | ad hoc (NFS) | Fig. 7a | Röhlsberger et al. 2002 |
| P-26 | Anisotropy: is Ku from loops derived with Ms measured on the same film, and is the anisotropy of the actual 100 nm and 8 nm layers measured or only inferred from 5 nm reference films? | ad hoc (anisotropy) | p. 5, S2 | Hellman et al. 2017 (doi:10.1103/RevModPhys.89.025006); unverified judgement for the transfer from 5 nm to 92 nm films |
| P-27 | Micromagnetics: are simulation inputs the measured quantities, is the code validated and is the simulated profile compared with the measured one? | ad hoc (micromagnetics) | SI p. 18 | Vansteenkiste et al. 2014 (doi:10.1063/1.4899186) |

## Part B: Reference triage

The paper has 42 references in the main text and 5 in the supplement. Record check was done only for references with an identifier that could be looked up with the method's script in this run (Crossref) or that I opened (see `04_references/`).

| Ref (list no.) | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 18 Dzemiantsova, Meier, Röhlsberger, Sci. Rep. 5, 16153 (2015) | theoretical basis (zero-field helix in soft film between hard layers with different anisotropy; energy storage; FMR filter); the text's "theoretically8" and application claims rest on it, though the in-text number does not match | p. 2, p. 11, abstract applications | matches (Crossref) | none found | high |
| 15 Fust et al., Sci. Rep. 6 (2016) | one of several supports (Dy-Fe helices at low T); cited in text as "Fust et al.16" | p. 2 | matches (Crossref, doi:10.1038/srep33986) | none found | high |
| 9 Vedmedenko and Altwein, PRL 112, 017206 (2014) | theoretical basis for energy-storing helices; cited as "Vedmedenko et al.,10" | p. 2 | arXiv record 1312.4342 exists, the lookup flagged the year (2013 arXiv against 2014 PRL: preprint date, not an error) | none found | high |
| 14 Röhlsberger et al., PRL 89, 237201 (2002) | basis of the NFS depth-resolved method and of the exchange-spring bilayer statement | p. 2, p. 6, p. 12 | matches (Crossref) | none found | medium |
| 40 Röhlsberger, Nuclear Condensed Matter Physics (Springer 2004) | source of the NFS "accuracy of around 1˚" | p. 12 | not checked (book, no identifier) | not checked | medium |
| 24 Willing et al., ACS AMI 13, 32343 (2021); 28 Schlage et al., Adv. Funct. Mater. 26, 7423 (2016) | prior OID non-collinear multilayers; basis of the novelty framing | p. 2–3 | not checked (no identifier given) | not checked | medium |
| 23 Bubendorff et al., EPL 75, 119 (2006) | origin of OID-induced anisotropy | p. 2 | not checked | not checked | medium |
| 31–33 Schlömann 1970; Liedke et al. 2013; Arranz et al. 2014 | theoretical basis for surface-roughness stray-field anisotropy | p. 9 | not checked | not checked | medium |
| 34 Thiaville et al., EPL 100 (2012) | basis for the √(A/Keff) length scale (about Dzyaloshinskii walls) | p. 10 | not checked | not checked | low |
| 39, 42 GenX, NEXUS | analysis software | p. 12 | 39 not checked; 42 DOI (zenodo) not resolvable with the Crossref lookup | none | low |
| 36 ILL data DOI (proposal 5-54-401) | data set for PNR; title mentions FeCo | p. 12 | DOI (DataCite) not resolvable with the method's Crossref lookup | not checked | low |
| 10 Parkin et al. PRL 64, 2304 (1990); 38 Causer et al. 2023 | background | p. 12 etc. | match (Crossref) | none found | low |

Background references (low priority, not individually opened): 1–8, 10–13, 16, 17, 19–22, 25–27, 29, 30, 35, 37, 41, and supplement refs. 1–5. Only mismatches are noted: none of those with a Crossref-resolvable identifier mismatched; refs. 21 (no venue, year or DOI), 29 (a thesis) and 41 (conference series) have incomplete or non-standard records; no notices were found for any record that was looked up.

**Incomplete or misnumbered citations in the text.** Reference numbers in the text for refs. 8–18 do not agree with the list: "Vedmedenko et al.,10" is list no. 9; "Fust et al.16" is list no. 15; "exchange-spring bilayer systems. 15" points to list no. 15 (Fust, Dy-Fe), while the exchange-spring bilayer work is list no. 14 (Röhlsberger 2002); "theoretically8" points to list no. 8 (Khajetoorians, atomic logic), while the described trilayer theory is list no. 18 (Dzemiantsova); "23,23" is a repeated number; "24" is used for two different statements; ref. 21 has no venue or year. These are Cosmetic unless a claim relies on the wrong source (noted in `04_references/`).

**Work not cited that a reader would expect.** None added: no specific source was opened that would change the review.

## Reading list for Phase 4

Refs. 18, 15, 9 (high); ref. 14 and ref. 40 as far as they can be reached (the PRL record is checked by lookup; its full text was not opened: expected `Could not access`).
