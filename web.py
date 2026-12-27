import sqlite3
from datetime import date, timedelta
from flask import Flask, render_template_string, request, redirect
app = Flask(__name__)

PAGE = """
<h1>Lab Chemical Inventory</h1>
<form method="post">
  <input name="name" placeholder="Chemical name" required>
  <input name="quantity" type="number" step="any" min="0" placeholder="Quantity" required>
  <select name="unit"><option>L</option><option>kg</option></select>
  <input name="expiry" type="date" required>
  <button>Add</button>
</form>
<br>
<table border="1" cellpadding="8">
  <tr><th>ID</th><th>Name</th><th>Quantity</th><th>Unit</th><th>Expiry</th><th>Status</th><th>Action</th></tr>
  {% for row in rows %}
  <tr>{% for value in row %}<td>{{ value }}</td>{% endfor %}
    <td>
      {% if row[4] < today %}<b style="color:red">Expired</b>
      {% elif row[4] <= soon %}<b style="color:orange">Expiring soon</b>
      {% endif %}
      {% if row[2] < 2 %}<b style="color:blue">Low stock</b>{% endif %}
    </td>
    <td><form method="post" action="/delete/{{ row[0] }}"><button>Delete</button></form></td>
  </tr>
  {% endfor %}
</table>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    conn = sqlite3.connect("inventory.db")
    if request.method == "POST":
        f = request.form
        conn.execute(
            "INSERT INTO chemicals (name, quantity, unit, expiry_date) VALUES (?, ?, ?, ?)",
            (f["name"], f["quantity"], f["unit"], f["expiry"]))
        conn.commit()
        conn.close()
        return redirect("/")
    rows = conn.execute("SELECT * FROM chemicals").fetchall()
    conn.close()
    today = date.today()
    return render_template_string(PAGE, rows=rows, today=str(today),
                                  soon=str(today + timedelta(days=30)))

@app.route("/delete/<int:cid>", methods=["POST"])
def delete(cid):
    conn = sqlite3.connect("inventory.db")
    conn.execute("DELETE FROM chemicals WHERE id = ?", (cid,))
    conn.commit()
    conn.close()
    return redirect("/")

app.run(debug=True)