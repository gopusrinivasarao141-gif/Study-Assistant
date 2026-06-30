import os
from google import genai
from google.genai import types
import gradio as gr
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def study_assistant(question, persona):
  system_prompt = personalities[persona]
  response = client.models.generate_content(
      model="gemini-2.5-flash",
      config=types.GenerateContentConfig(
          system_instruction=system_prompt,
          temperature=0.4,
          max_output_tokens=1000

                    
      ),
      contents=question
  )
  return response.text
  question = "What is LLMs"
  personality = "Friendly"
  print(study_assistant(question, personality))
  demo = gr.Interface(
      fn=study_assistant,
      inputs=[
          gr.Textbox(lines=4, placeholder="Ask a question...", label="Question"),
          gr.Radio(choices=list(personalities.keys()), value="Friendly", label="Personality")


      ],
      outputs=gr.Textbox(lines=10, label="Response"),
      title="Study Assistant",
      description="Ask a question and get an answer from your AI study assistant with a chosen personality."

  )
  demo.launch(debug=True)
                                    


