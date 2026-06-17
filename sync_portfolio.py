import os
import glob
import re

PORTFOLIO_DIR = "portfolio"
HTML_FILE = "index.html"

# Ensure the portfolio directory exists
if not os.path.exists(PORTFOLIO_DIR):
    os.makedirs(PORTFOLIO_DIR)

# Get all images in the portfolio directory
image_extensions = ('*.png', '*.jpg', '*.jpeg', '*.gif', '*.webp')
images = []
for ext in image_extensions:
    images.extend(glob.glob(os.path.join(PORTFOLIO_DIR, ext)))
images.extend(glob.glob(os.path.join(PORTFOLIO_DIR, ext.upper())))

images.sort()

# Generate HTML for the portfolio grid
grid_html = '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="portfolio-grid">\n'

if not images:
    grid_html += '          <div class="col-span-full text-center text-on-surface-variant py-12 border border-dashed border-white/10 rounded-3xl">Belum ada foto. Taruh foto di folder "portfolio" lalu jalankan script ini.</div>\n'
else:
    for i, img_path in enumerate(images):
        img_filename = os.path.basename(img_path)
        # We assume the images are served from the same directory structure
        web_path = f"portfolio/{img_filename}"
        
        delay = i * 0.1
        grid_html += f'''          <div class="glass-card rounded-3xl overflow-hidden group cursor-pointer reveal-up relative" style="transition-delay: {delay}s">
            <div class="relative aspect-video overflow-hidden">
              <img src="{web_path}" alt="Portfolio Image {i+1}" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
              <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
            </div>
          </div>\n'''

grid_html += '        </div>'

# Read HTML
with open(HTML_FILE, "r") as f:
    content = f.read()

# Try to find the existing portfolio grid and replace it
# We need a marker in the HTML. 
# Let's check if the section exists, if not we can't replace it blindly without markers.
# We will use HTML comments as markers.

marker_start = "<!-- PORTFOLIO_GRID_START -->"
marker_end = "<!-- PORTFOLIO_GRID_END -->"

pattern = re.compile(f"{marker_start}.*?{marker_end}", re.DOTALL)

new_section = f"{marker_start}\n        {grid_html}\n        {marker_end}"

if pattern.search(content):
    content = pattern.sub(new_section, content)
    print(f"Berhasil mengupdate {HTML_FILE} dengan {len(images)} foto portfolio!")
else:
    print(f"Error: Penanda {marker_start} tidak ditemukan di {HTML_FILE}.")
    print("Harap pastikan section Portfolio sudah terpasang di HTML.")

# Save HTML
with open(HTML_FILE, "w") as f:
    f.write(content)
