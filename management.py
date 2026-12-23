# management.py - Gestion des données

from data import parking_records, save_records

# 54. Enregistrer l'entrée d'un véhicule avec un ticket unique
def add_parking_record(record):
    if record["ticket_id"].strip() == "":
        print("Erreur : le ticket ne peut pas être vide.")
        return False
    if record["registration"].strip() == "":
        print("Erreur : l'immatriculation ne peut pas être vide.")
        return False
    if record["vehicle_type"].strip() == "":
        print("Erreur : le type de véhicule ne peut pas être vide.")
        return False
    if record["entry_time"].strip() == "":
        print("Erreur : l'heure d'entrée ne peut pas être vide.")
        return False
    if record["hours"] <= 0:
        print("Erreur : la durée doit être positive.")
        return False
    if record["hourly_rate"] <= 0:
        print("Erreur : le tarif horaire doit être positif.")
        return False

    for r in parking_records:
        if r["ticket_id"] == record["ticket_id"]:
            print("Erreur : ce ticket existe déjà.")
            return False
    parking_records.append(record)
    save_records()
    print("Véhicule enregistré avec succès.")
    return True


# 55. Clôturer et retirer un enregistrement du parking
def delete_parking_record(ticket_id):
    for r in parking_records:
        if r["ticket_id"] == ticket_id:
            parking_records.remove(r)
            save_records()
            print("Ticket clôturé et retiré du parking.")
            return True
    print("Erreur : ticket introuvable.")
    return False

# 56. Modifier la durée avec une valeur positive
def update_parking_duration(ticket_id, hours):
    if hours <= 0:
        print("Erreur : la durée doit être positive.")
        return False
    for r in parking_records:
        if r["ticket_id"] == ticket_id:
            r["hours"] = hours
            save_records()
            print("Durée modifiée avec succès.")
            return True
    print("Erreur : ticket introuvable.")
    return False
