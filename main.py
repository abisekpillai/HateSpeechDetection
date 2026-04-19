from crewai import Crew
from tasks import hate_speech_detection_task
from agents import hate_speech_detector

crew = Crew(
    agents=[hate_speech_detector],
    tasks=[hate_speech_detection_task],
)

text = "That country is less intelligent and incapable of contributing to society."

result = crew.kickoff(inputs={"text": text})
print("Response: ", result)