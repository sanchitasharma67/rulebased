import re,random
from colorama import Fore,init 
init(autoreset=True) 

destinations = { 
    "beaches ": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Mount Everest","Swiss Alps","rocky mountains"],
    "cities": ["Tokyo","Paris","New York"]

}
jokes = {
    "Why dont't programmers like nature? Too many bugs! ",
    "why did the computer go to the doctor, Becuz it had a virus!!!111!",
    "Why do travelers always feel warm becuz of all their hot spots!"
    
}
def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend_destination():
    print(Fore.YELLOW + "I am travelbot i can help. you with travel recommendations plz tell me where do u want to go? mountain,beach or cities :) ")
    preference=normalize_input(input("Enter your preference: "))
    if preference in destinations:

        suggestions = random.choice(destinations[preference])
        print(Fore.YELLOW + f"Based on yo input i would recommend you to visit {suggestions}")
        answer=input("Do you want another suggestion? (yes/no): ")
        if answer.lower() == "yes":
            print(Fore.YELLOW + "Noice enjoy it there")
        elif answer.lower() == "no":
            print(Fore.YELLOW + "No worries, enjoy your trip!")
        else:
            print(Fore.RED + "Invalid input plz respond with yes or no breh")
    else:
        print(Fore.RED + "Invalid preference choose from mountains beach or cities breh")
        recommend_destination()  




def packinng_tips():
    print(Fore.YELLOW + "I can provide you with packing tips based on your destination and duration of stay.")
    location = normalize_input(input("Enter your destination: "))
    duration = normalize_input(input("Enter the duration of your stay (in days): "))
    print(Fore.YELLOW + "Remember to pack essentials like clothing, toiletries, and any specific items you may need for your destination. Safe travels!")
    

def tell_joke():
    joke = random.choice(list(jokes))
    print(Fore.YELLOW + f"Here's a joke for you: {joke}")

def display_help():
    print(Fore.YELLOW + "I can help you with travel recommendations, packing tips, and even tell you a joke! Just type 'recommend', 'pack', or 'joke' to get started, or you can exit by typing 'exit' or even help with 'help' ' ")

def chat():
    print(Fore.YELLOW + "Hello! I am TravelBot. How can I assist you today?")
    while True:
        user_input = normalize_input(input("You: "))
        if user_input == "recommend":
            recommend_destination()
        elif user_input == "pack":
            packinng_tips()
        elif user_input == "joke":
            tell_joke()
        elif user_input == "help":
            display_help()
        elif user_input == "exit":
            print(Fore.YELLOW + "Goodbye! Safe travels!")
            break
        else:
            print(Fore.RED + "I didn't understand that. Type 'help' for options.")

if __name__ == "__main__":
  
  chat()