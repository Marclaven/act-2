try:
  
    username = input("Enter Username: ")
    age_input = input("Enter Age: ")
    
 
    age = int(age_input)

   
    with open("users.txt", "a") as file:
        file.write(f"{username} - {age}\n")
    print("Data saved successfully!")

except ValueError:
   
    print("Error: Age must be a valid number.")

except Exception as e:
    
    print(f"An unexpected error occurred: {e}")

else:
    
    print("\n--- Saved Users ---")
    try:
        with open("users.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No users found yet.")

finally:
   
    print("System complete.")