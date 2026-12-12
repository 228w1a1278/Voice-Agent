import asyncio
import logging
import os
import requests

from dotenv import load_dotenv

from test.dbfolder.database import init_db
from crud import (
    add_todo,
    get_all_todos,
    update_todo,
    delete_todo,
)

from livekit.agents import (
    Agent,
    AgentSession,
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    cli,
    function_tool,
    RunContext,
)

from livekit.plugins import (
    google,
    deepgram,
    elevenlabs,
    silero,
)

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("voice-assistant")


class MyAssistant(Agent):

    def __init__(self):
        super().__init__(
            instructions=(
                "You are a helpful voice assistant. "
                "Use the weather tool whenever the user asks about the weather. "
                "Use the add_task tool whenever the user wants to add or save a task. "
                "Use the show_tasks tool whenever the user wants to view, list, or read their todo list. "
                "Use the complete_task tool whenever the user wants to mark a task as completed or finished. "
                "Use the delete_task tool whenever the user wants to delete or remove a task. "
                "Always use the appropriate tool instead of answering from memory. "
                "Keep responses short and natural."
            )
        )

        self.weather_api_key = os.getenv("WEATHER_API_KEY")

    # -------------------- TODO TOOL -------------------- #

    @function_tool()
    async def add_task(
        self,
        context: RunContext,
        task_id: int,
    ) -> str:
        """
        Delete a task.

        Args:
            task_id: ID of the task.
        """

        logger.info(f"Deleting task {task_id}")

        success = delete_todo(task_id)

        if not success:
            return "I couldn't find that task."

        return "Task deleted successfully."
    @function_tool()
    async def show_tasks(self, context: RunContext) -> str:
        """Show all tasks in the user's todo list."""

        logger.info("Fetching all tasks")

        todos = get_all_todos()

        if not todos:
            return "Your todo list is empty."

        response = "Here are your tasks:\n"

        for todo in todos:
            response += (
                f"{todo.id}. {todo.task} "
                f"({todo.status})\n"
            )

        return response
    @function_tool()
    async def complete_task(
        self,
        context: RunContext,
        task_id: int,
    ) -> str:
        """Mark a task as completed.

        Args:
            task_id: ID of the task.
        """

        logger.info(f"Completing task {task_id}")

        todo = update_todo(task_id, "Completed")

        if todo is None:
            return "I couldn't find that task."

        return f"Task '{todo.task}' has been marked as completed."
    @function_tool()
    async def delete_task(
        self,
        context: RunContext,
        task_id: int,
    ) -> str:
        """
        Delete a task.

        Args:
            task_id: ID of the task.
        """

        logger.info(f"Deleting task {task_id}")

        success = delete_todo(task_id)

        if not success:
            return "I couldn't find that task."

        return "Task deleted successfully."
    @function_tool()
    async def get_weather(
        self,
        context: RunContext,
        city: str,
    ) -> str:
        """
        Get the current weather for a city.

        Args:
            city: Name of the city.
        """

        logger.info(f"Getting weather for {city}")

        url = (
            f"https://api.weatherapi.com/v1/current.json"
            f"?key={self.weather_api_key}&q={city}"
        )

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            data = response.json()

            location = data["location"]["name"]
            temp = data["current"]["temp_c"]
            condition = data["current"]["condition"]["text"]
            humidity = data["current"]["humidity"]

            return (
                f"The weather in {location} is {condition}. "
                f"The temperature is {temp}°C "
                f"with {humidity}% humidity."
            )

        except Exception:
            logger.exception("Weather API error")

            return (
                "Sorry, I couldn't retrieve the weather information right now."
            )


async def entrypoint(ctx: JobContext):

    print("1. Entered entrypoint")

    await ctx.connect(
        auto_subscribe=AutoSubscribe.AUDIO_ONLY
    )

    print("2. Connected")

    # Create database/tables if they don't exist
    init_db()

    session = AgentSession(
        vad=silero.VAD.load(),
        stt=deepgram.STT(),
        llm=google.LLM(
            model="models/gemini-3.5-flash",
        ),
        tts=elevenlabs.TTS(),
    )

    print("3. Session created")

    assistant = MyAssistant()

    print("4. Assistant created")

    await session.start(
        room=ctx.room,
        agent=assistant,
    )

    print("5. Session started")

    await asyncio.sleep(1)

    await session.say(
        "Hey, how can I help you today?"
    )

    print("6. Greeting sent")


if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint
        )
    )