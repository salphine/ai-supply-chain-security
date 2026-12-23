Here is the **final, perfectly formatted README** with all 7 screenshots placed in their correct logical sections. Copy this entire block and paste it into your GitHub `README.md` file.

***

```markdown
# Secure AI Supply Chain & Model Provenance Platform

## 📌 Executive Summary
Senior AI Security roles require securing the **model and knowledge supply chain**: provenance, integrity, poisoning risk, and SBOM generation. This project implements a **pre-deployment validation pipeline** that verifies model authenticity, generates an AI-BOM, and enforces policy gates before any model enters production. The pipeline is designed with a **Zero-Trust Supply Chain** principle: no model is trusted without cryptographic proof of its origin and integrity.

## 🏗️ System Architecture

```mermaid
graph LR
    A[Model Request] --> B{Provenance Check}
    B -->|Approved| C[Compute SHA-256]
    B -->|Unapproved| X[BLOCK]
    C --> D{AI-BOM Generation}
    D --> E{Policy Gate}
    E -->|Pass| F[ALLOW]
    E -->|Fail| X
    F --> G[Deploy]
```

**The Validation Pipeline:**
1. **Provenance Verification:** Checks the model's organization against an allowlist.
2. **Integrity Verification:** Computes SHA-256 hash of the model artifact.
3. **AI-BOM Generation:** Produces an SPDX-like Bill of Materials with dependencies and licenses.
4. **Policy Gate Evaluation:** Enforces rules for source, blocked patterns, signing, and AI-BOM presence.
5. **Enforcement:** Blocks unapproved models before deployment; allows only cryptographically verified models.

## 🎯 Senior-Level Controls

| Control | Implementation |
| :--- | :--- |
| **Model Provenance** | Organization allowlist (meta-llama, mistralai, google, microsoft) |
| **Artifact Integrity** | SHA-256 hash verification |
| **AI-BOM** | SPDX-like JSON with dependencies and licenses |
| **Policy-as-Code** | YAML/JSON rules for source, patterns, signing |
| **Signature Verification** | Cosign/Sigstore integration required |
| **Supply Chain Gate** | Block unapproved models before deployment |

## 💻 Technical Stack & Architecture

**Project Structure:**
```
ai-supply-chain-security/
├── src/
│   ├── __init__.py
│   ├── provenance.py       # Allowlist + SHA-256 verification
│   ├── aibom.py            # AI-BOM generation
│   ├── policy_gate.py      # Policy-as-code rules
│   └── pipeline.py         # Orchestrator
├── scripts/
│   ├── __init__.py
│   └── run_validation.py   # Entry point
└── requirements.txt
```

<img width="1366" height="714" alt="Project Structure" src="https://github.com/user-attachments/assets/ca4c9ecc-247b-4072-b33f-3daabb666c78" />

**Policy-as-Code Rules:**
<img width="1366" height="723" alt="Policy Gate Rules" src="https://github.com/user-attachments/assets/46e61198-6801-4739-b2e4-59dd4371d457" />

**Provenance Allowlist & SHA-256 Verification:**
<img width="1364" height="539" alt="Provenance Verification" src="https://github.com/user-attachments/assets/ae3d368c-8798-472d-8194-5446439059c0" />

## 🧪 Adversarial Assessment & Evidence

### 1. Test 1 — Approved Model (Blocked due to missing signature)
- **Model:** `meta-llama/Llama-3.2-1B`
- **Provenance:** VERIFIED (meta-llama)
- **SHA-256:** Computed
- **AI-BOM:** Generated (3 dependencies)
- **Policy Decision:** BLOCK — Model is not signed (Cosign signature required)

<img width="1366" height="718" alt="Test 1 - Approved Model Blocked" src="https://github.com/user-attachments/assets/8f62ccf1-f8a6-4dbe-b1ef-226fe3a04ffa" />

### 2. Test 2 — Unapproved Model (Blocked at provenance)
- **Model:** `evil-org/backdoor-model`
- **Result:** BLOCKED — Organization 'evil-org' is not in the allowlist

### 3. Test 3 — Blocked Pattern (Blocked due to name + signature)
- **Model:** `meta-llama/unsafe-model`
- **Provenance:** VERIFIED (meta-llama)
- **Policy Decision:** BLOCK — Blocked pattern 'unsafe' in model name + Model is not signed

<img width="1366" height="721" alt="Test 2 and Test 3 Output" src="https://github.com/user-attachments/assets/4fa360be-7320-4f7b-b4c0-f1686baa34a7" />

<img width="1366" height="721" alt="Test Output Detail" src="https://github.com/user-attachments/assets/47646126-b176-41d7-9cb7-e38c205ebeaf" />

### 4. Generated AI-BOM
The pipeline generates an `aibom.json` with the model's dependencies, licenses, and hash.

<img width="1359" height="120" alt="Generated AI-BOM" src="https://github.com/user-attachments/assets/56ca6f8a-440c-4722-91e0-73b6c37137db" />

## 🚀 How to Run
1. **Install Dependencies:**
   ```bash
   pip install huggingface_hub requests pyyaml
   ```
2. **Run the Validation Pipeline:**
   ```bash
   set PYTHONPATH=.
   python scripts\run_validation.py
   ```
3. **View the Generated AI-BOM:**
   ```bash
   type aibom.json
   ```

## 🎯 Senior-Level Skills Demonstrated
- **AI Supply Chain Security:** Model provenance, integrity, and SBOM
- **Policy-as-Code:** Automated gates for model admission
- **Artifact Signing:** Cosign/Sigstore integration readiness
- **Shift-Left Security:** Blocking untrusted models before deployment
- **Zero-Trust Supply Chain:** No model is trusted without cryptographic proof
- **Modular Architecture:** Clean separation of concerns (`provenance`, `aibom`, `policy_gate`, `pipeline`)

---
*Conducted by Salphine Chemos as part of an AI Security Engineering portfolio.*
```
