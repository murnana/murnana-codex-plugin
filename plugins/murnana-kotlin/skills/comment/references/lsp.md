# Using kotlin LSP (optional) and Keeping Context Small

When the active Codex session exposes LSP functionality and a skills language server is available, use it to fetch only the facts a comment needs instead of reading whole files. It is optional: the workflow also works with the available file-reading and search tools and the bundled comment scripts.

## Where the server comes from

- This package does not install or configure a language server. Use one already available in the Codex environment; do not assume one is present or ask to install it mid-task.
- JetBrains' Kotlin LSP is Alpha. It supports JVM projects built with Gradle or Maven; Android is experimental; Kotlin Multiplatform and Kotlin Toolchain (`module.yaml`) projects are not supported yet.

## Step 0: Decide whether to use it

1. If LSP functionality is unavailable is available in this session, skip LSP for the whole run. Don't ask the user to install anything mid-task; mention it once in the report (see below).
2. If the project is Kotlin Multiplatform (a `kotlin("multiplatform")` / `org.jetbrains.kotlin.multiplatform` plugin, or `commonMain` source sets) or uses `module.yaml`, skip LSP: results would be incomplete.
3. Otherwise, make one probe call: `documentSymbol` on the first target file.
   - Symbols returned → use LSP for the rest of the run.
   - Error result (server can't start, binary not found) → skip LSP for the rest of the run.
   - Timeout or empty result on a non-empty file → the server may still be importing the project and building its index; the first start of a large Gradle project can take minutes. Continue with file reading and search and retry LSP once later in the run, not in a loop.

## What to ask the server, per step of the skill

| Skill step | Operation | Use it to |
|---|---|---|
| Step 1 (scope) | `workspaceSymbol` | Find the file of a declaration named in the arguments. |
| Step 2 (inventory) | `documentSymbol` | Cross-check the script's `UNDOCUMENTED` list: classes, functions and properties in the file, and their visibility. |
| Step 2 | `hover` | Read the resolved signature, inferred types, nullability and any existing or inherited KDoc of a declaration. |
| Step 2 | `findReferences`, `incomingCalls` (after `prepareCallHierarchy`) | See how callers actually use a declaration: which arguments they pass, whether they handle `null` or catch exceptions. This shapes the contract in KDoc. References from other modules mean the declaration is API that needs KDoc. |
| Step 2 | `outgoingCalls` | Find what a function depends on, and which callees can throw, before writing `@throws`. |
| Step 3 (Why not) | `findReferences`, `goToImplementation` | Check a Why-not claim against the code, e.g. "plugins add cases at runtime": find the implementations that prove it. A claim the code contradicts is not written. |
| Step 4 (KDoc) | `goToDefinition` on an overridden member, `goToImplementation` on an interface member | Read the parent's documentation. An override that keeps the parent's contract needs no KDoc of its own. |
| Step 4 / Step 5 | `workspaceSymbol` | Confirm the target of a `[name]` link exists and find its qualified name when it is not imported. |

Positions given to the tool must point at the symbol's name, not at a keyword or a blank.

## Don't trust a result on its own

- An empty `findReferences` / `incomingCalls` result does not prove a declaration is unused. Confirm with Grep for the name (including reflection, DI, serialization and Java callers) before saying "unused" or dropping KDoc because "nobody calls it".
- If LSP and the source files disagree, trust what you can read in the files, and say in the report which source said what.
- Don't make edits based on diagnostics alone. After editing comments, read any diagnostics the server reports for the file. A warning about an unresolved KDoc link is a reason to fix the link. Other warnings that existed before your edit are not yours to fix; ignore them.

## Report

Add one line to the Japanese report saying how code was read:

- LSP used: say so, and list any results that text search had to correct.
- LSP not available or skipped: say so with the reason (LSP functionality is unavailable, cloud session, multiplatform project, server failed to start). If the reason was the missing tool, suggest installing the `kotlin-lsp` binary and a Kotlin language server configuration for the active Codex environment for more accurate reference and type lookups.

## Sources

- Code intelligence plugins: https://developers.openai.com/codex/skills
- LSP tool behavior: https://developers.openai.com/codex/skills
- Kotlin LSP: https://github.com/Kotlin/kotlin-lsp and https://kotlinlang.org/docs/kotlin-lsp.html
