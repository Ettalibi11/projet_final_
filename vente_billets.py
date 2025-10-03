import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, date
import json


#######################################################################
class Couleurs:
    ROUGE = '\033[91m'
    VERT = '\033[92m'
    JAUNE = '\033[93m'
    BLEU = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    BLANC = '\033[97m'
    GRAS = '\033[1m'
    SOULIGNE = '\033[4m'
    FIN = '\033[0m'
##############################classes Evenement + type ################
class Evenement:
      def _init_(self,id_evenement, titre, date, capacite, lieu, places_vendues, type, prix_standard):
          self.id_evenement = id_evenement
          self.titre = titre
          self.date = date
          self.capacite = capacite
          self.lieu = lieu
          self.places_vendues = places_vendues
          self.type = type
          self.prix_standard = prix_standard

      def _str_(self):
          return (f"les informations de cet Evenement :\n"
                  f"id_evenement: {self.id_evenement}\n "
                  f"titre: {self.titre}\n "
                  f"date: {self.date}\n "
                  f"capacite: {self.capacite}\n "
                  f"lieu: {self.lieu}\n "
                  f"places vendues: {self.places_vendues}")

      def calcule_prix(self):
              return float(self.prix_standard) + 0.5 * float(self.prix_standard)

      #cette methode to_dict sert à la sérialisation cad va nous permet de convertir cet objet
      # en dictionnaire  qu'on peut le stocker dans le fichier JSON
      def to_dict(self):
          return {"id_evenement": self.id_evenement,
                  "titre": self.titre,
                  "date": self.date.isoformat() if isinstance(self.date, date) else self.date,
                  "capacite": self.capacite,
                  "lieu": self.lieu,
                  "places_vendues": self.places_vendues,
                  "type": self.type,
                  "prix_standard": self.prix_standard
                  }

      #maintenant on va définir une méthode de classe pour convertir le dictionnaire Evenement dtocke dans le fichier JSON en un objet python pour l'affichage
      @classmethod
      def from_dict(cls, diction): # ici on diction c'est notre dictionnaire dans JSON, cls fait reference à la classe elle meme
          return cls(
              diction["id_evenement"],
              diction["titre"],
              datetime.fromisoformat(diction['date']) if 'T' in diction['date'] else diction['date'],
              diction["capacite"],
              diction["lieu"],
              diction["places_vendues"],
              diction["type"],
              diction["prix_standard"]
          )



class Concert(Evenement):
    def _init_(self, id_evenement, titre, date, capacite, lieu, places_vendues, prix_standard, artiste):
        super()._init_(id_evenement, titre, date, capacite, lieu, places_vendues, "Concert", prix_standard)
        self.artiste = artiste

    def to_dict(self):
        dict_parent = super().to_dict()
        dict_parent["artiste"] = self.artiste
        return dict_parent

    @classmethod
    def from_dict(cls, diction):
        return cls(
            diction["id_evenement"],
            diction["titre"],
            datetime.fromisoformat(diction['date']) if 'T' in diction['date'] else diction['date'],
            diction["capacite"],
            diction["lieu"],
            diction["places_vendues"],
            diction["prix_standard"],
            diction["artiste"]
        )


class Conference(Evenement):
    def _init_(self, id_evenement, titre, date, capacite, lieu, places_vendues, prix_standard, orateur_principal):
        super()._init_(id_evenement, titre, date, capacite, lieu, places_vendues, "Conference", prix_standard)
        self.orateur_principal = orateur_principal

    def to_dict(self):
        dict_parent = super().to_dict()
        dict_parent["orateur_principal"] = self.orateur_principal
        return dict_parent

    @classmethod
    def from_dict(cls, diction):
        return cls(
            diction["id_evenement"],
            diction["titre"],
            datetime.fromisoformat(diction['date']) if 'T' in diction['date'] else diction['date'],
            diction["capacite"],
            diction["lieu"],
            diction["places_vendues"],
            diction["prix_standard"],
            diction["orateur_principal"]
        )


class Acheteur:
      def _init_(self, id_acheteur, nom_acheteur, email_acheteur):
          self.id_acheteur = id_acheteur
          self.nom_acheteur = nom_acheteur
          self.email_acheteur = email_acheteur

      def to_dict(self):
          return {"id_acheteur": self.id_acheteur,
                  "nom_acheteur": self.nom_acheteur,
                  "email_acheteur": self.email_acheteur}

      @classmethod
      def from_dict(cls, acheteur_diction):
          return cls(
                 acheteur_diction["id_acheteur"],
                 acheteur_diction["nom_acheteur"],
                 acheteur_diction["email_acheteur"]
          )


class Billet:
      def _init_(self, type, prix, status=False):
          self.type = type
          self.prix = prix
          self.status =status
      def prix(self):
          if self.type == 'Standard':
              return self.prix

          elif self.type == 'VIP':
              prix_vip=self.prix + 0.5*self.prix
              return self.prix_vip
          else :
              print("Type billet non valide , Choisir un type Valide : \"Standard\" ou \"VIP\" ")


class Vente:
      def _init_(self, id_vente, id_Evenement, id_acheteur, type_billet, quantite, prix_total):
        self.id_vente = id_vente
        self.id_Evenement = id_Evenement
        self.id_acheteur = id_acheteur
        self.type_billet = type_billet
        self.quantite = quantite
        self.prix_total = prix_total

      def _str_(self):
        return (f"Vente : {self.id_vente}\n "
                f"id_Evenement: {self.id_Evenement}\n "
                f"id_acheteur: {self.id_acheteur}\n "
                f"type_billet: {self.type_billet}\n "
                f"quantite: {self.quantite}\n "
                f"prix total: {self.prix_total}"
                )
      def to_dict(self):
        return {"id_vente": self.id_vente,
                "id_Evenement": self.id_Evenement,
                "id_acheteur": self.id_acheteur,
                "type_billet": self.type_billet,
                "quantite": self.quantite,
                "prix_total": self.prix_total
               }
      @classmethod
      def from_dict(cls, vente_diction):
        return cls(
            vente_diction["id_vente"],
            vente_diction["id_Evenement"],
            vente_diction["id_acheteur"],
            vente_diction["type_billet"],
            vente_diction["quantite"],
            vente_diction["prix_total"]
        )


class Billetterie:
         def _init_(self, evenements, acheteurs, ventes):
             self.evenements = evenements
             self.acheteurs = acheteurs
             self.ventes = ventes
             self.fichier_json="bdd.json"

         # Ajouter_evenment permet de sauvegarder cet evenement dans le fichier JSON
         #l'evenement doit etre ajouter par l'admine
         def Ajouter_evenement(self,evenement):
             self.evenements.append(evenement)
             self.sauvegarder()

         #acheteur va  etre enregistré automatiquement par le systeme une fois éfféctuer un achat
         def Enregistrer_achteur(self, acheteur):
            self.acheteurs.append(acheteur)
            print(f"l'acheteur {acheteur.nom_acheteur} de l'email {acheteur.email_acheteur} est ajouté avec succées dans l'historique")
            self.sauvegarder()

        # la vente serait enregistré automatiquement
         def Enregistrer_vente(self,vente):
            self.ventes.append(vente)
            print(f"la vente de l'id {vente.id_vente}  est enregistré avec succées dans l'historique")
            self.sauvegarder()

         def modifier_lieu(self,id_event,nouveau_lieu):
             for event in self.evenements:
                 if event.id_evenement == id_event:
                     if int(event.places_vendues) > 0:
                         print("Vous ne pouvez pas modifiez cet evenement, deja des places sont vendues")
                     elif int(event.places_vendues) == 0:
                         event.lieu=nouveau_lieu
                         self.sauvegarder()
                         print(f"Lieu modifié avec succes pour l'evenement de l'id {event.id_evenement}")

         def modifier_date(self,id_event,nouveau_date):
             for event in self.evenements:
                 if event.id_evenement == id_event:
                     if int(event.places_vendues) > 0:
                         print("Vous ne pouvez pas modifiez cet evenement, deja des places sont vendues")
                     elif int(event.places_vendues) == 0:
                         event.date = nouveau_date
                         self.sauvegarder()
                         print(f"Date modifié avec succes pour l'evenement de l'id {event.id_evenement}")

         def modifier_capacite(self, id_event, new_capacite):
             for event in self.evenements:
                 if event.id_evenement == id_event:
                     if int(event.places_vendues) > 0:
                         print("Vous ne pouvez pas modifiez cet evenement, deja des places sont vendues")
                     elif int(event.places_vendues) == 0:
                          event.capacite = new_capacite
                          self.sauvegarder()
                          print(f"le nombre de places disponible est modifié avec succes pour l'evenement de l'id {event.id_evenement}")

         def sauvegarder(self):
             data={
                 'evenements':[event.to_dict() for event in self.evenements],
                 'acheteurs':[acheteur.to_dict() for acheteur in self.acheteurs],
                 'ventes':[vente.to_dict() for vente in self.ventes]
             }
             with open(self.fichier_json, 'w') as f:
                 json.dump(data, f, indent=4, ensure_ascii=False)
                 #print("Données sauvegardées avec succées dans bdd.json")

         # la fonction charger nous permet de faire la désérialisation cad transformer le dictionnaire enresitrer dans le fichier JSON en un objet python
         def charger(self):
             try:
                 with open(self.fichier_json, 'r') as f:
                     data = json.load(f)

                 self.evenements = []
                 for event_data in data.get('evenements', []):
                     if event_data.get('type') == 'Concert':
                         self.evenements.append(Concert.from_dict(event_data))
                     elif event_data.get('type') == 'Conference':
                         self.evenements.append(Conference.from_dict(event_data))
                     else:
                         self.evenements.append(Evenement.from_dict(event_data))

                 self.acheteurs = [Acheteur.from_dict(acheteur_data) for acheteur_data in data.get('acheteurs', [])]
                 self.ventes = [Vente.from_dict(vente_data) for vente_data in data.get('ventes', [])]
                 return True
             except FileNotFoundError:
                 print("Aucun fichier n'existe avec ce nom")
                 return False

                 # Dans la classe Billetterie, après la méthode charger() par exemple

         def generer_rapport_financier_et_frequentation(self):
             print(
                 f"{Couleurs.CYAN}{Couleurs.GRAS}--- Génération du Rapport Financier et de Fréquentation ---{Couleurs.FIN}")

             if not self.ventes:
                 print("Aucune vente enregistrée pour générer le rapport.")
                 return

             # 1. Charger l'historique_ventes dans un DataFrame Pandas
             ventes_df = pd.DataFrame([vente.to_dict() for vente in self.ventes])

             # Convertir 'prix_total' en numérique
             ventes_df['prix_total'] = pd.to_numeric(ventes_df['prix_total'])
             ventes_df['quantite'] = pd.to_numeric(ventes_df['quantite'])

             # CORRECTION : Renommer la colonne dans ventes_df pour correspondre à evenements_df
             ventes_df = ventes_df.rename(columns={'id_Evenement': 'id_evenement'})

             #print("Columns in ventes_df:", ventes_df.columns)

             # Joindre avec les informations des événements pour obtenir le type d'événement
             evenements_data = []
             for event in self.evenements:
                 event_dict = event.to_dict()
                 evenements_data.append({
                     'id_evenement': event_dict['id_evenement'],
                     'type_evenement': event_dict['type'],
                     'titre_evenement': event_dict['titre']
                 })

             evenements_df = pd.DataFrame(evenements_data)
             #print("Columns in evenements_df:", evenements_df.columns)

             # CORRECTION : Vérifier que les colonnes existent avant la jointure
             if 'id_evenement' not in ventes_df.columns:
                 print("Erreur : Colonne 'id_evenement' manquante dans ventes_df")
                 return
             if 'id_evenement' not in evenements_df.columns:
                 print("Erreur : Colonne 'id_evenement' manquante dans evenements_df")
                 return

             # Maintenant la jointure devrait fonctionner
             ventes_df = pd.merge(ventes_df, evenements_df, on='id_evenement', how='left')
             #print("Jointure réussie! Shape après jointure:", ventes_df.shape)

             # 2. Calculer et afficher le revenu total par type d'événement
             if 'type_evenement' in ventes_df.columns:
                 revenu_par_type_evenement = ventes_df.groupby('type_evenement')['prix_total'].sum()
                 #print(f"\n{Couleurs.BLEU}Revenu total par type d'événement :{Couleurs.FIN}")
                 #2print(revenu_par_type_evenement.to_string())
             else:
                 print("Colonne 'type_evenement' manquante après jointure")

             # 3. Calculer des statistiques sur les ventes
             nombre_moyen_billets_par_transaction = ventes_df['quantite'].mean()
             print(
                 f"\n{Couleurs.BLEU}Nombre moyen de billets par transaction : {nombre_moyen_billets_par_transaction:.2f}{Couleurs.FIN}")

             revenu_total_global = ventes_df['prix_total'].sum()
             print(f"{Couleurs.BLEU}Revenu total global : {revenu_total_global:.2f} dh{Couleurs.FIN}")

             total_billets_vendus = ventes_df['quantite'].sum()
             print(f"{Couleurs.BLEU}Nombre total de billets vendus : {total_billets_vendus}{Couleurs.FIN}")

             # 4. Créer un graphique à barres empilées
             if not ventes_df.empty and 'type_billet' in ventes_df.columns:
                 # Créer une colonne 'type_billet_label' pour des libellés plus clairs
                 ventes_df['type_billet_label'] = ventes_df['type_billet'].apply(
                     lambda x: 'VIP' if x == 'V' else 'Standard')

                 # CORRECTION : Utiliser 'id_evenement' (après renommage)
                 ventes_par_evenement_et_type = ventes_df.groupby(['id_evenement', 'type_billet_label'])[
                     'quantite'].sum().unstack(fill_value=0)

                 # Récupérer les titres d'événements pour les étiquettes de l'axe X
                 event_titles = {event.id_evenement: event.titre for event in self.evenements}
                 ventes_par_evenement_et_type = ventes_par_evenement_et_type.rename(index=event_titles)

                 if not ventes_par_evenement_et_type.empty:
                     ax = ventes_par_evenement_et_type.plot(kind='bar', stacked=True, figsize=(10, 6),
                                                            color=['skyblue', 'lightcoral'])
                     plt.title('Répartition des billets Standard vs. VIP vendus par événement')
                     plt.xlabel('Événement')
                     plt.ylabel('Nombre de billets vendus')
                     plt.xticks(rotation=45, ha='right')
                     plt.legend(title='Type de Billet')
                     plt.tight_layout()

                     fichier_rapport = 'rapport_ventes.png'
                     plt.savefig(fichier_rapport)
                     print(
                         f"\n{Couleurs.VERT}Graphique de répartition des ventes sauvegardé sous : {fichier_rapport}{Couleurs.FIN}")
                     plt.close()
                 else:
                     print("\nPas assez de données de ventes par type de billet pour créer le graphique.")
             else:
                 print("\nPas assez de données de ventes pour créer le graphique.")

             print(f"{Couleurs.CYAN}{Couleurs.GRAS}--- Fin du Rapport ---{Couleurs.FIN}")


##############################################Fonction principales############################################################
def Ajouter_evenement_admin():
    print(":::::::Bienvenue dans l'espace admin pour Ajouter des événements:::::")
    Acces_Billetterie = Billetterie([], [], [])
    Acces_Billetterie.charger()

    while True:
        id_event = input("Entrer l'id de l'événement : ")
        titre_event = input("Entrer le titre de l'événement : ")
        date_event = input("Entrer la date de l'Evenement : ")
        capacite_event = input("Saisir le nombre de places disponible pour cet evenement : ")
        lieu_event = input("Saisir le lieu de l'evenement : ")
        place_vendu = input("Saisir le nombre de places vendu : ")
        type_event = input("Saisir le type de l'evenement (Concert/Conference) : ").strip().capitalize()
        prix_ticket = input("Saisir le prix ticket pour cet evenement : ")

        # Créer l'événement selon le type
        if type_event == "Concert":
            artiste = input("Saisir le nom de l'artiste : ")
            evenement = Concert(id_event, titre_event, date_event, capacite_event, lieu_event,
                                place_vendu, prix_ticket, artiste)
        elif type_event == "Conference":
            orateur = input("Saisir le nom de l'orateur principal : ")
            evenement = Conference(id_event, titre_event, date_event, capacite_event, lieu_event,
                                   place_vendu, prix_ticket, orateur)
        else:
            # Pour les autres types, utiliser la classe mère
            evenement = Evenement(id_event, titre_event, date_event, capacite_event, lieu_event,
                                  place_vendu, type_event, prix_ticket)

        Acces_Billetterie.Ajouter_evenement(evenement)
        print("Événement enregistré avec succès!")

        while True:
            ajouter_autre_event = input("Voulez-vous ajouter d'autre evenement ? : saisir OUI ou NON ")
            if ajouter_autre_event.upper() == "OUI":
                break
            elif ajouter_autre_event.upper() == "NON":
                return
            else:
                print("Veuillez saisir OUI ou Non !!")


def Afficher_Evenements():
    print(":::::::Bienvenue dans l'espace admin ,Voici les événements disponibles :::::")
    billetterie=Billetterie([], [], [])
    billetterie.charger()
    print("" * 50)
    print(f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|{'prix_standard':<15}")
    print(""*50)
    for event in billetterie.evenements:
        print(f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|{event.prix_standard:<15}")
    print(""*50)

def Afficher_Evenements_client():
    print(f"{Couleurs.MAGENTA}{Couleurs.GRAS}:::::::Bienvenue dans l'espace Client,Voici les événements disponibles::::::::::::::::::::::{Couleurs.FIN}")

    billetterie=Billetterie([], [], [])
    billetterie.charger()
    print("" * 50)
    print(f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|{'prix standard':<15}|{'prix VIP':<15}")
    print(""*50)
    for event in billetterie.evenements:
        prix_vip = int(event.calcule_prix())
        print(f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|{event.prix_standard:<15}|{prix_vip:<15}")
    print(""*50)

    print(f"{Couleurs.MAGENTA}{Couleurs.GRAS}:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::{Couleurs.FIN}")

def Modifier_Evenement_admin():
    print("Modification d'un événement")
    billetterie=Billetterie([], [], [])
    billetterie.charger()
    print("------------->> choisir l'identifiant de l'evenement a modifer parmi la liste suivante")
    id_trouve=False
    id_event_input=""
    while  not id_trouve:
        print("" * 45)
        print(f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|")
        print("" * 45)
        for event in billetterie.evenements:
            print(f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|")
        print("" * 45)

        id_event_input=input("Entrer l'ID de l'événement choisit : ")
        for event in billetterie.evenements:
            if event.id_evenement == id_event_input:
                if int(event.places_vendues)>0:
                    print("Vous ne pouvez pas modifer cette evenment,deja des places sont vendues ")
                id_trouve=True
                break
        if not id_trouve:
            print("Identifiant n'existe pas ,Veuillez introduisez un Identifiant valide")

    print("---------------->> Choisir le paramétre à modifier")
    while True:
        print("---"*20)
        print("1. modifier le lieu")
        print("2. modifier la date")
        print("3. modifier le nombre de places disponibles ")
        print("4. revenu au menu principal")
        print("---" * 20)
        parameter_input=input("Entrer le numéro de votre choix : ")

        if parameter_input == "1":
           new_lieu=input("Entrer le nouveau lieu de l'evenement : ")
           billetterie.modifier_lieu(id_event_input, new_lieu)
        if parameter_input == "2":
            new_date=input("Entrer la nouvelle date de l'evenement :")
            billetterie.modifier_date(id_event_input,new_date)
        if parameter_input == "3":
            new_capacite=input("Entrer la nouveau nombre de places disponible pour cet evenement :")
            billetterie.modifier_capacite(id_event_input,new_capacite)
        if parameter_input == "4":
            return


def Supprimer_Evenement():
    print("%%%%%%%%%%%%% Bienvenue dans l'espace Admine pour Supprimer des événements %%%%%%%%%%%%%%%%%%%%%%%")
    print("<< Veuillez introduisez l'identifiant de l'evenement a supprimé parmi la liste suivante >>")
    billetterie = Billetterie([], [], [])
    billetterie.charger()
    print("" * 45)
    print(f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|")
    print("" * 45)
    for event in billetterie.evenements:
        print(f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|")
    print("" * 45)

    print("------------------------------------------------------")
    event_supprime_id=input("| Entrer l'ID de l'evenement a supprimé |")
    print("------------------------------------------------------")

    for i,event in enumerate(billetterie.evenements):
        if event.id_evenement == event_supprime_id:
            event_trouve=event
            del billetterie.evenements[i]
            print(f"L'evenement de l'identifiant {event_trouve.id_evenement} est supprimé avec succée.")
    billetterie.sauvegarder()
    return

def lister_evenements_passe():
    #print("oooooooooooooooooooooooo Liste des événements passé oooooooooooooooooooooooooo")
    billetterie = Billetterie([], [], [])
    billetterie.charger()

    aujourd_hui = date.today()
    #evenements_future = []
    evenements_passe = []

    for event in billetterie.evenements:
        event_date = datetime.strptime(event.date, '%Y-%m-%d').date()
        if event_date < aujourd_hui:
                evenements_passe.append(event)


    print("iiiiiiiiiiiiiiiiiiiiiiiiiiiii Liste des Evenements passés iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii")
    print("" * 45)
    print(f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|")
    print("" * 45)
    for event in evenements_passe:
        print(f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|")
    print("" * 45)
    print("iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii")

def lister_evenements_future():
    #print("oooooooooooooooooooooooo Liste des événements futures oooooooooooooooooooooooooo")
    billetterie = Billetterie([], [], [])
    billetterie.charger()

    aujourd_hui = date.today()
    evenements_future=[]
    #evenements_passe=[]

    for event in billetterie.evenements:
        event_date = datetime.strptime(event.date, '%Y-%m-%d').date()
        if event_date >= aujourd_hui:
                evenements_future.append(event)

    print("iiiiiiiiiiiiiiiiiiiiiiiiiiiii Liste des Evenements future iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii")
    print("" * 45)
    print(f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|")
    print("" * 45)
    for event in evenements_future:
        print(f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|")
    print("" * 45)
    print("iiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii")


def Acheter_billet():
    print("''''''''Bienvenue, Pour acheter un billet veuillez d'abord vous enregistrer'''''''''''")
    billetterie = Billetterie([], [], [])
    billetterie.charger()

    while True:
        nom_acheteur = input("Saisir votre nom complet : ").strip()
        if nom_acheteur:
            break
        print("Le nom ne peut pas être vide.")

    while True:
        email_acheteur = input("Saisir votre email : ").strip()

        if "@" not in email_acheteur or "." not in email_acheteur.split("@")[-1]:
            print("Format d'email invalide. Saisir email avec le format : exemple@domaine.com")
            continue

        email_exist = False
        for acheteur in billetterie.acheteurs:
            if acheteur.email_acheteur == email_acheteur:
                print("Cette email existe déjà. Veuillez saisir une nouvelle adresse email.")
                email_exist = True
                break

        if not email_exist:
            break

    print(f"{Couleurs.MAGENTA}{Couleurs.GRAS}***************************** Bienvenue {nom_acheteur.upper()}{Couleurs.FIN}")
    while True:
        Afficher_Evenements_client()
        id_event_choisit = input("Entrer l'ID de l'événement choisi : ").strip()
        id_exist = False
        event_choisi = None
        for event in billetterie.evenements:
            if event.id_evenement == id_event_choisit:
                id_exist = True
                event_choisi = event
                break
        if id_exist:
            break
        else:
            print("Identifiant non valide. Veuillez introduire un identifiant d'événement valide.")

    # Conversion de la quantité en entier
    while True:
        try:
            quantite_ticket = int(input("Entrer le nombre de tickets que vous voulez réserver : "))
            if quantite_ticket > 0:
                break
            else:
                print("Veuillez entrer un nombre positif.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")

    # Vérification de la capacité
    if int(event_choisi.capacite) < quantite_ticket:
        print("Aucun ticket n'est disponible pour cet événement en quantité demandée.")
        return

    while True:
        choix_type_ticket = input(
            "Veuillez choisir le type de ticket : entrer \"V\" pour VIP ou \"S\" pour STANDARD : ").strip().upper()

        if choix_type_ticket in ['V', 'S']:
            break  # Sort de la boucle si choix valide
        else:
            print("Vous devez entrer 'V' pour VIP ou 'S' pour STANDARD.")

    # Génération d'ID automatique pour l'acheteur
    if billetterie.acheteurs:
        dernier_id = max(int(acheteur.id_acheteur) for acheteur in billetterie.acheteurs)
        nouvel_id_acheteur = str(dernier_id + 1)
    else:
        nouvel_id_acheteur = "1"

    # Création de l'acheteur
    mon_acheteur = Acheteur(nouvel_id_acheteur, nom_acheteur, email_acheteur)

    # Calcul du prix
    if choix_type_ticket == 'V':
        prix = float(event_choisi.calcule_prix()) * quantite_ticket
    else:  # STANDARD
        prix = float(event_choisi.prix_standard) * quantite_ticket

    # Génération d'ID automatique pour la vente
    if billetterie.ventes:
        dernier_id_vente = max(int(vente.id_vente) for vente in billetterie.ventes)
        nouvel_id_vente = str(dernier_id_vente + 1)
    else:
        nouvel_id_vente = "1"

    # Création de la vente
    vente_acheteur = Vente(nouvel_id_vente, id_event_choisit, mon_acheteur.id_acheteur, choix_type_ticket,quantite_ticket,prix)

    # Validation ou annulation
    while True:
        valider_ou_annuler = input(
            "Si vous voulez valider votre achat entrer \"1\" sinon, si vous voulez annuler entrer \"0\" : ")
        if valider_ou_annuler in ['0', '1']:
            break
        print("Veuillez entrer '0' pour annuler ou '1' pour valider.")

    if valider_ou_annuler == '0':
        print("Votre achat est annulé")
        return
    elif valider_ou_annuler == '1':
        # Mise à jour des places vendues
        event_choisi.places_vendues = str(int(event_choisi.places_vendues) + quantite_ticket)

        # Enregistrement
        billetterie.acheteurs.append(mon_acheteur)
        billetterie.ventes.append(vente_acheteur)
        billetterie.sauvegarder()
        print(f"  Achat validé avec succès! voici votre billet")
        print(f"{Couleurs.JAUNE}{Couleurs.GRAS}==========================VOTRE BILLET==========================={Couleurs.FIN}")
        print("xxxxxxxxxxxxxx informations de Clientxxxxxxxxxxx")
        print(f"Client: {nom_acheteur.upper()}")
        print(f"Email: {email_acheteur.upper()}")
        print("xxxxxxxxxxxxxx informations d'Achatxxxxxxxxxxxx")
        print(f"   - Événement : {event_choisi.titre}")
        print(f"   - Type de ticket : {'VIP' if choix_type_ticket == 'V' else 'STANDARD'}")
        print(f"   - Quantité : {quantite_ticket}")
        print(f"   - Prix total : {prix} dh")
        print(f"   - ID de votre achat : {nouvel_id_vente}")
        print(f"{Couleurs.JAUNE}{Couleurs.GRAS}====================================================={Couleurs.FIN}")

        Afficher_Menu_Client()
         ##########################


def rechercher_par_artiste(nom_artiste):
    billetterie = Billetterie([], [], [])
    if billetterie.charger():
        resultats = []
        for event in billetterie.evenements:
            if hasattr(event, 'artiste') and event.artiste.lower() == nom_artiste.lower():
                resultats.append(event)
        if len(resultats) == 0:
         print("Acune Concert avec ce nom d'artiste")
         return
        #return resultats
        print(f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|{'Artiste':<15}")
        print("" * 45)
        for event in resultats:
            print(f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|{event.artiste:<15}|")
        print("" * 45)
    return []


def rechercher_par_orateur(nom_orateur):
    billetterie = Billetterie([], [], [])
    if billetterie.charger():
        resultats = []
        for event in billetterie.evenements:
            if hasattr(event, 'orateur_principal') and event.orateur_principal.lower() == nom_orateur.lower():
                resultats.append(event)

        if len(resultats) == 0:
         print("Acune Conference avec ce nom d'orateur")
         return
        #return resultats
        print(
            f"{'Titre Evenement':<20}|{'Type Evenement':<20}|{'ID Evenement':<15}|{'Date':<15}|{'Lieu':<15}|{'orateur':<15}")
        print("" * 45)
        for event in resultats:
            print(
                f"{event.titre:<20}|{event.type:<20}|{event.id_evenement:<15}|{event.date:<15}|{event.lieu:<15}|{event.orateur_principal:<15}|")
        print("" * 45)
    return []

def recherche_artiste():
    artiste= input("Entrer le nom de l'artiste que vous voulez recherchez: ")
    rechercher_par_artiste(artiste)

def recherche_orateur():
    orateur=input("Entrer le nom de l'orateur que vous voulez recherchez: ")
    rechercher_par_orateur(orateur)


########################### Menu Client ###################################################################
def Afficher_Menu_Client():
    while True:
        print(f"{Couleurs.VERT}{Couleurs.GRAS}#################### Menu client###########################{Couleurs.FIN}")
        print("|1|. Afficher les Evenements disponibles")
        print("|2|. Afficher les événements passés")
        print("|3|. Afficher les événement futures")
        print("|4|. recherche par artiste")
        print("|5|. recherche par orateur")
        print("|6|. Acheter un Billet ")
        print("|7|. revenir au menu principal")
        print(f"{Couleurs.VERT}{Couleurs.GRAS}############################################################{Couleurs.FIN}")

        choix = int(input("Entrer le numero de votre choix:"))
        if choix == 1:
            Afficher_Evenements_client()
        if choix==2:
            lister_evenements_passe()
        if choix == 3:
            lister_evenements_future()
        if choix==4:
            recherche_artiste()
        if choix==5:
            recherche_orateur()
        if choix==6:
            Acheter_billet()
        if choix==7:
            main()


########################### Menu Administrateur########################
def afficher_menu_administrateur():
        # Crée une instance de Billetterie et charge les données au début du menu admin
        # pour que toutes les options d'admin utilisent les données chargées
        billetterie_instance = Billetterie([], [], [])
        billetterie_instance.charger()
        while True:
            print(f"{Couleurs.VERT}{Couleurs.GRAS}!!!!!!!!!!!!!!!!Menu Administrateur !!!!!!!!!!!!!!!!!!!!!{Couleurs.FIN}")
            print("|1|. Afficher Evenment ")
            print("|2|. Ajouter Evenement ")
            print("|3|. Modifier Evenement ")
            print("|4|. supprimer Evenement ")
            print("|5|. Afficher Statistiques et Rapports")
            print("|6|. revenu au menu principal")
            print(f"{Couleurs.VERT}{Couleurs.GRAS}!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!{Couleurs.FIN}")

            choix = input("Entrer le numero de  votre choix:")
            if choix == "1":
                Afficher_Evenements()
            if choix == "2":
                Ajouter_evenement_admin()
            if choix == "3":
                Modifier_Evenement_admin()
            if choix =="4":
                Supprimer_Evenement()
            if choix =="5":
                billetterie_instance.generer_rapport_financier_et_frequentation()
            if choix =="6":
                main()
        print("######################################################")
#*#

######################## Menu Principale ################################
def main():
        print(f"{Couleurs.VERT}{Couleurs.GRAS}################ Menu Principal##################{Couleurs.FIN}")
        print("1. Administrateur")
        print("2. Client")
        print(f"{Couleurs.VERT}{Couleurs.GRAS}#################################################{Couleurs.FIN}")
        while True:
            choix = input("Vous etes Admin ou Client ?? : ").strip().lower()
            if choix == "1" or choix == "administrateur" or choix == "admin":
               afficher_menu_administrateur()
            if choix == "2" or choix == "client" :
               Afficher_Menu_Client()
            elif choix == "quitter" or choix == "exit":
                print("Au revoir !")
                break
            else:
               print("Choix invalide. Veuillez saisir '1' ou 'Administrateur' pour l'administration, '2' ou 'Client' pour le mode client, ou 'quitter' pour sortir.")


if _name_ == '_main_':
    main()