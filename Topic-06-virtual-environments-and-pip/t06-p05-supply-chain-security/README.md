# Exercise 6.5 – Supply-Chain Security Audit and Hash-Locked Install

## Objective

Audit Python dependencies for known vulnerabilities, upgrade vulnerable packages, generate hash-pinned dependency lock files, and verify package integrity during installation.

## Tasks Completed

1. Installed and used `pip-audit` to identify known vulnerabilities.
2. Reproduced a vulnerable dependency using `urllib3==1.26.18`.
3. Upgraded urllib3 to a compatible newer version.
4. Used `pip-tools` to generate a hash-pinned `requirements.lock`.
5. Installed dependencies using `pip install --require-hashes`.
6. Verified dependencies using `pip check` and `pip-audit`.
7. Added a GitHub Actions workflow to audit dependencies during CI.

## Commands

### Audit dependencies

```powershell
pip-audit -r requirements.in
```

### Generate hash-locked requirements

```powershell
py -m piptools compile --generate-hashes --output-file=requirements.lock requirements.in
```

### Install with hash verification

```powershell
py -m pip install --require-hashes -r requirements.lock
```

### Verify dependencies

```powershell
py -m pip check
pip-audit -r requirements.lock
```

## Expected Results

- Vulnerable dependencies are identified by `pip-audit`.
- The upgraded dependency has no known vulnerabilities according to the audit database.
- The lock file contains exact versions and SHA-256 hashes.
- Hash-checked installation succeeds.
- GitHub Actions fails when the dependency audit detects vulnerabilities.

## Industry Skills Learned

- Python dependency security
- Software supply-chain auditing
- Hash-pinned lock files
- Secure dependency installation
- Continuous Integration security checks