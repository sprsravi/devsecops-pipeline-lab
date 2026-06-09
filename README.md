# DevSecOps Security Pipeline Lab

## Overview
Automated security pipeline built with GitHub Actions that catches vulnerabilities
before code reaches production.

## Pipeline Architecture

Code Push → SAST Scan → Container Scan → Secrets Detection → Deploy
↓              ↓                ↓
Semgrep          Trivy           Gitleaks
(Code flaws)    (CVEs in image)  (Leaked secrets)

## Security Checks Implemented

### 1. SAST Scanning (Semgrep)
- SQL Injection detection
- Hardcoded credentials detection
- Path traversal detection

### 2. Container Security (Trivy)
- Base image CVE scanning
- Dependency vulnerability scanning
- Pipeline fails automatically on CRITICAL/HIGH findings

### 3. Secrets Detection (Gitleaks)
- Scans entire git history
- Catches API keys, passwords, tokens
- Blocks commit if secrets found

## Intentional Vulnerabilities (For Testing)
app/app.py contains three deliberate vulnerabilities:
- SQL Injection (Line 11)
- Hardcoded Password (Line 18)
- Path Traversal (Line 24)

These exist to prove the pipeline catches real security issues.

## Tools Used
| Tool | Purpose | Category |
|------|---------|----------|
| Semgrep | Static code analysis | SAST |
| Trivy | Container vulnerability scan | Container Security |
| Gitleaks | Secret detection | Secret Management |
| GitHub Actions | Pipeline orchestration | CI/CD |

## Real World Application
This pipeline maps directly to enterprise DevSecOps:
- Semgrep → replaces manual code review for security flaws
- Trivy → replaces manual patch management for containers
- Gitleaks → prevents credential exposure incidents