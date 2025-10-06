"""Recherche de mots de la langue française"""
#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires
def suppr_car(chaine):
    """Supprime les espaces."""
    mapping = str.maketrans({" ":"", "\n":"", "\t":""})
    return chaine.translate(mapping)

def read_data(filename):
    """Renvoie les lignes du ficher filename"""
    with open(filename, 'r', newline="", encoding="utf-8") as f:
        mots = f.readlines()
        l = []
        for x in mots:
            l.append(suppr_car(x))  # '\n' est considéré comme un seul caractère
    return l

def ensemble_mots(filename):
    """retourne les mots contenus dans filename"""
    return set(read_data(filename))

def mots_de_n_lettres(mots, n):
    """retourne le sous ensemble des mots de n lettres"""
    l = set()
    for x in mots:
        if len(x) == n:
            l.add(x)
    return l

def mots_avec(mots, s):
    """retourne le sous ensemble des mots incluant la lettre l"""
    l = set()
    for x in mots:
        if s in x:
            l.add(x)
    return l

def cherche1(mots, start, stop, n):
    """retourne le sous ensemble des mots de n lettres commençant par start et finissant par stop"""
    l = set()
    for x in mots_de_n_lettres(mots,n):
        if x[:len(start)] == start and x[len(x)-len(stop):len(x)] == stop:
            l.add(x)
    return l

def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """effectue une recherche complexe dans un ensemble de mots"""
    l = set()
    # normaliser les paramètres qui peuvent être des chaînes ou des itérables
    def _to_list(x):
        if x is None:
            return []
        if isinstance(x, str):
            return [x] if x != '' else []
        try:
            return list(x)
        except Exception:
            return [x]

    starts = _to_list(lstart)
    if len(starts) == 0:
        return set()
    mids = _to_list(lmid)
    if len(mids) == 0:
        return set()
    stops = _to_list(lstop)
    if len(stops) == 0:
        return set()

    # s'assurer que les bornes sont des entiers et que nmin <= nmax
    if nmin is None:
        nmin = 0
    if nmax is None:
        nmax = float('inf')

    for mot in mots:
        n = len(mot)
        if n < nmin or n > nmax:
            continue
        # test du préfixe (si fourni)
        if starts:
            if not any(mot.startswith(p) for p in starts):
                continue
        # test du suffixe (si fourni)
        if stops:
            if not any(mot.endswith(s) for s in stops):
                continue
        # test de la sous-chaîne intermédiaire (si fourni)
        if mids:
            ok_mid = False
            for m in mids:
                if m == '':
                    continue
                # on veut que m apparaisse quelque part dans le mot;
                # on considère ici que la sous-chaîne doit être strictement à l'intérieur
                if m in mot and not mot.startswith(m) and not mot.endswith(m):
                    ok_mid = True
                    break
            if not ok_mid:
                continue
        l.add(mot)
    return l

def main():
    """Fait des appels de test"""
    pass
    mots = read_data(FILENAME)
    ens = ensemble_mots(FILENAME)
    # print( [ mot for mot in ["chronophage", "procrastinateur",
    # "dangerosité", "gratifiant"] if mot in ens ] )
    # m17 = mots_de_n_lettres(ens, 17)
    # print(len(m17))
    # print( random.sample(list(m17), 10) )
    # mk = mots_avec(ens, 'k')
    # print(len(mk))
    # print( random.sample(list(mk), 5) )
    # moo = mots_avec(ens, 'oo')
    # print(len(moo))
    # print( random.sample(list(moo), 5) )
    # mz14 = cherche1(ens, 'z', '', 14)
    # print(mz14)
    # m21z = cherche1(ens, '', 'z', 18)
    # print(m21z)
    # m_z = cherche1(mots, 'z', 'z', 7)
    # print(m_z)
    # mab17ez = mots_avec(cherche1(ens, 'sur', 'ons', 17), 'x')
    # print(mab17ez)
    # mab17ez = cherche2(mots, 'a', 'b', 'z', 16, 16)
    # print(mab17ez)



if __name__ == "__main__":
    main()

# def main():
#     mots = liste_mots(FILENAME)

#     print( [ mots[i] for i in [24499, 28281, 57305, 118091, 199316, 223435, 336455] ])
#     # ['bachi-bouzouks', 'bayadères', 'coloquintes', 'ectoplasmes',
# 'macchabées', 'oryctéropes', 'zouaves']

#     print([ mot for mot in ["chronophage", "procrastinateur",
# "dangerosité", "gratifiant"] if mot in mots ])
#     # ['dangerosité', 'gratifiant']

#     m7 = mots_de_n_lettres(mots, 7)
#     print(len(m7))
#     # # 27945 mots de 7 lettres
#     print( random.sample(list(m7), 5))

#     mk = mots_avec(mots, 'k')
#     print(len(mk))
#     # # 1621 mots contenant un k
#     print( random.sample(list(mk), 5))

#     m7k = m7 & mk
#     print(len(m7k))
#     # 180 mots de 7 lettres contenant un k

#     mw = mots_avec(mots, 'w')
#     mkw = mk & mw
#     print(len(mkw))
#     # 32 mots contenant un k ET un w

#     mz = mots_avec(mots, 'z')
#     print(len(mz))
#     # 35177 mots contenant un z

#     m_z = { mot for mot in mz if mot.startswith('z')}
#     print(len(m_z))
#     # 796 mots commençant par z

#     mz_ = { mot for mot in mz if mot.endswith('z')}
#     print(len(mz_))
#     # 33118 mots terminant par z

#     mznt = mz - m_z - mz_
#     print(len(mznt))
#     # print()
#     # # 1330 mots avec z en position non terminale

#     print(m_z & mz_)

#     print(mznt&mk)

#     m_k = { mot for mot in mk if mot.startswith('k')}
#     print(len(m_k))
#     # 491 mots commençant par k

#     mk_ = { mot for mot in mk if mot.endswith('k')}
#     print(len(mk_))
#     # 84 mots terminant par k

#     mknt = mk - m_k - mk_
#     print(len(mknt))
#     # print()
#     # 1052 mots avec k en position non terminale

#     print(mknt&mz)


# if __name__ == "__main__":
#     main()
