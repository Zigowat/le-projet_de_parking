from data import *
def search_parking_record(ticket_id):
    for i in parking_records:
        if i["ticket_id"] == ticket_id:
            print("Le ticket existe :",i)
            return

    print("Le ticket n'existe pas.")


#Afficher tous les enregistrements des véhicules présents dans le parking.
def display_parking_records():
    for i in parking_records:
        print(i)
        print()


#Identifier et afficher le type de véhicule le plus fréquent dans le parking.
def display_top_vehicle_type():
    l = []
    d = {}

    for i in parking_records:
        l.append(i["vehicle_type"])

    s = set(l)
    l2 = list(s)

    for j in l2:
        compteur = 0
        for p in l:
            if j == p:
                compteur += 1
        d[j] = compteur

    r = max(d.values())

    for y in d.keys():
        if d[y] == r:
            print("Le type de véhicule le plus fréquent est :", y)

#Identifier et afficher l'enregistrement du véhicule ayant le coût total de stationnement le plus élevé.

def display_highest_fee_record():
    d = {}

    for i in parking_records:
        cout = i["hours"] * i["hourly_rate"]
        categorie = i["vehicle_type"]

        if categorie not in d:
            d[categorie] = i
        elif cout > d[categorie]["hours"] * d[categorie]["hourly_rate"]:
            d[categorie] = i

    for categorie in d:
        ticket = d[categorie]
        cout = ticket["hours"] * ticket["hourly_rate"]

        print("Catégorie :", categorie)
        print("Ticket :", ticket["ticket_id"])
        print("Coût le plus élevé :", cout)
        print()

    