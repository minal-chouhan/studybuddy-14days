
from studybuddy.llm import get_llm

# Create the LLM
llm = get_llm(temperature=0.3)

# Send messages to the model
response = llm.invoke([
    (
        "system",
        "You are a patient teacher who explains "
        "technical concepts to absolute beginners."
    ),
    (
        "human",
        "Explain what an LLM is in 3 short lines."
    )
])

# Print the model's response
print(response.content)
