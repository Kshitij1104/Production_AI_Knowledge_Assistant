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

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    records = []

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        for line_number, line in enumerate(
            file,
            start=1
        ):

            line = line.strip()

            if not line:
                continue

            try:

                record = json.loads(line)

            except json.JSONDecodeError as e:

                raise ValueError(
                    f"{path} - Invalid JSON "
                    f"on line {line_number}: {e}"
                )

            records.append(record)

    return records


# ============================================================
# VALIDATE RECORD
# ============================================================

def validate_record(record, index, dataset_name):

    errors = []

    # --------------------------------------------------------
    # messages
    # --------------------------------------------------------

    if "messages" not in record:

        errors.append(
            "missing 'messages'"
        )

        return errors

    messages = record["messages"]

    if not isinstance(messages, list):

        errors.append(
            "'messages' must be a list"
        )

        return errors

    if len(messages) < 2:

        errors.append(
            "must contain at least user and assistant messages"
        )

        return errors

    # --------------------------------------------------------
    # roles
    # --------------------------------------------------------

    valid_roles = {
        "system",
        "user",
        "assistant"
    }

    for message_number, message in enumerate(
        messages,
        start=1
    ):

        if not isinstance(message, dict):

            errors.append(
                f"message {message_number} is not an object"
            )

            continue

        role = message.get("role")

        content = message.get("content")

        if role not in valid_roles:

            errors.append(
                f"message {message_number}: "
                f"invalid role '{role}'"
            )

        if not isinstance(content, str):

            errors.append(
                f"message {message_number}: "
                "'content' must be a string"
            )

        elif not content.strip():

            errors.append(
                f"message {message_number}: "
                "content is empty"
            )

    # --------------------------------------------------------
    # First message should be user
    # --------------------------------------------------------

    if messages:

        if messages[0].get("role") != "user":

            errors.append(
                "first message must have role 'user'"
            )

    # --------------------------------------------------------
    # Last message should be assistant
    # --------------------------------------------------------

    if messages:

        if messages[-1].get("role") != "assistant":

            errors.append(
                "last message must have role 'assistant'"
            )

    if errors:

        print(
            f"\n[{dataset_name}] Example {index}:"
        )

        for error in errors:

            print(
                f"  ❌ {error}"
            )

    return errors


# ============================================================
# DUPLICATE DETECTION
# ============================================================

def find_duplicates(records):

    seen = {}
    duplicates = []

    for index, record in enumerate(
        records,
        start=1
    ):

        messages = json.dumps(
            record["messages"],
            sort_keys=True,
            ensure_ascii=False
        )

        if messages in seen:

            duplicates.append(
                (
                    seen[messages],
                    index
                )
            )

        else:

            seen[messages] = index

    return duplicates


# ============================================================
# QUESTION EXTRACTION
# ============================================================

def extract_questions(records):

    questions = set()

    for record in records:

        for message in record["messages"]:

            if message.get("role") == "user":

                questions.add(
                    message["content"].strip().lower()
                )

    return questions


# ============================================================
# DATASET VALIDATION
# ============================================================

def validate_dataset(
    records,
    dataset_name
):

    print(
        f"\n{'=' * 60}"
    )

    print(
        f"{dataset_name.upper()} DATASET"
    )

    print(
        f"{'=' * 60}"
    )

    print(
        f"Examples: {len(records)}"
    )

    total_errors = 0

    # --------------------------------------------------------
    # Record validation
    # --------------------------------------------------------

    for index, record in enumerate(
        records,
        start=1
    ):

        errors = validate_record(
            record,
            index,
            dataset_name
        )

        total_errors += len(errors)

    # --------------------------------------------------------
    # Duplicate validation
    # --------------------------------------------------------

    duplicates = find_duplicates(
        records
    )

    if duplicates:

        print(
            "\n❌ Duplicate examples found:"
        )

        for first, duplicate in duplicates:

            print(
                f"  Example {duplicate} "
                f"duplicates example {first}"
            )

        total_errors += len(duplicates)

    else:

        print(
            "✅ No duplicate examples"
        )

    # --------------------------------------------------------
    # Result
    # --------------------------------------------------------

    if total_errors == 0:

        print(
            "✅ Dataset structure is valid"
        )

    else:

        print(
            f"❌ Validation errors: "
            f"{total_errors}"
        )

    return total_errors


# ============================================================
# TRAIN / EVALUATION OVERLAP
# ============================================================

def check_overlap(
    training,
    evaluation
):

    train_questions = extract_questions(
        training
    )

    evaluation_questions = extract_questions(
        evaluation
    )

    overlap = (
        train_questions &
        evaluation_questions
    )

    print(
        f"\n{'=' * 60}"
    )

    print(
        "TRAIN / EVALUATION OVERLAP"
    )

    print(
        f"{'=' * 60}"
    )

    if overlap:

        print(
            "❌ Evaluation questions also appear "
            "in training data:"
        )

        for question in sorted(overlap):

            print(
                f"  - {question}"
            )

        return 1

    print(
        "✅ No question overlap detected"
    )

    return 0


# ============================================================
# MAIN
# ============================================================

def main():

    print(
        "\n🔍 Fine-Tuning Dataset Validator"
    )

    print(
        "Production AI Knowledge Assistant"
    )

    # --------------------------------------------------------
    # Load datasets
    # --------------------------------------------------------

    training = load_jsonl(
        TRAINING_FILE
    )

    evaluation = load_jsonl(
        EVALUATION_FILE
    )

    # --------------------------------------------------------
    # Validate
    # --------------------------------------------------------

    training_errors = validate_dataset(
        training,
        "training"
    )

    evaluation_errors = validate_dataset(
        evaluation,
        "evaluation"
    )

    overlap_errors = check_overlap(
        training,
        evaluation
    )

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    total_errors = (
        training_errors +
        evaluation_errors +
        overlap_errors
    )

    print(
        f"\n{'=' * 60}"
    )

    print(
        "FINAL RESULT"
    )

    print(
        f"{'=' * 60}"
    )

    print(
        f"Training examples:   {len(training)}"
    )

    print(
        f"Evaluation examples: {len(evaluation)}"
    )

    if total_errors == 0:

        print(
            "\n✅ DATASET VALIDATION PASSED"
        )

        print(
            "The dataset is ready for the next stage."
        )

    else:

        print(
            f"\n❌ DATASET VALIDATION FAILED"
        )

        print(
            f"Total errors: {total_errors}"
        )

        raise SystemExit(1)


if __name__ == "__main__":

    main()