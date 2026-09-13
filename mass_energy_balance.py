import streamlit as st
import pandas as pd


def mass_energy_balance_section():
    st.header("Mass & Energy Balance")
    st.caption("Built around the problem-solving style used in an introductory Felder & Rousseau course.")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Mixing Solver",
        "Dilution Solver",
        "One-Unknown Component Balance",
        "Reaction Conversion Solver",
        "Composition Tools",
        "Drying & Evaporation"
    ])

    with tab1:
        st.subheader("Mixing / Component Balance")

        col1, col2 = st.columns(2)

        with col1:
            F1 = st.number_input("Stream 1 flow rate", min_value=0.0, value=100.0, key="meb_mix_F1")
            x1 = st.number_input(
                "Stream 1 fraction of A",
                min_value=0.0,
                max_value=1.0,
                value=0.20,
                key="meb_mix_x1"
            )

        with col2:
            F2 = st.number_input("Stream 2 flow rate", min_value=0.0, value=50.0, key="meb_mix_F2")
            x2 = st.number_input(
                "Stream 2 fraction of A",
                min_value=0.0,
                max_value=1.0,
                value=0.80,
                key="meb_mix_x2"
            )

        if st.button("Solve Mixing Balance", key="meb_mix_solve"):
            F_out = F1 + F2

            if F_out == 0:
                st.error("Total outlet flow cannot be zero.")
            else:
                A1 = F1 * x1
                A2 = F2 * x2
                A_total = A1 + A2
                x_out = A_total / F_out

                st.subheader("Equation Setup")
                st.latex(r"F_{out}=F_1+F_2")
                st.latex(r"F_{out}x_{out}=F_1x_1+F_2x_2")

                st.subheader("Results")
                st.success(f"Outlet flow rate = {F_out:.4f}")
                st.success(f"Outlet fraction of A = {x_out:.4f}")
                st.write(f"Outlet percent A = {x_out * 100:.2f}%")

                df = pd.DataFrame({
                    "Stream": ["Stream 1", "Stream 2", "Outlet"],
                    "Total Flow": [F1, F2, F_out],
                    "Fraction A": [x1, x2, x_out],
                    "Amount of A": [A1, A2, A_total],
                    "Amount of non-A": [F1 - A1, F2 - A2, F_out - A_total]
                })
                st.subheader("Component Balance Table")
                st.dataframe(df, use_container_width=True)

    with tab2:
        st.subheader("Dilution Solver")
        st.write("Use this when adding pure solvent to lower the concentration of a solution.")

        initial_flow = st.number_input(
            "Initial solution flow rate",
            min_value=0.0,
            value=100.0,
            key="meb_dil_Fi"
        )
        initial_x = st.number_input(
            "Initial fraction of solute",
            min_value=0.0,
            max_value=1.0,
            value=0.40,
            key="meb_dil_xi"
        )
        final_x = st.number_input(
            "Desired final fraction of solute",
            min_value=0.0001,
            max_value=1.0,
            value=0.15,
            key="meb_dil_xf"
        )

        if st.button("Solve Dilution", key="meb_dil_solve"):
            if final_x >= initial_x:
                st.warning("For pure-solvent dilution, the final concentration must be below the initial concentration.")
            else:
                solute_amount = initial_flow * initial_x
                final_flow = solute_amount / final_x
                solvent_added = final_flow - initial_flow

                st.subheader("Equation Setup")
                st.latex(r"F_i x_i=F_f x_f")
                st.latex(r"F_f=\frac{F_i x_i}{x_f}")
                st.latex(r"\text{Solvent Added}=F_f-F_i")

                st.subheader("Results")
                st.success(f"Final flow rate = {final_flow:.4f}")
                st.success(f"Solvent added = {solvent_added:.4f}")

                df = pd.DataFrame({
                    "Quantity": [
                        "Initial flow",
                        "Initial solute fraction",
                        "Solute amount",
                        "Final solute fraction",
                        "Final flow",
                        "Solvent added"
                    ],
                    "Value": [
                        initial_flow,
                        initial_x,
                        solute_amount,
                        final_x,
                        final_flow,
                        solvent_added
                    ]
                })
                st.dataframe(df, use_container_width=True)

    with tab3:
        st.subheader("One-Unknown Component Balance")
        st.write("Solves a simple conserved-component relationship:")
        st.latex(r"F_{in}x_{in}=F_{out}x_{out}")

        solve_for = st.selectbox(
            "What do you want to solve for?",
            ["Outlet Flow", "Feed Flow", "Feed Composition", "Outlet Composition"],
            key="meb_one_unknown_choice"
        )

        if solve_for == "Outlet Flow":
            F_in = st.number_input("Feed flow rate", min_value=0.0, value=100.0, key="meb_ou1_Fin")
            x_in = st.number_input("Feed fraction of A", min_value=0.0, max_value=1.0, value=0.40, key="meb_ou1_xin")
            x_out = st.number_input("Outlet fraction of A", min_value=0.0001, max_value=1.0, value=0.20, key="meb_ou1_xout")

            if st.button("Solve Outlet Flow", key="meb_ou1_solve"):
                F_out = (F_in * x_in) / x_out
                st.success(f"Outlet flow rate = {F_out:.4f}")

        elif solve_for == "Feed Flow":
            F_out = st.number_input("Outlet flow rate", min_value=0.0, value=200.0, key="meb_ou2_Fout")
            x_in = st.number_input("Feed fraction of A", min_value=0.0001, max_value=1.0, value=0.40, key="meb_ou2_xin")
            x_out = st.number_input("Outlet fraction of A", min_value=0.0, max_value=1.0, value=0.20, key="meb_ou2_xout")

            if st.button("Solve Feed Flow", key="meb_ou2_solve"):
                F_in = (F_out * x_out) / x_in
                st.success(f"Feed flow rate = {F_in:.4f}")

        elif solve_for == "Feed Composition":
            F_in = st.number_input("Feed flow rate", min_value=0.0001, value=100.0, key="meb_ou3_Fin")
            F_out = st.number_input("Outlet flow rate", min_value=0.0, value=200.0, key="meb_ou3_Fout")
            x_out = st.number_input("Outlet fraction of A", min_value=0.0, max_value=1.0, value=0.20, key="meb_ou3_xout")

            if st.button("Solve Feed Composition", key="meb_ou3_solve"):
                x_in = (F_out * x_out) / F_in
                st.success(f"Feed fraction of A = {x_in:.4f}")
                st.write(f"Feed percent A = {x_in * 100:.2f}%")

        elif solve_for == "Outlet Composition":
            F_in = st.number_input("Feed flow rate", min_value=0.0, value=100.0, key="meb_ou4_Fin")
            x_in = st.number_input("Feed fraction of A", min_value=0.0, max_value=1.0, value=0.40, key="meb_ou4_xin")
            F_out = st.number_input("Outlet flow rate", min_value=0.0001, value=200.0, key="meb_ou4_Fout")

            if st.button("Solve Outlet Composition", key="meb_ou4_solve"):
                x_out = (F_in * x_in) / F_out
                st.success(f"Outlet fraction of A = {x_out:.4f}")
                st.write(f"Outlet percent A = {x_out * 100:.2f}%")

    with tab4:
        st.subheader("Reaction Conversion Solver")
        st.write("Conversion-based reaction balance using the style emphasized in introductory material-balance problems.")
        st.latex(r"\text{Conversion}=\frac{\text{moles reacted}}{\text{moles fed}}")
        st.write("General reaction:")
        st.latex(r"aA+bB\rightarrow cC+dD")

        col1, col2 = st.columns(2)

        with col1:
            reactant_a = st.text_input("Reactant A name", value="CH4", key="meb_rxn_A_name")
            coeff_a = st.number_input("Coefficient of A", min_value=0.0001, value=1.0, key="meb_rxn_A_coeff")
            reactant_b = st.text_input("Reactant B name", value="O2", key="meb_rxn_B_name")
            coeff_b = st.number_input("Coefficient of B", min_value=0.0001, value=2.0, key="meb_rxn_B_coeff")

        with col2:
            product_c = st.text_input("Product C name", value="CO2", key="meb_rxn_C_name")
            coeff_c = st.number_input("Coefficient of C", min_value=0.0001, value=1.0, key="meb_rxn_C_coeff")
            product_d = st.text_input("Product D name", value="H2O", key="meb_rxn_D_name")
            coeff_d = st.number_input("Coefficient of D", min_value=0.0001, value=2.0, key="meb_rxn_D_coeff")

        st.divider()

        col3, col4 = st.columns(2)
        with col3:
            feed_a = st.number_input(f"Moles of {reactant_a} fed", min_value=0.0, value=100.0, key="meb_rxn_A_feed")
            feed_b = st.number_input(f"Moles of {reactant_b} fed", min_value=0.0, value=250.0, key="meb_rxn_B_feed")

        with col4:
            basis_reactant = st.selectbox(
                "Conversion is based on which reactant?",
                [reactant_a, reactant_b],
                key="meb_rxn_basis"
            )
            conversion_percent = st.number_input(
                "Percent conversion",
                min_value=0.0,
                max_value=100.0,
                value=80.0,
                key="meb_rxn_conversion"
            )

        if st.button("Solve Reaction Balance", key="meb_rxn_solve"):
            conversion = conversion_percent / 100

            if basis_reactant == reactant_a:
                reacted_a = feed_a * conversion
                reaction_ratio = reacted_a / coeff_a
                reacted_b = coeff_b * reaction_ratio
            else:
                reacted_b = feed_b * conversion
                reaction_ratio = reacted_b / coeff_b
                reacted_a = coeff_a * reaction_ratio

            produced_c = coeff_c * reaction_ratio
            produced_d = coeff_d * reaction_ratio

            out_a = feed_a - reacted_a
            out_b = feed_b - reacted_b
            out_c = produced_c
            out_d = produced_d

            if out_a < -1e-9 or out_b < -1e-9:
                st.error("This conversion is impossible because it consumes more reactant than was fed.")
            else:
                total_out = out_a + out_b + out_c + out_d

                st.subheader("Equation Setup")
                st.write("Reaction:")
                st.latex(
                    rf"{coeff_a:g}\,{reactant_a}+{coeff_b:g}\,{reactant_b}"
                    rf"\rightarrow {coeff_c:g}\,{product_c}+{coeff_d:g}\,{product_d}"
                )

                st.subheader("Reaction Table")
                df = pd.DataFrame({
                    "Species": [reactant_a, reactant_b, product_c, product_d],
                    "In": [feed_a, feed_b, 0.0, 0.0],
                    "Reacted / Produced": [-reacted_a, -reacted_b, produced_c, produced_d],
                    "Out": [out_a, out_b, out_c, out_d]
                })
                st.dataframe(df, use_container_width=True)

                st.subheader("Results")
                st.success(f"{reactant_a} out = {out_a:.4f}")
                st.success(f"{reactant_b} out = {out_b:.4f}")
                st.success(f"{product_c} produced = {out_c:.4f}")
                st.success(f"{product_d} produced = {out_d:.4f}")

                if total_out > 0:
                    composition_df = pd.DataFrame({
                        "Species": [reactant_a, reactant_b, product_c, product_d],
                        "Outlet Moles": [out_a, out_b, out_c, out_d],
                        "Mole Fraction": [
                            out_a / total_out,
                            out_b / total_out,
                            out_c / total_out,
                            out_d / total_out
                        ]
                    })
                    st.subheader("Outlet Composition")
                    st.dataframe(composition_df, use_container_width=True)

                st.info("This version assumes two reactants and two products, with no inert species yet.")

    with tab5:
        st.subheader("Composition & Concentration Tools")

        tool = st.selectbox(
            "Choose a tool",
            [
                "Average Molecular Weight",
                "Molarity from Mass Percent and Specific Gravity",
                "Mass Flow to Component Molar Flow"
            ],
            key="meb_comp_tool"
        )

        if tool == "Average Molecular Weight":
            st.write("Use this when mole fractions and molecular weights are known.")

            num_species = st.number_input(
                "Number of species",
                min_value=2,
                max_value=6,
                value=2,
                step=1,
                key="meb_avgmw_n"
            )

            species_data = []
            for i in range(int(num_species)):
                st.write(f"Species {i + 1}")
                col1, col2, col3 = st.columns(3)

                with col1:
                    name = st.text_input(
                        f"Species name {i + 1}",
                        value=f"Species {i + 1}",
                        key=f"meb_avgmw_name_{i}"
                    )
                with col2:
                    mw = st.number_input(
                        f"MW of species {i + 1}",
                        min_value=0.0001,
                        value=28.0,
                        key=f"meb_avgmw_mw_{i}"
                    )
                with col3:
                    mole_percent = st.number_input(
                        f"Mole % of species {i + 1}",
                        min_value=0.0,
                        max_value=100.0,
                        value=50.0,
                        key=f"meb_avgmw_y_{i}"
                    )

                species_data.append({
                    "Species": name,
                    "MW": mw,
                    "Mole %": mole_percent,
                    "Mole Fraction": mole_percent / 100
                })

            if st.button("Calculate Average Molecular Weight", key="meb_avgmw_solve"):
                total_mole_percent = sum(item["Mole %"] for item in species_data)

                if abs(total_mole_percent - 100) > 0.01:
                    st.warning(f"Your mole percents add to {total_mole_percent:.2f}%, not 100%.")
                else:
                    avg_mw = sum(item["MW"] * item["Mole Fraction"] for item in species_data)
                    st.latex(r"\overline{MW}=\sum y_iMW_i")
                    st.success(f"Average molecular weight = {avg_mw:.4f}")

                    df = pd.DataFrame(species_data)
                    df["Contribution to Avg MW"] = df["MW"] * df["Mole Fraction"]
                    st.dataframe(df, use_container_width=True)

        elif tool == "Molarity from Mass Percent and Specific Gravity":
            st.write("Use this for concentrated-solution problems.")

            mass_percent = st.number_input(
                "Mass percent solute",
                min_value=0.0,
                max_value=100.0,
                value=70.0,
                key="meb_molarity_wt"
            )
            solute_mw = st.number_input(
                "Solute molecular weight, g/mol",
                min_value=0.0001,
                value=63.01,
                key="meb_molarity_mw"
            )
            specific_gravity = st.number_input(
                "Specific gravity of solution",
                min_value=0.0001,
                value=1.42,
                key="meb_molarity_sg"
            )

            if st.button("Calculate Molarity", key="meb_molarity_solve"):
                density_g_per_ml = specific_gravity
                density_g_per_l = density_g_per_ml * 1000
                solute_mass_g_per_l = density_g_per_l * (mass_percent / 100)
                molarity = solute_mass_g_per_l / solute_mw

                st.subheader("Equation Setup")
                st.latex(r"\rho_{\text{solution}}=SG\,\rho_{\text{water}}")
                st.latex(r"M=\frac{\text{moles solute}}{\text{L solution}}")

                st.subheader("Results")
                st.success(f"Solution density = {density_g_per_ml:.4f} g/mL")
                st.success(f"Solute mass per liter = {solute_mass_g_per_l:.4f} g/L")
                st.success(f"Molarity = {molarity:.4f} mol/L")

                df = pd.DataFrame({
                    "Quantity": [
                        "Mass percent solute",
                        "Specific gravity",
                        "Density",
                        "Solute MW",
                        "Solute mass per liter",
                        "Molarity"
                    ],
                    "Value": [
                        mass_percent,
                        specific_gravity,
                        density_g_per_ml,
                        solute_mw,
                        solute_mass_g_per_l,
                        molarity
                    ],
                    "Units": ["%", "dimensionless", "g/mL", "g/mol", "g/L", "mol/L"]
                })
                st.dataframe(df, use_container_width=True)

        elif tool == "Mass Flow to Component Molar Flow":
            st.write("Use this when total mass flow and mole-percent composition are given.")

            total_mass_flow = st.number_input(
                "Total mass flow rate",
                min_value=0.0,
                value=200.0,
                key="meb_massflow_total"
            )
            mass_flow_units = st.selectbox(
                "Mass flow units",
                ["kg/min", "kg/hr", "g/min", "lbm/hr"],
                key="meb_massflow_units"
            )
            num_species = st.number_input(
                "Number of species",
                min_value=2,
                max_value=6,
                value=2,
                step=1,
                key="meb_massflow_n"
            )

            species_data = []
            for i in range(int(num_species)):
                st.write(f"Species {i + 1}")
                col1, col2, col3 = st.columns(3)

                with col1:
                    name = st.text_input(
                        f"Species name {i + 1}",
                        value=f"Species {i + 1}",
                        key=f"meb_massflow_name_{i}"
                    )
                with col2:
                    mw = st.number_input(
                        f"MW of species {i + 1}, kg/kmol",
                        min_value=0.0001,
                        value=28.0,
                        key=f"meb_massflow_mw_{i}"
                    )
                with col3:
                    mole_percent = st.number_input(
                        f"Mole % of species {i + 1}",
                        min_value=0.0,
                        max_value=100.0,
                        value=50.0,
                        key=f"meb_massflow_y_{i}"
                    )

                species_data.append({
                    "Species": name,
                    "MW": mw,
                    "Mole %": mole_percent,
                    "Mole Fraction": mole_percent / 100
                })

            target_species = st.selectbox(
                "Component to find molar flow for",
                [item["Species"] for item in species_data],
                key="meb_massflow_target"
            )

            if st.button("Calculate Component Molar Flow", key="meb_massflow_solve"):
                total_mole_percent = sum(item["Mole %"] for item in species_data)

                if abs(total_mole_percent - 100) > 0.01:
                    st.warning(f"Your mole percents add to {total_mole_percent:.2f}%, not 100%.")
                else:
                    avg_mw = sum(item["MW"] * item["Mole Fraction"] for item in species_data)

                    if mass_flow_units == "kg/min":
                        total_kg_per_min = total_mass_flow
                    elif mass_flow_units == "kg/hr":
                        total_kg_per_min = total_mass_flow / 60
                    elif mass_flow_units == "g/min":
                        total_kg_per_min = total_mass_flow / 1000
                    else:
                        total_kg_per_min = total_mass_flow * 0.45359237 / 60

                    total_kmol_per_min = total_kg_per_min / avg_mw
                    target = next(item for item in species_data if item["Species"] == target_species)
                    component_kmol_per_min = total_kmol_per_min * target["Mole Fraction"]

                    st.subheader("Equation Setup")
                    st.latex(r"\overline{MW}=\sum y_iMW_i")
                    st.latex(r"\dot n_{total}=\frac{\dot m_{total}}{\overline{MW}}")
                    st.latex(r"\dot n_i=y_i\dot n_{total}")

                    st.subheader("Results")
                    st.success(f"Average molecular weight = {avg_mw:.4f} kg/kmol")
                    st.success(f"Total molar flow = {total_kmol_per_min:.6f} kmol/min")
                    st.success(f"{target_species} molar flow = {component_kmol_per_min:.6f} kmol/min")

                    df = pd.DataFrame(species_data)
                    df["Component Molar Flow, kmol/min"] = [
                        total_kmol_per_min * item["Mole Fraction"] for item in species_data
                    ]
                    st.dataframe(df, use_container_width=True)

    with tab6:
        st.subheader("Drying & Evaporation")

        tool = st.selectbox(
            "Choose a tool",
            ["Dryer Solver", "Moisture Basis Converter", "Evaporator Solver"],
            key="meb_drying_tool"
        )

        if tool == "Dryer Solver":
            st.write("Use this for drying problems where water is removed and dry solids remain constant.")

            feed_flow = st.number_input(
                "Feed flow rate",
                min_value=0.0,
                value=100.0,
                key="meb_dryer_feed_flow"
            )
            feed_water_percent = st.number_input(
                "Feed water wt%",
                min_value=0.0,
                max_value=100.0,
                value=60.0,
                key="meb_dryer_feed_water"
            )
            product_water_percent = st.number_input(
                "Product water wt%",
                min_value=0.0,
                max_value=100.0,
                value=25.0,
                key="meb_dryer_product_water"
            )

            if st.button("Solve Dryer", key="meb_dryer_solve"):
                feed_water_frac = feed_water_percent / 100
                product_water_frac = product_water_percent / 100

                feed_solids_frac = 1 - feed_water_frac
                product_solids_frac = 1 - product_water_frac

                solids_in = feed_flow * feed_solids_frac
                water_in = feed_flow * feed_water_frac

                if product_solids_frac <= 0:
                    st.error("Product cannot be 100% water.")
                elif product_water_percent >= feed_water_percent:
                    st.warning("For a drying operation, product water wt% should normally be lower than feed water wt%.")
                else:
                    product_flow = solids_in / product_solids_frac
                    water_out_product = product_flow * product_water_frac
                    water_evaporated = water_in - water_out_product
                    percent_water_removed = (water_evaporated / water_in * 100) if water_in > 0 else 0

                    st.subheader("Equation Setup")
                    st.latex(r"\text{Dry solids in}=\text{Dry solids out}")
                    st.latex(r"F(1-x_{w,F})=P(1-x_{w,P})")
                    st.latex(r"\text{Water evaporated}=Fx_{w,F}-Px_{w,P}")

                    st.subheader("Results")
                    st.success(f"Product flow rate = {product_flow:.4f}")
                    st.success(f"Water evaporated = {water_evaporated:.4f}")
                    st.success(f"Percent of entering water evaporated = {percent_water_removed:.2f}%")

                    df = pd.DataFrame({
                        "Stream": ["Feed", "Dried Product", "Evaporated Water"],
                        "Total Flow": [feed_flow, product_flow, water_evaporated],
                        "Water": [water_in, water_out_product, water_evaporated],
                        "Dry Solids": [solids_in, solids_in, 0.0]
                    })
                    st.dataframe(df, use_container_width=True)

        elif tool == "Moisture Basis Converter":
            st.write("Convert between wet-basis and dry-basis moisture content.")

            conversion_type = st.selectbox(
                "Conversion type",
                ["Wet Basis to Dry Basis", "Dry Basis to Wet Basis"],
                key="meb_moisture_type"
            )

            if conversion_type == "Wet Basis to Dry Basis":
                wet_basis_percent = st.number_input(
                    "Moisture content, wet basis %",
                    min_value=0.0,
                    max_value=99.999,
                    value=20.0,
                    key="meb_moisture_wb"
                )

                if st.button("Convert to Dry Basis", key="meb_moisture_to_db"):
                    x_wb = wet_basis_percent / 100
                    x_db = x_wb / (1 - x_wb)

                    st.latex(r"X_{DB}=\frac{X_{WB}}{1-X_{WB}}")
                    st.success(f"Moisture content, dry basis = {x_db:.4f}")
                    st.write(f"Dry basis percent = {x_db * 100:.2f}%")

            else:
                dry_basis_percent = st.number_input(
                    "Moisture content, dry basis %",
                    min_value=0.0,
                    value=25.0,
                    key="meb_moisture_db"
                )

                if st.button("Convert to Wet Basis", key="meb_moisture_to_wb"):
                    x_db = dry_basis_percent / 100
                    x_wb = x_db / (1 + x_db)

                    st.latex(r"X_{WB}=\frac{X_{DB}}{1+X_{DB}}")
                    st.success(f"Moisture content, wet basis = {x_wb:.4f}")
                    st.write(f"Wet basis percent = {x_wb * 100:.2f}%")

        elif tool == "Evaporator Solver":
            st.write("Use this when water is evaporated to concentrate a nonvolatile solute.")

            feed_flow = st.number_input(
                "Feed flow rate",
                min_value=0.0,
                value=1000.0,
                key="meb_evap_feed_flow"
            )
            feed_solute_percent = st.number_input(
                "Feed solute wt%",
                min_value=0.0,
                max_value=100.0,
                value=10.0,
                key="meb_evap_feed_solute"
            )
            product_solute_percent = st.number_input(
                "Product solute wt%",
                min_value=0.0001,
                max_value=100.0,
                value=40.0,
                key="meb_evap_product_solute"
            )

            if st.button("Solve Evaporator", key="meb_evap_solve"):
                if product_solute_percent <= feed_solute_percent:
                    st.warning("For concentration by evaporation, product solute wt% must exceed feed solute wt%.")
                else:
                    feed_solute_frac = feed_solute_percent / 100
                    product_solute_frac = product_solute_percent / 100

                    solute_in = feed_flow * feed_solute_frac
                    water_in = feed_flow - solute_in
                    product_flow = solute_in / product_solute_frac
                    water_out_product = product_flow - solute_in
                    water_evaporated = water_in - water_out_product

                    st.subheader("Equation Setup")
                    st.latex(r"\text{Solute in}=\text{Solute out}")
                    st.latex(r"Fx_F=Px_P")
                    st.latex(r"P=\frac{Fx_F}{x_P}")

                    st.subheader("Results")
                    st.success(f"Product flow rate = {product_flow:.4f}")
                    st.success(f"Water evaporated = {water_evaporated:.4f}")

                    df = pd.DataFrame({
                        "Stream": ["Feed", "Concentrated Product", "Evaporated Water"],
                        "Total Flow": [feed_flow, product_flow, water_evaporated],
                        "Solute": [solute_in, solute_in, 0.0],
                        "Water": [water_in, water_out_product, water_evaporated]
                    })
                    st.dataframe(df, use_container_width=True)
                    