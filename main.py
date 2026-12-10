# My mom's most repeated line - the classic Indonesian mom bath check
# with her "superpower" of smelling body odor from across the house.
# Authentic, specific to bath time, unique to Indonesian moms, funny from truth.

LINE = "Nak, sudah mandi? Jangan bohong bilang sudah, aku bisa cium bau badan kamu dari ruang tamu, lho!"

import os
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(LINE)
