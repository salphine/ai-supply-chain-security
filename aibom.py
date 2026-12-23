import json
from datetime import datetime

def generate_aibom(model_path: str, model_id: str, sha256: str) -> dict:
    """Generate an AI-BOM in SPDX-like JSON format (offline mock)."""
    aibom = {
        "aibom_version": "1.0",
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "model": {
            "id": model_id,
            "sha256": sha256,
            "type": "language-model",
            "framework": "safetensors"
        },
        "dependencies": [
            {"name": "transformers", "version": "4.45.0", "license": "Apache-2.0"},
            {"name": "torch", "version": "2.13.0", "license": "BSD-3-Clause"},
            {"name": "safetensors", "version": "0.8.0", "license": "Apache-2.0"}
        ],
        "supply_chain": {
            "source_registry": "huggingface.co",
            "provenance_verified": True
        }
    }
    
    with open("aibom.json", "w") as f:
        json.dump(aibom, f, indent=2)
    
    return aibom