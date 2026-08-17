"""
Verify that the trained LoRA adapter
can be loaded successfully.
"""
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
)

from peft import PeftModel

from fine_tuning.config import BASE_MODEL, OUTPUT_DIR


print("=" * 60)
print("LoRA Adapter Verification")
print("Production AI Knowledge Assistant")
print("=" * 60)


# ============================================================
# PATHS
# ============================================================

adapter_path = Path(OUTPUT_DIR)


# ============================================================
# CHECK ADAPTER
# ============================================================

adapter_file = adapter_path / "adapter_model.safetensors"

config_file = adapter_path / "adapter_config.json"


if not adapter_file.exists():

    raise FileNotFoundError(
        f"LoRA adapter not found: {adapter_file}"
    )


if not config_file.exists():

    raise FileNotFoundError(
        f"LoRA configuration not found: {config_file}"
    )


print("\n✅ LoRA adapter files found")


# ============================================================
# LOAD TOKENIZER
# ============================================================

print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    BASE_MODEL
)


# ============================================================
# LOAD BASE MODEL
# ============================================================

print("\nLoading base model...")

base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL
)


# ============================================================
# LOAD LoRA
# ============================================================

print("\nLoading LoRA adapter...")

model = PeftModel.from_pretrained(
    base_model,
    adapter_path
)


# ============================================================
# VERIFY
# ============================================================

print("\n" + "=" * 60)
print("VERIFICATION RESULT")
print("=" * 60)

print("Base model:")
print(BASE_MODEL)

print("\nLoRA adapter:")
print(adapter_path)

print("\n✅ LoRA adapter loaded successfully!")

print("\nTrainable parameters:")
model.print_trainable_parameters()