import json
import sys

with open("model.json") as f:
    model = json.load(f)

model_id = model["vault_model_id"]

# Mock Vault response
vault_response = {
    "model_id": model_id,
    "validation_status": "Pending"
}

if vault_response["validation_status"] != "Approved":
    print(
        f"❌ Merge blocked. "
        f"Model {model_id} validation status is "
        f"{vault_response['validation_status']}"
    )
    sys.exit(1)

print("✅ Governance check passed")
