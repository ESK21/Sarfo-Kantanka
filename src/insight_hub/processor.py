from typing import Dict

def get_system_status() -> Dict[str, str]:
    """Returns a simple status dictionary."""
    return {
            "status": "operational",
            "version": "0.1.0"
            }
