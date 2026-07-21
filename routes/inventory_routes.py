from services import inventory_service
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database.connection import get_db_connection
from services.inventory_service import initial_inventory, buy_inventory, sell_inventory, transfer_inventory, damage_inventory, expiry_inventory, return_inventory, get_inventory_balance, get_inventory_flow

inventory_bp = Blueprint("inventory", __name__, url_prefix="/inventory")


# 1. Inventory Main Menu
@inventory_bp.route("/")
def inventory_home():
    return render_template("inventory_forms/inventory_menu.html")


# ---------------------------------------------------
# 2. Initial Inventory
# ---------------------------------------------------
@inventory_bp.route("/initial", methods=["GET", "POST"])
def initial():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        warehouses = cursor.execute("""
            SELECT WarehouseCode, WarehouseName 
            FROM master_data.Warehouses 
            ORDER BY WarehouseCode
        """).fetchall()

        skus = cursor.execute("""
            SELECT SKUCode, SKUName 
            FROM master_data.SKUs 
            ORDER BY SKUCode
        """).fetchall()

        users = cursor.execute("""
            SELECT UserName, FullName 
            FROM master_data.Users 
            ORDER BY UserName
        """).fetchall()

    except Exception as e:
        return f"Database Query Error: {str(e)}"

    if request.method == "POST":
        warehouse = request.form.get("warehouse")
        sku = request.form.get("sku")
        quantity = request.form.get("quantity")
        reference = request.form.get("reference")
        user = request.form.get("user")
        notes = request.form.get("notes")

        try:
            initial_inventory(warehouse, sku, quantity, reference, user, notes)
            flash("Initial inventory recorded successfully!", "success")
        except Exception as e:
            flash(f"Error: {str(e)}", "danger")

        return redirect(url_for("inventory.initial"))

    return render_template(
        "inventory_forms/initial_inventory.html",
        warehouses=warehouses,
        skus=skus,
        users=users
    )

# ---------------------------------------------------
# 3. Buy Inventory
# ---------------------------------------------------
@inventory_bp.route("/buy", methods=["GET", "POST"])
def buy():

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        warehouses = cursor.execute("""
            SELECT WarehouseCode, WarehouseName 
            FROM master_data.Warehouses 
            ORDER BY WarehouseCode
        """).fetchall()

        skus = cursor.execute("""
            SELECT SKUCode, SKUName 
            FROM master_data.SKUs 
            ORDER BY SKUCode
        """).fetchall()

        users = cursor.execute("""
            SELECT UserName, FullName 
            FROM master_data.Users 
            ORDER BY UserName
        """).fetchall()

    except Exception as e:
        return f"Database Query Error: {str(e)}"

    if request.method == "POST":

        warehouse = request.form.get("warehouse")
        sku = request.form.get("sku")
        quantity = request.form.get("quantity")
        reference = request.form.get("reference")
        user = request.form.get("user")
        notes = request.form.get("notes")

        try:
            buy_inventory(warehouse, sku, quantity, reference, user, notes)
            flash("Purchase transaction recorded successfully!", "success")
        except Exception as e:
            flash(f"Error: {str(e)}", "danger")

        return redirect(url_for("inventory.buy"))

    return render_template(
        "inventory_forms/buy_inventory.html",
        warehouses=warehouses,
        skus=skus,
        users=users
    )


# ---------------------------------------------------
# 4. Sell Inventory
# ---------------------------------------------------

@inventory_bp.route("/sell", methods=["GET", "POST"])
def sell():

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        warehouses = cursor.execute("""
            SELECT WarehouseCode, WarehouseName 
            FROM master_data.Warehouses 
            ORDER BY WarehouseCode
        """).fetchall()

        skus = cursor.execute("""
            SELECT SKUCode, SKUName 
            FROM master_data.SKUs 
            ORDER BY SKUCode
        """).fetchall()

        users = cursor.execute("""
            SELECT UserName, FullName 
            FROM master_data.Users 
            ORDER BY UserName
        """).fetchall()

    except Exception as e:
        return f"Database Query Error: {str(e)}"

    if request.method == "POST":
        warehouse = request.form.get("warehouse")
        sku = request.form.get("sku")
        quantity = request.form.get("quantity")
        reference = request.form.get("reference")
        user = request.form.get("user")
        notes = request.form.get("notes")

        try:
            sell_inventory(warehouse, sku, quantity, reference, user, notes)
            flash("Sale transaction recorded successfully!", "success")
        except Exception as e:
            flash(f"Error: {str(e)}", "danger")

        return redirect(url_for("inventory.sell"))

    return render_template(
        "inventory_forms/sell_inventory.html",
        warehouses=warehouses,
        skus=skus,
        users=users
    )


# ---------------------------------------------------
# 5. Transfer Inventory
# ---------------------------------------------------

@inventory_bp.route("/transfer", methods=["GET", "POST"])
def transfer():

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        warehouses = cursor.execute("""
            SELECT WarehouseCode, WarehouseName
            FROM master_data.Warehouses
            ORDER BY WarehouseCode
        """).fetchall()

        skus = cursor.execute("""
            SELECT SKUCode, SKUName
            FROM master_data.SKUs
            ORDER BY SKUCode
        """).fetchall()

    except Exception as e:
        return f"Database Query Error: {str(e)}"

    if request.method == "POST":

        from_warehouse = request.form.get("from_warehouse")
        to_warehouse = request.form.get("to_warehouse")
        sku = request.form.get("sku")
        quantity = request.form.get("quantity")
        reference = request.form.get("reference")

        try:
            transfer_inventory(from_warehouse, to_warehouse, sku, quantity, reference)
            flash("Inventory transfer completed successfully!", "success")
        except Exception as e:
            flash(f"Error: {str(e)}", "danger")

        return redirect(url_for("inventory.transfer"))

    return render_template(
        "inventory_forms/transfer_inventory.html",
        warehouses=warehouses,
        skus=skus
    )


# ---------------------------------------------------
# 6. Damage Inventory
# ---------------------------------------------------

@inventory_bp.route("/damage", methods=["GET", "POST"])
def damage():

    conn = get_db_connection()
    cursor = conn.cursor()

    warehouses = cursor.execute("""
        SELECT WarehouseCode, WarehouseName
        FROM master_data.Warehouses
        ORDER BY WarehouseCode
    """).fetchall()

    skus = cursor.execute("""
        SELECT SKUCode, SKUName
        FROM master_data.SKUs
        ORDER BY SKUCode
    """).fetchall()

    users = cursor.execute("""
        SELECT UserName, FullName
        FROM master_data.Users
        ORDER BY UserName
    """).fetchall()

    if request.method == "POST":
        try:
            warehouse = request.form.get("warehouse")
            sku = request.form.get("sku")
            quantity = int(request.form.get("quantity"))
            reference = request.form.get("reference")
            notes = request.form.get("notes")
            user = request.form.get("user")

            damage_inventory(warehouse, sku, quantity, reference, notes, user)

            flash("Damage inventory transaction saved successfully.", "success")

        except Exception as e:
            flash(f"Database Error: {str(e)}", "danger")

        return redirect(url_for("inventory.damage"))

    return render_template(
        "inventory_forms/damage_inventory.html",
        warehouses=warehouses,
        skus=skus,
        users=users
    )


# ---------------------------------------------------
# 7. Expiry Inventory
# ---------------------------------------------------

@inventory_bp.route("/expiry", methods=["GET", "POST"])
def expiry():

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        warehouses = cursor.execute("""
            SELECT WarehouseCode, WarehouseName
            FROM master_data.Warehouses
            ORDER BY WarehouseCode
        """).fetchall()

        skus = cursor.execute("""
            SELECT SKUCode, SKUName
            FROM master_data.SKUs
            ORDER BY SKUCode
        """).fetchall()

        users = cursor.execute("""
            SELECT UserName, FullName
            FROM master_data.Users
            ORDER BY UserName
        """).fetchall()

    except Exception as e:
        return f"Database Query Error: {str(e)}"

    if request.method == "POST":
        try:
            warehouse = request.form.get("warehouse")
            sku = request.form.get("sku")
            quantity = int(request.form.get("quantity"))
            reference = request.form.get("reference")
            user = request.form.get("user")
            notes = request.form.get("notes")

            expiry_inventory(warehouse, sku, quantity, reference, user, notes)

            flash("Expiry inventory transaction recorded successfully.", "success")

        except Exception as e:
            flash(f"Database Error: {str(e)}", "danger")

        return redirect(url_for("inventory.expiry"))

    return render_template(
        "inventory_forms/expiry_inventory.html",
        warehouses=warehouses,
        skus=skus,
        users=users
    )


# ---------------------------------------------------
# 8. Return Inventory
# ---------------------------------------------------
@inventory_bp.route("/return", methods=["GET", "POST"])
def inventory_return():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # Fetching dropdown data matching your established pattern
        warehouses = cursor.execute("""
            SELECT WarehouseCode, WarehouseName
            FROM master_data.Warehouses
            ORDER BY WarehouseCode
        """).fetchall()

        skus = cursor.execute("""
            SELECT SKUCode, SKUName
            FROM master_data.SKUs
            ORDER BY SKUCode
        """).fetchall()

        users = cursor.execute("""
            SELECT UserName, FullName
            FROM master_data.Users
            ORDER BY UserName
        """).fetchall()

    except Exception as e:
        return f"Database Query Error: {str(e)}"

    if request.method == "POST":
        try:
            # 1. Collect form data
            warehouse = request.form.get("warehouse")
            sku = request.form.get("sku")
            quantity_raw = request.form.get("quantity")
            reference = request.form.get("reference")
            user = request.form.get("user")
            notes = request.form.get("notes")

            # 2. Validation & Execution
            if not warehouse or not sku or not quantity_raw:
                flash("Warehouse, SKU, and Quantity are required.", "danger")
            else:
                quantity = int(quantity_raw)

                # 3. Call service (Parameter order matches your test exactly)
                # [warehouse, sku, quantity, reference, user, notes]
                return_inventory(warehouse, sku, quantity, reference, user, notes)

                flash("Return transaction recorded successfully!", "success")

        except Exception as e:
            flash(f"Error: {str(e)}", "danger")

        return redirect(url_for("inventory.inventory_return"))

    # Render template using your preferred folder structure
    return render_template(
        "inventory_forms/return_inventory.html",
        warehouses=warehouses,
        skus=skus,
        users=users
    )


# ---------------------------------------------------
# 9. Query Inventory Flow
# ---------------------------------------------------

@inventory_bp.route("/inventory-flow")
def inventory_flow():
    data = inventory_service.get_inventory_flow()

    if data is None:
        data = []

    return render_template(
        "inventory_forms/inventory_flow.html",
        data=data
    )

# ---------------------------------------------------
# 10. Query Inventory Balance
# ---------------------------------------------------

@inventory_bp.route("/inventory-balance")
def inventory_balance_view():

    columns, rows = get_inventory_balance()

    if rows is None:
        rows = []

    return render_template(
        "inventory_forms/inventory_balance.html",
        columns=columns,
        rows=rows
    )