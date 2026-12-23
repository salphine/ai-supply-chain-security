from src.provenance import download_and_verify
from src.aibom import generate_aibom
from src.policy_gate import evaluate_model
def validate_model(model_id: str, model_path: str = "model.safetensors"):
    """Run the full supply-chain validation pipeline."""
    print(f"=== VALIDATING: {model_id} ===")
    
    # 1. Provenance & integrity
    result = download_and_verify(model_id, model_path)
    if result["status"] == "BLOCKED":
        print(f"BLOCKED: {result['provenance']['reason']}")
        return result
    
    print(f"Provenance: VERIFIED ({result['provenance']['organization']})")
    print(f"SHA-256: {result['sha256']}")
    
    # 2. Generate AI-BOM
    aibom = generate_aibom(result["file_path"], model_id, result["sha256"])
    print(f"AI-BOM: Generated ({len(aibom['dependencies'])} dependencies)")
    
    # 3. Policy gate
    decision = evaluate_model(model_id, result["sha256"], aibom)
    print(f"Policy Decision: {decision['decision']}")
    if decision["violations"]:
        for v in decision["violations"]:
            print(f"  - {v}")
    
    return decision