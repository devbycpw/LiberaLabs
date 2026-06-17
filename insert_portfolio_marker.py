import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# Replace the entire case-studies marquee with the marker
pattern = r'<div class="marquee-container relative space-y-6 flex flex-col items-center">.*?</div>\s*</section>'

new_section = """<!-- PORTFOLIO_GRID_START -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6" id="portfolio-grid">
          <div class="col-span-full text-center text-on-surface-variant py-12 border border-dashed border-white/10 rounded-3xl">Belum ada foto. Taruh foto di folder "portfolio" lalu jalankan "python3 sync_portfolio.py" di terminal.</div>
        </div>
        <!-- PORTFOLIO_GRID_END -->
      </div>
    </section>"""

content = re.sub(pattern, new_section, content, flags=re.DOTALL)

with open("/Users/rys/LiberaLabs/index.html", "w") as f:
    f.write(content)
print("Inserted portfolio markers successfully.")
