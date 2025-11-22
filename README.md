# Frontend for Multi-Agent Tourism System

This project contains the React frontend for the Multi-Agent Tourism System. It provides a user interface to interact with the backend API to get weather information and tourist attractions for a given place.

## How to Run

Before running the frontend, ensure the backend server is already running. Refer to the `backend/README.md` for instructions on how to start the backend.

### 1. Using VS Code Integrated Terminal

The recommended way to run this project is using the integrated terminal in VS Code.

*   **Open the Project in VS Code:**
    *   Launch VS Code.
    *   Go to `File` > `Open Folder...` and select the root directory of your project (`multi-agent-tourism-system`).
*   **Open a New Terminal:**
    *   Go to `Terminal` > `New Terminal` (or press `Ctrl+Shift+` `` ` ``).
*   **Navigate to the Frontend Directory:**
    ```bash
    cd frontend
    ```
*   **Start the Frontend Development Server:**
    ```bash
    .\start.bat
    ```
    (or `npm start` if `start.bat` is not found or you prefer direct npm command)

    The application will typically open in your default web browser at `http://localhost:3000`. If port `3000` is already in use, it will suggest another port (e.g., `http://localhost:3001`). Make sure to use the URL indicated in your terminal.

### 2. Using a Standard Command Prompt/Terminal

*   **Navigate to the Frontend Directory:**
    ```bash
    cd path\to\your\project\multi-agent-tourism-system\frontend
    ```
*   **Start the Frontend Development Server:**
    ```bash
    .\start.bat
    ```
    (or `npm start`)

    The application will open in your default web browser at the indicated URL (e.g., `http://localhost:3000` or `http://localhost:3001`).

## How to Interact with the Application

Once the frontend application is running in your browser:

1.  **Enter a Place Name:** You will see an input field with the placeholder "Enter a place to visit (e.g., Bangalore)". Type the name of the city, town, or district you wish to plan a trip for (e.g., "Udupi", "Bangalore", "London").
2.  **Click "Plan My Trip":** After entering the place name, click the "Plan My Trip" button.
3.  **View the Response:** The application will display the weather information and/or a list of tourist attractions for the entered place, formatted clearly below the input field.

**Example Input:**
`Udupi`
`Bangalore`
`London`

**Expected Output:**
The response will include current weather conditions and a list of tourist attractions, each on a new line, based on the information retrieved from the backend.

---

This project was bootstrapped with [Create React App](https://github.com/facebook/create-react-app).




# Backend for Multi-Agent Tourism System

This project contains the FastAPI backend for the Multi-Agent Tourism System. It orchestrates various AI agents (Weather, Places) to provide tourism information based on user queries.

## Setup and Installation

1.  **Navigate to the Backend Directory:**
    Open your terminal or command prompt and change to the `backend` directory:
    ```bash
    cd path\to\your\project\multi-agent-tourism-system\backend
    ```

2.  **Install Dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    # Create a virtual environment (if you don't have one)
    python -m venv venv
    # Activate the virtual environment
    # On Windows:
    .\venv\Scripts\activate
    # On macOS/Linux:
    # source venv/bin/activate

    # Install required packages
    pip install -r requirements.txt
    ```

## How to Run

### 1. Using VS Code Integrated Terminal

*   **Open the Project in VS Code:**
    *   Launch VS Code.
    *   Go to `File` > `Open Folder...` and select the root directory of your project (`multi-agent-tourism-system`).
*   **Open a New Terminal:**
    *   Go to `Terminal` > `New Terminal` (or press `Ctrl+Shift+` `` ` ``).
*   **Navigate to the Backend Directory:**
    ```bash
    cd backend
    ```
*   **Activate Virtual Environment (if used):**
    ```bash
    .\venv\Scripts\activate
    ```
*   **Start the Backend Server:**
    ```bash
    .\start.bat
    ```
    (or `uvicorn main:app --host 0.0.0.0 --port 8000 --reload` if `start.bat` is not found or you prefer the direct uvicorn command)

    The backend server will start and typically listen on `http://0.0.0.0:8000`. You will see output indicating that Uvicorn is running.

### 2. Using a Standard Command Prompt/Terminal

*   **Navigate to the Backend Directory:**
    ```bash
    cd path\to\your\project\multi-agent-tourism-system\backend
    ```
*   **Activate Virtual Environment (if used):**
    ```bash
    .\venv\Scripts\activate
    ```
*   **Start the Backend Server:**
    ```bash
    .\start.bat
    ```
    (or `uvicorn main:app --host 0.0.0.0 --port 8000 --reload`)

## API Endpoints

*   **GET `/`**: Basic health check. Returns `{"message": "Welcome to the Tourism AI Agent Backend!"}`
*   **POST `/plan_trip`**: Main endpoint for trip planning.
    *   **Request Body (JSON):**
        ```json
        {
            "place": "Your City/District Name",
            "query_type": "all" // Optional: "weather", "places", or "all" (default)
        }
        ```
    *   **Response:** A JSON object containing the requested tourism information.

## Troubleshooting

*   If the frontend cannot connect to the backend, ensure the backend server is running and check the terminal output for any errors.
*   CORS issues: The backend is configured to allow requests from `http://localhost:3000` and `http://localhost:3001`. If your frontend is running on a different port, you will need to update the `origins` list in `main.py`.
