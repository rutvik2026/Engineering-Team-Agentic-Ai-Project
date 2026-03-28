#!/usr/bin/env python
import os
from dotenv import load_dotenv
from engineering_team.crew import EngineeringTeam

load_dotenv()

# Create output folder
os.makedirs("output", exist_ok=True)


# 🔥 CLEAN FUNCTION (IMPORTANT)
def clean_file(file_path):
    try:
        with open(file_path, "r") as f:
            content = f.read()

        content = content.replace("```python", "")
        content = content.replace("```", "")

        with open(file_path, "w") as f:
            f.write(content)

    except Exception as e:
        print(f"Error cleaning {file_path}: {e}")


requirements = """
A simple account management system for trading simulation.
Users can deposit, withdraw, buy/sell shares, and track profit/loss.
"""

module_name = "accounts"
class_name = "Account"


def run():
    inputs = {
        "requirements": requirements,
        "module_name": module_name,
        "class_name": class_name
    }

    # 🔥 Run crew
    EngineeringTeam().crew().kickoff(inputs=inputs)

    # 🔥 CLEAN FILES (VERY IMPORTANT)
    clean_file(f"output/{module_name}.py")
    clean_file("output/app.py")
    clean_file(f"output/test_{module_name}.py")

    print("✅ Files generated and cleaned successfully!")


if __name__ == "__main__":
    run()