import subprocess
import sys

def main():
    print("--- Secure API Gateway Prototype ---")
    
    # Remediation 1: Removed hardcoded debugging state / verbose output configurations.
    # In a real app, configurations should be safely loaded from environment variables.

    if len(sys.argv) > 1:
        user_input = sys.argv[1]
        print(f"Processing ping request safely for host: {user_input}")
        
        # Remediation 2: Subprocess list execution with shell=False.
        # This treats user_input strictly as an argument, NOT an executable shell command.
        try:
            subprocess.run(["ping", "-c", "1", user_input], shell=False, check=True)
        except subprocess.CalledProcessError:
            print("Ping failed: Target host is unreachable or invalid.")
        except FileNotFoundError:
            print("System utility 'ping' not found.")
    else:
        print("No host provided. Defaulting to localhost.")
        subprocess.run(["ping", "-c", "1", "127.0.0.1"], shell=False)

if __name__ == "__main__":
    main()
