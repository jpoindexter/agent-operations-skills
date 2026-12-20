# Choosing between similar jobs

Start with the first unresolved decision. These fictional cases exercised the dispatcher and local instruction cards. They are examples of how to apply the procedures, without live financial, customer or audio activity.

## A filter with perfect precision

Of 1,000 messages, a rule retains 40. Every retained message is relevant. A separate review finds 4 relevant messages among 80 sampled from the 960 rejects.

Use [prefilter](../skills/aops-prefilter/SKILL.md) to check what the rule missed. If the sample is representative, the estimated number of missed messages is 960 × 4/80 = 48. Estimated message recall is 40/(40 + 48), about 45%. The confirmed fact is that at least four relevant messages were missed. Counting customers requires a separate identity and deduplication check.

Use [classify](../skills/aops-classify/SKILL.md) instead when reviewers disagree about what constitutes a relevant message.

## A speaker changes a number

Playback stops after the user interrupts a proposed quantity of fifteen with a correction to fifty. An action is already pending.

Use [voice-turn](../skills/aops-voice-turn/SKILL.md) to invalidate the abandoned turn and clear queued audio. Keep the new quantity provisional until the utterance is final. Check what happened to the pending operation and whether the changed terms are authorized. Do not send a replacement blindly.

Use [voice-latency](../skills/aops-voice-latency/SKILL.md) when the unresolved issue is the delay before playback stops.

## Two workers receive a payment event

Both workers receive the same input. A remote acknowledgment is lost. No further payment is authorized.

Use [checkpoint](../skills/aops-checkpoint/SKILL.md) for the existing incident. Correlate all worker attempts to the same intended effect. Reconcile with the destination if authorized. Hold uncertain results. A missing acknowledgment provides no evidence that the effect failed.

Use [idempotency](../skills/aops-idempotency/SKILL.md) for prevention at design time. Use [retry](../skills/aops-retry/SKILL.md) to assess a new attempt only after the outcome and current permission are known.

## Scope of verification

An independent reviewer selected these three routes and exercised the JSON reader. The review prompted clarifications about units of analysis, finalizing a corrected spoken turn, and reconciling concurrent attempts. These cases are now public examples. Do not reuse them as a blind benchmark.
