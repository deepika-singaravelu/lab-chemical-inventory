import sqlite3

conn = sqlite3.connect("inventory.db")
cur = conn.cursor()

while True:
    print("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit 7.Alerts 8.Safety")
    choice = input("Choice: ")

    if choice == "1":
        name = input("Chemical name: ")
        quantity = float(input("Quantity: "))
        unit = input("Unit (L or kg): ")
        expiry = input("Expiry date (YYYY-MM-DD): ")
        cur.execute(
            "INSERT INTO chemicals (name, quantity, unit, expiry_date) VALUES (?, ?, ?, ?)",
            (name, quantity, unit, expiry))
        conn.commit()
        print("Added")

    elif choice == "2":
        for row in cur.execute("SELECT * FROM chemicals"):
            print(row)

    elif choice == "3":
        name = input("Search name: ")
        cur.execute("SELECT * FROM chemicals WHERE name LIKE ?", ("%" + name + "%",))
        rows = cur.fetchall()
        print(rows if rows else "Not found")

    elif choice == "4":
        cid = input("ID: ")
        quantity = float(input("New quantity: "))
        cur.execute("UPDATE chemicals SET quantity = ? WHERE id = ?", (quantity, cid))
        conn.commit()
        print("Updated" if cur.rowcount else "ID not found")

    elif choice == "5":
        cid = input("ID to delete: ")
        cur.execute("DELETE FROM chemicals WHERE id = ?", (cid,))
        conn.commit()
        print("Deleted" if cur.rowcount else "ID not found")

    elif choice == "7":
        print("Low stock (below 2):")
        for row in cur.execute("SELECT * FROM chemicals WHERE quantity < 2"):
            print(row)

        print("Expired or expiring within 30 days:")
        for row in cur.execute("SELECT * FROM chemicals WHERE expiry_date <= date('now', '+30 days')"):
            print(row)

    elif choice == "8":
        groups = {"acetone": "flammable", "ethanol": "flammable",
                  "methanol": "flammable", "hydrogen peroxide": "oxidizer",
                  "hydrochloric acid": "acid", "sodium hydroxide": "base"}
        found = {}
        for (name,) in cur.execute("SELECT name FROM chemicals"):
            key = name.strip().lower()
            if key in groups:
                found.setdefault(groups[key], []).append(key)
            else:
                print("Not checked:", name)

        for a, b in [("flammable", "oxidizer"), ("acid", "base")]:
            if a in found and b in found:
                print("WARNING: do not store together:", found[a], "and", found[b])      
    elif choice == "6":
        break

conn.close()