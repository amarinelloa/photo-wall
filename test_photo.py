# Test for Photo_info.py. Run it with: .venv/bin/python -m pytest -v
# pytest runs every function whose name starts with "test_".

from pathlib import Path

import pytest

import Photo_info

# The photo we test with. It is next to this file, in the "photos" folder.
test_photo = Path(__file__).parent / "photos" / "_DSC7310.jpg"


# skipif: if the photo is missing, pytest skips the test instead of failing.
@pytest.mark.skipif(not test_photo.exists(), reason="photo _DSC7310.jpg is missing")
def test_sony_photo():
    # Read the EXIF and make a Photo, like Html_generator.py does.
    photo = Photo_info.Photo(test_photo.name, Photo_info.read_exif(test_photo))

    # "assert" checks that something is true. If not, the test fails.
    camera = photo.camera()
    assert "SONY" in camera
    assert "ILCE-7M2" in camera

    settings = photo.settings()
    parts = settings.split(" · ")

    iso = parts[0]
    aperture = parts[1]
    focal_length = parts[2]
    shutter_speed = parts[3]

    assert "40 mm" == focal_length
    assert "f/4.5" == aperture
    assert "1/1000 s" == shutter_speed
    assert "ISO 100" == iso

