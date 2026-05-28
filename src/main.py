"""AutoGPT Playground — starter scaffold."""

from datetime import datetime


def run_agent(task: str) -> str:
    return f"[AutoGPT Playground] task accepted: {task}"


if __name__ == '__main__':
    now = datetime.utcnow().isoformat()
    print(f"AutoGPT Playground started at {now}Z")
    print(run_agent('demo'))
