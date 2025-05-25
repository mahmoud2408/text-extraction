import re
import sys
import os
from codecs import open


def updateNames(file_tmp, file_org):
    try:
        os.rename(file_org, 'old__' + file_org)
        os.rename(file_tmp, file_org)
        os.remove('old__' + file_org)
    except Exception as e:
        print(e)
        raise


def encoder_UCS2_LE_BOM(file_name, mode, bom_included=True):
    file = open(file_name, mode, encoding='utf-16-le')
    if mode == 'w' and bom_included:
        file.write(u'\ufeff')
    elif mode == 'r':
        file.read(2)  
    return file


def normalize(text):
    return text.lower().replace(u'é', 'e') + text


def trier():
    dic = encoder_UCS2_LE_BOM('subst.dic', 'r')
    Temp = encoder_UCS2_LE_BOM('Temp.dic', 'w')
    sort_dic = {normalize(line): line for line in dic.readlines()}
    for line_key in sorted(sort_dic.keys()):
        Temp.write(sort_dic[line_key])
    dic.close()
    Temp.close()
    updateNames('Temp.dic', 'subst.dic')


def eliminer_doubles():
    dic = encoder_UCS2_LE_BOM('subst.dic', 'r')
    Temp = encoder_UCS2_LE_BOM('Temp.dic', 'w')

    result = dic.readlines()
    final_res = {line.lower(): line for line in result}.values()

    for line in final_res:
        Temp.write(line)
    dic.close()
    Temp.close()
    updateNames('Temp.dic', 'subst.dic')


subst = open("subst.dic", 'r', encoding="utf-16-le")
subst_lines = subst.readlines()
subst.close()

if len(sys.argv) < 2:
    print(" erreur 0 argument passer un argument")
    exit()
else:
    corpus_medical = open(sys.argv[1], 'r', encoding='utf-8').read()
    dic_init = encoder_UCS2_LE_BOM('subst.dic', 'a')
    dic_enri = encoder_UCS2_LE_BOM('subst_corpus.dic', 'w')
    code = r'(?:([A-Za-z][\w-]{5,}))\s*(?:[0-9]+\s*(?:mg|ml|cp|g|flac|gramme|gamma|kg|mn|½|µg).+\b|[0-9]+/j\b)'
    subst_extracted = re.findall(code, corpus_medical, re.I)
    comp = 0
    for ss in subst_extracted:
        dic_init.write(ss.lower() + ',.N+subst\n')
        dic_enri.write(ss.lower() + ',.N+subst\n')
        comp += 1
    dic_init.close()
    dic_enri.close()

    eliminer_doubles()
    trier()

sortie = open("subst_corpus.dic", 'r', encoding="utf--16-le")
lis = sortie.readlines()
affec = 1
for j in lis:
    print(str(affec) + "- " + j.split(',')[0])
    affec = affec + 1
sortie.close()

affec = 1
comp = 0
infos2 = open("infos2.txt", 'w', encoding="utf-8")
sortie = open("subst_corpus.dic", 'r', encoding="utf--16-le")
lis = sortie.readlines()
for i in list(set(lis)):
    affec = affec + 1
lettre = 'a'
while ord(lettre) <= ord('z'):
    for j in list(set(lis)):
        if j.startswith(lettre):
            comp = comp + 1
    infos2.write("le nombre des mediacaments avec la lettre " + str(lettre) + " est: " + str(comp) + "\n")
    lettre = chr(ord(lettre) + 1)
infos2.write("le nombre des mediacaments total est: " + str(affec - 1) + "\n")
sortie.close()
infos2.close()

affec = 1
comp = 0
out = open("subst_corpus.dic", 'r', encoding="utf--16-le")
inf = out.readlines()
out.close()

chaine = []
for a in list(set(inf)):
    if a in list(set(subst_lines)):
        x = 0
    else:
        chaine.append(a)
infos3 = open("info3.txt", 'w', encoding="utf-8")
lettre = 'a'
while ord(lettre) <= ord('z'):
    for j in list(set(chaine)):
        if j.startswith(lettre):
            comp = comp + 1
            affec = affec + 1
    infos3.write("le nombre des mediacaments avec la lettre " + str(lettre) + " est: " + str(comp) + "\n")
    lettre = chr(ord(lettre) + 1)
infos3.write("le nombre des mediacaments total est: " + str(affec - 1) + "\n")
infos3.close()

#Bakalem Mahmoud Fares _ Bait Farouk