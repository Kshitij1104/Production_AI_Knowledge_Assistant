"""
AI model configuration.

Single source of truth for all AI model names.
"""


# ============================================================
# GOOGLE GEMINI
# ============================================================

LLM_MODEL = "gemini-3.5-flash"

EMBEDDING_MODEL = "gemini-embedding-2"


# ============================================================
# FINE-TUNED MODEL
# ============================================================

# Hugging Face base model used for LoRA fine-tuning.
LORA_BASE_MODEL = (
    "HuggingFaceTB/SmolLM2-360M-Instruct"
)

# Local LoRA adapter produced by the fine-tuning pipeline.
LORA_ADAPTER_PATH = (
    "fine_tuning/output"
)