
from datetime import datetime
import requests


def generate_log(data):
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Log data must be a list.")

    # STEP 2: Generate a filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write log entries into the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Print confirmation
    print(f"Log written to {filename}")

    return filename


def fetch_data():
    """Fetch a sample post from JSONPlaceholder API."""
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=10
        )

        if response.status_code == 200:
            return response.json()

        return {}

    except requests.RequestException as error:
        print(f"Error fetching data: {error}")
        return {}


if __name__ == "__main__":
    # Fetch data from the API
    post = fetch_data()

    # Prepare log entries
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported",
        f"Fetched post title: {post.get('title', 'No title found')}"
    ]

    # Generate the log file
    generate_log(log_data)

    # Display the fetched title
    print("Fetched Post Title:", post.get("title", "No title found"))
