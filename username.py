def main():
    try:
        username = input("Enter Username: ")
        age_input = input("Enter Age: ")
        age = int(age_input)

        with open("users.txt", "a") as file:
            file.write(f"{username} - {age}\n")
        
        print("\nData saved successfully!")

    except ValueError:
        print("\nError: Please enter a valid number for age.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

    else:
        print("\n--- Current Saved Users ---")
        try:
            with open("users.txt", "r") as file:
                content = file.read()
                if content:
                    print(content.strip())
                else:
                    print("The file is currently empty.")
        except FileNotFoundError:
            print("No data file found yet.")

    finally:
        print("\nSystem complete.")

if __name__ == "__main__":
    main()