# Client Query Management System

A Streamlit-based web application for managing client queries with role-based access (Client and Support team).

## Features

- **User Registration & Authentication**: Secure user registration and login with role-based access
- **Client Dashboard**: Submit queries with email, mobile number, heading, and description
- **Support Dashboard**: View all queries and manage their status (Open/Closed)
- **MySQL Database**: Persistent data storage with proper schema

## Tech Stack

- **Frontend**: Streamlit
- **Database**: MySQL
- **Backend**: Python 3.8+
- **Dependencies**: See `requirment.txt`

## Project Structure

```
├── app.py                 # Main Streamlit application
├── auth.py               # Authentication functions (login, register)
├── client.py             # Client-side page functionality
├── support.py            # Support team dashboard functionality
├── db.py                 # Database configuration and initialization
├── requirment.txt        # Python dependencies
├── .env.example          # Environment variables template
└── .gitignore            # Git ignore patterns
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- MySQL Server running locally or accessible
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Project Client query"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirment.txt
   ```

4. **Configure environment variables**
   - Copy `.env.example` to `.env`
   - Update the values in `.env` with your MySQL credentials:
     ```
     DB_HOST=localhost
     DB_USER=root
     DB_PASSWORD=your_mysql_password
     DB_NAME=client_query_db
     ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

The application will open in your default browser at `http://localhost:8501`

## Usage

### For Clients
1. Register with a username, password, and select "Client" role
2. Log in with your credentials
3. Submit queries with email, mobile number, heading, and description
4. View confirmation after successful submission

### For Support Team
1. Register with a username, password, and select "Support" role
2. Log in with your credentials
3. View all client queries in the dashboard
4. Enter a Query ID and click "Close Query" to update status

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE,
    hashed_password VARCHAR(255),
    role VARCHAR(20)
)
```

### Queries Table
```sql
CREATE TABLE queries (
    query_id INT AUTO_INCREMENT PRIMARY KEY,
    mail_id VARCHAR(100),
    mobile_number VARCHAR(15),
    query_heading VARCHAR(255),
    query_description TEXT,
    status VARCHAR(20),
    query_created_time DATETIME,
    query_closed_time DATETIME
)
```

## Security Notes

- Passwords are hashed using SHA-256
- Environment variables are used for sensitive configuration
- Never commit `.env` file to version control (use `.env.example` as template)
- Ensure MySQL server is secured with strong credentials

## Future Enhancements

- Email notifications for query status updates
- Advanced filtering and search functionality
- Analytics dashboard
- Query category/priority levels
- File attachment support
- API endpoints for integrations

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please open an issue in the repository.
