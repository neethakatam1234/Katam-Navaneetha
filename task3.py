import spacy
nlp = spacy.load("en_core_web_sm")
def chatbot_response(user_input):
    doc = nlp(user_input.lower())
    
    if any(word in ["hi", "hello", "hey", "greetings"] for word in [token.text for token in doc]):
        return "Hello! How can I help you today?"

    if "task" in user_input.lower():
        if "1" in user_input or "one" in user_input:
            return "Task 1 is about fetching data from an API and creating visualizations."
        elif "2" in user_input or "two" in user_input:
            return "Task 2 is about reading data from a file and generating a PDF report."
        elif "3" in user_input or "three" in user_input:
            return "Task 3 is building a chatbot using NLP. Looks like you’re working on it now!"
        elif "4" in user_input or "four" in user_input:
            return "Task 4 is creating a predictive model using scikit-learn."
        else:
            return "There are 4 tasks in total. Which one do you want to know about?"

    
    if "internship" in user_input.lower() or "codtech" in user_input.lower():
        return "Your internship provider is Codtech. Make sure to submit all tasks before the deadline."

    
    if "completed" in user_input.lower() or "done" in user_input.lower():
        return "That’s great! Remember to store your code in GitHub and follow submission guidelines."

    if "bye" in user_input.lower() or "exit" in user_input.lower():
        return "Goodbye! All the best with your internship tasks."

    return "Sorry, I didn't understand that. Can you rephrase?"

print("Bot: Hello! I am your Codtech Internship Assistant. Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Bot:", response)
    if "goodbye" in response.lower():
        break
