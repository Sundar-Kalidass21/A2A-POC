from fastapi import FastAPI, HTTPException
from core.models import A2ATask, A2AResult
from core.protocol import validate_action
from core.logging import get_logger

app = FastAPI(title="Worker Agent")
logger = get_logger("worker_agent")

AGENT_ID = "worker_agent"


@app.post("/a2a/task", response_model=A2AResult)
def handle_task(task: A2ATask):
    logger.info(f"Received task {task.task_id} from {task.sender}")

    if task.receiver != AGENT_ID:
        raise HTTPException(status_code=400, detail="Wrong receiver")

    try:
        validate_action(task.action)

        if task.action == "create_learning_plan":
            topic = task.payload.get("topic", "unknown")

            plan = [
                "Learn fundamentals",
                "Understand core concepts",
                "Build mini projects",
                "Refactor & optimize"
            ]

            return A2AResult(
                task_id=task.task_id,
                status="completed",
                output={
                    "topic": topic,
                    "plan": plan
                }
            )

    except Exception as e:
        logger.error(str(e))
        return A2AResult(
            task_id=task.task_id,
            status="failed",
            output={"error": str(e)}
        )
