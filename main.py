import argparse
from ui.cli import run_cli
from ui.gradio_app import launch_gradio

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["cli", "gradio"], default="gradio")
    parser.add_argument("--url", help="YouTube video URL for CLI mode")
    parser.add_argument("--lang", default="English", help="Language (English/Hindi)")
    args = parser.parse_args()

    if args.mode == "cli":
        if not args.url:
            print("Please provide a video URL using --url")
        else:
            run_cli(args.url, args.lang)
    else:
        launch_gradio()

if __name__ == "__main__":
    main()
