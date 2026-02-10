# Idempotent Request Processor

A reliability-focused backend component that guarantees safe and repeatable request execution by preventing duplicate processing using idempotency keys. Designed to model how production systems handle retries, network uncertainty, and duplicate requests without causing inconsistent state or unintended side effects.

---

## Purpose

In distributed and fault-prone environments, clients often retry operations due to timeouts, network instability, or uncertain outcomes. Without idempotency protection, repeated requests may lead to duplicated transactions, inconsistent data, or irreversible side effects.

This project demonstrates a controlled idempotent processing mechanism that ensures a request is executed exactly once, regardless of how many times it is received.

---

## Core Concept

Idempotency ensures that performing the same operation multiple times produces the same result as performing it once.

Examples:
- A payment request retried multiple times should **not charge multiple times**
- A resource creation request retried should **not duplicate records**
- A distributed system recovering from failure should **not replay side effects**

---

## System Workflow

<img width="1024" height="1536" alt="image" src="https://github.com/user-attachments/assets/90aa2ae1-87b5-4700-ad9b-6f35ccedfe20" />
