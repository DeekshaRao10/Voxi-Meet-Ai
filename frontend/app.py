import streamlit as st
from streamlit_option_menu import option_menu
import requests

st.set_page_config(
    page_title="VoxaMeet AI",
    page_icon="🎤",
    layout="wide"
)

with st.sidebar:

    st.title("🎤 VoxaMeet AI")
    st.caption("AI Webinar Registration Assistant")

    selected = option_menu(
        menu_title="Navigation",
        options=[
            "Register Webinar",
            "PersonaPlex Assistant",
            "Schedule",
            "Admin Dashboard"
        ],
        icons=[
            "pencil-square",
            "mic",
            "calendar-event",
            "bar-chart"
        ],
        default_index=0
    )

# --------------------------------------------------
# REGISTER PAGE
# --------------------------------------------------

if selected == "Register Webinar":

    st.title("📝 Webinar Registration")

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input("Name")

        email = st.text_input("Email")

        phone = st.text_input("Phone Number")

    with col2:

        webinar = st.text_input("Webinar Name")

        webinar_date = st.date_input(
            "Webinar Date"
        )

        webinar_time = st.time_input(
            "Webinar Time"
        )

        platform = st.selectbox(
            "Platform",
            [
                "Zoom",
                "Google Calendar"
            ]
        )

    if st.button("Register"):

        payload = {
            "name": name,
            "email": email,
            "phone": phone,
            "webinar": webinar,
            "webinar_date": str(webinar_date),
            "webinar_time": str(webinar_time),
            "platform": platform
        }

        try:

            response = requests.post(
                "http://127.0.0.1:8000/register",
                json=payload
            )

            if response.status_code == 200:

                st.success(
                    "Registration Saved Successfully"
                )

            else:

                st.error(
                    "Registration Failed"
                )

        except Exception as e:

            st.error(
                f"Connection Error: {e}"
            )

# --------------------------------------------------
# PERSONAPLEX PAGE
# --------------------------------------------------

elif selected == "PersonaPlex Assistant":

    st.title("🎤 PersonaPlex Assistant")

    st.info(
        "PersonaPlex integration will be added here."
    )

    st.button(
        "🎤 Start Voice Registration",
        use_container_width=True
    )

# --------------------------------------------------
# SCHEDULE PAGE
# --------------------------------------------------

elif selected == "Schedule":

    st.title("📅 Webinar Schedule")

    st.info(
        "No webinar schedules available."
    )

# --------------------------------------------------
# ADMIN DASHBOARD
# --------------------------------------------------

elif selected == "Admin Dashboard":

    st.title("📊 Admin Dashboard")

    try:

        response = requests.get(
            "http://127.0.0.1:8000/registrations"
        )

        if response.status_code == 200:

            registrations = response.json()[
                "registrations"
            ]

            st.metric(
                "Total Registrations",
                len(registrations)
            )

            st.markdown("---")

            if registrations:

                dashboard_data = []

                for row in registrations:

                    dashboard_data.append(
                        {
                            "ID": row[0],
                            "Name": row[1],
                            "Email": row[2],
                            "Phone": row[3],
                            "Webinar": row[4],
                            "Date": row[5],
                            "Time": row[6],
                            "Platform": row[7]
                        }
                    )

                st.dataframe(
                    dashboard_data,
                    use_container_width=True
                )

            else:

                st.info(
                    "No registrations found."
                )

    except Exception as e:

        st.error(
            f"Connection Error: {e}"
        )