"""Optional text-layer checks. Also visually inspect the category order in Fig. 8a."""
import subprocess,sys
s=' '.join(subprocess.check_output(['pdftotext','-layout',sys.argv[1],'-'],stderr=subprocess.DEVNULL).decode().split())
for phrase in ['2,399 requirements with tests','Reported done Flagged open Not mentioned','Tests fail n = 922','28% 35% 37%','Tests pass n = 1,477','39% 34% 27%','255 of 826','Figure 8 Follow-through and reporting in Claude-Opus-5.5','153 threads receive no follow-up']:
    assert phrase in s,phrase
print('Figure 8 and thread counts present')
