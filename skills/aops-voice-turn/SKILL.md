---
name: aops-voice-turn
description: "Design a real-time voice turn boundary when the speaker interrupts or corrects the agent."
---

# Handle a spoken interruption

**Inputs.** Turn identifiers, partial transcripts, playback queue, consent and pending tools. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Track capture, provisional interpretation, committed intent and playback separately. Give revisions a new generation identity.
2. On interruption, cancel outstanding speech, discard stale queued audio and reconcile tool effects separately. Treat corrected words as provisional until finalized. Before a consequential action, reconcile earlier attempts and require authority for the corrected terms.
3. Test overlapping speech and an interruption just before a commitment. Confirm obsolete text cannot trigger an action after cancellation.

## Return

Return the accepted turn, superseded segments, outstanding effects and next safe response. Do not activate audio input.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

Silencing playback does not cancel a tool that already received an instruction.

## Sources

Gulli & Nawalgaria, PDF pp. 189–193
