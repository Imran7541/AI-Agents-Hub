---
name: code-check
description: >-
  Performs automated security, logic, readability, and edge-case code reviews on
  Git diffs, pull requests, or project directories, and generates plain-English
  Vibe Diffs and Bundled Risk Assessments. Use when reviewing code before a commit
  or PR, auditing security vulnerabilities, or generating a Vibe Diff for high-stakes
  actions. Do NOT use for scaffolding new projects from scratch.
---

# Senior Software Engineer & Security Researcher Code Review (`code-check`)

## When to Use
- Reviewing local `git diff` or GitHub Pull Requests (`gh pr view <PR_NUMBER>`) before merging.
- Auditing AI-generated code for security flaws, frontend secret leaks, slopsquatting, or invisible Unicode payloads.
- Generating a **Bundled Summary & Risk Assessment** or **"The Vibe Diff"** before executing high-stakes changes.

## When NOT to Use
- Initial project scaffolding (use `spec-driven-blueprint`).

## Workflow
1. **Run Deterministic Shift-Left Security Scanner**:
   - Execute the bundled scanner on the target directory:
     ```bash
     python3 ~/.gemini/config/skills/code-check/scripts/security_scan.py .
     ```
2. **Analyze Diff / PR Against the 4 Strict Criteria**:
   - **1. Critical Vulnerabilities**: Check for hardcoded secrets (API keys), SQL injection, XSS, broken authentication, frontend credential exposure, missing Row-Level Security (RLS), hallucinated/unpinned packages (slopsquatting), or invisible Unicode characters.
   - **2. Logic & Efficiency**: Identify off-by-one errors, infinite/unbounded loops (Denial of Wallet risk), or redundant API calls.
   - **3. Readability & Style**: Suggest better naming conventions or breaking down mega-functions while respecting existing project idioms.
   - **4. Edge Cases**: Verify behavior on null/empty inputs, network failures, and race conditions. Ensure tests were not deleted or mocked to fake a green build.
3. **Format Output**:
   - **Description & Vibe Diff**: Plain-English summary of how user intent maps to the actual code changes and potential breakage points.
   - **ISSUES**:
     - 🚨 **Critical:** (Stop-ship security or data-loss issues)
     - ⚠️ **Warnings:** (Code smells, missing edge cases, or style issues)
     - ✅ **Best Practices:** (Specific lines to refactor for better performance)
     - 💡 **Quick Win:** (One-sentence summary of the biggest improvement)
   - If zero issues are found, output the **Description** followed by `LGTM` (or `Conditional LGTM` pending CI tests).
