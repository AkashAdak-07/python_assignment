import logging
from datetime import datetime

logging.basicConfig(
    filename="user_activity.log",          # Log file name
    level=logging.INFO,                    # Log level
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class UserActivityLogger:
    def __init__(self, username):
        self.username = username
        logging.info(f"User '{self.username}' session started.")

    def log_action(self, action: str):
        """Logs any activity the user performs"""
        logging.info(f"User '{self.username}' performed action: {action}")

    def logout(self):
        """Logs user logout"""
        logging.info(f"User '{self.username}' logged out.")
        print("Logout successful!")

def main():
    username = input("Enter username: ")
    user = UserActivityLogger(username)

    while True:
        print("\n--- User Activity Menu ---")
        print("1. View Dashboard")
        print("2. Upload File")
        print("3. Delete File")
        print("4. Logout and Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Opening dashboard...")
            user.log_action("Viewed Dashboard")

        elif choice == "2":
            print("Uploading file...")
            user.log_action("Uploaded a file")

        elif choice == "3":
            print("Deleting file...")
            user.log_action("Deleted a file")

        elif choice == "4":
            user.logout()
            break

        else:
            print("Invalid option!")
            user.log_action("Entered invalid option")


if __name__ == "__main__":
    main()
