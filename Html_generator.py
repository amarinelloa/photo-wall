# This program finds the photos in the "photos" folder
# and creates a web page (Photos.html) that shows them.

# escape and quote make file names safe to use in a web page.
from html import escape
# Path helps us work with files and folders.
from pathlib import Path
from urllib.parse import quote

# Pillow gives this error when a file is broken or is not a real photo.
from PIL import UnidentifiedImageError

# Our own module: finds the photos and reads their camera information.
import Photo_info

# The folder where this program is saved.
project_folder = Path(__file__).parent

# The folder with the photos.
photos_folder = project_folder / "photos"

# Step 1: find the photos (.jpg and .JPG) with our Photo_info module.
photos = Photo_info.find_photos(photos_folder)

# Step 2: for each photo, make the photo and the information lines under it.
# <figure> holds one photo, <figcaption> holds the text under it.
# "src" is where the photo is. "alt" is the text shown if it cannot load.
# quote() makes the file name safe for a link (for example, spaces).
# escape() makes text safe to put in the page.
image_tags = ""
for photo in photos:
    # Read the camera information. If it is broken or missing,
    # print a message, show "unknown" and go on with the next photo.
    try:
        info = Photo_info.Photo(photo.name, Photo_info.read_exif(photo))
        date = info.date()
        camera = info.camera()
        settings = info.settings()
    except (UnidentifiedImageError, ValueError) as error:
        print(f"Could not read EXIF of {photo.name}: {error}")
        date = camera = settings = "unknown"

    image_tags += "    <figure>\n"
    image_tags += f'      <img src="photos/{quote(photo.name)}" alt="{escape(photo.name)}">\n'
    image_tags += "      <figcaption>\n"
    # One line (<div>) for each piece of information, in this order.
    for line in [photo.name, date, camera, settings]:
        image_tags += f"        <div>{escape(line)}</div>\n"
    image_tags += "      </figcaption>\n"
    image_tags += "    </figure>\n"

# Step 3: make the full page.
# The <style> part puts the photos in two columns of the same width.
# In CSS we write {{ and }} because { and } have a special meaning in an f-string.
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Photo Wall</title>
  <!-- The Ubuntu font, loaded from Google Fonts (needs internet). -->
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Ubuntu&display=swap">
  <style>
    body {{ margin: 16px; }}
    .wall {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
    .wall figure {{ margin: 0; }}
    .wall img {{ width: 100%; height: auto; }}
    /* The text under each photo: centered, in Ubuntu (or sans-serif without internet). */
    .wall figcaption {{ text-align: center; font-family: 'Ubuntu', sans-serif; }}
  </style>
</head>
<body>
  <div class="wall">
{image_tags}  </div>
</body>
</html>
"""

# Step 4: save the page next to this program and print the number of photos.
page_file = project_folder / "Photos.html"
page_file.write_text(page, encoding="utf-8")
print(f"{len(photos)} photos")
