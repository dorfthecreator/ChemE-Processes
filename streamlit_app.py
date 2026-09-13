import math
import streamlit as st

try:
    import pubchempy as pcp
except Exception:
    pcp = None

try:
    from CoolProp.CoolProp import PropsSI
except Exception:
    PropsSI = None

from mass_energy_balance import mass_energy_balance_section

st.set_page_config(
    page_title="ChemE Process Toolkit",
    page_icon="⚗️",
    layout="wide"
)

st.title("Chemical Engineering Process Toolkit")
st.write(
    "A practical toolkit for chemical engineering calculations. "
    "The Mass & Energy Balance section is the main focus while the app continues to grow."
)

tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "Unit Conversion",
    "Reynolds Number",
    "Heat Exchanger",
    "Chemical Property Finder",
    "Pressure Drop",
    "Mixture Properties",
    "Mass & Energy Balance"
])

with tab1:
    st.header("Unit Conversions")

    conversion_type = st.selectbox(
        "Choose conversion type",
        ["Length", "Volume", "Mass", "Force", "Pressure", "Temperature", "Energy"],
        key="unit_conversion_type"
    )

    value = st.number_input("Enter value", value=1.0, key="unit_conversion_value")

    if conversion_type == "Length":
        unit = st.selectbox(
            "Convert from",
            ["Meters", "Feet", "Inches", "Centimeters"],
            key="length_from"
        )
        if unit == "Meters":
            meters = value
        elif unit == "Feet":
            meters = value / 3.28084
        elif unit == "Inches":
            meters = value / 39.3701
        else:
            meters = value / 100

        st.write(f"{meters:.6g} meters")
        st.write(f"{meters * 3.28084:.6g} feet")
        st.write(f"{meters * 39.3701:.6g} inches")
        st.write(f"{meters * 100:.6g} centimeters")

    elif conversion_type == "Volume":
        unit = st.selectbox(
            "Convert from",
            ["Liters", "Milliliters", "Cubic Meters", "Gallons"],
            key="volume_from"
        )
        if unit == "Liters":
            liters = value
        elif unit == "Milliliters":
            liters = value / 1000
        elif unit == "Cubic Meters":
            liters = value * 1000
        else:
            liters = value * 3.785411784

        st.write(f"{liters:.6g} liters")
        st.write(f"{liters * 1000:.6g} milliliters")
        st.write(f"{liters / 1000:.6g} cubic meters")
        st.write(f"{liters / 3.785411784:.6g} US gallons")

    elif conversion_type == "Mass":
        unit = st.selectbox(
            "Convert from",
            ["Kilograms", "Grams", "Pounds"],
            key="mass_from"
        )
        if unit == "Kilograms":
            kg = value
        elif unit == "Grams":
            kg = value / 1000
        else:
            kg = value * 0.45359237

        st.write(f"{kg:.6g} kilograms")
        st.write(f"{kg * 1000:.6g} grams")
        st.write(f"{kg / 0.45359237:.6g} pounds")

    elif conversion_type == "Force":
        unit = st.selectbox(
            "Convert from",
            ["Newtons", "Pound-force"],
            key="force_from"
        )
        newtons = value if unit == "Newtons" else value * 4.4482216153
        st.write(f"{newtons:.6g} newtons")
        st.write(f"{newtons / 4.4482216153:.6g} lbf")

    elif conversion_type == "Pressure":
        unit = st.selectbox(
            "Convert from",
            ["Pa", "kPa", "bar", "atm", "psi"],
            key="pressure_from"
        )
        to_pa = {
            "Pa": 1.0,
            "kPa": 1000.0,
            "bar": 100000.0,
            "atm": 101325.0,
            "psi": 6894.757293
        }
        pa = value * to_pa[unit]
        st.write(f"{pa:.6g} Pa")
        st.write(f"{pa / 1000:.6g} kPa")
        st.write(f"{pa / 100000:.6g} bar")
        st.write(f"{pa / 101325:.6g} atm")
        st.write(f"{pa / 6894.757293:.6g} psi")

    elif conversion_type == "Temperature":
        unit = st.selectbox(
            "Convert from",
            ["Celsius", "Fahrenheit", "Kelvin"],
            key="temperature_from"
        )
        if unit == "Celsius":
            c = value
        elif unit == "Fahrenheit":
            c = (value - 32) * 5 / 9
        else:
            c = value - 273.15

        st.write(f"{c:.6g} °C")
        st.write(f"{c * 9/5 + 32:.6g} °F")
        st.write(f"{c + 273.15:.6g} K")

    elif conversion_type == "Energy":
        unit = st.selectbox(
            "Convert from",
            ["J", "kJ", "cal", "kcal", "Btu"],
            key="energy_from"
        )
        to_j = {
            "J": 1.0,
            "kJ": 1000.0,
            "cal": 4.184,
            "kcal": 4184.0,
            "Btu": 1055.05585262
        }
        joules = value * to_j[unit]
        st.write(f"{joules:.6g} J")
        st.write(f"{joules / 1000:.6g} kJ")
        st.write(f"{joules / 4.184:.6g} cal")
        st.write(f"{joules / 4184:.6g} kcal")
        st.write(f"{joules / 1055.05585262:.6g} Btu")

with tab2:
    st.header("Reynolds Number Calculator")

    rho = st.number_input("Density, ρ (kg/m³)", min_value=0.0, value=1000.0, key="re_rho")
    velocity = st.number_input("Average velocity, v (m/s)", min_value=0.0, value=1.0, key="re_v")
    diameter = st.number_input("Pipe diameter, D (m)", min_value=0.0, value=0.05, key="re_d")
    viscosity = st.number_input(
        "Dynamic viscosity, μ (Pa·s)",
        min_value=0.000000001,
        value=0.001,
        format="%.6f",
        key="re_mu"
    )

    if st.button("Calculate Reynolds Number", key="re_solve"):
        reynolds = rho * velocity * diameter / viscosity
        st.latex(r"Re=\frac{\rho vD}{\mu}")
        st.success(f"Re = {reynolds:,.2f}")

        if reynolds < 2300:
            st.write("Flow regime: **Laminar**")
        elif reynolds < 4000:
            st.write("Flow regime: **Transitional**")
        else:
            st.write("Flow regime: **Turbulent**")

with tab3:
    st.header("Heat Exchanger Calculator")
    st.write("Log Mean Temperature Difference (LMTD) calculator.")

    arrangement = st.selectbox(
        "Flow arrangement",
        ["Counterflow", "Parallel flow"],
        key="hx_arrangement"
    )

    th_in = st.number_input("Hot inlet temperature", value=150.0, key="hx_th_in")
    th_out = st.number_input("Hot outlet temperature", value=100.0, key="hx_th_out")
    tc_in = st.number_input("Cold inlet temperature", value=20.0, key="hx_tc_in")
    tc_out = st.number_input("Cold outlet temperature", value=60.0, key="hx_tc_out")

    if st.button("Calculate LMTD", key="hx_solve"):
        if arrangement == "Counterflow":
            dt1 = th_in - tc_out
            dt2 = th_out - tc_in
        else:
            dt1 = th_in - tc_in
            dt2 = th_out - tc_out

        if dt1 <= 0 or dt2 <= 0:
            st.error("Both terminal temperature differences must be positive for this simple LMTD calculation.")
        elif abs(dt1 - dt2) < 1e-12:
            lmtd = dt1
            st.success(f"LMTD = {lmtd:.4f}")
        else:
            lmtd = (dt1 - dt2) / math.log(dt1 / dt2)
            st.latex(r"LMTD=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}")
            st.success(f"LMTD = {lmtd:.4f}")

with tab4:
    st.header("Chemical Property Finder")
    st.write("Search PubChem by compound name.")

    query = st.text_input("Compound name", value="water", key="chem_query")

    if st.button("Search Compound", key="chem_search"):
        if pcp is None:
            st.error("PubChemPy is not installed. Add `pubchempy` to requirements.txt.")
        else:
            try:
                compounds = pcp.get_compounds(query, "name")
                if not compounds:
                    st.warning("No compound found.")
                else:
                    c = compounds[0]
                    st.write(f"**CID:** {getattr(c, 'cid', 'N/A')}")
                    st.write(f"**Molecular formula:** {getattr(c, 'molecular_formula', 'N/A')}")
                    st.write(f"**Molecular weight:** {getattr(c, 'molecular_weight', 'N/A')}")
                    st.write(f"**IUPAC name:** {getattr(c, 'iupac_name', 'N/A')}")
                    st.write(f"**Canonical SMILES:** {getattr(c, 'canonical_smiles', 'N/A')}")
            except Exception as exc:
                st.error(f"PubChem lookup failed: {exc}")

with tab5:
    st.header("Pressure Drop Calculator")
    st.write("Darcy–Weisbach pressure-drop calculation.")

    f = st.number_input("Darcy friction factor, f", min_value=0.0, value=0.02, key="pd_f")
    length = st.number_input("Pipe length, L (m)", min_value=0.0, value=10.0, key="pd_l")
    diameter = st.number_input("Pipe diameter, D (m)", min_value=0.000001, value=0.05, key="pd_d")
    density = st.number_input("Fluid density, ρ (kg/m³)", min_value=0.0, value=1000.0, key="pd_rho")
    velocity = st.number_input("Average velocity, v (m/s)", min_value=0.0, value=1.0, key="pd_v")

    if st.button("Calculate Pressure Drop", key="pd_solve"):
        dp = f * (length / diameter) * (density * velocity**2 / 2)
        st.latex(r"\Delta P=f\frac{L}{D}\frac{\rho v^2}{2}")
        st.success(f"Pressure drop = {dp:,.2f} Pa")
        st.write(f"{dp/1000:,.4f} kPa")

with tab6:
    st.header("Mixture Properties")
    st.write("Simple binary-mixture calculations.")

    m1 = st.number_input("Component 1 mass", min_value=0.0, value=40.0, key="mixprop_m1")
    m2 = st.number_input("Component 2 mass", min_value=0.0, value=60.0, key="mixprop_m2")
    mw1 = st.number_input("Component 1 MW", min_value=0.000001, value=18.015, key="mixprop_mw1")
    mw2 = st.number_input("Component 2 MW", min_value=0.000001, value=46.07, key="mixprop_mw2")

    if st.button("Calculate Mixture Fractions", key="mixprop_solve"):
        total_mass = m1 + m2
        if total_mass <= 0:
            st.error("Total mass must be greater than zero.")
        else:
            w1 = m1 / total_mass
            w2 = m2 / total_mass
            n1 = m1 / mw1
            n2 = m2 / mw2
            nt = n1 + n2
            x1 = n1 / nt
            x2 = n2 / nt
            st.write(f"Component 1 mass fraction = {w1:.4f}")
            st.write(f"Component 2 mass fraction = {w2:.4f}")
            st.write(f"Component 1 mole fraction = {x1:.4f}")
            st.write(f"Component 2 mole fraction = {x2:.4f}")

with tab7:
    mass_energy_balance_section()
