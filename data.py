import os

FILENAME = "parking.txt"

parking_record = {
    "ticket_id": "",
    "registration": "",
    "vehicle_type": "",
    "entry_time": "",
    "hours": 0,
    "hourly_rate": 0,
}
parking_records = []


def load_records():
    if os.path.exists(FILENAME):
        parking_records.clear()
        with open(FILENAME, "r") as f:
            for line in f:
                if line.strip() == "":
                    continue
                parts = line.strip().split(";")
                if len(parts) == 6:
                    record = {
                        "ticket_id": parts[0],
                        "registration": parts[1],
                        "vehicle_type": parts[2],
                        "entry_time": parts[3],
                        "hours": float(parts[4]),"hourly_rate": float(parts[5]),
                    }
                    parking_records.append(record)


def save_records():
    with open(FILENAME, "w") as f:
        for record in parking_records:
            f.write(
                record["ticket_id"] + ";" +
                record["registration"] + ";" +
                record["vehicle_type"] + ";" +
                record["entry_time"] + ";" +
                str(record["hours"]) + ";" +
                str(record["hourly_rate"]) + "\n"
            )


load_records()