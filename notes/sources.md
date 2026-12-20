# Source notes

The page references in each skill use **one-based PDF positions**, including covers. Printed page numbers may differ. The references point to ideas and design tradeoffs. The specific tests, stop rules and worked examples are editorial applications.

## Books

- Victor Dibia, [Designing Multi-Agent Systems](https://multiagentbook.com/), first edition, November 2025, ISBN 979-8-9931012-2-4. The 400-page file has 15 numbered chapters. Its comparisons of orchestration strategies, human control, checkpoints and task-level evaluation informed the coordination and verification jobs.
- Antonio Gulli and Anant Nawalgaria, [Building AI Agents](https://doi.org/10.1007/978-3-032-39096-7), eBook ISBN 978-3-032-39096-7. The 340-page file has 22 numbered chapters. Its sections on skill packaging, execution boundaries, always-on workers, evaluation and improvement informed the operating procedures. This is a separate work from Gulli’s earlier book on agentic design patterns.

## Additional guides

- [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) informed the handoff and recovery rules. Leave the next session enough verifiable state to continue one useful step.
- [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) informed the distinction between an agent's activity log and the resulting state. Read the actual destination before counting success.

## Method and limits

The expanded release used local Unlimited OCR on every page of both files and checked the results against their embedded text. The [extraction audit](extraction-audit.md) records how page coverage, token overlap and diminishing returns were measured. The [coverage map](coverage.md) traces all 37 numbered chapters, the epilogue, conclusion and appendices to the procedures they informed.

Automated screening covered every page. Close reading and visual review were selective. Keep the PDFs, extracted text, screenshots, intermediate files and private logs out of contributions.
