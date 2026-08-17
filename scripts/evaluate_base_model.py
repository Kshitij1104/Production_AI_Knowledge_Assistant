"""
Evaluate the base SmolLM2 model
without the LoRA adapter.
"""

import sys
import json
from pathlib import Path

import torch

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
)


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
print("Base Model Evaluation")
print("Production AI Knowledge Assistant")
print("=" * 60)

print(f"Device: {DEVICE}")
print(f"Base model: {BASE_MODEL}")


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

model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL
)

model = model.to(DEVICE)

model.eval()

print("✅ Base model loaded")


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
# EVALUATION
# ============================================================

print("\n" + "=" * 60)
print("BASE MODEL RESULTS")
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


    print(f"\nExample {index}")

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


        if (
            actual.strip().lower()
            ==
            expected.strip().lower()
        ):

            print(
                "Result:   ✅ EXACT MATCH"
            )

            correct += 1

        else:

            print(
                "Result:   ❌ DIFFERENT"
            )


    except Exception as e:

        print(
            f"Result:   ❌ ERROR: {e}"
        )


# ============================================================
# FINAL RESULT
# ============================================================

accuracy = (
    correct / len(records)
    if records
    else 0
)


print("\n" + "=" * 60)
print("BASE MODEL EVALUATION")
print("=" * 60)

print(
    f"Correct: {correct}/{len(records)}"
)

print(
    f"Exact-match accuracy: {accuracy:.2%}"
)

print("=" * 60)