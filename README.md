# Automated Financial Engine with SQL Persistence

A full-stack Python application that bridges the gap between raw data logic and persistent relational storage. This project demonstrates the implementation of **Idempotency** to maintain data integrity in a local environment.

## 🚀 The Challenge
The initial build faced a critical data duplication bug. Every execution of the script redundantly added entries to the database, resulting in a corrupted state of **$-460.0**.

## 🛠️ The Solution (The "Smart Migrator")
I engineered a custom migration script using **SQLite3** and conditional logic to:
* **Enforce Uniqueness**: Prevents duplicate expense entries.
* **Maintain Persistence**: Data survives application restarts.
* **Dynamic Visualization**: Injects real-time SQL aggregates into a responsive HTML5 dashboard.

## 📊 Results
- **Initial State**: $-460.0 (Data Redundancy Bug)
- **Final State**: $180.0 (Verified Accuracy)

## 🛠 Tech Stack
- **Backend**: Python 3
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3
