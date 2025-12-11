def chatbot_reply(message):
    msg = message.lower()

    # Greeting
    if any(word in msg for word in ["hi", "hello", "hey"]):
        return "Hello! How can I help you today?"

    # About
    if "your name" in msg:
        return "I am your rule-based chatbot."

    # Help
    if msg == "help":
        return "You can ask: hi, services, track order, book appointment, contact."

    # Services
    if "services" in msg:
        return "We offer: Booking, Tracking, Customer support."

    # Track order
    if "track" in msg:
        return "Please enter your order ID."

    # Default
    return "Sorry, I don't understand. Type 'help' to see available commands."
