import unicodedata

def print_line(text=""):
    print(text)

def demander_nom():
    nom = input("Ton nom : ").strip()
    return nom if nom else "Élève mystère"

def pause():
    input("\nAppuie sur Entrée pour continuer...")

def normaliser_texte(text):
    text = text.lower()
    text = ''.join(c for c in unicodedata.normalize('NFD', text)
                   if unicodedata.category(c) != 'Mn')
    text = text.replace(" ", "").replace("-", "").replace(".", "")
    return text

def choisir_salle_par_entrée(salles):
    choix = input("\nDans quelle salle veux-tu aller ? ").strip()
    choix_norm = normaliser_texte(choix)
    for nom_salle in salles.keys():
        if normaliser_texte(nom_salle) == choix_norm:
            return nom_salle
    print("Salle inconnue.")
    return None

def main():
    print_line("🏫 Bienvenue au lycée Sainte Céline !")
    print_line("Ton objectif : récupérer la clé et t’échapper.\n")
    nom = demander_nom()
    print_line(f"Bonne chance, {nom} !\n")

    inventaire = []

    salles = {
        "physique-chimie": "M. ARNULFO",
        "sciences": "Mme DEVAUX",
        "emc": "M. FEVRIER",
        "français": "Mme FIFILS",
        "maths": "Mme FOURNIER",
        "histoire-géo": "Mme MENIS",
        "allemand": "M. OUM",
        "anglais": "Mme RABARIJAONA",
        "gymnase": "M. SCHAUB",
        "informatique": "M. SEREN ROSSO",
        "sortie": "Portail du lycée"
    }

    quetes = {
        "anglais": {"objet_a_prendre":"craie", "objet_demande":None, "prochain_objet":"indice_fevrier", "enigme":None},
        "français": {"objet_a_prendre":None, "objet_demande":"craie", "prochain_objet":"note", "enigme":("Je suis un poète de 16 ans qui adore l'émancipation créatrice", "arthur")},
        "histoire-géo": {"objet_a_prendre":None, "objet_demande":None, "prochain_objet":"document_histoire", "enigme":("Quel roi français est mort à la Révolution en 1793 ?", "louisxvi")},
        "physique-chimie": {"objet_a_prendre":None, "objet_demande":None, "prochain_objet":"bouteille_d_eau", "enigme":("Je suis chaud et lumineux dans le ciel, qui suis-je ?", "soleil")},
        "emc": {"objet_a_prendre":None, "objet_demande":"document_histoire", "prochain_objet":"cle_usb", "enigme":None},
        "informatique": {"objet_a_prendre":None, "objet_demande":"cle_usb", "prochain_objet":"truc_final", "enigme":("Je calcule et exécute des programmes. Qui suis-je ?", "ordinateur")},
        "maths": {"objet_a_prendre":None, "objet_demande":"truc_final", "prochain_objet":"clef_lycee", "enigme":None},
        "sciences": {"objet_a_prendre":"microscope", "objet_demande":None, "prochain_objet":None, "enigme":None},
        "allemand": {"objet_a_prendre":"dictionnaire", "objet_demande":None, "prochain_objet":None, "enigme":None},
        "gymnase": {"objet_a_prendre":"ballon", "objet_demande":None, "prochain_objet":None, "enigme":None},
        "sortie": {"objet_a_prendre":None, "objet_demande":"clef_lycee", "prochain_objet":None, "enigme":None},
    }

    sortie_faite = False

    while not sortie_faite:
        print_line("\nSalles disponibles :")
        for s in salles.keys():
            print_line(f"- {s} ({salles[s]})")
        salle_choisie = choisir_salle_par_entrée(salles)

        if not salle_choisie:
            continue

        prof = salles[salle_choisie]
        print_line(f"\nTu entres dans la salle de {prof} ({salle_choisie}).")
        q = quetes.get(salle_choisie, None)

        if not q:
            print_line("Il n'y a rien à faire ici pour le moment.")
            pause()
            continue

        # Objet à prendre
        if q["objet_a_prendre"]:
            obj = q["objet_a_prendre"]
            if obj in inventaire:
                print_line("Il n'y a plus rien à prendre ici.")
            else:
                print_line(f"Tu trouves {obj} sur le bureau.")
                inventaire.append(obj)
            pause()
            continue

        # Objet à donner au prof
        if q["objet_demande"]:
            obj_demande = q["objet_demande"]
            if obj_demande in inventaire:
                print_line(f"{prof} te demande {obj_demande}. Tu le donnes.")
                inventaire.remove(obj_demande)
                if q["enigme"]:
                    question, reponse = q["enigme"]
                    print_line(f"{prof} te pose une énigme : {question}")
                    rep = input("Ta réponse : ").strip().lower().replace(" ", "").replace("-", "")
                    if reponse in rep:
                        print_line("✅ Bonne réponse !")
                    else:
                        print_line("❌ Mauvaise réponse, mais tu reçois quand même l'objet.")
                nouvel_obj = q["prochain_objet"]
                if nouvel_obj:
                    print_line(f"{prof} te donne {nouvel_obj} !")
                    inventaire.append(nouvel_obj)
                q["objet_demande"] = None
                pause()
                continue
            else:
                print_line(f"{prof} te demande {obj_demande}, tu ne l'as pas encore.")
                pause()
                continue

        # Énigme sans objet à donner
        if q["enigme"]:
            question, reponse = q["enigme"]
            print_line(f"{prof} te pose une énigme : {question}")
            rep = input("Ta réponse : ").strip().lower().replace(" ", "").replace("-", "")
            if reponse in rep:
                print_line("✅ Bonne réponse !")
            else:
                print_line("❌ Mauvaise réponse, mais tu reçois quand même l'objet.")
            nouvel_obj = q["prochain_objet"]
            if nouvel_obj:
                print_line(f"{prof} te donne {nouvel_obj} !")
                inventaire.append(nouvel_obj)
            q["enigme"] = None
            pause()
            continue

        # Salle sortie
        if salle_choisie == "sortie":
            if "clef_lycee" in inventaire:
                print_line("🎉 Tu utilises la clé pour ouvrir le portail et t’échapper du lycée Sainte Céline !")
                sortie_faite = True
                break
            else:
                print_line("Le portail est fermé. Tu as besoin de la clé du lycée.")
                pause()
                continue

        # Sinon, rien à faire ici
        print_line("Il n'y a plus rien pour toi ici ou la salle est fermée.")
        pause()

    print_line("\n🎉 Félicitations ! Tu as terminé le jeu !")
    print_line(f"Objets récupérés pendant le jeu : {', '.join(inventaire)}")

if __name__ == "__main__":
    main()
