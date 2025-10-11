import gradio as gr
import time
from app.downloader import download_audio
from app.transcriber import transcribe_audio
from app.summarizer import summarize_transcript
from app.utils import parse_ai_response
from app.pdf_generator import generate_pdf

# --- Processing Function ---
def process_video(url, language, progress=gr.Progress()):
    progress(0, desc="📥 Downloading video audio...")
    audio_path = download_audio(url)
    time.sleep(0.2)

    progress(0.3, desc="🎧 Transcribing audio with Whisper...")
    transcript = transcribe_audio(audio_path)
    time.sleep(0.2)

    progress(0.6, desc="🧠 Summarizing with Azure OpenAI...")
    ai_text = summarize_transcript(transcript, language)
    time.sleep(0.2)

    summary, key_points, qa = parse_ai_response(ai_text)

    progress(1.0, desc="✅ Done! Preparing results...")
    return summary, key_points, qa

# --- App Layout ---
def launch_gradio():
    with gr.Blocks(theme=gr.themes.Soft(), css="""
        #title {text-align:center; font-size:2em; font-weight:700; color:#e0e0e0;}
        #subtitle {text-align:center; color:#a0a0a0; margin-bottom:20px;}
        .gr-button {font-weight:600;}
    """) as demo:

        gr.Markdown("<div id='title'>🤖 AI-Driven YouTube Video Summarizer</div>")
        gr.Markdown("<div id='subtitle'>Generate structured <b>Summary</b>, <b>Key Points</b>, and <b>Q&A</b> from any YouTube video.<br><i>Now with real-time progress and improved layout.</i></div>")

        with gr.Row():
            url_input = gr.Textbox(label="🎬 YouTube Video URL", placeholder="https://youtube.com/watch?v=example")
            language_choice = gr.Dropdown(["English", "Hindi"], value="English", label="🌐 Output Language")

        generate_btn = gr.Button("✨ Generate Summary", variant="primary")

        with gr.Tab("📄 Summary"):
            summary_out = gr.Markdown("Waiting for summary...")
        with gr.Tab("🧠 Key Points"):
            keypoints_out = gr.Markdown("Waiting for key points...")
        with gr.Tab("❓ Q&A"):
            qa_out = gr.Markdown("Waiting for Q&A...")

        generate_btn.click(
            fn=process_video,
            inputs=[url_input, language_choice],
            outputs=[summary_out, keypoints_out, qa_out],
        )

        gr.Markdown("---")
        gr.Markdown("<center>Made with ❤️ by <b>Nawal Kishor</b></center>")

    demo.launch()