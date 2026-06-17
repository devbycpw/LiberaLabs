import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

new_glows = """    <!-- Ambient Background Gradients for Glassmorphism -->
    <div class="fixed inset-0 w-full h-full overflow-hidden z-[-1] pointer-events-none">
      <!-- Subtle Grid Overlay -->
      <div class="absolute inset-0 bg-[linear-gradient(to_right,#8080800a_1px,transparent_1px),linear-gradient(to_bottom,#8080800a_1px,transparent_1px)] bg-[size:40px_40px]"></div>
      <!-- Glowing Orbs (Subtle) -->
      <div class="absolute top-[-10%] left-[-10%] w-[50vw] h-[50vw] rounded-full bg-primary/10 blur-[140px]"></div>
      <div class="absolute top-[30%] right-[-10%] w-[40vw] h-[60vw] rounded-full bg-indigo-600/10 blur-[140px]"></div>
      <div class="absolute bottom-[-10%] left-[10%] w-[50vw] h-[50vw] rounded-full bg-purple-700/10 blur-[140px]"></div>
    </div>"""

# Replace the existing ambient glow section
content = re.sub(
    r'<!-- Ambient Background Gradients for Glassmorphism -->.*?</div>\s*<header',
    new_glows + '\n\n    <header',
    content,
    flags=re.DOTALL
)

with open("/Users/rys/LiberaLabs/index.html", "w") as f:
    f.write(content)
print("Updated ambient glows to be subtle successfully.")
