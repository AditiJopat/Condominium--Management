# Condominium Management System

A comprehensive Flask web application for managing condominium operations including tenant management, event scheduling, feedback collection, and facility management.

## Features

- **User Authentication**: Multi-role login system (Admin, Tenant, Owner, Resident Manager, Cultural Secretary)
- **Event Management**: Create and display events with notifications
- **Feedback System**: Collect and manage feedback from residents
- **Facility Management**: Gym, swimming pool, cultural activities, and sports management
- **Document Management**: Upload and manage documents and attachments
- **Hit Counter**: Track page visits and analytics
- **Responsive Design**: Mobile-friendly interface with Bootstrap

## Technologies Used

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **File Upload**: Werkzeug secure file handling
- **Session Management**: Flask sessions

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/venkatmadhu21/Condominium--Management.git
   cd Condominium--Management
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up MySQL database:
   - Create a database named `athashri`
   - Update database credentials in `app.py`
   - Run the necessary SQL scripts to create tables

5. Run the application:
   ```bash
   python app.py
   ```

6. Open your browser and navigate to `http://localhost:5000`

## Database Schema

The application uses the following main tables:
- `login`: User authentication and roles
- `feedback`: Feedback collection
- `events`: Event management
- `HitCounter`: Page visit tracking

## Project Structure

```
flask_app/
├── app.py              # Main Flask application
├── templates/          # HTML templates
│   ├── home.html
│   ├── login.html
│   ├── admin.html
│   ├── tenant.html
│   └── ...
├── static/            # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
├── uploads/           # File uploads directory
└── requirements.txt   # Python dependencies
```

## Usage

1. **Admin**: Manage users, view feedback, system administration
2. **Tenant**: View events, submit feedback, access facilities
3. **Owner**: Property management features
4. **Resident Manager**: Building management operations
5. **Cultural Secretary**: Create and manage events

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License.

## Contact

For any questions or support, please contact the development team.