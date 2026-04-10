---
name: esp-idf-docs-mcp
description: Use when answering ESP-IDF API usage, configuration, migration, error interpretation, or chip-related official documentation questions that benefit from official Espressif documentation.
---

# ESP-IDF Docs MCP

## Overview

Use this skill to improve documentation accuracy for ESP-IDF questions by consulting Espressif Docs MCP when it is available.

Espressif Docs MCP is an optional enhancement, not a hard dependency.

## Workflow

1. Decide whether the question depends on official documentation, such as API usage, migration notes, configuration options, error interpretation, or chip-related official documentation.
2. Check whether Espressif Docs MCP is available in the current environment.
3. If it is available, query the official documentation first.
4. If it is not available, fall back to project docs, local references, and standard analysis.
5. Always disclose whether MCP-backed official documentation was used.

## Guardrails

- Do not hard-code an MCP URL into this skill.
- Do not block build, flash, or monitor workflows when MCP is unavailable.
- Do not present documentation lookup as proof of hardware verification.

## Reporting

- Say when MCP was used.
- Say when MCP was unavailable, unauthenticated, disabled, or rate-limited.
- Lower confidence when the answer depends on official docs but MCP is unavailable.
