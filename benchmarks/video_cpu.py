"""Offline CPU checks. Optional input: a trusted local video. Writes only temporary files."""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, features


def check(folder, *args):
    subprocess.run(args, cwd=folder, check=True, timeout=60)


def run(folder, video):
    def call(*args):
        check(folder, *args)

    if video:
        call('ffmpeg', '-v', 'error', '-i', video, '-frames:v', '1', '-vf',
             'scale=540:960', 'source.png')
    else:
        Image.new('RGB', (540, 960), '#15334b').save(folder / 'source.png')
    (folder / 'art.svg').write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="540" height="960">'
        '<circle cx="270" cy="320" r="105" fill="#39e5dd"/></svg>', encoding='utf8')
    call('inkscape', 'art.svg', '--export-filename=overlay.png')
    with Image.open(folder / 'overlay.png') as layer:
        assert layer.size == (540, 960) and layer.mode == 'RGBA'
        assert layer.getpixel((0, 0))[3] == 0 and layer.getpixel((270, 320))[3] == 255
    print('Inkscape OK: transparent overlay')
    call('magick', 'source.png', 'overlay.png', '-composite', 'mix.png')
    call('magick', 'mix.png', '-resize', '270x480', 'phone.png')
    with Image.open(folder / 'phone.png') as im:
        assert im.size == (270, 480) and im.convert('RGB').getpixel((135, 160)) == (57, 229, 221)
    print('ImageMagick OK: composite + phone preview')
    assert features.check('webp')
    with Image.open(folder / 'mix.png') as im:
        rgb = im.convert('RGB')
        for size in (256, 512):
            frame = rgb.copy()
            frame.thumbnail((size, size))
            target = folder / f'{size}.webp'
            frame.save(target, lossless=True)
            with Image.open(target) as copy:
                assert copy.size == (size * 9 // 16, size)
                assert ImageChops.difference(frame, copy.convert('RGB')).getbbox() is None
    print('Pillow OK: both WebP sizes pixel-exact')
    (folder / 'ar.srt').write_text('1\n00:00:00,250 --> 00:00:00,750\nأين تذهب القطرة؟\n', encoding='utf8')
    call('ffmpeg', '-v', 'error', '-framerate', '4', '-loop', '1', '-i', 'mix.png',
         '-vf', "subtitles=ar.srt:force_style='FontName=DejaVu Sans,FontSize=18'",
         '-frames:v', '4', 'test%d.png')
    frames = [Image.open(folder / f'test{i}.png').convert('RGB') for i in range(1, 5)]
    boxes = [ImageChops.difference(frames[0], im).getbbox() for im in frames]
    assert boxes[1] and boxes[1] == boxes[2] and not boxes[3] and boxes[1][1] > 480
    print('libass OK: caption visible only at 0.25 and 0.50 seconds; not a language check')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable validation')
    with tempfile.TemporaryDirectory() as tmp:
        run(Path(tmp), str(Path(sys.argv[1]).resolve(strict=True)) if len(sys.argv) > 1 else None)
