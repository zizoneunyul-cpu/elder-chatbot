import gradio as gr

def chat(message, history):
    return f"안녕하세요! '{message}'라고 말씀하셨군요."

demo = gr.ChatInterface(fn=chat)

demo.launch()