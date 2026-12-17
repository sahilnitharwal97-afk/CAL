
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="RGB Color Mixer",
    page_icon="🎨",
    layout="centered"
)

# Title
st.title("🎨 RGB Color Mixer")
st.write("Adjust RGB values and click the Color button.")

st.divider()

# RGB Scales
R_scale = st.slider("Red", 0, 255, 0)
G_scale = st.slider("Green", 0, 255, 0)
B_scale = st.slider("Blue", 0, 255, 0)

# Color button
if st.button("Color"):
    
    # Make color
    color = f"#{R_scale:02x}{G_scale:02x}{B_scale:02x}"

    # Change background preview
    st.markdown(
        f"""
        <div style="
            background-color: {color};
            height: 200px;
            border-radius: 15px;
            border: 2px solid white;
            ">
        </div>
        """,
        unsafe_allow_html=True
    )

    st.success(f"Color Generated: {color}")

    st.write("Red:", R_scale)
    st.write("Green:", G_scale)
    st.write("Blue:", B_scale)
