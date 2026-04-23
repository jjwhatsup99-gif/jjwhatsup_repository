import streamlit as st

# 1. Page Configuration (Wide layout often looks better for top bars)
st.set_page_config(layout="wide")
st.markdown("""
    <style>
        /* Reduce top and side whitespace */
        .block-container {
            padding-top: 2rem !important;
            padding-bottom: 0rem !important;
            padding-left: 5rem !important;
            padding-right: 5rem !important;
        }
        
        /* Optional: Give the whole app a soft background color */
        .stApp {
            background-color: #777777;
        }
    </style>
""", unsafe_allow_html=True)

# 2. Define your page content as functions (Your existing code)
def home():
    st.header("Current Stock")
    st.write("This is a simple message to the user.")
    name = st.text_input("Enter Item Name:")
    quantity = st.number_input("How many are in stock?", min_value=0, step=1)
    category = st.selectbox("Category", ["Shoes", "Costumes", "Accessories"])
    if st.button("Add to Inventory"):
        st.success(f"Added {quantity} {name} to {category}!")

def jazz():
    st.write("this is the jazz page")

def search():
    st.write("this is the search page")

def search2():
    st.write("this is the settings page")

# 3. Setup Pages and Initialize Navigation (Hidden)
pages = [
    st.Page(home, title="Home", icon=":material/home:"),
    st.Page(jazz, title="Jazz", icon=":material/bar_chart:"),
    st.Page(search, title="Search", icon=":material/search:"),
    st.Page(search2, title="Settings", icon=":material/settings:")
]

# position="hidden" lets us build our own custom menu
current_page = st.navigation(pages, position="hidden")

# 4. Create Centered Custom Menu
# Branding
st.image(r"C:\Users\James\Documents\Hailey Dance Inventory\Helmet.jpg", width=100)
st.title("PHS Dance Inventory")

# Centering with columns
_, col1, col2, col3, col4, _ = st.columns([2, 1, 1, 1, 1, 2])

with col1:
    st.page_link(pages[0], label="Home", icon=":material/home:")
with col2:
    st.page_link(pages[1], label="Jazz", icon=":material/bar_chart:")
with col3:
    st.page_link(pages[2], label="Search", icon=":material/search:")
with col4:
    st.page_link(pages[3], label="Settings", icon=":material/settings:")

st.divider()

# 5. Run the current page content
current_page.run()
