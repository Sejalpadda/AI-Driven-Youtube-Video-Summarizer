from openai import AzureOpenAI
from config.settings import AZURE_API_KEY, AZURE_ENDPOINT, AZURE_DEPLOYMENT

client = AzureOpenAI(
    api_key=AZURE_API_KEY,
    api_version="2024-12-01-preview",
    azure_endpoint=AZURE_ENDPOINT
)

def summarize_transcript(transcript, language="English"):
    """Uses Azure OpenAI to summarize transcript and generate key points & Q&A."""
    prompt = f"""
Please analyze the following transcript and provide the response in three sections:

1. Summary: A concise summary of the video.
2. Key Points: A bullet-point list of main ideas.
3. Q&A: 3 relevant questions and answers based on the content.

Respond in {language}.

Transcript:
{transcript}
"""

    response = client.chat.completions.create(
        model=AZURE_DEPLOYMENT,
        messages=[
            {"role": "system", "content": "You summarize videos and generate structured insights."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
