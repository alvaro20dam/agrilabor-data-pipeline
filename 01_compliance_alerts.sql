SELECT 
    e.employee_name,
    e.us_state,
    DATE_TRUNC('week', t.work_date)::DATE AS inicio_semana,
    SUM(t.hours_worked) AS total_horas_semanales,
    CASE 
        WHEN SUM(t.hours_worked) > 48 THEN 'RIESGO CRÍTICO: Multa por Sobreutilización'
        WHEN SUM(t.hours_worked) < 20 THEN 'ALERTA: Subutilización Contractual'
        ELSE 'Cumplimiento Óptimo'
    END AS estatus_compliance
FROM fact_timecards t
JOIN dim_employees e ON t.employee_id = e.employee_id
GROUP BY e.employee_name, e.us_state, DATE_TRUNC('week', t.work_date)
ORDER BY total_horas_semanales DESC;