import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
from openai import OpenAI
import os
import re

client = OpenAI(
    api_key=os.environ["XAI_API_KEY"],
    base_url="https://api.x.ai/v1"
)

def get_video_id(url):
    match = re.search(r"(?:v=|youtu\.be/)([^&?/]+)", url)
    return match.group(1) if match else None

st.title("YouTube Video Summarizer")

url = st.text_input("Enter YouTube Video URL")

if st.button("Summarize"):

    if not url:
        st.warning("Enter a YouTube URL")
        st.stop()

    video_id = get_video_id(url)

    if not video_id:
        st.error("Invalid YouTube URL")
        st.stop()

    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        text = " ".join(item["text"] for item in transcript)

        response = client.chat.completions.create(
            model="grok-3-mini",
            messages=[
                {
                    "role": "user",
                    "content": f"Summarize this video in 5 simple points:\n\n{text[:15000]}"
                }
            ]
        )

        st.subheader("Summary")
        st.write(response.choices[0].message.content)

    except Exception as e:
        st.error(str(e))