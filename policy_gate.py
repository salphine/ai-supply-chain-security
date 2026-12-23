import yaml

POLICY = {
    "allowed_sources": ["meta-llama", "mistralai", "google", "microsoft"],
    "blocked_patterns": ["unsafe", "uncensored", "backdoor"],
    "require_signing": True,
    "require_aibom": True
}

def evaluate_model(model_id: str, sha256: str, aibom: dict, signature: str = None) -> dict:
    """Evaluate model against policy gates."""
    violations = []
    
    # 1. Source check
    org = model_id.split("/")[0]
    if org not in POLICY["allowed_sources"]:
        violations.append(f"Source '{org}' not in allowlist")
    
    # 2. Name pattern check
    for pattern in POLICY["blocked_patterns"]:
        if pattern in model_id.lower():
            violations.append(f"Blocked pattern '{pattern}' in model name")
    
    # 3. Signing check
    if POLICY["require_signing"] and not signature:
        violations.append("Model is not signed (Cosign signature required)")
    
    # 4. AI-BOM check
    if POLICY["require_aibom"] and not aibom:
        violations.append("AI-BOM is missing")
    
    if violations:
        return {"decision": "BLOCK", "violations": violations}
    return {"decision": "ALLOW", "model_id": model_id, "sha256": sha256}