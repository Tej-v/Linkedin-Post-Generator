import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

#Load Environment variables from .env file
load_dotenv()


#Initialise OpenAI Client
# Try Streamlit secrets first (for deployment), then fall back to .env (for local)
try:
    api_key = st.secrets["OPENAI_API_KEY"]
except:
    api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

def generate_linkedin_post(topic, tone, length, temperature=0.7, top_p=1.0):
    """
    Generate a LinkedIn post using OpenAI API

    Args:
        topics (str): The topic for the post (E.g , "AI in healthcare)
        tone (str): The tone - "Casual" or "Professional"
        length (str): The length - "Short", "Medium", or "Long"
    Returns:
        str: The generated LinkedIN Post
    """
# PromPt 

    prompt = f""" You are a professional LinkedIn Content Creator.

Write a LinkedIn Post about {topic} in a {tone} tone.
The post should be {length} length.

Requirements:
- Start with an engaging hook
- Include 3-5 bullet points with key insights
- Add relevant emojis
- End with 5 relevant hashtags
- Keep it authentic and valuable

Generate the post now:"""

    #Calling OpenAI API

    response = client.chat.completions.create(
        model= "gpt-4o-mini",
        messages = [
            {"role": "system", "content": """You are an expert LinkedIn writer and content writing expert who can write 
            about anything in a way that catches people's attention and has people engaging. You use simple language to 
            explain complex terminologies and use examples for better understanding. You use correct and popular hashtags
             to improve post impressions. For posts celebrating achievements like promotions, certifications, 
             or anniversaries, you explain how one reached that goal and encourage others to participate or try."""},
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        top_p=top_p
    )
     # Extract and return the generated post
    return response.choices[0].message.content

       
   




