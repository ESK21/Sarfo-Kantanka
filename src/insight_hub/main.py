print("Insight_hub System: Online")

from insight_hub.processor import get_system_status

def main():
    """Entry point for the application."""
    data = get_system_status()
    print(f"System check: {data['status'].upper()}")
    print(f"Running Version: {data['version']}")
if __name__ == "__main__":
          main()
