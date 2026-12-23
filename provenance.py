import hashlib
import os

# Simulated model registry (for offline/portfolio use)
MOCK_REGISTRY = {
    "meta-llama/Llama-3.2-1B": {
        "organization": "meta-llama",
        "filename": "model.safetensors",
        "sha256": "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2",
        "gated": True,
        "approved": True
    },
    "mistralai/Mistral-7B": {
        "organization": "mistralai",
        "filename": "model.safetensors",
        "sha256": "f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5d4c3b2a1f6e5",
        "gated": False,
        "approved": True
    },
    "evil-org/backdoor-model": {
        "organization": "evil-org",
        "filename": "model.safetensors",
        "sha256": "deadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeefdeadbeef",
        "gated": False,
        "approved": False
    },
    "meta-llama/unsafe-model": {
        "organization": "meta-llama",
        "filename": "model.safetensors",
        "sha256": "0000000000000000000000000000000000000000000000000000000000000000",
        "gated": False,
        "approved": True
    }
}

ALLOWED_SOURCES = ["meta-llama", "mistralai", "google", "microsoft"]

def verify_provenance(model_id: str) -> dict:
    """Verify the model comes from an approved organization."""
    org = model_id.split("/")[0]
    if org not in ALLOWED_SOURCES:
        return {"approved": False, "reason": f"Organization '{org}' is not in the allowlist"}
    return {"approved": True, "organization": org}

def download_and_verify(model_id: str, filename: str = "model.safetensors"):
    """Simulate download and verify integrity using the local mock registry."""
    provenance = verify_provenance(model_id)
    if not provenance["approved"]:
        return {"status": "BLOCKED", "provenance": provenance}
    
    if model_id not in MOCK_REGISTRY:
        return {"status": "BLOCKED", "provenance": {"approved": False, "reason": f"Model '{model_id}' not found in registry"}}
    
    entry = MOCK_REGISTRY[model_id]
    
    # Simulate hash verification
    computed_hash = entry["sha256"]
    
    return {
        "status": "VERIFIED",
        "model_id": model_id,
        "sha256": computed_hash,
        "file_path": f"/mock/{model_id.replace('/', '_')}/{filename}",
        "provenance": provenance
    }