"""
Evaluate the fine-tuned LoRA model
using the evaluation dataset.
"""

import sys
import json
from pathlib import Path

import torch

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
)

from peft import PeftModel


# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)


# ============================================================
# CONFIG
# ============================================================

from fine_tuning.config import (
    BASE_MODEL,
    OUTPUT_DIR,
    VALIDATION_FILE,
)


# ============================================================
# DEVICE
# ============================================================

DEVICE = (
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)


print("=" * 60)
print("LoRA Model Evaluation")
print("Production AI Knowledge Assistant")
print("=" * 60)

print(f"Device: {DEVICE}")
print(f"Base model: {BASE_MODEL}")
print(f"Adapter: {OUTPUT_DIR}")


# ============================================================
# LOAD EVALUATION DATA
# ============================================================

print("\nLoading evaluation dataset...")

records = []

with open(
    VALIDATION_FILE,
    "r",
    encoding="utf-8"
) as file:

    for line in file:

        line = line.strip()

        if line:

            records.append(
                json.loads(line)
            )


print(
    f"Evaluation examples: {len(records)}"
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
# LOAD BASE MODEL
# ============================================================

print("\nLoading base model...")

base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL
)


# ============================================================
# LOAD LoRA ADAPTER
# ============================================================

print("\nLoading LoRA adapter...")

model = PeftModel.from_pretrained(
    base_model,
    OUTPUT_DIR
)


model = model.to(DEVICE)

model.eval()


print("✅ Fine-tuned model loaded")


# ============================================================
# GENERATE RESPONSE
# ============================================================

def generate_response(question):

    prompt = (
        "<|im_start|>user\n"
        f"{question}\n"
        "<|im_end|>\n"
        "<|im_start|>assistant\n"
    )

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    with torch.no_grad():

        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            temperature=0.0,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id,
        )

    generated_tokens = outputs[
        0
    ][
        inputs["input_ids"].shape[1]:
    ]

    response = tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    )

    return response.strip()


# ============================================================
# EVALUATE
# ============================================================

print("\n" + "=" * 60)
print("EVALUATION RESULTS")
print("=" * 60)


correct = 0


for index, record in enumerate(
    records,
    start=1
):

    messages = record["messages"]

    question = next(
        message["content"]
        for message in messages
        if message["role"] == "user"
    )

    expected = next(
        message["content"]
        for message in messages
        if message["role"] == "assistant"
    )


    print(
        f"\nExample {index}"
    )

    print(
        f"Question: {question}"
    )

    print(
        f"Expected: {expected}"
    )


    try:

        actual = generate_response(
            question
        )

        print(
            f"Model:    {actual}"
        )


        if actual.strip().lower() == expected.strip().lower():

            print("Result:   ✅ EXACT MATCH")

            correct += 1

        else:

            print("Result:   ❌ DIFFERENT")


    except Exception as e:

        print(
            f"Result:   ❌ ERROR: {e}"
        )


# ============================================================
# FINAL SCORE
# ============================================================

accuracy = (
    correct / len(records)
    if records
    else 0
)


print("\n" + "=" * 60)
print("FINAL EVALUATION")
print("=" * 60)

print(
    f"Correct: {correct}/{len(records)}"
)

print(
    f"Exact-match accuracy: {accuracy:.2%}"
)

print("=" * 60)