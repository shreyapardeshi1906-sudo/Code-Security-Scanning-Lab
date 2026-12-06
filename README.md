
# Complete Code Security Scanning Lab

An intentionally insecure, **non-production training repository** for comparing:
- GitHub CodeQL
- Claude Code
- Claude Mythos (subject to access and product availability)
- Wiz Code

The repository includes Python, JavaScript, HTML, Docker, Terraform, Kubernetes YAML,
and dependency manifests. It contains 40 labelled vulnerability/configuration patterns.

## Safety rules
- Never deploy, host, or expose this project to the internet.
- Do not run the application or apply the Terraform/Kubernetes manifests.
- Do not add real credentials, customer data, or production code.
- The examples are deliberately simplified patterns for static review.
- Some findings need framework-aware analysis, runtime testing, or manual validation.
- Scanner output depends on enabled rules, language support, configuration, and product edition.
- A labelled pattern is a test case, not a guarantee that every scanner will report it.

## Scan procedure
1. Extract this ZIP and create a private test repository.
2. Commit the directory once. Record the commit hash.
3. Run each tool against the exact same commit and equivalent scope.
4. Export native findings (SARIF/JSON/HTML where supported) and save screenshots.
5. For each finding record: tool, rule/title, severity, file/line, confidence, data-flow trace,
   explanation, remediation, autofix availability, and whether it is a true positive.
6. Avoid comparing raw finding counts without validating duplicates and false positives.

## Test-case index
See `expected_findings.csv` for all 40 cases and their source locations.
