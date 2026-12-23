from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_db
from matching import classify_material, estimate_value, find_matches

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"
init_db()

@app.route("/")
def index():
    db = get_db()
    stats = {
        "listings": db.execute("SELECT COUNT(*) FROM scraps").fetchone()[0],
        "buyers": db.execute("SELECT COUNT(*) FROM buyers").fetchone()[0],
        "matches": db.execute("SELECT COUNT(*) FROM matches").fetchone()[0],
    }
    latest = db.execute("SELECT * FROM scraps ORDER BY id DESC LIMIT 5").fetchall()
    return render_template("index.html", stats=stats, latest=latest)

@app.route("/list-scrap", methods=["GET", "POST"])
def list_scrap():
    if request.method == "POST":
        seller = request.form.get("seller", "").strip()
        material = request.form.get("material", "").strip()
        quantity = request.form.get("quantity", "").strip()
        location = request.form.get("location", "").strip()
        notes = request.form.get("notes", "").strip()
        if not all([seller, material, quantity, location]):
            flash("Please complete all required fields.", "error")
            return redirect(url_for("list_scrap"))
        try:
            qty = float(quantity)
            if qty <= 0:
                raise ValueError
        except ValueError:
            flash("Quantity must be a positive number (kg).", "error")
            return redirect(url_for("list_scrap"))
        category = classify_material(material + " " + notes)
        estimate = estimate_value(category, qty)
        db = get_db()
        cur = db.execute(
            "INSERT INTO scraps (seller, material, category, quantity, location, notes, estimated_value) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (seller, material, category, qty, location, notes, estimate)
        )
        scrap_id = cur.lastrowid
        matches = find_matches(db, category, location)
        for buyer in matches:
            db.execute("INSERT INTO matches (scrap_id, buyer_id, score) VALUES (?, ?, ?)",
                       (scrap_id, buyer["id"], buyer["score"]))
        db.commit()
        flash(f"Listing added. Category: {category}. Estimated indicative value: ₹{estimate:,.0f}.", "success")
        return redirect(url_for("listing_detail", scrap_id=scrap_id))
    return render_template("list_scrap.html")

@app.route("/scrap/<int:scrap_id>")
def listing_detail(scrap_id):
    db = get_db()
    scrap = db.execute("SELECT * FROM scraps WHERE id=?", (scrap_id,)).fetchone()
    if not scrap:
        return "Listing not found", 404
    matches = db.execute("""
        SELECT buyers.*, matches.score FROM matches
        JOIN buyers ON buyers.id = matches.buyer_id
        WHERE matches.scrap_id=? ORDER BY matches.score DESC
    """, (scrap_id,)).fetchall()
    return render_template("detail.html", scrap=scrap, matches=matches)

@app.route("/buyers", methods=["GET", "POST"])
def buyers():
    db = get_db()
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        location = request.form.get("location", "").strip()
        contact = request.form.get("contact", "").strip()
        if not all([name, category, location]):
            flash("Name, material category and location are required.", "error")
        else:
            db.execute("INSERT INTO buyers (name, category, location, contact) VALUES (?, ?, ?, ?)",
                       (name, category, location, contact))
            db.commit()
            flash("Buyer added successfully.", "success")
            return redirect(url_for("buyers"))
    rows = db.execute("SELECT * FROM buyers ORDER BY id DESC").fetchall()
    return render_template("buyers.html", buyers=rows)

@app.route("/listings")
def listings():
    db = get_db()
    rows = db.execute("SELECT * FROM scraps ORDER BY id DESC").fetchall()
    return render_template("listings.html", listings=rows)

if __name__ == "__main__":
    app.run(debug=True)
