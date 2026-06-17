import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

tech_stack_start_pattern = r'<section[^>]*id="tech-stack"[^>]*>'
tech_stack_match = re.search(tech_stack_start_pattern, content)

if tech_stack_match:
    start_idx = tech_stack_match.start()
    end_idx = content.find('</section>', start_idx) + 10

    # Define the items
    row1_items = """
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <img alt="Node.js" class="w-6 h-6 object-contain" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDD0AnVs9LFhjxGvDWwdSaiTkaD3MKPyevez6fSwKYdLV0YSXFFiwSq48BDQ01x5hF24t2DAIyGRNOBvf8DNJK5BNhCEXN7m3yAdPZFDYGvyMkKxDc9GxQeF88fTiqeLeeItRwvDQ1DdTfFS45YsyG0qaMJns2ttel6h7YyUpI4VkdbfKiWTVJu6dpWnzmro2io-ngOFp18RX8EMZNPjjnhAmBqkfcGssTlq2TmsCSibWE8hImmbaiHYCZe1z1lHO8F6TBDrsM_7Sg" />
              <span class="font-bold text-sm text-white">Node.js</span>
            </div>
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <img alt="Laravel" class="w-6 h-6 object-contain" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAn2GqhY0O9dsBb5HVo-Va0LgHyJ9cBcTPuHkT_L768MGVoXsFngJDSEuwvoqWB-fEjNDCflLXjhLKZW59oyuT8uDssqxPR7XSzUi0usjIgiNvVCUPC1Dz5PLkWVDYjmxKu8u-RPjqMK7K7ZhaHyWExpjp725VchSnqbbxA41BpdjPjnjM6jD4JLSvshsVQt4-5RX25PUECB_8nYX54JWdW_facncpU5dllWUq2p4dOnPCn4P_9dyjZncPaL6MqA2-qLYS7-gcYFlw" />
              <span class="font-bold text-sm text-white">Laravel</span>
            </div>
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <span class="material-symbols-outlined text-primary" data-icon="database">database</span>
              <span class="font-bold text-sm text-white">PostgreSQL</span>
            </div>
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <span class="material-symbols-outlined text-primary" data-icon="cloud">cloud</span>
              <span class="font-bold text-sm text-white">AWS</span>
            </div>
"""

    row2_items = """
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <span class="material-symbols-outlined text-primary" data-icon="web">web</span>
              <span class="font-bold text-sm text-white">Next.js</span>
            </div>
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <span class="material-symbols-outlined text-primary" data-icon="smartphone">smartphone</span>
              <span class="font-bold text-sm text-white">React Native</span>
            </div>
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <span class="material-symbols-outlined text-primary" data-icon="css">css</span>
              <span class="font-bold text-sm text-white">Tailwind CSS</span>
            </div>
            <div class="tech-pill flex items-center space-x-3 px-8 py-4 rounded-full">
              <span class="material-symbols-outlined text-primary" data-icon="smart_toy">smart_toy</span>
              <span class="font-bold text-sm text-white">AI Automation</span>
            </div>
"""
    # 4 repetitions for left half, 4 for right half = 8 total repetitions to ensure it's huge
    full_row1 = row1_items * 8
    full_row2 = row2_items * 8

    new_tech_stack = f"""    <section class="py-section-padding px-gutter overflow-hidden bg-black" id="tech-stack">
      <div class="marquee-container relative space-y-8 flex flex-col items-center">
        <!-- Row 1: Backend/DevOps (Moves LEFT) -->
        <div class="w-full relative overflow-hidden mask-fade-edges py-2">
          <div class="flex animate-marquee-left space-x-6 w-max items-center">
{full_row1}          </div>
        </div>
        <!-- Row 2: Frontend/Tools (Moves RIGHT) -->
        <div class="w-full relative overflow-hidden mask-fade-edges py-2">
          <div class="flex animate-marquee-right space-x-6 w-max items-center">
{full_row2}          </div>
        </div>
      </div>
    </section>"""

    new_content = content[:start_idx] + new_tech_stack + content[end_idx:]

    with open("/Users/rys/LiberaLabs/index.html", "w") as f:
        f.write(new_content)
    print("Fixed tech stack marquee.")
else:
    print("Could not find tech stack section.")
