from google.adk.agents.llm_agent import Agent
import datetime
import pytz

# Mock tool implementation
def get_current_time(city: str) -> dict:
    """Returns the current local time in the specified city."""
    try:
        # mapping a few common cities to time zones
        city_timezone_map = {
            "dhaka": "Asia/Dhaka",
            "new york": "America/New_York",
            "london": "Europe/London",
            "tokyo": "Asia/Tokyo",
            "sydney": "Australia/Sydney",
            "dubai": "Asia/Dubai",
        }
        tz_name = city_timezone_map.get(city.lower())
        if not tz_name:
            return {"status": "error", "message": f"City '{city}' not recognized."}

        tz = pytz.timezone(tz_name)
        time_str = datetime.datetime.now(tz).strftime("%I:%M %p")
        return {"status": "success", "city": city, "time": time_str}
    except Exception as e:
        return {"status": "error", "message": str(e)}

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description="Tells the current time in a specified city.",
    instruction="You are a helpful assistant that tells the current time in cities. Use the 'get_current_time' tool for this purpose.",
    tools=[get_current_time],
)