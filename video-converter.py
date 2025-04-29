from pathlib import Path
import subprocess

INPUT_DIR = Path("videos")
OUTPUT_DIR = Path("videos/h264")

VIDEO_EXTENSIONS = {".mp4", ".mkv", ".avi", ".mov", ".webm", ".flv"}


def convert_to_h264(input_file: Path, output_file: Path) -> None:
    command = [
        "ffmpeg",
        "-i", str(input_file),
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "23",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-movflags", "+faststart",
        str(output_file),
    ]

    subprocess.run(command, check=True)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    videos = [
        file
        for file in INPUT_DIR.iterdir()
        if file.is_file() and file.suffix.lower() in VIDEO_EXTENSIONS
    ]

    print(f"Found {len(videos)} video(s).")

    for index, video in enumerate(videos, start=1):
        output_file = OUTPUT_DIR / f"{video.stem}.mp4"

        print(f"[{index}/{len(videos)}] Converting: {video.name}")

        try:
            convert_to_h264(video, output_file)
            print(f"  ✓ Saved: {output_file}")
        except subprocess.CalledProcessError:
            print(f"  ✗ Failed: {video.name}")

    print("Done.")


if __name__ == "__main__":
    main()
