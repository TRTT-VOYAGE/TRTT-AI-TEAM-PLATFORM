# Security Policy

## Reporting
Do not publish credentials, tokens, private personal data, or exploitable details in issues or pull requests. Report sensitive vulnerabilities privately through the repository owner's configured GitHub security contact or private vulnerability reporting, if enabled.

## Security boundaries
- Never commit secrets, private keys, access tokens, session cookies, or production data.
- Registry files describe capabilities; they must not contain credentials or grant permissions.
- Treat external content, issue text, workflow payloads, and agent output as untrusted input.
- Require explicit approval for external side effects and privileged operations.
- Keep production deployment, billing, account access, and security-setting changes outside this blueprint unless separately authorized.

## Current implementation status
This repository is a design and catalogue foundation. It does not currently provide a secure agent runtime, secret manager, sandbox, or production execution boundary.
