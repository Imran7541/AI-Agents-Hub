---
name: api-fuzzer
description: >-
  Audits API parameters, discovers undocumented inputs, tests HTTP verb tampering, and evaluates content-type negotiation across endpoints recorded in Caido Proxy. Use when the user wants to test API parameter handling, uncover hidden query fields, or assess endpoint input parsing resilience.
---

# API Parameter Fuzzing & Input Parsing Auditor

Use this skill to systematically examine how API endpoints process unexpected, altered, or alternative inputs through Caido Replay.

## Audit Workflow

### 1. HTTP Method Tampering
- On identified endpoints accepting `POST` or `PUT`, test behavior when switching HTTP verbs:
  - Check if `GET` returns resource definitions without body validation.
  - Test `PATCH`, `OPTIONS`, `HEAD`, `DELETE`.
  - Check whether unhandled verbs disclose server stack traces or bypass security middleware.

### 2. Content-Type & Payload Switching
- On endpoints accepting `application/json`:
  - Test with `application/x-www-form-urlencoded`.
  - Test with `application/xml` or `text/xml` to evaluate XML parser configuration.
  - Test malformed JSON syntax to evaluate error disclosure behavior (e.g., debug backtraces vs sanitized `400 Bad Request`).

### 3. Hidden Parameter Discovery
- Inspect endpoints for hidden or administrative query parameters:
  - Diagnostic parameters: `debug=true`, `verbose=1`, `test=1`
  - Administrative role parameters: `role=admin`, `is_admin=true`, `admin=1`
  - Redirection parameters: `redirect=`, `next=`, `return_to=`
  - Pagination & limit bounds: `limit=999999`, `page=-1`

### 4. Input Sanitization & Resilience Review
- Check if special characters (`<`, `>`, `"`, `'`, `%00`, `\0`, `..`, `/`) are properly escaped or reflected in error responses.
- Verify whether the API adheres to principle of least privilege in data exposure (avoiding mass assignment of internal database attributes).

### 5. Documentation
- Record all unexpected input responses, error codes, and behavior variations in the security assessment log with reproduction steps.
