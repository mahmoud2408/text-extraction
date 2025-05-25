import os
from os import path

Unitex_path=".\\UnitexToolLogger" 
if path.exists("corpus-medical_snt"):
    os.system("rd /s corpus-medical_snt") 
os.mkdir("corpus-medical_snt")
os.system(f"{Unitex_path} Normalize corpus-medical.txt -r Norm.txt")
os.system(f"{Unitex_path} Tokenize corpus-medical.txt -a Alphabet.txt")
os.system(f"{Unitex_path} Compress subst.dic -o subst.bin")
os.system(f"{Unitex_path} Dico -t corpus-medical.snt -a Alphabet.txt subst.bin") 
os.system(f"{Unitex_path} Grf2Fst2 posologie.grf")
os.system(f"{Unitex_path} Locate -t corpus-medical.snt posologie.fst2 -a Alphabet.txt -L -I --all") 
os.system(f"{Unitex_path} Concord corpus-medical_snt/concord.ind -f \"Courrier new\" -s 12 -l 40 -r 55")

#Bakalem Mahmoud Fares _ Bait Farouk