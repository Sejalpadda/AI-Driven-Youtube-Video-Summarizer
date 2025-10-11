from app.downloader import download_audio
from app.transcriber import transcribe_audio
from app.summarizer import summarize_transcript
from app.utils import parse_ai_response
from app.pdf_generator import generate_pdf

def run_cli(url, language="English"):
    """Runs summarizer in CLI mode."""
    print("Downloading audio...")
    audio_path = download_audio(url)

    print("Transcribing audio...")
    transcript = transcribe_audio(audio_path)

    print("Generating summary...")
    ai_text = summarize_transcript(transcript, language)
    summary, key_points, qa = parse_ai_response(ai_text)

    print("\n=== SUMMARY ===\n", summary)
    print("\n=== KEY POINTS ===\n", key_points)
    print("\n=== Q&A ===\n", qa)

    pdf_path = generate_pdf(summary, key_points, qa)
    print(f"\n✅ PDF saved at: {pdf_path}")
