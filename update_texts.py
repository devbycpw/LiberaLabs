import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# 1. Company Name & Domain
content = content.replace("Liberal Tech", "Libera Labs")
content = content.replace("liberaltech.id", "liberalabs.id")
content = content.replace("liberaltech", "liberalabs") # just in case
content = content.replace("LiberalTech", "LiberaLabs")

# 2. Email Address
content = content.replace("hello@liberalabs.id", "libera.code@gmail.com") # since we just replaced liberaltech with liberalabs

# 3. Phone Number
content = content.replace("+62 812-3456-7890", "085334887415")

# 4. Instagram Footer Link
old_ig = """            <a
              class="w-10 h-10 rounded-full border border-white/10 flex items-center justify-center hover:bg-white/5 transition-colors"
              href="#"
            >
              <span class="material-symbols-outlined text-sm" data-icon="share"
                >share</span
              >
            </a>"""

new_ig = """            <a
              class="px-4 py-2 rounded-full border border-white/10 flex items-center justify-center hover:bg-white/5 transition-colors space-x-2"
              href="https://instagram.com/libera.labs"
              target="_blank"
            >
              <span class="material-symbols-outlined text-sm">alternate_email</span>
              <span class="font-bold text-sm">libera.labs</span>
            </a>"""

if old_ig in content:
    content = content.replace(old_ig, new_ig)

with open("/Users/rys/LiberaLabs/index.html", "w") as f:
    f.write(content)

print("Updates applied successfully.")
