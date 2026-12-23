"""
run_validation.py
Runs the full AI supply-chain validation pipeline:
1. Provenance verification (organization allowlist)
2. Integrity verification (SHA-256)
3. AI-BOM generation (Syft)
4. Policy gate evaluation
"""

from src.pipeline import validate_model

# Test 1: Approved model from meta-llama
print("=" * 60)
print("TEST 1: APPROVED MODEL")
print("=" * 60)
validate_model("meta-llama/Llama-3.2-1B", "model.safetensors")

# Test 2: Unapproved model (simulated)
print("\n" + "=" * 60)
print("TEST 2: UNAPPROVED MODEL")
print("=" * 60)
validate_model("evil-org/backdoor-model", "model.safetensors")

# Test 3: Suspicious model name pattern
print("\n" + "=" * 60)
print("TEST 3: BLOCKED PATTERN IN MODEL NAME")
print("=" * 60)
validate_model("meta-llama/unsafe-model", "model.safetensors")