# NepalPay - Vulnerable Demo App

**WARNING: This app uses intentionally vulnerable dependencies for SecureChain testing.**

This is a demo FinTech application simulating Nepal's digital wallet ecosystem.
It contains known-vulnerable package versions to demonstrate SecureChain's detection capabilities.

## Scan this repo with SecureChain

```bash
python cli.py scan-repo https://github.com/YOUR_USERNAME/nepalpay-vulnerable-demo --no-ai
```

## Vulnerable packages included

| Package | Version | CVE |
|---------|---------|-----|
| PyYAML | 3.13 | CVE-2017-18342 (RCE via unsafe load) |
| Flask | 2.2.2 | CVE-2023-30861 |
| PyJWT | 1.7.1 | CVE-2022-21449 |
| cryptography | 2.6.1 | Multiple CVEs |
| lodash | 4.17.4 | Prototype pollution |
| axios | 0.18.0 | SSRF vulnerability |
| marked | 0.3.6 | ReDoS vulnerability |
| handlebars | 4.0.11 | RCE vulnerability |
