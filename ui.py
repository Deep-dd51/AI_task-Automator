import gradio as gr
from utils import search_and_summarize
from slides_generator import generate_ppt

def automate_task(topic):
    summary = search_and_summarize(topic)
    ppt_path = generate_ppt(summary, topic)
    return summary, ppt_path

gr.Interface(
    fn=automate_task,
    inputs="text",
    outputs=["text", "file"],
    title="AI Task Automator for Students",
    description="Enter a topic to get summarized notes and presentation"
).launch()
