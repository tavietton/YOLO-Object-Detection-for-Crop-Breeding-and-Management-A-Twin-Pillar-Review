# Item 1 -- Target-visibility coding manual (2026-07-21)

Applies to the 84 direct-YOLO (Role A) studies in Supplementary Table S3.

## Seven visibility dimensions, scored per study

Scale for each: **0 = low difficulty, 1 = moderate difficulty, 2 = high difficulty, NA = insufficient information** in the accessible text to judge.

1. **Relative object size** -- target extent as a fraction of the image/frame. 0 = large/dominant in frame; 1 = moderate; 2 = small object explicitly noted as a challenge (e.g., tiny pest, distant small fruit).
2. **Target density** -- instances per unit area/image. 0 = sparse/individual; 1 = moderate clustering; 2 = dense/heavily clustered, overlapping instances.
3. **Occlusion** -- fraction of a typical target obscured by other targets/foliage/structures. 0 = minimal/not reported as an issue; 1 = partial/moderate; 2 = severe occlusion explicitly reported as a challenge.
4. **Target-background contrast** -- visual separation between target and background. 0 = high contrast (distinct color/controlled backdrop); 1 = moderate; 2 = low contrast/camouflage explicitly noted.
5. **Background clutter** -- visual complexity of the non-target scene. 0 = clean/controlled background; 1 = some clutter; 2 = complex field/canopy clutter explicitly noted as a challenge.
6. **Morphological variability** -- how much target appearance changes across growth stage/cultivar/lighting. 0 = stable appearance; 1 = some variability; 2 = high variability explicitly noted.
7. **Imaging control** -- acquisition conditions. 0 = fully controlled (lab/greenhouse, fixed setup); 1 = semi-controlled; 2 = uncontrolled field conditions (variable weather/lighting/angle/platform motion).

**Tier mapping** (for cross-checking against the manuscript's existing 3-tier axis): a study whose *dominant* difficulty dimension(s) score 2 maps to Tier 3 (low visibility); a study whose dominant dimension is target density/occlusion (score 2 on those, others lower) maps to Tier 2 (densely clustered); a study with mostly 0s across all seven maps to Tier 1 (high visibility). Where dimensions conflict or no single dominant dimension is identifiable, code `Tier = Ambiguous` and say why.

## Detector-design response fields, scored per study (yes/no/NA)

- **ExtraSmallObjectHead** -- added a P2 or finer detection head / extra small-object scale.
- **MultiScaleFusion** -- FPN/PAN/BiFPN or other explicit multi-scale feature-fusion modification.
- **ResolutionPreserving** -- space-to-depth, dilated/atrous convolution, or similar operation preserving spatial detail.
- **DeformableConv** -- deformable convolution or deformable attention.
- **Attention** -- channel/spatial/self-attention module (CBAM, SE, CA, transformer-attention, etc.) added to the backbone/neck.
- **TransformerHybrid** -- a transformer block/backbone combined with YOLO.
- **LightweightBackbone** -- MobileNet/GhostNet/ShuffleNet or a named "lightweight"/"tiny"/nano-scale backbone swap.
- **PruningQuantization** -- explicit model pruning, quantization, or knowledge distillation.
- **Tracking** -- paired with a tracker (DeepSORT, Kalman filter, ByteTrack, etc.) for multi-frame/video use.
- **Segmentation** -- instance/semantic segmentation head alongside detection.
- **PoseKeypoint** -- pose or keypoint estimation head (e.g., for grasp-point/picking-point localization).
- **SyntheticData** -- synthetic/augmented/GAN-generated training data.

## Source basis field

For every study, record **SourceBasis**: `full_text` (methods/results actually read) or `abstract_only` (only abstract/title accessible -- code conservatively, mark NA more often, and do not infer a dimension score from the task name alone without textual support).

## Output

One row per study (CiteNum, ShortCitation, the 7 dimension scores, DominantDimension(s), Tier, the 12 detector-response yes/no/NA fields, SourceBasis, one-sentence Rationale).
