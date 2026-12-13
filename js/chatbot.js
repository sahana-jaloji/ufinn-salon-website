/* =========================================
   U FINN SALON - AI CHATBOT
   Frontend JavaScript
========================================= */

// FastAPI backend URL
const API_URL = "https://ufinn-salon-website.onrender.com";


document.addEventListener("DOMContentLoaded", () => {

    // Get chatbot elements
    const chatbotToggle = document.getElementById("chatbot-toggle");

    const chatbotWindow = document.getElementById("chatbot-window");

    const chatbotClose = document.getElementById("chatbot-close");

    const chatMessages = document.getElementById("chat-messages");

    const userInput = document.getElementById("user-input");

    const sendButton = document.getElementById("send-button");


    // Check whether all required elements exist
    if (!chatbotToggle ||
        !chatbotWindow ||
        !chatbotClose ||
        !chatMessages ||
        !userInput ||
        !sendButton
    ) {
        console.error("Chatbot HTML elements are missing.");
        return;
    }


    // =====================================
    // OPEN CHATBOT
    // =====================================

    chatbotToggle.addEventListener("click", () => {

        chatbotWindow.classList.add("open");

        userInput.focus();

    });


    // =====================================
    // CLOSE CHATBOT
    // =====================================

    chatbotClose.addEventListener("click", () => {

        chatbotWindow.classList.remove("open");

    });


    // =====================================
    // SEND MESSAGE ON BUTTON CLICK
    // =====================================

    sendButton.addEventListener("click", sendMessage);


    // =====================================
    // SEND MESSAGE ON ENTER KEY
    // =====================================

    userInput.addEventListener("keydown", (event) => {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            sendMessage();

        }

    });


    // =====================================
    // DISPLAY MESSAGE
    // =====================================

    function displayMessage(message, sender) {

        const messageElement = document.createElement("div");

        messageElement.classList.add(sender);

        // textContent prevents HTML injection
        messageElement.textContent = message;

        chatMessages.appendChild(messageElement);

        scrollToBottom();

        return messageElement;

    }


    // =====================================
    // SCROLL TO LATEST MESSAGE
    // =====================================

    function scrollToBottom() {

        chatMessages.scrollTop = chatMessages.scrollHeight;

    }


    // =====================================
    // SEND MESSAGE TO FASTAPI
    // =====================================

    async function sendMessage() {

        const message = userInput.value.trim();

        // Prevent empty messages
        if (!message) return;

        // Prevent multiple requests simultaneously
        if (sendButton.disabled) return;


        // Display user's message
        displayMessage(message, "user-message");


        // Clear input
        userInput.value = "";


        // Disable send button
        sendButton.disabled = true;

        userInput.disabled = true;


        // Display loading message
        const loadingMessage = displayMessage(
            "Thinking...",
            "bot-message"
        );


        try {

            // Send request to FastAPI
            const response = await fetch(API_URL, {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    message: message
                })

            });


            // Convert response into JSON
            const data = await response.json();

            // Show API errors instead of hiding them behind a generic message
            if (!response.ok) {
                throw new Error(
                    data.detail || `Chat API returned HTTP ${response.status}.`
                );
            }


            // Remove loading message
            loadingMessage.remove();


            // Display AI response
            if (data.answer) {

                displayMessage(
                    data.answer,
                    "bot-message"
                );

            } else {

                displayMessage(
                    "Sorry, I couldn't generate an answer. Please try again.",
                    "bot-message"
                );

            }


        } catch (error) {

            console.error("Chatbot Error:", error);


            // Remove loading message
            loadingMessage.remove();


            // Display error message
            const errorMessage = error instanceof TypeError
                ? "I can't reach the chatbot API. Check that the backend is running at http://127.0.0.1:8000 and that CORS allows http://localhost:3000."
                : error.message || "Sorry, I couldn't generate an answer. Please try again.";

            displayMessage(errorMessage, "bot-message");

        } finally {

            // Enable input and button again
            sendButton.disabled = false;

            userInput.disabled = false;

            userInput.focus();

            scrollToBottom();

        }

    }

});