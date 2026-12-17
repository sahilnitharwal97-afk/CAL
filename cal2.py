
import streamlit as st
import math

# Page configuration
st.set_page_config(
    page_title="Scientific Calculator",
    page_icon="🧮",
    layout="centered"
)

# Initialize session state
if "display" not in st.session_state:
    st.session_state.display = "0"

if "first_number" not in st.session_state:
    st.session_state.first_number = None

if "operator" not in st.session_state:
    st.session_state.operator = None

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
h1 {
    text-align: center;
    color: #60A5FA;
}
div.stButton > button {
    width: 100%;
    height: 48px;
    background-color: #15803D;
    color: white;
    font-size: 18px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# Calculator functions
def get_digit(digit):
    if st.session_state.display == "0":
        st.session_state.display = str(digit)
    else:
        st.session_state.display += str(digit)


def clear():
    st.session_state.display = "0"
    st.session_state.first_number = None
    st.session_state.operator = None


def get_operator(op):
    try:
        st.session_state.first_number = float(
            st.session_state.display
        )
        st.session_state.operator = op
        st.session_state.display = "0"
    except ValueError:
        st.session_state.display = "Error"


def get_result():
    try:
        first = st.session_state.first_number
        second = float(st.session_state.display)
        op = st.session_state.operator

        if first is None or op is None:
            return

        if op == "+":
            result = first + second
        elif op == "-":
            result = first - second
        elif op == "*":
            result = first * second
        elif op == "/":
            result = first / second if second != 0 else "Error"
        elif op == "^":
            result = first ** second
        else:
            result = "Error"

        if result != "Error":
            st.session_state.display = str(
                round(result, 8)
            )
        else:
            st.session_state.display = "Error"

        st.session_state.first_number = None
        st.session_state.operator = None

    except (ValueError, OverflowError, ZeroDivisionError):
        st.session_state.display = "Error"


# Scientific functions
def scientific_function(func):
    try:
        x = float(st.session_state.display)

        if func == "sin":
            result = math.sin(math.radians(x))
        elif func == "cos":
            result = math.cos(math.radians(x))
        elif func == "tan":
            result = math.tan(math.radians(x))
        elif func == "sqrt":
            result = math.sqrt(x)
        elif func == "square":
            result = x ** 2
        elif func == "log":
            result = math.log10(x)
        elif func == "ln":
            result = math.log(x)
        elif func == "factorial":
            if x < 0 or not x.is_integer():
                raise ValueError
            result = math.factorial(int(x))
        elif func == "1/x":
            result = 1 / x
        elif func == "pi":
            result = math.pi
        elif func == "abs":
            result = abs(x)

        st.session_state.display = str(round(result, 8))

    except (ValueError, ZeroDivisionError, OverflowError):
        st.session_state.display = "Error"


# Title
st.title("🧮 Scientific Calculator")
st.caption("Python + Streamlit Scientific Calculator")

st.divider()

# Display
st.subheader("Display")
st.text_input(
    "Result",
    key="display",
    disabled=True
)

st.divider()

# Scientific buttons
st.subheader("Scientific Functions")

scientific_buttons = [
    ("sin", "sin"),
    ("cos", "cos"),
    ("tan", "tan"),
    ("√", "sqrt"),
    ("x²", "square"),
    ("log", "log"),
    ("ln", "ln"),
    ("n!", "factorial"),
    ("1/x", "1/x"),
    ("π", "pi"),
    ("|x|", "abs")
]

cols = st.columns(4)

for i, (label, func) in enumerate(scientific_buttons):
    with cols[i % 4]:
        if st.button(label, key=f"sci_{func}"):
            scientific_function(func)
            st.rerun()

st.divider()

# Number buttons
st.subheader("Number Pad")

buttons = [
    ["7", "8", "9", "+"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "*"],
    ["C", "0", "=", "/"]
]

for row in buttons:
    cols = st.columns(4)

    for i, btn in enumerate(row):
        with cols[i]:
            if st.button(btn, key=f"num_{btn}_{row[0]}"):
                if btn.isdigit():
                    get_digit(btn)
                elif btn == "C":
                    clear()
                elif btn == "=":
                    get_result()
                else:
                    get_operator(btn)

                st.rerun()

# Power operation
st.divider()

col1, col2 = st.columns(2)

with col1:
    if st.button("xʸ  Power"):
        get_operator("^")
        st.rerun()

with col2:
    if st.button("Clear All"):
        clear()
        st.rerun()

st.caption("Developed using Python and Streamlit")
