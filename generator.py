import pandas as pd
import numpy as np
import psycopg2
from datetime import datetime, timedelta

# 1. Configuración de la conexión a PostgreSQL
# Cambia 'tu_contraseña_aqui' por la contraseña real de tu usuario postgres
DB_PARAMS = {
    "host": "localhost",
    "database": "agrilabor_db",
    "user": "postgres",
    "password": "P057g#3sQL",
    "port": "5432",
}


def init_database():
    conn = psycopg2.connect(**DB_PARAMS)
    cur = conn.cursor()

    # Crear tablas
    cur.execute("""
        DROP TABLE IF EXISTS fact_production;
        DROP TABLE IF EXISTS fact_timecards;
        DROP TABLE IF EXISTS dim_employees;

        CREATE TABLE dim_employees (
            employee_id INT PRIMARY KEY,
            employee_name VARCHAR(100),
            us_state VARCHAR(2),
            contract_type VARCHAR(20),
            hourly_rate NUMERIC(10, 2)
        );

        CREATE TABLE fact_timecards (
            timecard_id SERIAL PRIMARY KEY,
            employee_id INT REFERENCES dim_employees(employee_id),
            work_date DATE,
            hours_worked NUMERIC(5, 2),
            is_digital BOOLEAN
        );

        CREATE TABLE fact_production (
            production_id SERIAL PRIMARY KEY,
            employee_id INT REFERENCES dim_employees(employee_id),
            work_date DATE,
            crop_type VARCHAR(50),
            units_collected INT
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    print("¡Estructura de tablas creada con éxito en agrilabor_db!")


def generate_and_insert_data():
    # Población base de empleados (Simulando CA y TX con leyes estrictas)
    employees = [
        (101, "John Doe", "CA", "Hourly", 18.50),
        (102, "Maria Rodriguez", "CA", "Piece-Rate", 16.00),
        (103, "James Smith", "TX", "Hourly", 15.00),
        (104, "Juana Martinez", "TX", "Piece-Rate", 15.00),
        (105, "Robert Johnson", "CA", "Hourly", 19.00),
    ]

    conn = psycopg2.connect(**DB_PARAMS)
    cur = conn.cursor()

    # Insertar empleados
    cur.executemany("INSERT INTO dim_employees VALUES (%s, %s, %s, %s, %s);", employees)

    # Generar registros de 4 semanas (Junio 2026)
    start_date = datetime(2026, 6, 1)

    for emp_id, name, state, c_type, rate in employees:
        current_date = start_date
        week_hours = 0

        for d in range(28):  # 28 días de registros
            date_str = current_date.strftime("%Y-%m-%d")
            is_weekend = current_date.weekday() in [5, 6]

            # Forzar algunas anomalías de sobreutilización/subutilización y horas extra semanales
            if emp_id == 101 and d >= 21:  # Última semana: sobreutilizar a John Doe
                hours = (
                    12.0  # Provoca horas extra masivas y riesgo de multa contractual
                )
            elif emp_id == 103 and d < 7:  # Primera semana: subutilizar a James
                hours = 2.0  # Incumplimiento de mínimo de horas por contrato
            else:
                hours = 0.0 if is_weekend else float(np.random.choice([8.0, 8.5, 9.0]))

            # Simular uso de papel y lápiz (False) vs App Móvil (True)
            is_digital = False if emp_id in [102, 104] else True

            if hours > 0:
                cur.execute(
                    "INSERT INTO fact_timecards (employee_id, work_date, hours_worked, is_digital) VALUES (%s, %s, %s, %s);",
                    (emp_id, date_str, hours, is_digital),
                )

            # Si es pago por pieza, simular recolección con inconsistencias manuales
            if c_type == "Piece-Rate" and not is_weekend:
                # Inconsistencia: recolectó muy poco pero el papel dice mucho o viceversa
                units = (
                    int(np.random.normal(50, 10))
                    if is_digital
                    else int(np.random.choice([20, 110]))
                )
                cur.execute(
                    "INSERT INTO fact_production (employee_id, work_date, crop_type, units_collected) VALUES (%s, %s, %s, %s);",
                    (emp_id, date_str, "Strawberries", units),
                )

            current_date += timedelta(days=1)

    conn.commit()
    cur.close()
    conn.close()
    print("¡Datos sintéticos inyectados correctamente!")


if __name__ == "__main__":
    init_database()
    generate_and_insert_data()
