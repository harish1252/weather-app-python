Weather App 🌤️
A simple Python weather application that fetches current weather information for any city using the OpenWeatherMap API.

Features
🌍 Get weather information for any city worldwide
🌡️ Display temperature in Celsius
☀️ Shows current weather conditions
🔒 Secure API key handling with environment variables
Prerequisites
Python 3.6 or higher
OpenWeatherMap API key (free)
Installation
Clone this repository
bash
git clone https://github.com/YOUR_USERNAME/weather-app-python.git
cd weather-app-python
Install required packages
bash
pip install -r requirements.txt
Get your API key
Go to OpenWeatherMap
Sign up for a free account
Generate your API key
Set up environment variables
Create a .env file in the project root
Add your API key:
OPENWEATHER_API_KEY=your_actual_api_key_here
Usage
Run the application:

bash
python app.py
Enter a city name when prompted, and get instant weather information!

Example Output
Enter the name of a city: London
The weather in London is Clouds with a temperature of 15°C.
File Structure
weather-app-python/
├── app.py              # Main application file
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (not tracked by git)
├── .gitignore         # Git ignore file
└── README.md          # This file
Dependencies
requests - For making HTTP API calls
python-dotenv - For loading environment variables
Security Note
⚠️ Never commit your .env file to version control! Your API key should remain private.

Contributing
Fork the repository
Create a feature branch
Make your changes
Submit a pull request
License
This project is open source and available under the MIT License.

Troubleshooting
API key not found error:

Make sure your .env file exists in the project root
Check that your API key is correctly formatted in the .env file
Ensure there are no extra spaces around the equals sign
API request failed:

Check your internet connection
Verify your API key is valid and active
Make sure you haven't exceeded the free tier limits
Contact
If you have any questions or suggestions, feel free to open an issue on GitHub!

Made with ❤️ and Python

