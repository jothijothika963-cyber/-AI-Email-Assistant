import streamlit as st

st.set_page_config(page_title="AI Email Assistant", page_icon="📧")

st.title("📧 AI Email Assistant")
st.write("Create professional email replies easily!")

email = st.text_area("Paste the email you received:")

style = st.selectbox(
    "Choose reply style",
    ["Professional", "Friendly", "Short"]
)

if st.button("Generate Reply"):
    if email.strip():
        if style == "Professional":
            reply = f"""Dear Sir/Madam,

Thank you for your email.

I appreciate your message and will review the details.

Best regards."""
        elif style == "Friendly":
            reply = """Hello!

Thank you for reaching out.
I appreciate your message.

Best wishes!"""
        else:
            reply = """Thank you for your email.
I will get back to you soon."""

        st.subheader("Generated Reply")
        st.text_area("Your reply:", reply, height=180)
        st.success("Reply generated successfully!")
    else:
        st.warning("Please enter an email first.")
