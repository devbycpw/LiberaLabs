import re

with open("/Users/rys/LiberaLabs/index.html", "r") as f:
    content = f.read()

# Define the new workflow section
new_workflow = """    <!-- New Workflow Section: Bagaimana Kami Bekerja -->
    <section class="py-section-padding px-gutter bg-black" id="workflow">
      <div class="max-w-container-max mx-auto">
        <div class="text-center mb-16">
          <span class="text-primary font-bold text-xs uppercase tracking-[0.2em] mb-4 block">Proses Kami</span>
          <h2 class="font-h2 text-h2 md:text-5xl">Bagaimana Kami Bekerja</h2>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 relative group/container mt-20">
          <!-- Animated Connector Line (Desktop) -->
          <div class="hidden lg:block absolute top-[4.5rem] left-8 w-[calc(100%-4rem)] h-[2px] bg-white/5 z-0 overflow-hidden rounded-full">
            <div class="w-full h-full bg-gradient-to-r from-transparent via-primary/50 to-transparent -translate-x-full group-hover/container:animate-[marquee-right_2s_ease-in-out_infinite]"></div>
          </div>

          <!-- Phase 1 -->
          <div class="glass-card relative z-10 p-8 pt-10 rounded-[32px] border border-white/5 overflow-hidden transition-all duration-500 hover:-translate-y-4 hover:shadow-[0_20px_40px_-15px_rgba(147,51,234,0.3)] hover:border-primary/40 group bg-black/40 backdrop-blur-2xl">
            <!-- Giant Background Number -->
            <div class="absolute -right-4 -bottom-6 text-[140px] font-black text-white/[0.02] group-hover:text-primary/[0.08] transition-colors duration-700 pointer-events-none select-none leading-none">1</div>
            
            <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-primary/20 to-primary/0 flex items-center justify-center mb-10 border border-primary/20 group-hover:scale-110 transition-transform duration-500 shadow-[inset_0_0_20px_rgba(147,51,234,0.1)]">
              <span class="material-symbols-outlined text-primary text-3xl" style="font-variation-settings: 'FILL' 1;">forum</span>
            </div>
            
            <div class="flex flex-col relative z-10">
              <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-3">Phase 01</span>
              <h4 class="font-bold text-2xl mb-4 text-white group-hover:text-primary-fixed transition-colors">Discussion</h4>
              <p class="text-on-surface-variant text-sm leading-relaxed">
                Berdiskusi mendalam untuk memahami akar masalah bisnis Anda (Solving Problem).
              </p>
            </div>
          </div>

          <!-- Phase 2 -->
          <div class="glass-card relative z-10 p-8 pt-10 rounded-[32px] border border-white/5 overflow-hidden transition-all duration-500 hover:-translate-y-4 hover:shadow-[0_20px_40px_-15px_rgba(147,51,234,0.3)] hover:border-primary/40 group bg-black/40 backdrop-blur-2xl lg:mt-8">
            <!-- Giant Background Number -->
            <div class="absolute -right-4 -bottom-6 text-[140px] font-black text-white/[0.02] group-hover:text-primary/[0.08] transition-colors duration-700 pointer-events-none select-none leading-none">2</div>
            
            <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-primary/20 to-primary/0 flex items-center justify-center mb-10 border border-primary/20 group-hover:scale-110 transition-transform duration-500 shadow-[inset_0_0_20px_rgba(147,51,234,0.1)]">
              <span class="material-symbols-outlined text-primary text-3xl" style="font-variation-settings: 'FILL' 1;">terminal</span>
            </div>
            
            <div class="flex flex-col relative z-10">
              <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-3">Phase 02</span>
              <h4 class="font-bold text-2xl mb-4 text-white group-hover:text-primary-fixed transition-colors">Developing</h4>
              <p class="text-on-surface-variant text-sm leading-relaxed">
                Proses engineering presisi untuk membangun solusi berbasis Web Development & Mobile Development.
              </p>
            </div>
          </div>

          <!-- Phase 3 -->
          <div class="glass-card relative z-10 p-8 pt-10 rounded-[32px] border border-white/5 overflow-hidden transition-all duration-500 hover:-translate-y-4 hover:shadow-[0_20px_40px_-15px_rgba(147,51,234,0.3)] hover:border-primary/40 group bg-black/40 backdrop-blur-2xl">
            <!-- Giant Background Number -->
            <div class="absolute -right-4 -bottom-6 text-[140px] font-black text-white/[0.02] group-hover:text-primary/[0.08] transition-colors duration-700 pointer-events-none select-none leading-none">3</div>
            
            <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-primary/20 to-primary/0 flex items-center justify-center mb-10 border border-primary/20 group-hover:scale-110 transition-transform duration-500 shadow-[inset_0_0_20px_rgba(147,51,234,0.1)]">
              <span class="material-symbols-outlined text-primary text-3xl" style="font-variation-settings: 'FILL' 1;">package_2</span>
            </div>
            
            <div class="flex flex-col relative z-10">
              <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-3">Phase 03</span>
              <h4 class="font-bold text-2xl mb-4 text-white group-hover:text-primary-fixed transition-colors">Deliver</h4>
              <p class="text-on-surface-variant text-sm leading-relaxed">
                Menyerahkan produk digital yang stabil, siap pakai, dan tepat waktu.
              </p>
            </div>
          </div>

          <!-- Phase 4 -->
          <div class="glass-card relative z-10 p-8 pt-10 rounded-[32px] border border-white/5 overflow-hidden transition-all duration-500 hover:-translate-y-4 hover:shadow-[0_20px_40px_-15px_rgba(147,51,234,0.3)] hover:border-primary/40 group bg-black/40 backdrop-blur-2xl lg:mt-8">
            <!-- Giant Background Number -->
            <div class="absolute -right-4 -bottom-6 text-[140px] font-black text-white/[0.02] group-hover:text-primary/[0.08] transition-colors duration-700 pointer-events-none select-none leading-none">4</div>
            
            <div class="w-16 h-16 rounded-2xl bg-gradient-to-br from-primary/20 to-primary/0 flex items-center justify-center mb-10 border border-primary/20 group-hover:scale-110 transition-transform duration-500 shadow-[inset_0_0_20px_rgba(147,51,234,0.1)]">
              <span class="material-symbols-outlined text-primary text-3xl" style="font-variation-settings: 'FILL' 1;">autorenew</span>
            </div>
            
            <div class="flex flex-col relative z-10">
              <span class="text-primary font-bold text-[10px] uppercase tracking-[0.3em] mb-3">Phase 04</span>
              <h4 class="font-bold text-2xl mb-4 text-white group-hover:text-primary-fixed transition-colors">Repeat</h4>
              <p class="text-on-surface-variant text-sm leading-relaxed">
                Dukungan berkelanjutan, pemeliharaan (maintenance), dan scaling sistem dengan AI Automation.
              </p>
            </div>
          </div>

        </div>
      </div>
    </section>"""

# Find the workflow section
start_pattern = r'<!-- New Workflow Section: Bagaimana Kami Bekerja -->.*?<section class="py-section-padding px-gutter bg-black" id="workflow">'
start_match = re.search(start_pattern, content, re.DOTALL)

if start_match:
    start_idx = start_match.start()
    # Find the end of the section
    end_idx = content.find('</section>', start_idx) + 10
    
    # Replace
    new_content = content[:start_idx] + new_workflow + content[end_idx:]
    
    with open("/Users/rys/LiberaLabs/index.html", "w") as f:
        f.write(new_content)
    print("Replaced successfully.")
else:
    print("Could not find the workflow section.")
