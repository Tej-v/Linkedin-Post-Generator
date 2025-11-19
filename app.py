import streamlit as st
import streamlit.components.v1 as components

def copy_button(text_to_copy):
    """Create a button that copies text to clipboard using JavaScript"""
    copy_script = f"""
        <script>
        function copyToClipboard() {{
            const text = `{text_to_copy}`;
            navigator.clipboard.writeText(text).then(function() {{
                alert('✅ Copied to clipboard!');
            }}, function(err) {{
                alert('❌ Failed to copy. Please copy manually.');
            }});
        }}
        </script>
        <button onclick="copyToClipboard()" style="
            background-color: #FF4B4B;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
        ">
            📋 Copy to Clipboard
        </button>
    """
    components.html(copy_script, height=60)

from utils.openai_helper import generate_linkedin_post

#Page Configuration
st.set_page_config(
    page_title = "LinkedIn Post Generator",
    page_icon = "📝",
    layout = "wide"
)

#Title and Description
st.title("📝 LinkedIn Post Generator")
st.markdown("Generate engaging LinkedIn Posts Powered by AI!")

#Sidebar for Inputs
st.sidebar.header("🎯 Post Configuration")

#Input fields
topic = st.sidebar.text_input(
    "Topic",
    placeholder="e.g., AI in healthcare",
    help="What do you want to write about?"
)

tone = st.sidebar.selectbox(
    "Tone",
    ["casual", "professional"],
    help="Choose the writing style"
)

length = st.sidebar.selectbox(
    "Length",
    ["short", "medium", "long"],
    help="How long should the post be?"
) 

# Advanced settings
st.sidebar.header("⚙️ Advanced Settings")

temperature = st.sidebar.slider(
    "Temperature (Creativity)",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1,
    help="Higher = more creative, Lower = more focused"
)

top_p = st.sidebar.slider(
    "Top P (Nucleus Sampling)",
    min_value=0.0,
    max_value=1.0,
    value=1.0,
    step=0.1,
    help="Controls diversity of word choices"
)

# Generate button
if st.sidebar.button("🚀 Generate Post", type="primary"):
    if not topic:
        st.error("⚠️ Please enter a topic!")
    elif len(topic) < 3:
        st.error("⚠️ Topic too short! Please be more specific.")
    else:
        # Show what settings are being used
        st.info(f"🎯 Generating {tone} post about '{topic}' with creativity level {temperature}")
        
        with st.spinner("✨ AI is crafting your perfect LinkedIn post..."):
            try:
                # Generate the post
                post = generate_linkedin_post(
                    topic=topic,
                    tone=tone,
                    length=length,
                    temperature=temperature,
                    top_p=top_p
                )
                
                # Success!
                st.success("✅ Post generated successfully!")
                st.balloons()  # Fun celebration!
                
                # Display the post
                st.markdown("### 📝 Your LinkedIn Post:")
                st.markdown(post)
                
                # Copy section
                st.markdown("---")
                st.markdown("### 📋 Copy Your Post")

                # Show the post in a text area for reference
                st.text_area(
                    "Your generated post:",
                    post,
                    height=250,
                    label_visibility="collapsed",
                    key="post_display"
                )

                # JavaScript copy button
                copy_button(post)

                # Backup instructions
                st.caption("💡 If the button doesn't work, click in the box above and press Ctrl+A → Ctrl+C")

            except Exception as e:
                st.error(f"❌ Error generating post: {str(e)}")
                st.info("💡 Try adjusting your settings or check your internet connection.")


# Instructions in main area
if "post" not in locals():
    st.info("""
    👈 **Get started:**
    1. Enter a topic in the sidebar
    2. Choose your tone and length
    3. Adjust creativity settings (optional)
    4. Click "Generate Post"
    """)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: gray; padding: 20px;'>
    <p>Built by <strong>[Tejaswini Velpula]</strong></p>
    <p>🔗 <a href='https://linkedin.com/in/tejaswini-velpula' target='_blank'>LinkedIn</a> | 
    🐙 <a href='https://github.com/Tej-v' target='_blank'>GitHub</a></p>
    <p><small>Powered by OpenAI GPT-3.5 & Streamlit</small></p>
</div>
""", unsafe_allow_html=True)

