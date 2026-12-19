                "text/csv"
            )

    elif selected_page == "Platform Data":
        hero("Platform data", "Explore the core data behind MealMint.")

        tab1, tab2, tab3, tab4 = st.tabs([
            "Restaurants", "Menu", "Wallets", "MealMint Flex"
        ])

        with tab1:
            st.dataframe(query("SELECT * FROM restaurants"), use_container_width=True, hide_index=True)

        with tab2:
            st.dataframe(query("SELECT * FROM menu"), use_container_width=True, hide_index=True)

        with tab3:
            st.dataframe(query("SELECT * FROM wallets"), use_container_width=True, hide_index=True)

        with tab4:
            st.dataframe(query("SELECT * FROM flex_records"), use_container_width=True, hide_index=True)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#82928A;font-size:12px;'>"
    "🥑 <b>MealMint</b> — Order Food. Pay Smart. Grow Together."
    "<br>Academic prototype • All payments and financing features are simulated."
    "</p>",
    unsafe_allow_html=True
)
