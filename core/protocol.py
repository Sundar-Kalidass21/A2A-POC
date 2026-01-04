SUPPORTED_ACTIONS = {
    "create_learning_plan"
}


def validate_action(action: str) -> None:
    if action not in SUPPORTED_ACTIONS:
        raise ValueError(f"Unsupported action: {action}")