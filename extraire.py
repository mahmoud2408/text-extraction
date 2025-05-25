import os
import sys
import re
import codecs
from collections import defaultdict

if len(sys.argv) != 2:
    print("erreur trop d'argument passez un et un seul argument : le chemin du dossier VIDAL")
    sys.exit(1)

dir_path = sys.argv[1]

if not os.path.isdir(dir_path):
    print(f"Erreur : le dossier {dir_path} n'existe pas.")
    sys.exit(1)

substances = defaultdict(list)

for filename in sorted(os.listdir(dir_path)):
    if filename.endswith(".htm"):
        filepath = os.path.join(dir_path, filename)
        with codecs.open(filepath, 'r', 'utf-8') as file:
            content = file.read()

            pattern = r'<a href="Substance/[^"]+">([^<]+)</a>'
            matches = re.findall(pattern, content)
            for match in matches:
                first_letter = match[0].upper()
                substances[first_letter].append(match)

with codecs.open('subst.dic', 'w', 'utf-16-le') as dic_file:
    dic_file.write('\ufeff')  
    for letter in sorted(substances):
        for substance in sorted(substances[letter]): 
            dic_file.write(f"{substance},.N+subst\n")


letter_counts = {letter: len(substances[letter]) for letter in substances}
total_count = sum(letter_counts.values())

 
with open('infos1.txt', 'w', encoding='utf-8') as infos_file:
    for letter in sorted(letter_counts):
        infos_file.write(f"{letter}: {letter_counts[letter]}\n")
    infos_file.write(f"Total: {total_count}\n")

print("maintenant vérifiez les fichiers infos1.txt et subst.dict")

#Bakalem Mahmoud Fares _ Bait Farouk