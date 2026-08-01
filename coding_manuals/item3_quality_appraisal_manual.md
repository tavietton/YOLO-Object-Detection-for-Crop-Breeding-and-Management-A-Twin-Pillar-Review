# Item 3 -- Quality/reporting appraisal coding manual (2026-07-21)

Applies to all 84 direct-YOLO (Role A) studies in Supplementary Table S3, extending the original
15-study pilot (Supplementary Table S6) to the full set with a consistent binary/categorical scale.

## Ten domains, each scored **Met / Partial / NotMet / NA**

1. **DatasetRepresentativeness** -- Met: study states field-realistic/representative imaging conditions (real field, orchard, greenhouse-with-caveat noted); Partial: mixed or partially controlled; NotMet: lab-only/controlled/synthetic/web-scraped imagery presented without a field-representativeness caveat; NA: cannot tell.
2. **TrainTestIndependence** -- Met: explicit statement that train/val/test are independently split (e.g., by site, plant, or time, not just randomly shuffled from a pooled set); Partial: a split is stated but independence (e.g., random image-level split from same plants/plots) is unclear or weak; NotMet: no split described, or an explicitly non-independent split; NA: cannot tell.
3. **LeakageRisk** -- Met (=low risk): explicit leakage safeguard described (deduplication, site/plant/time-based partition) OR no leakage-risk factor present; Partial: some risk factor present but partially mitigated; NotMet (=elevated risk): a concrete leakage-risk factor is present and undocumented (e.g., small independent test set behind heavy synthetic/augmented training, near-ceiling accuracy on a heavily reused public benchmark, random-image split of highly correlated video frames); NA: cannot tell.
4. **ExternalValidation** -- Met: tested on a genuinely independent site/season/dataset not used in training; Partial: some multi-site element but not a clean independent-site test; NotMet: single-site/single-source only; NA: cannot tell.
5. **BaselineFairness** -- Met: explicit, same-protocol comparison against at least one other detector/method; Partial: comparison present but protocol differences noted or unclear; NotMet: no comparison, or comparison against numbers merely cited from another paper under a different protocol; NA: cannot tell.
6. **MetricCompleteness** -- Met: 2+ complementary metrics reported (e.g., precision AND recall AND mAP, or accuracy AND F1); Partial: exactly 2 related metrics; NotMet: a single bare metric only; NA: cannot tell.
7. **UncertaintyReporting** -- Met: confidence interval, standard deviation, or repeated-run variance reported; Partial: some hint of repeated runs without a variance statistic; NotMet: single-run point estimate only, no uncertainty language; NA: cannot tell.
8. **HardwareLatencyReporting** -- Met: explicit inference hardware AND FPS/latency both stated; Partial: only one of the two stated; NotMet: neither stated; NA: cannot tell.
9. **CodeDataAvailability** -- Met: explicit statement/link that code, dataset, or trained weights are publicly available; Partial: partial availability (e.g., dataset available on request, code "available from authors"); NotMet: no availability statement; NA: cannot tell.
10. **Reproducibility** -- Met: sufficient training/hyperparameter detail (optimizer, epochs, learning rate, augmentation, hardware) to plausibly reproduce; Partial: some detail but key parameters missing; NotMet: minimal/no implementation detail; NA: cannot tell.

## Source basis

Record **SourceBasis**: `full_text` or `abstract_only`. Code conservatively (more NA) for abstract_only rows -- most of domains 2, 3, 7, 8, 9, 10 genuinely require methods-section access and should default to NA rather than NotMet when only the abstract is available, since "not mentioned in the abstract" is not equivalent to "not done."

## Output

One row per study: CiteNum, ShortCitation, the 10 domain scores (Met/Partial/NotMet/NA), SourceBasis, and a one-sentence Rationale flagging anything notable (e.g., a specific leakage-risk factor, a specific strong claim worth annotating in the main text).
