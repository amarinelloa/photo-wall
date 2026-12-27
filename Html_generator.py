# This program finds the photos in the "photos" folder
# and creates a web page (Photos.html) that shows them.

# escape and quote make file names safe to use in a web page.
from html import escape
# Path helps us work with files and folders.
from pathlib import Path
from urllib.parse import quote

# The folder where this program is saved.
project_folder = Path(__file__).parent

# The folder with the photos.
photos_folder = project_folder / "photos"

# Step 1: find the photos.
# Start with an empty list, then add each photo we find.
photos = []
for file in sorted(photos_folder.iterdir()):
    # lower() changes ".JPG" to ".jpg", so we accept both.
    if file.suffix.lower() == ".jpg":
        photos.append(file)

# Step 2: make one <img> tag for each photo.
# "src" is where the photo is. "alt" is the text shown if it cannot load.
# quote() makes the file name safe for a link (for example, spaces).
# escape() makes the file name safe as text in the page.
image_tags = ""
for photo in photos:
    image_tags += f'    <img src="photos/{quote(photo.name)}" alt="{escape(photo.name)}">\n'

# Step 3: make the full page.
# The <style> part puts the photos in two columns of the same width.
# In CSS we write {{ and }} because { and } have a special meaning in an f-string.
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Photo Wall</title>
  <style>
    body {{ margin: 16px; }}
    .wall {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
    .wall img {{ width: 100%; height: auto; }}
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
