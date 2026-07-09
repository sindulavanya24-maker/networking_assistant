# Networking Assistant
https://networkingassistant-cfrjyx3h5swhms3xmsnen7.streamlit.app/
A comprehensive networking assistance application with proper project structure and architecture.

## Project Structure

```
networking_assistant/
├── docs/
│   └── ER_Diagram.png          # Entity Relationship Diagram
├── services/
│   └── main.py                 # Main service module
└── README.md                   # Project documentation
```

## ER Diagram

The ER Diagram shows the data model relationships:
- **Users** - User accounts and profiles
- **Connections** - Network connections between users
- **Messages** - Communication between users
- **Sessions** - User session tracking

See `docs/ER_Diagram.png` for the visual representation.

## Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/sindulavanya24-maker/networking_assistant.git

# Navigate to project directory
cd networking_assistant

# Install dependencies (when available)
pip install -r requirements.txt
```

### Running the Application

```bash
# Run the main service
python services/main.py
```

## Development

This project follows clean architecture principles with proper separation of concerns.

## License

MIT License - See LICENSE file for details
