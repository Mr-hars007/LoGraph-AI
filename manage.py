#!/usr/bin/env python
import os
import sys
import subprocess
import time
import webbrowser
# Add Docker Desktop to system PATH if running on Windows (fallback path matching user environment)
docker_bin = r"C:\Users\hars1\AppData\Local\Programs\DockerDesktop\resources\bin"
if os.path.exists(docker_bin) and docker_bin not in os.environ.get("PATH", ""):
    os.environ["PATH"] = docker_bin + os.pathsep + os.environ.get("PATH", "")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def check_docker():
    try:
        res = subprocess.run(["docker", "info"], capture_output=True, text=True)
        return res.returncode == 0
    except Exception:
        return False

def run_cmd(cmd, wait=True):
    print(f"\n> Running: {' '.join(cmd)}")
    try:
        if wait:
            res = subprocess.run(cmd)
            return res.returncode == 0
        else:
            subprocess.Popen(cmd)
            return True
    except Exception as e:
        print(f"Error running command: {e}")
        return False

def select_logs_submenu():
    while True:
        clear_screen()
        print("=== LoGraph AI Container Logs Menu ===")
        print("1. All Containers (Follow)")
        print("2. Central Backend (lograph-backend)")
        print("3. AI Service (lograph-ai-service)")
        print("4. Frontend Nginx (lograph-frontend)")
        print("5. Frontend Microservice (ms-fe)")
        print("6. Backend Microservice (ms-be)")
        print("7. Database Microservice (ms-db)")
        print("8. Go Back")
        print("=====================================")
        choice = input("Select a service (1-8): ").strip()
        
        if choice == "8":
            break
            
        service_map = {
            "1": [],
            "2": ["lograph-backend"],
            "3": ["lograph-ai-service"],
            "4": ["lograph-frontend"],
            "5": ["microservice-fe"],
            "6": ["microservice-be"],
            "7": ["microservice-db"]
        }
        
        if choice in service_map:
            args = ["docker", "compose", "logs", "-f", "--tail=50"] + service_map[choice]
            try:
                subprocess.run(args)
            except KeyboardInterrupt:
                print("\nLogs stream stopped.")
                time.sleep(1)
        else:
            print("Invalid selection.")
            time.sleep(1)

def select_portals_submenu():
    while True:
        clear_screen()
        print("=== LoGraph AI Microservice Portals ===")
        print("1. Open GNN Operations Dashboard (http://localhost:8080)")
        print("2. Open Expo 3D Studio (http://localhost:8080/expo.html)")
        print("3. Open Aura Ecommerce Consumer Store (http://localhost:8080/store.html)")
        print("4. Open Real-Time Microservice Traffic Controller (http://localhost:8080/traffic.html)")
        print("5. Open MS FE Portal (http://localhost:8001)")
        print("6. Open MS BE Portal (http://localhost:8002)")
        print("7. Open MS DB Portal (http://localhost:8003)")
        print("8. Go Back")
        print("======================================")
        choice = input("Select an endpoint (1-8): ").strip()
        
        url_map = {
            "1": "http://localhost:8080",
            "2": "http://localhost:8080/expo.html",
            "3": "http://localhost:8080/store.html",
            "4": "http://localhost:8080/traffic.html",
            "5": "http://localhost:8001",
            "6": "http://localhost:8002",
            "7": "http://localhost:8003"
        }
        
        if choice == "8":
            break
        elif choice in url_map:
            print(f"Opening {url_map[choice]} in browser...")
            webbrowser.open(url_map[choice])
            time.sleep(1)
        else:
            print("Invalid selection.")
            time.sleep(1)

def main():
    if not check_docker():
        print("[ERROR] Docker daemon is not running or 'docker' command is unavailable.")
        print("Please launch Docker Desktop and add Docker bin files to your system PATH.")
        sys.exit(1)
        
    while True:
        clear_screen()
        print("=== LoGraph AI CLI Automation Manager ===")
        print("1. Start Stack (docker compose up -d)")
        print("2. Stop Stack & Wipe Volumes (docker compose down -v)")
        print("3. Stop Stack (docker compose down)")
        print("4. Rebuild & Start Stack (docker compose up --build -d)")
        print("5. Show Service Status (docker compose ps)")
        print("6. View Service Logs (Submenu)")
        print("7. Access Web Portals & Dashboards (Submenu)")
        print("8. Connect to PostgreSQL CLI Shell")
        print("9. Run E2E Verification Integration Test")
        print("10. Generate & Cache Hardware Store Images (frontend/cache)")
        print("0. Exit")
        print("========================================")
        choice = input("Enter choice (0-10): ").strip()
        
        if choice == "0":
            print("Exiting manager. Goodbye!")
            break
        elif choice == "1":
            run_cmd(["docker", "compose", "up", "--build", "-d", "--remove-orphans"])
            input("\nPress Enter to continue...")
        elif choice == "2":
            run_cmd(["docker", "compose", "down", "-v", "--remove-orphans"])
            input("\nPress Enter to continue...")
        elif choice == "3":
            run_cmd(["docker", "compose", "down", "--remove-orphans"])
            input("\nPress Enter to continue...")
        elif choice == "4":
            run_cmd(["docker", "compose", "up", "--build", "-d", "--remove-orphans"])
            input("\nPress Enter to continue...")
        elif choice == "5":
            run_cmd(["docker", "compose", "ps"])
            input("\nPress Enter to continue...")
        elif choice == "6":
            select_logs_submenu()
        elif choice == "7":
            select_portals_submenu()
        elif choice == "8":
            print("\nConnecting to PostgreSQL CLI shell. Type '\\q' to exit.")
            cmd = ["docker", "compose", "exec", "-it", "lograph-database", "psql", "-U", "postgres", "-d", "lograph"]
            try:
                # Need shell=True on windows to execute interactive exec cleanly in cmd/powershell
                subprocess.run(cmd)
            except Exception as e:
                print(f"Error launching PostgreSQL console: {e}")
            input("\nPress Enter to continue...")
        elif choice == "9":
            run_cmd([sys.executable, "test_e2e.py"])
            input("\nPress Enter to continue...")
        elif choice == "10":
            cache_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scripts", "cache_store_images.py")
            run_cmd([sys.executable, cache_script, "--download"])
            input("\nPress Enter to continue...")
        else:
            print("Invalid choice. Try again.")
            time.sleep(1)

if __name__ == "__main__":
    main()
