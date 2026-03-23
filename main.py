from face_auth import authenticate
from gui import run_gui

def main():
    print("Starting AI Assistant...")

    if not authenticate():
        print("Access Denied ❌")
        return

    print("Access Granted ✅")

    run_gui()

if __name__ == "__main__":
    main()