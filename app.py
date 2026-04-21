import gradio as gr
from src.chatbot import load_knowledge_base, get_response
from src.prompt import build_prompt

kb = load_knowledge_base()

def respond(message, history):
    if history is None:
        history = []

    kb = load_knowledge_base()

    prompt = build_prompt(kb, history, message)

    response = get_response(prompt)

    history.append((message, response))

    return "", history


with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
# 🤖 AI Customer Support Assistant

Ask questions about products, usage, or support.

✔ Accurate answers from knowledge base  
✔ No hallucinated claims  
✔ Safe responses for sensitive queries  
""")

    chatbot = gr.Chatbot(height=400)
    
    with gr.Row():
        msg = gr.Textbox(
            placeholder="Ask your question here...",
            scale=4
        )
        send = gr.Button("Send", scale=1)

    clear = gr.Button("Clear Chat")

    send.click(respond, [msg, chatbot], [msg, chatbot])
    msg.submit(respond, [msg, chatbot], [msg, chatbot])

    clear.click(lambda: [], None, chatbot, queue=False)

demo.launch(share=True)