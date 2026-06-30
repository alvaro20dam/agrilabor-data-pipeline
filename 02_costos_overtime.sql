WITH calculo_semanal AS (
    SELECT 
        e.employee_name,
        e.hourly_rate,
        DATE_TRUNC('week', t.work_date)::DATE AS inicio_semana,
        SUM(t.hours_worked) AS horas_totales
    FROM fact_timecards t
    JOIN dim_employees e ON t.employee_id = e.employee_id
    GROUP BY e.employee_name, e.hourly_rate, DATE_TRUNC('week', t.work_date)
)
SELECT 
    employee_name,
    inicio_semana,
    horas_totales,
    CASE 
        WHEN horas_totales > 40 THEN 40 
        ELSE horas_totales 
    END AS horas_regulares,
    CASE 
        WHEN horas_totales > 40 THEN horas_totales - 40 
        ELSE 0 
    END AS horas_extra,
    (CASE WHEN horas_totales > 40 THEN 40 ELSE horas_totales END * hourly_rate) AS costo_regular,
    (CASE WHEN horas_totales > 40 THEN horas_totales - 40 ELSE 0 END * hourly_rate * 1.5) AS costo_sobretiempo,
    ((CASE WHEN horas_totales > 40 THEN 40 ELSE horas_totales END * hourly_rate) + 
     (CASE WHEN horas_totales > 40 THEN horas_totales - 40 ELSE 0 END * hourly_rate * 1.5)) AS costo_laboral_total
FROM calculo_semanal
ORDER BY horas_extra DESC;