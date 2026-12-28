# 🔐 SecurePass Checker

A fast, privacy-first Python CLI that checks password strength **locally** — your password never leaves your computer.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge) ![Privacy](https://img.shields.io/badge/Privacy-100%25%20Local-00C853?style=for-the-badge)

## ✨ Features
- Entropy estimate in bits
- Length, character variety and pattern checks
- Detects common passwords, sequences, repeats and keyboard walks
- Clear score (0–100), grade and practical improvement tips
- JSON output for scripts and automation
- Zero dependencies — Python standard library only

## 🚀 Usage
```bash
python securepass.py
python securepass.py --json
```
The tool prompts securely with hidden input.

## 🧪 Tests
```bash
python -m unittest discover -s tests -v
```

## 🛡️ Privacy
No network calls. No logging. No storage.

Made by **Abu Talha — Cyber Solution BD** · https://github.com/talha441
