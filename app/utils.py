import sqlite3
import os
from datetime import datetime, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), '../Data/delivery_system.db')

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            customer_phone TEXT NOT NULL,
            delivery_address TEXT NOT NULL,
            items TEXT NOT NULL,
            total_amount REAL NOT NULL,
            order_status TEXT NOT NULL,
            driver_name TEXT DEFAULT 'Unassigned',
            order_time TEXT NOT NULL,
            dispatch_time TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_db_connection():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def load_orders():
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def search_orders_flexible(search_query):
    init_db()
    clean_query = search_query.strip()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM orders 
        WHERE UPPER(order_id) = ? 
           OR UPPER(customer_name) LIKE ? 
           OR customer_phone LIKE ?
    ''', (clean_query.upper(), f"%{clean_query.upper()}%", f"%{clean_query}%"))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def update_order_status(order_id, status, driver_name):
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor()
    if status == "Dispatched":
        dispatch_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute('''
            UPDATE orders SET order_status = ?, driver_name = ?, dispatch_time = ? WHERE order_id = ?
        ''', (status, driver_name, dispatch_now, order_id))
    else:
        cursor.execute('''
            UPDATE orders SET order_status = ?, driver_name = ? WHERE order_id = ?
        ''', (status, driver_name, order_id))
    conn.commit()
    conn.close()

def calculate_eta(dispatch_time_str, status):
    if status == "Delivered": return "Delivered and Received 🎉"
    if status == "Pending": return "Awaiting Dispatch Manifest Assignment ⏳"
    if not dispatch_time_str: return "Processing Hub Allocation..."
    try:
        dispatch_time = datetime.strptime(dispatch_time_str, "%Y-%m-%d %H:%M:%S")
        return (dispatch_time + timedelta(minutes=45)).strftime("%I:%M %p (Today)")
    except ValueError:
        return "Calculating Route Estimation..."

def get_status_ui_meta(status):
    config = {
        "Pending": {"bg": "#FEF3C7", "text": "#D97706", "hex": "#FFA500", "step": 1},
        "Dispatched": {"bg": "#E0F2FE", "text": "#0369A1", "hex": "#1E90FF", "step": 2},
        "Out for Delivery": {"bg": "#F3E8FF", "text": "#6B21A8", "hex": "#8A2BE2", "step": 3},
        "Delivered": {"bg": "#D1FAE5", "text": "#065F46", "hex": "#2ECC71", "step": 4}
    }
    return config.get(status, {"bg": "#F1F5F9", "text": "#475569", "hex": "#64748B", "step": 0})