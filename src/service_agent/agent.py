from langchain.tools import tool

from .rag_store import search_manuals
from .salesforce import (
    get_case_details,
    get_vehicle_history,
    update_case_summary,
    create_followup_task,
)
from .notifications import send_critical_notification


@tool
def get_case_tool(case_id: str) -> str:
    """Fetch Salesforce case details by case ID."""
    return get_case_details(case_id)


@tool
def get_vehicle_history_tool(case_id: str) -> str:
    """Fetch vehicle history associated with a Salesforce case."""
    return get_vehicle_history(case_id)


@tool
def search_manuals_tool(query: str) -> str:
    """Search technical repair manuals using RAG."""
    return search_manuals(query)


@tool
def update_case_tool(case_id: str, summary: str) -> str:
    """Update the Salesforce case with a technical summary."""
    update_case_summary(case_id, summary)
    return f"Case {case_id} updated."


@tool
def create_task_tool(case_id: str, owner_id: str, instructions: str) -> str:
    """Create a Salesforce follow-up task for a technician."""
    create_followup_task(case_id, owner_id, instructions)
    return f"Task created for case {case_id}."


@tool
def notify_tool(message: str) -> str:
    """Send a critical Slack or Teams notification."""
    send_critical_notification(message)
    return "Notification sent."


class LocalAgent:
    def invoke(self, payload: dict):
        case_id = "500-demo-case"

        case_details = get_case_tool.invoke({"case_id": case_id})
        vehicle_history = get_vehicle_history_tool.invoke({"case_id": case_id})
        manuals = search_manuals_tool.invoke(
            {
                "query": f"{case_details}\n{vehicle_history}\nBrake warning light and ABS fault"
            }
        )

        summary = (
            "Technical Summary:\n"
            "The case indicates a brake and ABS-related issue. "
            "Vehicle history shows recurring brake and ABS service patterns. "
            "Relevant repair guidance was found in the technical manuals.\n\n"
            f"Retrieved Context:\n{manuals[:1000]}"
        )

        update_case_tool.invoke({"case_id": case_id, "summary": summary})
        create_task_tool.invoke(
            {
                "case_id": case_id,
                "owner_id": "005-demo",
                "instructions": "Inspect ABS sensor, brake pads, and wiring harness. Confirm repair path.",
            }
        )
        notify_tool.invoke(
            {
                "message": f"Critical case {case_id}: brake/ABS issue detected. Summary prepared."
            }
        )

        return {"output": summary}


def build_agent():
    return LocalAgent()
