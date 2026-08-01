# Item 5 -- Two-axis integration-framework coding manual (2026-07-21)

Applies to all 84 direct-YOLO studies (Supplementary Table S3, Role A). Replaces the single five-stage
`DownstreamIntegrationLevel` scale (measurement only / decision support / decision support via GWAS /
robotic prototype / autonomous action) with **two independent axes**, per Ton's explicit critique: a
single ordinal scale wrongly implies a breeding image-to-GWAS pipeline and a harvesting robot are
directly comparable "how far along" the same line. They are not on the same line. Code each study on
both axes independently; a study's Axis 1 stage does not constrain or predict its Axis 2 stage.

## Axis 1 -- Biological/analytical integration

How far the detector's output is carried toward a biological or decision-relevant claim.

1. **Detection output** -- the study reports raw detection results (counts, bounding boxes, segmentation
   masks, classifications) and stops there; no further biological trait is computed or the trait is
   merely the detection target itself restated (e.g., "we detected 340 panicles" with no further use of
   that count).
2. **Derived biological trait** -- detection output is converted into a biologically meaningful
   measurement beyond the raw count/box: size, area, growth rate, severity score, ripeness stage,
   density, yield estimate, etc. Most phenotyping and monitoring studies reach at least this stage.
3. **Association or prediction** -- the derived trait is used as input to a statistical or predictive
   model linking it to a genetic, environmental, or outcome variable: GWAS, genomic selection, yield
   forecasting regression against later harvest, disease-spread prediction, or similar. Score this stage
   only if the study itself performs or directly feeds such an analysis, not if it merely speculates
   that the trait "could be used for" this purpose.
4. **Demonstrated selection or management decision** -- the study demonstrates an actual decision made or
   enacted from the trait/prediction: selecting or ranking genotypes/accessions on the trait, triggering
   or simulating a management action (spray timing, harvest timing, thinning) from the model output. A
   discussion-section suggestion that the work "could inform" decisions does not qualify; the decision
   step must be shown, applied, or simulated within the study itself.

## Axis 2 -- Operational integration

How far the detection system itself is deployed toward real-world operation, independent of what
biological question it answers.

1. **Offline measurement** -- detection is run on previously collected images/video in a research
   setting; no live or field-deployed system is described.
2. **Human decision support** -- detection output is delivered to a human in a form meant to support a
   real decision (a monitoring dashboard, a field report, an alert), whether or not the paper confirms
   the decision was actually acted on.
3. **Integrated downstream module** -- detection output feeds automatically into another automated
   system or software pipeline without a human decision step in between (e.g., auto-updates a
   farm-management database, auto-triggers an irrigation or spray schedule module), but does not itself
   drive a physical actuator.
4. **Actuated prototype** -- detection output drives a physical actuator (robotic arm, gripper, cutting
   tool) in a research/lab or single-field-trial prototype; this is the stage nearly all harvesting-
   robotics studies in this corpus reach.
5. **Autonomous field action** -- the system performs the physical action autonomously under real field
   conditions beyond a single controlled demonstration (e.g., a multi-run or multi-site field trial of
   the same autonomous system, not merely one bench test).
6. **Routine operational deployment** -- the system is described as in regular, ongoing real-world use
   (commercial, institutional, or extended multi-season operational use), not a one-off research
   demonstration. Expect this stage to be rare-to-absent in an academic corpus.

## Coding rules

- Code from full methods/results text where accessible; abstract-only coding is conservative (prefer the
  lower/more literal stage when the abstract does not state enough to justify a higher one).
- Each axis: report the stage number (1-4 for Axis 1, 1-6 for Axis 2) plus a one-sentence rationale
  quoting or paraphrasing the specific textual basis for that stage, not the detector's general topic.
- A study can score Axis 1 = 1 with Axis 2 = 4 (e.g., a harvesting robot that only reports "grasp point
  detected" as its biological content but is a fully actuated prototype) or the reverse (Axis 1 = 3,
  Axis 2 = 1: a GWAS-linked phenotyping pipeline run entirely offline). Do not let one axis anchor the
  other.
- Record **SourceBasis**: `full_text` or `abstract_only`.

## Output

One row per study: CiteNum, ShortCitation, AnalyticalAxis (1-4), AnalyticalAxis_Rationale,
OperationalAxis (1-6), OperationalAxis_Rationale, SourceBasis.
