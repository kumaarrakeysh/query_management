# Client Query Management System

A Streamlit-based web application for managing client queries. It allows clients to register, log in, raise queries, and track their status. Support agents can also log in to view and manage these queries.

## Code Structure

The project is structured as a multipage Streamlit application with a MySQL database backend.

### Main File
- `app.py`: The entry point for the Streamlit application. It sets up the main page and provides navigation instructions to use the sidebar for accessing other pages.

### Pages Directory (`pages/`)
Streamlit uses the `pages/` directory for multipage apps. Each file here represents a separate page in the application.
- `1_Register.py`: Handles new user registration, capturing their details and storing them securely.
- `2_Login.py`: Manages user authentication for both clients and support agents.
- `3_Client_Dashboard.py`: Dashboard for clients to view their existing queries and submit new ones.
- `4_Support_Dashboard.py`: Dashboard for support agents to review all client queries, update their status, and manage resolutions.

### Utilities and Configuration
- `db_config.py`: Contains database configuration and the connection setup (`get_connection`) to connect to the MySQL database (`client_query_db`).
- `utils.py`: Includes helper functions used across the application, such as:
  - `hash_password(password)`: For securely hashing user passwords.
  - `generate_query_id()`: For automatically generating unique Query IDs (e.g., Q001, Q002).
  - `fetch_queries()`: Retrieves query data from the database into a pandas DataFrame and calculates resolution times.
- `data_import.py`: A script used to seed the initial database with query data. It reads `initial_queries.csv` and inserts the records into the `queries` table.
- `initial_queries.csv`: The initial dataset containing sample queries.

### Dependencies
- `requirements.txt`: Lists all the Python packages required to run the project.

## Setup and Installation

1. **Setup Database**: Ensure your MySQL server is running. Create the specified MySQL database.
2. **Run Data Import**: Seed the initial database with query data by running the data import script:
   ```bash
   python data_import.py
   ```
3. **Run the Application**: Start the Streamlit app:
   ```bash
   streamlit run app.py
   ```
