"""
LoRA fine-tuning script for
Production AI Knowledge Assistant.
"""
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


import torch
from datasets import load_dataset

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)

from peft import (
    LoraConfig,
    get_peft_model,
)

from fine_tuning.config import (
    BASE_MODEL,
    TRAIN_FILE,
    VALIDATION_FILE,
    OUTPUT_DIR,
    LOG_DIR,
    LORA_R,
    LORA_ALPHA,
    LORA_DROPOUT,
    NUM_EPOCHS,
    LEARNING_RATE,
    BATCH_SIZE,
    GRADIENT_ACCUMULATION_STEPS,
    MAX_LENGTH,
    LOGGING_STEPS,
    SAVE_STRATEGY,
    EVALUATION_STRATEGY,
    SEED,
)


# ============================================================
# DEVICE
# ============================================================

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


print("=" * 60)
print("LoRA Fine-Tuning")
print("Production AI Knowledge Assistant")
print("=" * 60)

print(f"Device: {DEVICE}")
print(f"Base model: {BASE_MODEL}")


# ============================================================
# DIRECTORIES
# ============================================================

Path(OUTPUT_DIR).mkdir(
    parents=True,
    exist_ok=True
)

Path(LOG_DIR).mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# LOAD DATASET
# ============================================================

print("\nLoading datasets...")

dataset = load_dataset(
    "json",
    data_files={
        "train": str(TRAIN_FILE),
        "validation": str(VALIDATION_FILE),
    },
)


print(
    f"Training examples: "
    f"{len(dataset['train'])}"
)

print(
    f"Evaluation examples: "
    f"{len(dataset['validation'])}"
)


# ============================================================
# LOAD TOKENIZER
# ============================================================

print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    BASE_MODEL
)


if tokenizer.pad_token is None:

    tokenizer.pad_token = tokenizer.eos_token


# ============================================================
# FORMAT CHAT EXAMPLE
# ============================================================

def format_example(example):

    messages = example["messages"]

    text = ""

    for message in messages:

        role = message["role"]
        content = message["content"]

        text += (
            f"<|im_start|>{role}\n"
            f"{content}\n"
            f"<|im_end|>\n"
        )

    return {
        "text": text
    }


# ============================================================
# FORMAT DATASET
# ============================================================

print("\nFormatting dataset...")

dataset = dataset.map(
    format_example
)


# ============================================================
# TOKENIZE
# ============================================================

def tokenize(example):

    return tokenizer(
        example["text"],
        truncation=True,
        max_length=MAX_LENGTH,
    )


print("\nTokenizing dataset...")

tokenized_dataset = dataset.map(
    tokenize,
    batched=True,
    remove_columns=dataset["train"].column_names,
)


# ============================================================
# LOAD BASE MODEL
# ============================================================

print("\nLoading base model...")

model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL
)

model.config.use_cache = False


# ============================================================
# APPLY LoRA
# ============================================================

print("\nConfiguring LoRA...")

lora_config = LoraConfig(
    r=LORA_R,
    lora_alpha=LORA_ALPHA,
    lora_dropout=LORA_DROPOUT,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=[
        "q_proj",
        "k_proj",
        "v_proj",
        "o_proj",
    ],
)


model = get_peft_model(
    model,
    lora_config
)


print("\nTrainable parameters:")

model.print_trainable_parameters()


# ============================================================
# DATA COLLATOR
# ============================================================

data_collator = DataCollatorForLanguageModeling(
    tokenizer=tokenizer,
    mlm=False,
)


# ============================================================
# TRAINING ARGUMENTS
# ============================================================

training_args = TrainingArguments(

    output_dir=str(OUTPUT_DIR),

    num_train_epochs=NUM_EPOCHS,

    per_device_train_batch_size=BATCH_SIZE,

    per_device_eval_batch_size=BATCH_SIZE,

    gradient_accumulation_steps=(
        GRADIENT_ACCUMULATION_STEPS
    ),

    learning_rate=LEARNING_RATE,

    logging_steps=LOGGING_STEPS,

    save_strategy=SAVE_STRATEGY,

    eval_strategy=EVALUATION_STRATEGY,

    seed=SEED,

    report_to="none",

    fp16=False,

    bf16=False,

    dataloader_pin_memory=False,
)


# ============================================================
# TRAINER
# ============================================================

trainer = Trainer(

    model=model,

    args=training_args,

    train_dataset=tokenized_dataset["train"],

    eval_dataset=tokenized_dataset["validation"],

    processing_class=tokenizer,

    data_collator=data_collator,
)


# ============================================================
# TRAIN
# ============================================================

print("\nStarting LoRA training...")

trainer.train()


# ============================================================
# SAVE ADAPTER
# ============================================================

print("\nSaving fine-tuned adapter...")

model.save_pretrained(
    OUTPUT_DIR
)

tokenizer.save_pretrained(
    OUTPUT_DIR
)


# ============================================================
# FINAL EVALUATION
# ============================================================

print("\nRunning evaluation...")

metrics = trainer.evaluate()


print("\nEvaluation metrics:")

for key, value in metrics.items():

    print(
        f"{key}: {value}"
    )


# ============================================================
# COMPLETE
# ============================================================

print("\n" + "=" * 60)
print("FINE-TUNING COMPLETE")
print("=" * 60)

print(
    f"Adapter saved to: "
    f"{OUTPUT_DIR}"
)