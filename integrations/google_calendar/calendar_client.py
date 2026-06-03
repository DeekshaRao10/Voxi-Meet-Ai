class GoogleCalendarClient:
    def __init__(self, credentials_path: str = None):
        self.credentials_path = credentials_path

    def create_event(self, summary: str, start_time: str, end_time: str = None):
        """
        Mock method for creating a Google Calendar event.
        """
        print(f"Creating Google Calendar event: '{summary}' starting at {start_time}")
        return {
            "html_link": "https://calendar.google.com/event?id=mock_event_id",
            "event_id": "mock_event_id"
        }
