import os
import sys

def main():
    print("--- Secure API Gateway Prototype ---")
    debug_mode = True 
    
    if debug_mode:
        print("[DEBUG MODE] Verbose logging enabled.")

    if len(sys.argv) > 1:
        user_input = sys.argv[1]
        print(f"Processing ping request for host: {user_input}")
        # Critical Vulnerability: Unsanitized input
        os.system(f"ping -c 1 {user_input}") 
    else:
        print("No host provided. Defaulting to localhost.")
        os.system("ping -c 1 127.0.0.1")

if __name__ == "__main__":
    main()