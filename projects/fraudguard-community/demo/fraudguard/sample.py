"""Synthetic records used by the guided demonstration."""

SAMPLE_ROWS = [
    {"transaction_id": "DEMO-100", "customer_id": "C-01", "amount": "7800", "timestamp": "2026-11-06T09:00:00", "country": "BO", "device_id": "DEVICE-A", "payment_method": "card"},
    {"transaction_id": "DEMO-101", "customer_id": "C-02", "amount": "120", "timestamp": "2026-11-06T09:01:00", "country": "BO", "device_id": "DEVICE-X", "payment_method": "wallet"},
    {"transaction_id": "DEMO-102", "customer_id": "C-02", "amount": "130", "timestamp": "2026-11-06T09:03:00", "country": "BO", "device_id": "DEVICE-X", "payment_method": "wallet"},
    {"transaction_id": "DEMO-103", "customer_id": "C-02", "amount": "125", "timestamp": "2026-11-06T09:05:00", "country": "PE", "device_id": "DEVICE-X", "payment_method": "wallet"},
    {"transaction_id": "DEMO-104", "customer_id": "C-02", "amount": "140", "timestamp": "2026-11-06T09:07:00", "country": "PE", "device_id": "DEVICE-X", "payment_method": "wallet"},
    {"transaction_id": "DEMO-200", "customer_id": "C-03", "amount": "80", "timestamp": "2026-11-06T10:00:00", "country": "BO", "device_id": "DEVICE-SHARED", "payment_method": "transfer"},
    {"transaction_id": "DEMO-201", "customer_id": "C-04", "amount": "75", "timestamp": "2026-11-06T10:02:00", "country": "BO", "device_id": "DEVICE-SHARED", "payment_method": "transfer"},
    {"transaction_id": "DEMO-202", "customer_id": "C-05", "amount": "90", "timestamp": "2026-11-06T10:04:00", "country": "BO", "device_id": "DEVICE-SHARED", "payment_method": "transfer"},
]


# Kept in source so the app can serve synthetic CSVs without committing export files.
RECONCILIATION_EXAMPLES = {
    "ventas-casos": """transaction_id,expected_amount,currency,expected_status
000-DEMO-CORRECTA,"18,50",BOB,settled
DEMO-SIN-PAGO,16.00,BOB,settled
DEMO-VENTA-DOBLE,20.00,BOB,settled
DEMO-VENTA-DOBLE,20.00,BOB,settled
DEMO-PAGO-DOBLE,22.00,BOB,settled
DEMO-MONEDA,25.00,BOB,settled
DEMO-IMPORTE,21.00,BOB,settled
DEMO-PENDIENTE,27.00,BOB,settled
DEMO-REEMBOLSO,30.00,BOB,settled
DEMO-CONTRACARGO,31.00,BOB,settled
DEMO-ESTADO,32.00,BOB,settled
DEMO-DECIMAL,12.34,BOB,settled
""",
    "procesador-casos": """transaction_id,charged_amount,currency,actual_status,settled_at
000-DEMO-CORRECTA,18.50,BOB,settled,2026-01-01T10:00:00
DEMO-SIN-VENTA,17.00,BOB,settled,2026-01-01T10:01:00
DEMO-VENTA-DOBLE,20.00,BOB,settled,2026-01-01T10:02:00
DEMO-PAGO-DOBLE,22.00,BOB,settled,2026-01-01T10:03:00
DEMO-PAGO-DOBLE,22.00,BOB,settled,2026-01-01T10:04:00
DEMO-MONEDA,25.00,USD,settled,2026-01-01T10:05:00
DEMO-IMPORTE,20.00,BOB,settled,2026-01-01T10:06:00
DEMO-PENDIENTE,27.00,BOB,pending,
DEMO-REEMBOLSO,30.00,BOB,refunded,
DEMO-CONTRACARGO,31.00,BOB,chargeback,
DEMO-ESTADO,32.00,BOB,desconocido,
DEMO-DECIMAL,"1,234",BOB,settled,2026-01-01T10:07:00
""",
    "procesador-fila-incompleta": """transaction_id,charged_amount,currency,actual_status,settled_at
000-DEMO-CORRECTA,18.50,BOB,settled
""",
}
