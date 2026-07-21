# db_helper.py
from database.connection import get_db_connection


def execute_procedure(procedure_name, params=None):
    """
    Executes a stored procedure for INSERT, UPDATE, DELETE actions.
    Returns True if successful, False if failed.
    """
    connection = get_db_connection()

    if connection is None:
        raise Exception("Database connection failed")

    cursor = connection.cursor()

    try:
        if params:
            placeholders = ",".join(["?"] * len(params))
            query = f"EXEC {procedure_name} {placeholders}"
            cursor.execute(query, params)
        else:
            query = f"EXEC {procedure_name}"
            cursor.execute(query)

        connection.commit()
        return True

    except Exception as e:
        connection.rollback()
        print("Procedure execution error:", e)
        return False

    finally:
        cursor.close()
        connection.close()


def execute_procedure_fetch(procedure_name, params=None):
    """
    Executes a stored procedure for SELECT / REPORT queries.
    Returns list of dictionaries.
    """
    connection = get_db_connection()

    if connection is None:
        raise Exception("Database connection failed")

    cursor = connection.cursor()

    try:
        if params:
            placeholders = ",".join(["?"] * len(params))
            query = f"EXEC {procedure_name} {placeholders}"
            cursor.execute(query, params)
        else:
            query = f"EXEC {procedure_name}"
            cursor.execute(query)

        if cursor.description:
            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchall()
            return [dict(zip(columns, row)) for row in rows]

        return []

    except Exception as e:
        print("Procedure fetch error:", e)
        return []

    finally:
        cursor.close()
        connection.close()
