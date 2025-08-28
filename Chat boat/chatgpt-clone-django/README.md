# ChatGPT Clone Django

This project is a simple clone of ChatGPT using the OpenAI API, built with Django. It allows users to interact with a chat interface and receive responses from the AI model.

## Project Structure

The project consists of the following files and directories:

- `manage.py`: Command-line utility for interacting with the Django project.
- `requirements.txt`: Lists the Python packages required for the project.
- `README.md`: Documentation for the project.
- `.env.example`: Template for environment variables.
- `.gitignore`: Specifies files and directories to be ignored by Git.
- `chatgpt_clone/`: Main Django application directory containing settings and configuration files.
- `chat/`: Django app for handling chat functionality, including views, models, and templates.
- `docs/`: Documentation for available models from Hugging Face and GitHub.

## Setup Instructions

1. **Set up a virtual environment**:
   - Create a virtual environment using `python -m venv venv`.
   - Activate the virtual environment:
     - On Windows: `venv\Scripts\activate`
     - On macOS/Linux: `source venv/bin/activate`

2. **Install the required packages**:
   - Run the following command to install the necessary packages:
     ```
     pip install -r requirements.txt
     ```

3. **Create a `.env` file**:
   - Copy `.env.example` to `.env` and add your OpenAI API key and other necessary environment variables.

4. **Run migrations**:
   - Apply database migrations using:
     ```
     python manage.py migrate
     ```

5. **Start the development server**:
   - Run the server with the following command:
     ```
     python manage.py runserver
     ```

6. **Access the application**:
   - Open your web browser and go to `http://127.0.0.1:8000/` to interact with the chat interface.

## Usage

Once the application is running, you can send messages to the AI model and receive responses in real-time. The chat history will be displayed, allowing you to see the conversation flow.

## Additional Information

For more details on available models from Hugging Face and GitHub, refer to the `docs/huggingface_models.md` file.