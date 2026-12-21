"""Fetch public course metadata and English captions, without downloading video.

No browser cookies, proxy rotation, authentication workarounds, or access bypasses.
Failed retrievals are recorded rather than replaced with invented course content.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import truststore

# Respect the operating system's certificate authorities; never disable TLS checks.
truststore.inject_into_ssl()

import requests
from yt_dlp import YoutubeDL
from youtube_transcript_api import YouTubeTranscriptApi

ROOT = Path(__file__).resolve().parents[1]
VIDEO_ID = "xTtL8E4LzTQ"
URL = f"https://www.youtube.com/watch?v={VIDEO_ID}"


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


class TimedSession(requests.Session):
    def request(self, *args, **kwargs):
        kwargs.setdefault("timeout", 20)
        return super().request(*args, **kwargs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=["metadata", "transcript", "both"], default="both")
    args = parser.parse_args()
    report = {"attempted_at_utc": datetime.now(timezone.utc).isoformat(), "url": URL}
    if args.only in ("metadata", "both"):
        try:
            options = {
                "skip_download": True, "quiet": True, "no_warnings": False,
                "socket_timeout": 20, "retries": 0, "extractor_retries": 0,
                "ignore_no_formats_error": True,
            }
            with YoutubeDL(options) as downloader:
                info = downloader.extract_info(URL, download=False)
            if not info:
                raise RuntimeError("YouTube returned no metadata")
            keys = ["id", "title", "channel", "channel_id", "channel_url", "uploader",
                    "duration", "upload_date", "description", "chapters", "webpage_url"]
            metadata = {key: info.get(key) for key in keys}
            metadata["retrieved_at_utc"] = report["attempted_at_utc"]
            metadata["source"] = "YouTube via yt-dlp"
            save(ROOT / "source/course_metadata.json", metadata)
            save(ROOT / "source/chapters.json", info.get("chapters") or [])
            (ROOT / "source/description.txt").write_text(info.get("description") or "", encoding="utf-8")
            report["metadata"] = {"status": "retrieved", "chapter_count": len(info.get("chapters") or [])}
        except Exception as error:
            report["metadata"] = {"status": "failed", "error_type": type(error).__name__, "error": str(error)}
    if args.only in ("transcript", "both"):
        try:
            with TimedSession() as session:
                api = YouTubeTranscriptApi(http_client=session)
                tracks = api.list(VIDEO_ID)
                save(ROOT / "source/transcript/available_tracks.json", [
                    {"language": t.language, "language_code": t.language_code,
                     "is_generated": t.is_generated} for t in tracks
                ])
                transcript = tracks.find_transcript(["en", "en-US", "en-GB"]).fetch()
            save(ROOT / "source/transcript/en.json", {
                "video_id": VIDEO_ID, "language": transcript.language,
                "language_code": transcript.language_code,
                "is_generated": transcript.is_generated,
                "segments": transcript.to_raw_data(),
            })
            report["transcript"] = {"status": "retrieved", "segment_count": len(transcript)}
        except Exception as error:
            report["transcript"] = {"status": "failed", "error_type": type(error).__name__, "error": str(error)}
    save(ROOT / "source" / f"extraction_report_{args.only}.json", report)
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return int(any(isinstance(v, dict) and v.get("status") == "failed" for v in report.values()))


if __name__ == "__main__":
    raise SystemExit(main())
