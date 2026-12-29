# Group E: Novelty and scope

### E-01: ETiCT introduced

**Claim (verbatim).** "This study introduces electron-tomography-informed nano-CT (ETiCT), a two-part strategy that uses high-resolution electron tomography (ET) to improve lower-resolution nano-CT images of larger volumes." (Abstract)

**Internal evidence.** Both parts are carried out (Secs. 2.2, 2.3). "Larger volumes" is shown quantitatively only inside the ET-covered region.

**Literature.** Reference [2], with a shared author, states that correlative 360° ET and nano-CT on the same particle were used so that ET improves nano-CT pore segmentation [C-001, abstract only]. The paper cites it for AI segmentation in general and does not say that the first part was done before. For the second part, a search in this run found no earlier ET-target super-resolution of nano-CT.

**Alternatives.** The 2021 segmentation may have used thresholds guided by ET and not a classifier trained on ET annotations; the abstract does not say.

**Standard practice.** The relation to the earlier workflow stated (P-10).

**Strongest reading.** The super-resolution part is new as far as found; ET-guided nano-CT segmentation is an earlier approach, here with a supervised classifier.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** A statement of how the first workflow differs from that of [2].
- **Summary:** ET-guided nano-CT segmentation was already reported in the paper's reference 2.

### E-02: a gap in grayscale ET-to-nano-CT super-resolution

**Check.** One web search in this run found no such method; this is not an exhaustive search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No counterexample found in a limited search.

### E-03: supports quantitative, scale-bridging 3D characterization

**Claim (verbatim).** "Together, these ETiCT workflows improve segmentation fidelity and interface sharpness, supporting quantitative, scale-bridging 3D characterization of hierarchical porous and particulate materials." (Abstract)

**Internal evidence.** One silica monolith, one specimen. Super-resolution is slice-wise 2D with no 3D analysis; no quantitative descriptor is derived from its output. The LFOV scale is not used (stated in Sec. 3). No particulate material is studied. Segmentation fidelity is not scored (B-01).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A downstream descriptor from the improved data checked against a reference (P-10, P-15).

**Strongest reading.** On one porous silica specimen the workflows give smaller segmented pores and sharper 2D images in the region near the ET volume.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.3.4, 3, 4
- **Would settle it:** A validated 3D descriptor over a volume larger than the ET field, ideally on a second material.
- **Summary:** One specimen, 2D super-resolution and no validated larger-volume descriptor.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
