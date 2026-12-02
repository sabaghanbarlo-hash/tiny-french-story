"""Animated scripts (file name ending in -fx) must be valid Story scripts with a caption, and one must render."""
import glob, os, shutil
import pytest
from tinyfr.autodirect import parse_any
from tinyfr import acting

FILES = sorted(glob.glob("story-bank/*-fx.txt") + glob.glob("lessons/web/*-fx.txt"))


def _load(path):
    script = parse_any(open(path, encoding="utf-8").read())
    acting.check(script)
    return script


@pytest.mark.skipif(not FILES, reason="no animated scripts in the repo right now")
@pytest.mark.parametrize("path", FILES)
def test_animated_script_is_valid(path):
    _load(path)
    if path.startswith("story-bank/"):
        assert os.path.exists(path[:-4] + ".caption"), "missing .caption file"


@pytest.mark.skipif(not FILES or not shutil.which("ffmpeg"), reason="needs an animated script and ffmpeg")
def test_one_animated_script_renders(tmp_path):
    from tinyfr.render import render
    script = _load(FILES[0])
    stem = os.path.splitext(os.path.basename(FILES[0]))[0]      # ends in -fx, so the animation switches on
    render(script, str(tmp_path), stem, True, None, ("story", "vocab"), 1)
    assert os.path.exists(os.path.join(str(tmp_path), stem + ".mp4"))
