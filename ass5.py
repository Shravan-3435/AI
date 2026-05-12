def chatbot(): 
    print("Chatbot: Hello! Welcome to Customer Support.") 
    print("Type 'exit' to end the chat.\n") 
    while True: 
        user = input("You: ").lower() 
        if user == "exit": 
            print(" Chatbot: Thank you! Have a nice day ") 
            break 
        elif "hello" in user or "hi" in user: 
            print("Chatbot: Hello! How can I help you?") 
        elif "price" in user: 
            print("Chatbot: Our products range from ₹500 to ₹5000.") 
        elif "hours" in user or "open" in user: 
            print("Chatbot: We are open from 9 AM to 9 PM.") 
        elif "location" in user or "where" in user: 
            print("Chatbot: We are located in Pune, Maharashtra.") 
        elif "return" in user: 
            print("Chatbot: You can return a product within 7 days.") 
        elif "contact" in user: 
            print("Chatbot: You can call us at 9876543210.") 
        else: 
            print("Chatbot: Sorry, I didn't understand that. Can you rephrase?") 
chatbot()