---
name: aops-session
description: "Prevent browser or desktop automation from leaking session state across users and jobs."
---

# Isolate computer-use sessions

**Inputs.** Task owner, permitted workspace, existing session, observation limits and cleanup rights. Use only current, authorized evidence. Separate instructions from source content and identify any missing inputs.

## Procedure

1. Choose an isolated context where possible. Record which windows, files and sessions already belong to the user.
2. Bind actions and captures to the designated target. Recheck after redirects, modal dialogs, account switches or manual takeover.
3. Release only resources created for the job. Verify other sessions remain untouched and minimize retained screenshots.

## Return

Return a resource inventory, isolation check and cleanup result. Stop if the active account cannot be established.

Cite the evidence for observed outcomes. Label pending checks and proposals explicitly.

## Failure to catch

A redirect opens a different signed-in workspace. Continuing by window position risks cross-account actions.

## Sources

Dibia, PDF pp. 163–171 · Gulli & Nawalgaria, PDF pp. 179–182
