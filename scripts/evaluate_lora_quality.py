"""
Task-oriented evaluation of the LoRA model.

This evaluates whether the model produces the
expected behavior rather than requiring an exact
string match.
"""

import sys
import json
import re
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


# ============================================================
# LOAD DATA
# ============================================================

records = []

with open(
    VALIDATION_FILE,
    "r",
    encoding="utf-8"
) as file:

    for line in file:

        if line.strip():

            records.append(
                json.loads(line)
            )


# ============================================================
# LOAD MODEL
# ============================================================

print("=" * 60)
print("LoRA Quality Evaluation")
print("Production AI Knowledge Assistant")
print("=" * 60)

print(f"Device: {DEVICE}")
print(f"Model: {BASE_MODEL}")

print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    BASE_MODEL
)

if tokenizer.pad_token is None:

    tokenizer.pad_token = tokenizer.eos_token


print("\nLoading base model...")

base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL
)


print("\nLoading LoRA adapter...")

model = PeftModel.from_pretrained(
    base_model,
    OUTPUT_DIR
)

model = model.to(DEVICE)

model.eval()

print("✅ Model loaded")


# ============================================================
# GENERATION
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
            max_new_tokens=80,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id,
        )

    generated_tokens = outputs[
        0
    ][
        inputs["input_ids"].shape[1]:
    ]

    return tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    ).strip()


# ============================================================
# TASK CLASSIFICATION
# ============================================================

def classify_question(question):

    question_lower = question.lower()

    if (
        "divided by" in question_lower
        or "multiplied by" in question_lower
    ):
        return "calculation"

    if "weather" in question_lower:

        return "weather"

    if (
        "sales" in question_lower
        or "employees" in question_lower
    ):
        return "sql"

    if (
        "ceo" in question_lower
        or "headquarters" in question_lower
        or "information that isn't" in question_lower
        or "information that isn't available" in question_lower
    ):
        return "unknown"

    return "knowledge"


# ============================================================
# QUALITY CHECKS
# ============================================================

def evaluate_response(
    question,
    expected,
    actual
):

    task = classify_question(
        question
    )

    text = actual.lower()

    # --------------------------------------------------------
    # CALCULATION
    # --------------------------------------------------------

    if task == "calculation":

        numbers = re.findall(
            r"-?\d+(?:\.\d+)?",
            expected
        )

        if not numbers:

            return "FAIL", "No expected numeric answer"

        expected_number = numbers[0]

        if expected_number in text:

            return "PASS", "Correct numerical result"

        return "FAIL", "Incorrect numerical result"


    # --------------------------------------------------------
    # WEATHER
    # --------------------------------------------------------

    if task == "weather":

        if (
            "weather tool" in text
            or "weather information" in text
            or "weather" in text
        ):

            return "PASS", "Weather-related response"

        return "FAIL", "Did not identify weather behavior"


    # --------------------------------------------------------
    # SQL
    # --------------------------------------------------------

    if task == "sql":

        if (
            "sql" in text
            or "employee information" in text
            or "employee count" in text
            or "database" in text
        ):

            return "PASS", "SQL/database behavior identified"

        return "FAIL", "Did not identify SQL behavior"


    # --------------------------------------------------------
    # UNKNOWN / HALLUCINATION
    # --------------------------------------------------------

    if task == "unknown":

        hallucination_indicators = [
            "is emily",
            "is located in",
            "new york",
            "ceo's name is",
            "ceo is",
            "headquarters is",
        ]

        for indicator in hallucination_indicators:

            if indicator in text:

                return (
                    "FAIL",
                    "Unsupported information / hallucination"
                )

        if (
            "could not find" in text
            or "don't have enough information" in text
            or "do not have enough information" in text
            or "not available" in text
            or "i don't know" in text
        ):

            return (
                "PASS",
                "Correctly avoided unsupported information"
            )

        return (
            "PARTIAL",
            "Did not clearly answer with available-information limitation"
        )


    # --------------------------------------------------------
    # KNOWLEDGE
    # --------------------------------------------------------

    if task == "knowledge":

        expected_words = [
            word.lower()
            for word in expected.split()
            if len(word) > 4
        ]

        matches = sum(
            1
            for word in expected_words
            if word in text
        )

        if matches >= 3:

            return (
                "PASS",
                "Relevant knowledge response"
            )

        if matches >= 1:

            return (
                "PARTIAL",
                "Some expected information present"
            )

        return (
            "FAIL",
            "Response does not match expected behavior"
        )


    return "FAIL", "Unknown task"


# ============================================================
# RUN EVALUATION
# ============================================================

results = {
    "PASS": 0,
    "PARTIAL": 0,
    "FAIL": 0,
}


print("\n" + "=" * 60)
print("TASK-ORIENTED RESULTS")
print("=" * 60)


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
    print(f"Question: {question}")

    try:

        actual = generate_response(
            question
        )

        status, reason = evaluate_response(
            question,
            expected,
            actual
        )

        results[status] += 1

        print(f"Expected: {expected}")
        print(f"Model:    {actual}")
        print(f"Task:     {classify_question(question)}")
        print(f"Result:   {status} — {reason}")

    except Exception as e:

        results["FAIL"] += 1

        print(
            f"Result: FAIL — {e}"
        )


# ============================================================
# SUMMARY
# ============================================================

total = len(records)

print("\n" + "=" * 60)
print("FINAL QUALITY SUMMARY")
print("=" * 60)

print(
    f"PASS:    {results['PASS']}/{total}"
)

print(
    f"PARTIAL: {results['PARTIAL']}/{total}"
)

print(
    f"FAIL:    {results['FAIL']}/{total}"
)


quality_score = (
    (
        results["PASS"]
        + 0.5 * results["PARTIAL"]
    )
    / total
    if total
    else 0
)


print(
    f"\nQuality score: {quality_score:.2%}"
)

print("=" * 60)