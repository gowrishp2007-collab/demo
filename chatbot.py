
import streamlit as st
from google import genai

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Gemini AI Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        for image in message.get("images", []):
            st.image(image["data"], width=250)

# Chat input with image upload inside
prompt = st.chat_input(
    "Ask anything...",
    accept_file="multiple",
    file_type=["png", "jpg", "jpeg"]
)

# Process user message
if prompt:

    question = prompt.text
    uploaded_files = prompt.files

    if question.strip() or uploaded_files:

        # Prepare user message
        user_message = {
            "role": "user",
            "content": question,
            "images": []
        }

        for uploaded_file in uploaded_files:

            image_data = uploaded_file.getvalue()

            user_message["images"].append({
                "data": image_data,
                "mime_type": uploaded_file.type
            })

        st.session_state.messages.append(user_message)

        # Display user message
        with st.chat_message("user"):

            st.write(question)

            for image in user_message["images"]:
                st.image(image["data"], width=250)

        # Generate Gemini response
        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

                contents = []

                for message in st.session_state.messages:

                    parts = []

                    if message["content"].strip():
                        parts.append(
                            genai.types.Part.from_text(
                                text=message["content"]
                            )
                        )

                    for image in message.get("images", []):

                        parts.append(
                            genai.types.Part.from_bytes(
                                data=image["data"],
                                mime_type=image["mime_type"]
                            )
                        )

                    if message["role"] == "user":

                        contents.append(
                            genai.types.Content(
                                role="user",
                                parts=parts
                            )
                        )

                    else:

                        contents.append(
                            genai.types.Content(
                                role="model",
                                parts=parts
                            )
                        )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents
                )

                answer = response.text

                st.write(answer)

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "images": []
        })
