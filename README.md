# 🎮 AI-Driven YouTube Video Summarizer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Azure OpenAI](https://img.shields.io/badge/API-Azure%20OpenAI-orange.svg)](https://azure.microsoft.com/en-us/products/ai-services/openai-service)
[![Whisper](https://img.shields.io/badge/ASR-Whisper-blue.svg)](https://github.com/openai/whisper)

> A lightweight yet powerful application that **downloads**, **transcribes**, and **summarizes** YouTube videos into structured reports with **Summary**, **Key Points**, and **Q&A sections**, complete with a downloadable **PDF** — all powered by **Azure OpenAI** and **Whisper**. 🎧📄  

<p align="center">
  <img src="assets/demo_ui.png" alt="YouTube Summarizer Demo" width="700">
</p>

---

## 🌟 Features

- 🎥 **YouTube Integration**  
  - Fetches and processes any YouTube video using `yt-dlp`.  
- 🧠 **AI-Based Summarization**  
  - Uses **Azure OpenAI (GPT)** to generate a clean, structured summary.  
- 🕤️ **Speech-to-Text**  
  - Transcribes video audio to text using **OpenAI Whisper**.  
- 📄 **Automatic PDF Export**  
  - Generates a detailed PDF with all sections ready to download.  
- 💬 **Dual Mode Support**  
  - Use via **CLI** or **Gradio Web UI**.  
- 🌐 **Multilingual Output**  
  - Generate summaries in English or Hindi.  

---

## 🚀 Getting Started

### Prerequisites

```bash
python -m pip install -r requirements.txt
```

**Required Packages**
- yt-dlp  
- openai (for Azure OpenAI API)  
- whisper  
- gradio  
- fpdf  
- python-dotenv  

---

### ⚙️ Setup

1. **Clone the Repository**
   ```bash
   git clone https://github.com/<your-username>/AI-Driven-YouTube-Video-Summarizer.git
   cd AI-Driven-YouTube-Video-Summarizer
   ```

2. **Create a `.env` File**
   ```bash
   AZURE_OPENAI_KEY=your_azure_key_here
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_DEPLOYMENT=gpt-4o
   ```

3. **Run the Application**
   - **Web (Gradio UI):**
     ```bash
     python main.py
     ```
   - **Command Line:**
     ```bash
     python main.py --mode cli --url "https://youtube.com/watch?v=example"
     ```

---

## 💡 Example Workflow

```text
🤖 AI-Driven YouTube Video Summarizer

Please enter video URL: https://youtube.com/watch?v=abcd1234
Downloading audio...
Transcribing audio...
Generating summary...

=== SUMMARY ===
This video discusses key concepts in deep learning...

=== KEY POINTS ===
• Neural networks and their evolution
• Backpropagation and optimization
• Real-world applications

=== Q&A ===
Q1. What is the main focus of the video?
A1. Deep learning fundamentals and trends.

✅ PDF saved at: /tmp/video_summary.pdf
```

---

## 🧩 Web Interface Preview

- Enter any **YouTube URL**  
- Choose **output language (English/Hindi)**  
- Click **✨ Generate Summary**  
- Wait for progress bar completion  
- Then click **⬇️ Download PDF**

<p align="center">
  <img src="assets/gradio_ui_demo.png" alt="Gradio UI Demo" width="700">
</p>

---

## 📁 Project Structure

```
ai-youtube-summarizer/
├── main.py                     # Entry point (CLI or Gradio)
│
├── ui/
│   ├── cli.py                  # Command-line interface logic
│   └── gradio_app.py           # Web interface built with Gradio
│
├── app/
│   ├── downloader.py           # Downloads video audio using yt-dlp
│   ├── transcriber.py          # Converts speech to text using Whisper
│   ├── summarizer.py           # Summarizes transcript using Azure OpenAI
│   ├── utils.py                # Parses AI response into sections
│   └── pdf_generator.py        # Exports results into PDF
│
├── config/
│   └── settings.py             # Loads API keys and environment variables
│
├── requirements.txt
├── .env                        # Environment configuration
└── README.md
```

---

## ⚙️ Configuration Notes

| Variable | Description |
|-----------|-------------|
| `AZURE_OPENAI_KEY` | Azure OpenAI API key |
| `AZURE_OPENAI_ENDPOINT` | Resource endpoint (e.g., `https://my-ai.openai.azure.com/`) |
| `AZURE_OPENAI_DEPLOYMENT` | Model deployment name (e.g., `gpt-4o`) |

---

## 🧠 Tech Stack

- **Language:** Python 3.9+  
- **Frameworks:** Gradio (UI), Whisper (ASR)  
- **AI Model:** Azure OpenAI GPT-4o  
- **Audio Downloader:** yt-dlp  
- **PDF Engine:** FPDF  
- **Environment Manager:** python-dotenv  

---

## 📊 Example Output (PDF)

**Summary Section**
```text
The video explains key principles behind machine learning algorithms...
```

**Key Points**
```text
• Introduces deep learning architectures  
• Explains data preprocessing steps  
• Covers model evaluation metrics
```

**Q&A Section**
```text
Q: What is the main takeaway?  
A: Understanding neural networks and optimization techniques.
```

---

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request.

1. Fork the repository  
2. Create a feature branch (`git checkout -b feature/pdf-button`)  
3. Commit your changes (`git commit -m "Added PDF download feature"`)  
4. Push (`git push origin feature/pdf-button`)  
5. Open a Pull Request  

---

## 📝 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [yt-dlp](https://pypi.org/project/yt-dlp/) for audio extraction  
- [OpenAI Whisper](https://github.com/openai/whisper) for transcription  
- [Azure OpenAI Service](https://azure.microsoft.com/en-us/products/ai-services/openai-service) for summarization  
- [Gradio](https://www.gradio.app/) for UI  
- [FPDF](https://pypi.org/project/fpdf/) for PDF generation  

