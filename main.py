import management
import display
from data import save_records


def display_menu():
    print("========== MENU PARKING ==========")
    print("1. Enregistrer l'entrée d'un véhicule")
    print("2. Clôturer un ticket")
    print("3. Rechercher un ticket")
    print("4. Afficher le stationnement le plus coûteux")
    print("5. Afficher les véhicules présents")
    print("6. Modifier une durée")
    print("7. Afficher le type de véhicule dominant")
    print("0. Quitter")
    print("==================================")

def main():
    while True:
        display_menu()
        choice = input("Entrez votre choix : ").strip()

        if choice == "1":
            ticket_id = input("Entrez le numéro du ticket : ").strip()
            registration = input("Entrez l'immatriculation : ").strip()
            vehicle_type = input("Entrez le type de véhicule : ").strip()
            entry_time = input("Entrez l'heure d'entrée (HH:MM) : ").strip()
            hours = float(input("Entrez la durée : ").strip())
            hourly_rate = float(input("Entrez le tarif horaire : ").strip())

            record = {
                "ticket_id": ticket_id,
                "registration": registration,
                "vehicle_type": vehicle_type,
                "entry_time": entry_time,
                "hours": hours,
                "hourly_rate": hourly_rate,
            }
            management.add_parking_record(record)

        elif choice == "2":
            ticket_id = input("Entrez le numéro du ticket : ").strip()
            management.delete_parking_record(ticket_id)

        elif choice == "3":
            ticket_id = input("Entrez le numéro du ticket : ").strip()
            display.search_parking_record(ticket_id)

        elif choice == "4":
            display.display_highest_fee_record()

        elif choice == "5":
            display.display_parking_records()

        elif choice == "6":
            ticket_id = input("Entrez le numéro du ticket : ").strip()
            hours = float(input("Entrez la nouvelle durée : ").strip())
            management.update_parking_duration(ticket_id, hours)

        elif choice == "7":
            display.display_top_vehicle_type()

        elif choice == "0":
            save_records()
            print("Données sauvegardées. Au revoir !")
            break

        else:
            print("Choix invalide.")
if __name__ == "__main__":
 main()