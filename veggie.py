import time
from enum import Enum


class TaskStatus(Enum):
    IDLE = "IDLE"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class VeggieAIMiner:
    def __init__(self):
        self.name = "Prepare vegetables and fruits"
        self.items = ["carrot", "tomato", "potato", "apple", "banana"]
        self.status = TaskStatus.IDLE
        self.log = []

    def _log(self, message):
        print(message)
        self.log.append(message)

    def plan(self):
        return [
            ("navigate", "vegetable section"),
            *[("collect", item) for item in self.items],
            ("wash", "sink"),
            ("place", "basket"),
            ("finish", None)
        ]

    def execute(self):
        self.status = TaskStatus.RUNNING
        self._log(f"🚀 Start task: {self.name}")

        for action, target in self.plan():
            time.sleep(0.5)

            if action == "navigate":
                self._log(f"🤖 Navigating to {target}")

            elif action == "collect":
                self._log(f"👀 Detecting {target}")
                self._log(f"✋ Picking {target}")

            elif action == "wash":
                self._log(f"💧 Washing all items at {target}")

            elif action == "place":
                self._log(f"🧺 Placing vegetables and fruits into {target}")

            elif action == "finish":
                self.status = TaskStatus.COMPLETED
                self._log("✅ Task completed")

        return self.report()

    def report(self):
        return {
            "task": self.name,
            "status": self.status.value,
            "items": self.items,
            "reward": 1.2,
            "logs": self.log
        }


if __name__ == "__main__":
    miner = VeggieAIMiner()
    result = miner.execute()
    print("\n📊 RESULT:")
    print(result)
