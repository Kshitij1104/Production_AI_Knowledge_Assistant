import json
from pathlib import Path


# ============================================================
# CONFIGURATION
# ============================================================

DATA_DIR = Path("data/fine_tuning")

TRAINING_FILE = DATA_DIR / "training_data.jsonl"
EVALUATION_FILE = DATA_DIR / "evaluation_data.jsonl"


# ============================================================
# LOAD JSONL
# ============================================================

def load_jsonl(path):

    records = []

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:

            line = line.strip()

            if line:

                records.append(
                    json.loads(line)
                )

    return records


# ============================================================
# APPROXIMATE TOKEN COUNT
# ============================================================

def estimate_tokens(text):

    # Rough approximation:
    # 1 token ≈ 4 characters for English text

    return max(
        1,
        len(text) // 4
    )


# ============================================================
# ANALYZE DATASET
# ============================================================

def analyze_dataset(
    records,
    dataset_name
):

    print(
        f"\n{'=' * 60}"
    )

    print(
        f"{dataset_name.upper()} DATASET ANALYSIS"
    )

    print(
        f"{'=' * 60}"
    )

    example_sizes = []
    total_messages = 0
    total_characters = 0
    total_tokens = 0

    user_messages = 0
    assistant_messages = 0
    system_messages = 0

    for record in records:

        messages = record["messages"]

        example_text = ""

        for message in messages:

            content = message["content"]

            example_text += content + " "

            total_messages += 1

            if message["role"] == "user":
                user_messages += 1

            elif message["role"] == "assistant":
                assistant_messages += 1

            elif message["role"] == "system":
                system_messages += 1

        characters = len(
            example_text
        )

        tokens = estimate_tokens(
            example_text
        )

        example_sizes.append(
            tokens
        )

        total_characters += characters
        total_tokens += tokens

    # --------------------------------------------------------
    # Statistics
    # --------------------------------------------------------

    examples = len(records)

    average_tokens = (
        total_tokens / examples
        if examples
        else 0
    )

    minimum_tokens = (
        min(example_sizes)
        if example_sizes
        else 0
    )

    maximum_tokens = (
        max(example_sizes)
        if example_sizes
        else 0
    )

    # --------------------------------------------------------
    # Display
    # --------------------------------------------------------

    print(
        f"Examples:              {examples}"
    )

    print(
        f"Total messages:        {total_messages}"
    )

    print(
        f"User messages:         {user_messages}"
    )

    print(
        f"Assistant messages:    {assistant_messages}"
    )

    print(
        f"System messages:       {system_messages}"
    )

    print(
        f"Total characters:      {total_characters}"
    )

    print(
        f"Approximate tokens:    {total_tokens}"
    )

    print(
        f"Average tokens/example:{average_tokens:.1f}"
    )

    print(
        f"Minimum tokens:        {minimum_tokens}"
    )

    print(
        f"Maximum tokens:        {maximum_tokens}"
    )


# ============================================================
# MAIN
# ============================================================

def main():

    print(
        "\n🔎 Fine-Tuning Dataset Analyzer"
    )

    print(
        "Production AI Knowledge Assistant"
    )

    training = load_jsonl(
        TRAINING_FILE
    )

    evaluation = load_jsonl(
        EVALUATION_FILE
    )

    analyze_dataset(
        training,
        "training"
    )

    analyze_dataset(
        evaluation,
        "evaluation"
    )

    print(
        f"\n{'=' * 60}"
    )

    print(
        "DATASET ANALYSIS COMPLETE"
    )

    print(
        f"{'=' * 60}"
    )


if __name__ == "__main__":

    main()