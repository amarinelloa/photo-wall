# This module finds photos and reads their camera information (EXIF).
# EXIF is extra data the camera saves inside each .jpg file.

# Path helps us work with files and folders.
from pathlib import Path

# Pillow is the library that opens photos and reads EXIF.
# Image opens a photo. ExifTags turns tag numbers into names.
from PIL import ExifTags, Image


def find_photos(folder):
    """Return a sorted list of the paths of all .jpg and .JPG files in a folder."""
    folder = Path(folder)

    # Stop with a clear message if the folder does not exist.
    if not folder.is_dir():
        raise FileNotFoundError(f"The folder does not exist: {folder}")

    # Start with an empty list, then add each photo we find.
    photos = []
    for file in sorted(folder.iterdir()):
        # lower() changes ".JPG" to ".jpg", so we accept both.
        if file.suffix.lower() == ".jpg":
            photos.append(file)

    # Stop with a clear message if there are no photos.
    if not photos:
        raise ValueError(f"No .jpg photos in the folder: {folder}")

    return photos


def read_exif(path):
    """Open a photo and return its EXIF as a dictionary {tag name: value}."""
    # "with" closes the photo file again when we are done.
    with Image.open(path) as image:
        exif = image.getexif()

        # The EXIF has two parts:
        # - the main part, with the brand (Make) and model (Model)
        # - the "Exif" part, with the date and the camera settings
        tags = dict(exif)
        tags.update(exif.get_ifd(ExifTags.IFD.Exif))

    # If the photo has no EXIF at all, we say so with an error.
    if not tags:
        raise ValueError("no EXIF data")

    # The tags have numbers (for example 271). TAGS turns them into names ("Make").
    named_tags = {}
    for number, value in tags.items():
        name = ExifTags.TAGS.get(number, number)
        named_tags[name] = value
    return named_tags


class Photo:
    """One photo: its name and its EXIF information."""

    def __init__(self, name, exif):
        self.name = name
        self.exif = exif

    def _get(self, tag):
        """Return the value of one EXIF tag, or "unknown" if it is missing."""
        return self.exif.get(tag, "unknown")

    def date(self):
        """Return the date the photo was taken, for example "2026-09-28 14:46"."""
        value = self._get("DateTimeOriginal")
        if value == "unknown":
            return value
        # The camera writes "2026:09:28 14:46:13".
        # split(" ") gives the day part and the time part.
        day, time = value.split(" ")
        # In the day part we change ":" to "-", and from the time we keep hours:minutes.
        return day.replace(":", "-") + " " + time[:5]

    def camera(self):
        """Return the brand and model, for example "SONY ILCE-7M2"."""
        # str() makes sure we have text. strip() removes spaces at the start and end.
        brand = str(self._get("Make")).strip()
        model = str(self._get("Model")).strip()
        return f"{brand} {model}"

    def settings(self):
        """Return ISO, aperture, focal length and shutter speed in one line."""
        # ISO: some cameras save one number, others a list of numbers.
        iso = self._get("ISOSpeedRatings")
        if isinstance(iso, tuple):
            iso = iso[0]

        # Aperture, for example f/4.5. ":g" writes 4.5 as "4.5" and 4.0 as "4".
        aperture = self._get("FNumber")
        if aperture != "unknown":
            aperture = f"{float(aperture):g}"

        # Focal length, for example 40 mm.
        focal = self._get("FocalLength")
        if focal != "unknown":
            focal = f"{float(focal):g}"

        # Shutter speed: the camera saves seconds, for example 0.001.
        # Below 1 second we write it as a fraction, for example 1/1000.
        shutter = self._get("ExposureTime")
        if shutter != "unknown":
            seconds = float(shutter)
            if seconds < 1:
                shutter = f"1/{round(1 / seconds)}"
            else:
                shutter = f"{seconds:g}"

        return f"ISO {iso} · f/{aperture} · {focal} mm · {shutter} s"
