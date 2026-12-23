# Video reverse-engineering file — verification + simulation tests 2026-12-23
All 17 tools in Saleem's file were already registered in video-reverse-engineering; none added/duplicated.
GitHub API verified 2026-12-23 (stars/license/pushed_at): yt-dlp 217703 Unlicense, rea-video 21269 Apache-2.0, youtube-transcript-api 8749 MIT, faster-whisper 27732 MIT, whisper.cpp 56395 MIT, whisperX 27086 BSD-2, silero-vad 10964 MIT, FFmpeg 70224 NOASSERTION(build-dependent), PySceneDetect 5874 BSD-3, TransNetV2 1100 MIT **stale pushed 2023-12-04**, imagehash 3900 BSD-2, librosa 10367 ISC, pyloudnorm 804 MIT pushed 2026-01-04, tesseract 78054 Apache-2.0, RapidOCR 8899 Apache-2.0, morluto/rea 508420 MIT (stars treated weak signal).
Isolated CPU tests (benchmarks/vre-test, synthetic 5.5s tone/silence + Arabic/English OCR image):
- silero-vad ONNX: 0.52s, RSS 62MB -> TESTED 80 (sine != speech caveat)
- librosa 1.0.1: 13.0s incl import, RSS 262MB, beat.tempo API moved -> TESTED 74
- faster-whisper 1.2.1 tiny int8: file path broken with PyAV 19.1, numpy workaround, 45.7s/5.5s shared CPU, RSS 280MB -> TESTED 72
- RapidOCR default: Arabic garbled unreadable, 11.3s, RSS 628MB -> stays EXPERIMENTAL, demoted; Tesseract (Arabic model) remains OCR primary untested (no binary here)
Structural learning only, platform terms/law, no copying protected content.
