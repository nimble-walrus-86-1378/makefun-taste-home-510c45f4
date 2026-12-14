import os
text = "Tomato egg stir-fry: salt the tomatoes first, cook them until they surrender into sauce, then fold in barely-set eggs off the heat—sweet, silky, and exactly like home."
print(text)
os.makedirs('/output', exist_ok=True)
open('/output/entry.txt', 'w').write(text)
