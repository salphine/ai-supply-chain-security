from src.pipeline import validate_model

# Test 1: Approved model from meta-llama
validate_model("meta-llama/Llama-3.2-1B", "model.safetensors")

# Test 2: Unapproved model (simulated)
validate_model("evil-org/backdoor-model", "model.safetensors")