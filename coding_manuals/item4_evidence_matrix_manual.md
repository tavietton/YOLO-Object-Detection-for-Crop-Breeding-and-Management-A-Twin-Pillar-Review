# Item 4 -- Technical evidence matrix coding manual (2026-07-21)

Applies to all 84 direct-YOLO studies. **Reuses fields already coded in Item 1 (architecture-response
fields: ExtraSmallObjectHead, MultiScaleFusion, ResolutionPreserving, DeformableConv, Attention,
TransformerHybrid, LightweightBackbone, PruningQuantization, Tracking, Segmentation, PoseKeypoint,
SyntheticData) and Item 3 (CodeDataAvailability, HardwareLatencyReporting, ExternalValidation,
TrainTestIndependence) rather than re-coding them** -- this manual covers only the remaining variables
Item 4 asks for that Items 1 and 3 did not already capture.

## New variables to code, each as **Reported / NotReported / NotApplicable**, plus the value where Reported

1. **BaseYOLOVersion** -- already in Supplementary Table S3 (Detector_Verified); do not recode, just carry it forward.
2. **AnchorBasedOrFree** -- Reported if the paper states or its named base version implies anchor-based vs. anchor-free (e.g., YOLOv8+ is anchor-free by design, YOLOv3/v4/v5 anchor-based; if the paper doesn't discuss it and the base version alone doesn't settle it, NotReported).
3. **LossFunctionChange** -- Reported (with the named loss, e.g., "CIoU→SIoU", "focal loss added") if the paper describes a specific loss-function modification; NotReported if using stock loss unmodified or not discussed.
4. **ParameterCount** -- Reported (with value, e.g., "6.2M params") if stated; else NotReported.
5. **FLOPs** -- Reported (with value) if stated; else NotReported.
6. **InputResolution** -- Reported (with value, e.g., "640x640") if stated; else NotReported.
7. **ModelFileSize** -- Reported (with value, e.g., "14.2 MB") if stated; else NotReported.
8. **OriginalImageCount** -- Reported (with value) if the number of original (non-augmented) images is stated; else NotReported.
9. **AugmentedImageCount** -- Reported (with value) if the post-augmentation training set size is stated; NotApplicable if the paper states no augmentation was used; else NotReported.
10. **ObjectInstanceCount** -- Reported (with value) if the number of annotated object instances/bounding boxes is stated (distinct from image count); else NotReported.
11. **TrainValTestSplitRatio** -- Reported (with the exact ratio, e.g., "70/15/15" or "8:1:1") if stated numerically; else NotReported. (Distinct from Item 3's TrainTestIndependence, which is about whether the split was independent, not the ratio itself.)
12. **SitesSeasons** -- Reported (with the count, e.g., "3 sites, 2 seasons") if the number of distinct collection sites and/or growing seasons is stated; else NotReported.
13. **IoUConvention** -- already partly in Table S3 for the original 81; for the 25 new breeding studies and to confirm/complete the rest, code Reported (with the value, e.g., "0.5", "0.5:0.95") if an explicit IoU threshold is stated for the primary detection metric; NotApplicable if the study's primary metric isn't IoU-based (e.g., pure classification accuracy); else NotReported.
14. **ConfidenceThreshold** -- Reported (with value) if the confidence/objectness threshold used for evaluation is stated; else NotReported.
15. **License** -- Reported (with the license name) if the paper or its linked dataset/code repository states a license; else NotReported.
16. **AnnotationProtocol** -- Reported (with a brief description) if the paper describes who annotated the data and how (e.g., "manually annotated by 3 experts using LabelImg," "semi-automatic with human verification"); else NotReported.

## Source basis

Record **SourceBasis**: `full_text` or `abstract_only`. For abstract_only studies, expect nearly all of
these technical variables to be NotReported (not NA -- the manual's own working assumption, stated by
Ton's memo, is that abstracts essentially never carry this level of technical detail; only mark Reported
if the abstract genuinely states the value).

## Output

One row per study: CiteNum, ShortCitation, the 16 fields above (status + value where Reported),
SourceBasis, one-sentence Rationale.
