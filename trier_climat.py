import pandas as pd
import io

fichier_source = 'Actuel.csv'
fichier_destination = 'Actuel_trie.csv'

print("Début du traitement...")

try:
    lignes_data = []
    header = None

    with open(fichier_source, 'r', encoding='utf-8') as f:
        for ligne in f:
            ligne = ligne.strip()
            if ligne.startswith('"') and ligne.endswith('"'):
                ligne = ligne[1:-1]
            
            if ligne.startswith('# Point;'):
                header = [h.strip() for h in ligne.replace('# ', '').split(';') if h.strip()]
            elif not ligne.startswith('#') and ligne:
                if ligne.endswith(';'):
                    ligne = ligne[:-1]
                lignes_data.append(ligne)


    df = pd.read_csv(io.StringIO('\n'.join(lignes_data)), sep=';', names=header, header=None)

    
    df_trie = df.sort_values(by=['Point', 'Annee'], ascending=[True, True])

    df_trie.to_csv(fichier_destination, index=False, sep=';', encoding='utf-8')
    
    print(f"Succès ! Le fichier trié est disponible ici : {fichier_destination}")

except Exception as e:
    print(f"Une erreur est survenue : {e}")