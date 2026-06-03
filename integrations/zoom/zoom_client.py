class ZoomClient:
    def __init__(self, api_key: str = None, api_secret: str = None):
        self.api_key = api_key
        self.api_secret = api_secret

    def create_meeting(self, topic: str, start_time: str, duration: int = 60):
        """
        Mock method for creating a Zoom meeting.
        """
        print(f"Creating Zoom meeting: '{topic}' at {start_time}")
        return {
            "join_url": "https://zoom.us/j/mock_meeting_id",
            "meeting_id": "mock_meeting_id"
        }
