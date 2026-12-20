---
name: aops-voice-latency
description: "Locate delay between end of speech and first audible response in a voice system."
---

# Measure conversational latency

**Inputs.** Timestamped, consented events with clock, transport and buffering metadata. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Separate end-of-turn detection, upload, recognition, reasoning, synthesis and playback. Trace overlapping stages on one timeline.
2. Compute time to first audible output and cancellation delay separately. Use tail measurements across comparable turns and mark missing timestamps.
3. Compare a proposed change on the same permitted workload. Reject speedups that clip corrections, change meaning or disclose additional data.

## Return

Return the critical path, observed latency range and one measurable next optimization. No new recordings are authorized.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A server returns a token immediately while a client buffers several seconds of audio. The token timestamp misses the user delay.

## Sources

Gulli & Nawalgaria, PDF pp. 189–195
