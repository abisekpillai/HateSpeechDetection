from crewai import Crew
from tasks import create_task
from agents import hate_speech_detector

def run_agent(user_input):
    hate_speech_detection_task = create_task(user_input)

    crew = Crew(
        agents=[hate_speech_detector],
        tasks=[hate_speech_detection_task]
    )

    result = crew.kickoff()
    return result
