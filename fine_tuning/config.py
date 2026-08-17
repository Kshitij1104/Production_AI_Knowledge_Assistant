"""
Fine-tuning configuration for the
Production AI Knowledge Assistant.
"""

from pathlib import Path


# ============================================================
# MODEL
# ============================================================

BASE_MODEL = "HuggingFaceTB/SmolLM2-360M-Instruct"


# ============================================================
# DATA
# ============================================================

DATA_DIR = Path("data/fine_tuning")

TRAIN_FILE = DATA_DIR / "training_data.jsonl"

VALIDATION_FILE = DATA_DIR / "evaluation_data.jsonl"


# ============================================================
# OUTPUT
# ============================================================

OUTPUT_DIR = Path(
    "fine_tuning/output"
)

LOG_DIR = Path(
    "fine_tuning/logs"
)


# ============================================================
# LoRA CONFIGURATION
# ============================================================

LORA_R = 8

LORA_ALPHA = 16

LORA_DROPOUT = 0.05


# ============================================================
# TRAINING CONFIGURATION
# ============================================================

NUM_EPOCHS = 3

LEARNING_RATE = 2e-4

BATCH_SIZE = 1

GRADIENT_ACCUMULATION_STEPS = 4

MAX_LENGTH = 512


# ============================================================
# LOGGING
# ============================================================

LOGGING_STEPS = 1

SAVE_STRATEGY = "epoch"

EVALUATION_STRATEGY = "epoch"


# ============================================================
# RANDOM SEED
# ============================================================

SEED = 42