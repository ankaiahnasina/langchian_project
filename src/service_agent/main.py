from .agent import build_agent


def main():
    agent = build_agent()

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Process Salesforce case 500-demo-case. "
                        "Fetch the case, fetch vehicle history, search manuals, "
                        "generate a technical summary, update Salesforce, create a task, "
                        "and notify if critical."
                    ),
                }
            ]
        }
    )

    print(result["output"])


if __name__ == "__main__":
    main()
