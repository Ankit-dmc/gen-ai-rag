from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-5",
    input="Write a short poem about the moon."
)

print(response.output_text)