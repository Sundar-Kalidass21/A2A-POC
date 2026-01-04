import requests
from core.models import A2ATask
from core.logging import get_logger

logger = get_logger("planner_agent")

WORKER_ENDPOINT = "http://localhost:8001/a2a/task"


def delegate_task():
    task = A2ATask(
        sender="planner_agent",
        receiver="worker_agent",
        action="create_learning_plan",
        payload={"topic": "React"}
    )

    logger.info(f"Sending task {task.task_id} to worker")

    # ✅ FIX: mode="json" to serialize datetime safely
    response = requests.post(
        WORKER_ENDPOINT,
        json=task.model_dump(mode="json")
    )
    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    result = delegate_task()
    print("\n=== A2A RESULT ===")
    print(result)
