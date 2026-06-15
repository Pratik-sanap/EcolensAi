import sqlite3
import os
from datetime import datetime

DB_NAME = "ecosort_history.db"

def get_connection():
    """Establishes a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes the database schema if it doesn't already exist."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS waste_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            image_name TEXT NOT NULL,
            waste_name TEXT NOT NULL,
            category TEXT NOT NULL,
            recyclable TEXT NOT NULL,
            disposal_method TEXT NOT NULL,
            impact TEXT NOT NULL,
            tips TEXT NOT NULL,
            decomposition_time TEXT NOT NULL,
            confidence REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_analysis(image_name, analysis):
    """
    Saves an analysis record to the database.
    analysis is expected to be a dictionary containing:
    waste_name, category, recyclable, disposal_method, impact, tips, decomposition_time, confidence
    """
    conn = get_connection()
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO waste_history (
            timestamp, image_name, waste_name, category, recyclable, 
            disposal_method, impact, tips, decomposition_time, confidence
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        timestamp,
        image_name,
        analysis.get("waste_name", "Unknown"),
        analysis.get("category", "General"),
        analysis.get("recyclable", "No"),
        analysis.get("disposal_method", "Landfill"),
        analysis.get("impact", "Unknown"),
        analysis.get("tips", "N/A"),
        analysis.get("decomposition_time", "Unknown"),
        float(analysis.get("confidence", 0.0))
    ))
    conn.commit()
    conn.close()

def get_all_history():
    """Retrieves all analysis history, sorted by timestamp descending."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM waste_history ORDER BY id DESC")
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows

def get_dashboard_stats():
    """Fetches summary statistics for dashboarding."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Total uploads
    cursor.execute("SELECT COUNT(*) FROM waste_history")
    total_uploads = cursor.fetchone()[0]
    
    # Category counts
    cursor.execute("SELECT category, COUNT(*) as count FROM waste_history GROUP BY category")
    categories = [dict(row) for row in cursor.fetchall()]
    
    # Recyclable counts
    cursor.execute("SELECT recyclable, COUNT(*) as count FROM waste_history GROUP BY recyclable")
    recyclables = [dict(row) for row in cursor.fetchall()]
    
    # Recent uploads (last 5)
    cursor.execute("SELECT timestamp, waste_name, category, recyclable, confidence FROM waste_history ORDER BY id DESC LIMIT 5")
    recent = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    return {
        "total_uploads": total_uploads,
        "categories": categories,
        "recyclables": recyclables,
        "recent": recent
    }

def clear_history():
    """Clears all records in the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM waste_history")
    conn.commit()
    conn.close()
